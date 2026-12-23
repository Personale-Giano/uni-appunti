"""Scarica da solo il materiale nuovo da Moodle UniTo (i-learn Informatica) e dal tutorato MDAG.

Usa il token dell'app Moodle (lo stesso dell'app sul telefono), quindi niente browser e niente login
a ogni controllo. Il token sta FUORI dal repo pubblico: C:/Users/admin/.uni_sync/tokens.json

  python -X utf8 sync_moodle.py                 # scarica tutto ciò che è nuovo o cambiato + annunci nuovi
  python -X utf8 sync_moodle.py --elenco        # dice cosa c'è di nuovo senza scaricare
  python -X utf8 sync_moodle.py --verifica      # controlla che i token funzionino (e chi è l'utente)
  python -X utf8 sync_moodle.py --salva-token <sito> "moodlemobile://token=..."   # salva un token nuovo
  python -X utf8 sync_moodle.py --login tutorato   # chiede utente e password NEL TERMINALE (non salvata), salva il token

I file finiscono nello specchio _sistema/fonti/_moodle/<sito>/<corso>/<sezione>/... (ignorato da git);
lo stato (file e annunci già visti) è in _sistema/moodle_sync_stato.json.
Alla fine stampa un riepilogo e lo scrive in _sistema/moodle_sync_ultimo.md.
"""
import base64, hashlib, html, json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

AGENTE = Path(__file__).resolve().parents[2]
SISTEMA = AGENTE / "_sistema"
SPECCHIO = SISTEMA / "fonti" / "_moodle"
STATO = SISTEMA / "moodle_sync_stato.json"
ULTIMO = SISTEMA / "moodle_sync_ultimo.md"
TOKENS = Path.home() / ".uni_sync" / "tokens.json"

SITI = {
    "ilearn": "https://informatica.i-learn.unito.it",
    "tutorato": "https://tutoratoonline.orientamente.unito.it",
}
# corsi da saltare anche se iscritti (archivi già scaricati a parte)
ESCLUDI = {"tutorato": {1235, 1170, 1072}}
MAX_MB = 300  # file più grandi: segnalati, non scaricati


def carica(p, vuoto):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else vuoto


def salva(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def pulito(s, n=90):
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", str(s)).strip(" .")
    return (s or "_")[:n]


def appiattisci(params, prefisso=""):
    out = {}
    for k, v in params.items():
        chiave = f"{prefisso}[{k}]" if prefisso else str(k)
        if isinstance(v, dict):
            out.update(appiattisci(v, chiave))
        elif isinstance(v, (list, tuple)):
            out.update(appiattisci(dict(enumerate(v)), chiave))
        else:
            out[chiave] = v
    return out


class Sito:
    def __init__(self, nome, token):
        self.nome, self.base, self.token = nome, SITI[nome], token

    def ws(self, funzione, **params):
        dati = {"wstoken": self.token, "wsfunction": funzione, "moodlewsrestformat": "json", **appiattisci(params)}
        req = urllib.request.Request(f"{self.base}/webservice/rest/server.php",
                                     data=urllib.parse.urlencode(dati).encode(), method="POST")
        with urllib.request.urlopen(req, timeout=60) as r:
            d = json.load(r)
        if isinstance(d, dict) and d.get("exception"):
            raise RuntimeError(f"{self.nome} {funzione}: {d.get('errorcode')} {d.get('message')}")
        return d

    def scarica(self, url, dest):
        sep = "&" if "?" in url else "?"
        url = url.replace("/pluginfile.php/", "/webservice/pluginfile.php/") if "/webservice/" not in url else url
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(dest.suffix + ".parziale")
        with urllib.request.urlopen(f"{url}{sep}token={self.token}", timeout=300) as r, open(tmp, "wb") as f:
            while blocco := r.read(1 << 20):
                f.write(blocco)
        tmp.replace(dest)


def salva_token(nome, testo):
    m = re.search(r"token=([A-Za-z0-9+/=_-]+)", testo)
    grezzo = m.group(1) if m else testo.strip()
    try:
        parti = base64.b64decode(grezzo + "=" * (-len(grezzo) % 4)).decode().split(":::")
        token = parti[1] if len(parti) > 1 else parti[0]
    except Exception:
        token = grezzo
    if not re.fullmatch(r"[0-9a-f]{32}", token):
        sys.exit("Il testo non contiene un token Moodle valido.")
    t = carica(TOKENS, {})
    t[nome] = token
    salva(TOKENS, t)
    info = Sito(nome, token).ws("core_webservice_get_site_info")
    print(f"token di {nome} salvato: utente {info.get('username')}, sito {info.get('sitename')}")


def login(nome):
    import getpass
    utente = input(f"Nome utente per {SITI[nome]}: ").strip()
    password = getpass.getpass("Password (non si vede mentre scrivi, non viene salvata): ")
    dati = urllib.parse.urlencode({"username": utente, "password": password, "service": "moodle_mobile_app"}).encode()
    with urllib.request.urlopen(urllib.request.Request(f"{SITI[nome]}/login/token.php", data=dati, method="POST"), timeout=60) as r:
        d = json.load(r)
    del password
    if not d.get("token"):
        sys.exit(f"Accesso non riuscito: {d.get('error') or d}")
    salva_token(nome, d["token"])


def in_chiaro(t):
    """Testo HTML di Moodle senza marcatori."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t or ""))).strip()


def testi_del_corso(s, corso, sezioni):
    """Testi che non sono file: sommari di sezione, etichette, quiz e resoconti nelle attività «lezione».

    Aggiunta del 23 dic 2026: le registrazioni di Programmazione sono link dentro le etichette e i
    resoconti di Mate corso B sono attività «lezione», quindi prima non li vedeva nessuno.
    Restituisce (chiave, sezione, nome, html).
    """
    for sez in sezioni:
        yield f"sez{sez['id']}", sez.get("name", ""), "sommario", sez.get("summary") or ""
        for mod in sez.get("modules", []):
            if mod.get("modname") in ("label", "quiz"):
                yield f"mod{mod['id']}", sez.get("name", ""), f"{mod['modname']} {in_chiaro(mod.get('name'))[:60]}", \
                    (mod.get("description") or "") or (mod.get("name") or "")
    if any(m.get("modname") == "lesson" for z in sezioni for m in z.get("modules", [])):
        for x in s.ws("mod_lesson_get_lessons_by_courses", courseids=[corso["id"]]).get("lessons", []):
            yield f"lesson{x['id']}", "attività lezione", x.get("name", ""), x.get("intro") or ""


def main():
    args = sys.argv[1:]
    if args[:1] == ["--salva-token"]:
        return salva_token(args[1], args[2])
    if args[:1] == ["--login"]:
        return login(args[1])
    tokens = carica(TOKENS, {})
    if not tokens:
        sys.exit(f"Nessun token in {TOKENS}: serve fare una volta la procedura del token (vedi skill /moodle).")
    solo_elenco, verifica = "--elenco" in args, "--verifica" in args
    stato = carica(STATO, {"file": {}, "annunci": {}, "link": {}})
    stato.setdefault("testi", {})
    testi_nuovi = []
    nuovi, cambiati, grossi, annunci, link_nuovi, errori = [], [], [], [], [], []

    for nome, token in tokens.items():
        s = Sito(nome, token)
        try:
            info = s.ws("core_webservice_get_site_info")
        except Exception as e:
            errori.append(f"{nome}: token non valido o scaduto ({e}). Rifare la procedura del token.")
            continue
        if verifica:
            print(f"{nome}: ok, utente {info.get('username')}")
            continue
        corsi = [c for c in s.ws("core_enrol_get_users_courses", userid=info["userid"])
                 if c["id"] not in ESCLUDI.get(nome, set())]
        for c in corsi:
            cartella_corso = SPECCHIO / nome / f"{c['id']}_{pulito(c.get('shortname') or c['fullname'], 60)}"
            try:
                sezioni = s.ws("core_course_get_contents", courseid=c["id"])
            except Exception as e:
                errori.append(f"{nome} corso {c['id']}: {e}")
                continue
            for sez in sezioni:
                for mod in sez.get("modules", []):
                    if mod.get("modname") == "url":
                        for cont in mod.get("contents", []):
                            k = f"{nome}|{mod['id']}"
                            if cont.get("fileurl") and k not in stato["link"]:
                                stato["link"][k] = cont["fileurl"]
                                link_nuovi.append(f"[{c['fullname']}] {mod['name']}: {cont['fileurl']}")
                        continue
                    for cont in mod.get("contents", []) or []:
                        if cont.get("type") != "file" or not cont.get("fileurl"):
                            continue
                        k = f"{nome}|{cont['fileurl'].split('?')[0]}"
                        firma = f"{cont.get('timemodified')}|{cont.get('filesize')}"
                        prima = stato["file"].get(k)
                        if prima and prima["firma"] == firma:
                            continue
                        dest = cartella_corso / pulito(f"{sez.get('section', 0):02d} {sez.get('name', '')}", 70) / pulito(mod.get("name", ""), 70)
                        for parte in (cont.get("filepath") or "/").strip("/").split("/"):
                            if parte:
                                dest = dest / pulito(parte, 70)
                        nome_file = cont["filename"]
                        if "." not in nome_file[-6:] and cont.get("mimetype") == "application/pdf":
                            nome_file += ".pdf"
                        dest = dest / pulito(nome_file, 120)
                        riga = {"corso": c["fullname"], "sezione": sez.get("name", ""), "modulo": mod.get("name", ""),
                                "file": cont["filename"], "mb": round((cont.get("filesize") or 0) / 1e6, 2),
                                "percorso": str(dest.relative_to(AGENTE)).replace("\\", "/")}
                        if (cont.get("filesize") or 0) > MAX_MB * 1e6:
                            grossi.append(riga); continue
                        if not solo_elenco:
                            try:
                                s.scarica(cont["fileurl"], dest)
                            except Exception as e:
                                errori.append(f"{cont['filename']}: {e}"); continue
                            stato["file"][k] = {"firma": firma, "percorso": riga["percorso"], "quando": time.strftime("%Y-%m-%d %H:%M")}
                        (cambiati if prima else nuovi).append(riga)
                        # pagine HTML (es. «Registrazione delle lezioni» di Fondamenti): estrai i link Webex nuovi
                        if not solo_elenco and dest.suffix.lower() in (".html", ".htm") and dest.exists():
                            testo_html = dest.read_text(encoding="utf-8", errors="ignore")
                            for url in dict.fromkeys(re.findall(r'https://unito\.webex\.com/[^"\'<>\s]+', testo_html)):
                                kw = f"{nome}|webex|{url}"
                                if kw not in stato["link"]:
                                    stato["link"][kw] = url
                                    link_nuovi.append(f"[{c['fullname']}] {mod.get('name', '')} (dentro {cont['filename']}): {url}")
            # testi della pagina (sommari, etichette, quiz, resoconti) e link Webex che contengono
            try:
                for chiave, sezione, titolo, corpo in testi_del_corso(s, c, sezioni):
                    chiaro = in_chiaro(corpo)
                    if not chiaro:
                        continue
                    k = f"{nome}|{chiave}"
                    impronta = hashlib.md5(chiaro.encode("utf-8")).hexdigest()
                    if stato["testi"].get(k) != impronta:
                        stato["testi"][k] = impronta
                        testi_nuovi.append(f"[{c['fullname']}] {sezione} › {titolo}: {chiaro[:700]}")
                    for url in dict.fromkeys(re.findall(r'https://unito\.webex\.com/[^"\'<>\s]+', html.unescape(corpo))):
                        kw = f"{nome}|webex|{url}"
                        if kw not in stato["link"]:
                            stato["link"][kw] = url
                            link_nuovi.append(f"[{c['fullname']}] {sezione} › {titolo}: {url}")
            except Exception as e:
                errori.append(f"{nome} testi corso {c['id']}: {e}")
            # annunci e forum
            try:
                forum = s.ws("mod_forum_get_forums_by_courses", courseids=[c["id"]])
            except Exception as e:
                errori.append(f"{nome} forum corso {c['id']}: {e}"); forum = []
            for f in forum:
                if f.get("type") not in ("news", "general"):
                    continue
                try:
                    disc = s.ws("mod_forum_get_forum_discussions", forumid=f["id"], page=0, perpage=15).get("discussions", [])
                except Exception as e:
                    errori.append(f"forum {f['id']}: {e}"); continue
                for d in disc:
                    k = f"{nome}|{d['discussion']}"
                    if k in stato["annunci"]:
                        continue
                    testo = re.sub(r"<[^>]+>", " ", d.get("message", ""))
                    testo = re.sub(r"\s+", " ", testo).strip()
                    annunci.append({"corso": c["fullname"], "forum": f["name"], "titolo": d.get("name"),
                                    "data": time.strftime("%d/%m/%Y", time.localtime(d.get("created") or d.get("timemodified", 0))),
                                    "testo": testo[:1200]})
                    if not solo_elenco:
                        stato["annunci"][k] = d.get("timemodified")
    if verifica:
        for e in errori: print(e)
        return
    if not solo_elenco:
        stato["ultimo_controllo"] = time.strftime("%Y-%m-%d %H:%M")
        salva(STATO, stato)

    r = [f"# Controllo Moodle del {time.strftime('%d/%m/%Y %H:%M')}" + (" (solo elenco)" if solo_elenco else ""), ""]
    for titolo, lista in (("File nuovi", nuovi), ("File aggiornati", cambiati)):
        r.append(f"## {titolo}: {len(lista)}")
        r += [f"- [{x['corso']}] {x['sezione']} › {x['modulo']} › **{x['file']}** ({x['mb']} MB) → `{x['percorso']}`" for x in lista]
        r.append("")
    if grossi:
        r.append(f"## File oltre {MAX_MB} MB, non scaricati: {len(grossi)}")
        r += [f"- [{x['corso']}] {x['file']} ({x['mb']} MB)" for x in grossi]; r.append("")
    r.append(f"## Annunci e messaggi nuovi: {len(annunci)}")
    for a in annunci:
        r += [f"### [{a['corso']}] {a['titolo']} ({a['data']}, {a['forum']})", a["testo"], ""]
    if testi_nuovi:
        r.append(f"## Testi nuovi o cambiati (resoconti, etichette, quiz): {len(testi_nuovi)}")
        r += [f"- {x}" for x in testi_nuovi]; r.append("")
    if link_nuovi:
        r.append(f"## Link nuovi (es. registrazioni Webex): {len(link_nuovi)}")
        r += [f"- {x}" for x in link_nuovi]; r.append("")
    if errori:
        r.append("## Errori"); r += [f"- {e}" for e in errori]
    testo = "\n".join(r)
    ULTIMO.write_text(testo, encoding="utf-8")
    print(testo)


if __name__ == "__main__":
    main()
