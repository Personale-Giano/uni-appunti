"""Formulario interattivo di Matematica discreta per il Quaderno online.

Legge  _sistema/formulario/mate_contenuti.json  (contenuti verificati: non si modificano qui)
e      _sistema/formulario/strumenti.js         (strumenti di calcolo, testati da test_strumenti.js)
e scrive una pagina autosufficiente (CSS e JS inline, solo i Google Fonts del Quaderno come risorsa esterna).

Uso: python formulario_html.py                      -> scrive _sistema/formulario/matematica-discreta.html
     python formulario_html.py <cartella_uscita>    -> scrive <cartella_uscita>/formulario/matematica-discreta.html
Opzioni: --subito   non aspetta il JSON: se manca o è incompleto si ferma subito.
Variabile FORMULARIO_JSON: percorso di un JSON diverso (per le prove).

Se il JSON non c'è ancora o è incompleto (manca una delle chiavi sezioni, decisore_combinatoria, metodi)
lo script lo ricontrolla ogni 60 secondi, al massimo per 30 minuti, poi si ferma con un messaggio chiaro.
"""
import html
import json
import os
import re
import sys
import time
import unicodedata
from datetime import date
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
BASE = SCRIPTS.parent
CARTELLA = BASE / "formulario"
JSON_PATH = Path(os.environ.get("FORMULARIO_JSON") or CARTELLA / "mate_contenuti.json")
STRUMENTI_JS = CARTELLA / "strumenti.js"
NOME_FILE = "matematica-discreta.html"
COLORE = ("#b8302c", "#ff9188")          # Matematica discreta: chiaro, scuro (come in schemi_html.py)
ESAME = date(2027, 1, 19)
RIASSUNTO = "../riassunti/matematica-discreta.html"
CHIAVI = ("sezioni", "decisore_combinatoria", "metodi")
TIPI = {"definizione": "Definizione", "formula": "Formula", "teorema": "Teorema", "metodo": "Metodo",
        "tabella": "Tabella", "trappola": "Trappola", "esempio": "Esempio"}
ESAME_TXT = {3: "Esce quasi sempre all'esame", 2: "Esce spesso all'esame", 1: "Esce a volte all'esame"}
ATTESA_PASSO, ATTESA_MAX = 60, 30 * 60


# ---------------------------------------------------------------- lettura del JSON
def prova_a_leggere():
    """(dati, None) se il JSON è completo, altrimenti (None, motivo)."""
    if not JSON_PATH.exists():
        return None, f"il file {JSON_PATH} non esiste ancora"
    try:
        dati = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        return None, f"il file {JSON_PATH.name} non è ancora un JSON valido ({e.__class__.__name__}: {e})"
    if not isinstance(dati, dict):
        return None, f"{JSON_PATH.name} non contiene un oggetto JSON"
    mancano = [k for k in CHIAVI if not isinstance(dati.get(k), list) or not dati.get(k)]
    if mancano:
        return None, f"in {JSON_PATH.name} mancano (o sono vuote) le chiavi: {', '.join(mancano)}"
    return dati, None


def aspetta_json(subito):
    inizio = time.monotonic()
    while True:
        dati, motivo = prova_a_leggere()
        if dati:
            return dati
        passato = time.monotonic() - inizio
        if subito or passato + ATTESA_PASSO > ATTESA_MAX:
            print(f"ERRORE: non posso generare il formulario: {motivo}.")
            print("Il JSON dei contenuti deve avere le chiavi «sezioni», «decisore_combinatoria» e «metodi».")
            if not subito:
                print(f"Ho aspettato {int(passato // 60)} minuti senza successo.")
            sys.exit(2)
        print(f"In attesa del JSON: {motivo}. Ricontrollo tra {ATTESA_PASSO} secondi "
              f"(aspetto ancora al massimo {int((ATTESA_MAX - passato) // 60)} minuti).", flush=True)
        time.sleep(ATTESA_PASSO)


def ident(t, pref=""):
    s = unicodedata.normalize("NFKD", str(t)).encode("ascii", "ignore").decode().lower()
    return pref + (re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "x")


def lista_cap(c):
    if c is None or c == "":
        return []
    if isinstance(c, (int, float)):
        return [int(c)]
    if isinstance(c, str):
        return [int(x) for x in re.findall(r"\d+", c)]
    return [int(x) for x in c if str(x).strip().isdigit()]


def controlla(dati):
    """Errori bloccanti e avvisi. Non tocca il contenuto matematico: normalizza solo id, cap, esame."""
    errori, avvisi, visti = [], [], set()
    for i, s in enumerate(dati["sezioni"]):
        dove = f"sezione {i + 1}"
        if not s.get("titolo"):
            errori.append(f"{dove}: manca il titolo")
        s["_id"] = ident(s.get("id") or s.get("titolo") or f"s{i}")
        s["_cap"] = lista_cap(s.get("capitoli"))
        if not isinstance(s.get("voci"), list):
            errori.append(f"{dove} ({s.get('titolo')}): manca la lista «voci»"); s["voci"] = []
        for j, v in enumerate(s["voci"]):
            d2 = f"{dove}, voce {j + 1} ({v.get('titolo', '?')})"
            if not v.get("titolo"):
                errori.append(f"{d2}: manca il titolo")
            if not (v.get("testo") or v.get("formula")):
                errori.append(f"{d2}: mancano sia il testo sia la formula")
            t = v.get("tipo")
            if t not in TIPI:
                avvisi.append(f"{d2}: tipo «{t}» sconosciuto, lo tratto come «definizione»")
                v["tipo"] = "definizione"
            try:
                v["_esame"] = max(0, min(3, int(v.get("esame") or 0)))
            except (TypeError, ValueError):
                avvisi.append(f"{d2}: «esame» non numerico"); v["_esame"] = 0
            vid = ident(v.get("id") or v.get("titolo") or f"{i}-{j}")
            if vid in visti:
                avvisi.append(f"{d2}: id «{vid}» ripetuto, aggiungo un suffisso")
                k = 2
                while f"{vid}-{k}" in visti:
                    k += 1
                vid = f"{vid}-{k}"
            visti.add(vid)
            v["_id"] = vid
            v["_cap"] = lista_cap(v.get("cap"))
            if not isinstance(v.get("tag"), list):
                v["tag"] = [v["tag"]] if v.get("tag") else []
    ids = {n.get("id") for n in dati["decisore_combinatoria"]}
    for n in dati["decisore_combinatoria"]:
        if not n.get("domanda") or not n.get("risposte"):
            errori.append(f"decisore, nodo «{n.get('id')}»: mancano domanda o risposte")
        for r in n.get("risposte") or []:
            if r.get("va_a") and r["va_a"] not in ids:
                errori.append(f"decisore, nodo «{n.get('id')}»: la risposta «{r.get('testo')}» porta a «{r['va_a']}», che non esiste")
            if not r.get("va_a") and not r.get("formula"):
                avvisi.append(f"decisore, nodo «{n.get('id')}»: la risposta «{r.get('testo')}» non ha né «va_a» né «formula»")
    for k, m in enumerate(dati["metodi"]):
        m["_id"] = ident(m.get("id") or m.get("titolo") or f"m{k}", "")
        m["_cap"] = lista_cap(m.get("cap"))
        if not m.get("titolo") or not isinstance(m.get("passi"), list):
            errori.append(f"metodo {k + 1}: mancano il titolo o la lista dei passi")
    return errori, avvisi


# ---------------------------------------------------------------- HTML dei contenuti
def ricco(t):
    """HTML semplice dal JSON (verificato). Si toglie solo ciò che non deve mai finire in pagina."""
    t = str(t or "")
    t = re.sub(r"(?is)<\s*(script|style|iframe|object|embed)\b.*?(</\s*\1\s*>|$)", "", t)
    t = re.sub(r"(?i)\son\w+\s*=\s*(\"[^\"]*\"|'[^']*'|[^\s>]+)", "", t)
    t = re.sub(r"(?i)javascript:", "", t)
    return t.replace("\n", "<br>")


def proteggi(t):
    """Nelle formule le parentesi brevi non vanno a capo a metà: spazi non separabili dentro (n − k), (n + k − 1 su k)…"""
    return re.sub(r"\(([^()<>]{1,32})\)", lambda m: "(" + m.group(1).replace(" ", "\u00a0") + ")", str(t or ""))


def colonne_tabella(t):
    """Aggiunge data-col alle celle (dal titolo di colonna) così su telefono la tabella si impila in blocchi."""
    def tab(m):
        righe = re.findall(r"(?is)<tr>(.*?)</tr>", m.group(0))
        if not righe:
            return m.group(0)
        tit = [solo_testo(c).strip() for c in re.findall(r"(?is)<t[hd][^>]*>(.*?)</t[hd]>", righe[0])]
        out = "<table><tr class=\"tit\">" + righe[0] + "</tr>"
        for r in righe[1:]:
            k = [0]
            def cella(c):
                i = k[0]; k[0] += 1
                col = tit[i] if i < len(tit) else ""
                return f'<{c.group(1)} data-col="{html.escape(col, quote=True)}"{c.group(2)}>{proteggi(c.group(3))}</{c.group(1)}>'
            out += "<tr>" + re.sub(r"(?is)<(t[hd])([^>]*)>(.*?)</\1>", cella, r) + "</tr>"
        return out + "</table>"
    return re.sub(r"(?is)<table>.*?</table>", tab, t)


def solo_testo(t):
    return html.unescape(re.sub(r"<[^>]+>", " ", str(t or "")))


def att(t):
    return html.escape(str(t), quote=True)


def link_cap(caps, classe="cap"):
    return "".join(f'<a class="{classe}" href="{RIASSUNTO}#cap{c}" title="Rileggi il capitolo {c} nel riassunto">Cap. {c}</a>' for c in caps)


IC = {
    "cerca": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>',
    "tema": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor" stroke="none"/></svg>',
    "warn": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5 2.8 19.5h18.4z"/><path d="M12 10v4.2M12 17v.1"/></svg>',
    "stella": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3.6 2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/></svg>',
    "copia": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8.5" y="8.5" width="11" height="11" rx="2.2"/><path d="M15.5 8.5V6.2a1.7 1.7 0 0 0-1.7-1.7H6.2a1.7 1.7 0 0 0-1.7 1.7v7.6a1.7 1.7 0 0 0 1.7 1.7h2.3"/></svg>',
    "giu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m7 10 5 5 5-5"/></svg>',
    "libro": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21.5z"/><path d="M4 19V5.5"/></svg>',
    "bivio": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21v-7M12 14 6 8M12 14l6-6M6 8V4M6 4H3M6 4h3M18 8V4m0 0h-3m3 0h3"/></svg>',
    "calc": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8.5 7h7M8.5 11h.01M12 11h.01M15.5 11h.01M8.5 14.5h.01M12 14.5h.01M15.5 14.5h.01M8.5 18h.01M12 18h.01M15.5 18h.01"/></svg>',
    "passi": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 5.5h1.5v3M4 8.5h3M4 15.5c0-1 2.8-1 2.8.4 0 1-2.8 1.8-2.8 2.6h3"/></svg>',
    "stampa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 9V4h10v5M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2"/><rect x="7" y="14" width="10" height="7" rx="1"/></svg>',
    "lista": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/></svg>',
    "x": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
}

# icone ripetute in ogni scheda: un solo <symbol> nella pagina e un <use> nelle schede (pagina più leggera)
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24">{IC[k].split(">", 1)[1].rsplit("</svg>", 1)[0]}</symbol>' for k in ("stella", "copia", "giu", "warn")) + '</svg>'
USE = {k: f'<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{k}"/></svg>' for k in ("stella", "copia", "giu", "warn")}

# simbolo di riserva se il JSON non ha l'icona di una sezione
SIMBOLI = [("insiem", "∪"), ("induz", "ℕ"), ("relaz", "∼"), ("funz", "↦"), ("cardin", "#"), ("cassett", "#"),
           ("combin", "n!"), ("permut", "σ"), ("divis", "∣"), ("mcd", "∣"), ("congru", "≡"), ("eulero", "φ"), ("phi", "φ"),
           ("grupp", "G")]


def simbolo(s):
    if s.get("icona"):
        return str(s["icona"])
    t = ident(s.get("titolo", ""))
    return next((v for k, v in SIMBOLI if k in t), "§")


def voce_html(v, sez, extra=""):
    tipo = v["tipo"]
    vid = v["_id"]
    es = v["_esame"]
    # il testo della scheda lo legge il JS dalla pagina: qui solo ciò che non si vede (i tag).
    # Il titolo della sezione no: altrimenti «bezout» troverebbe tutte le schede di «Divisibilità, MCD, Bézout…»
    cerca = " ".join(map(str, v["tag"]))
    pips = ""
    if es:
        pips = (f'<span class="ex" title="{ESAME_TXT[es]}"><span class="pips" aria-hidden="true">' +
                "".join(f'<i class="{"on" if k < es else ""}"></i>' for k in range(3)) +
                f'</span><span class="ex-t">{"esame" if es >= 2 else ""}</span><span class="sr">{ESAME_TXT[es]}</span></span>')
    corpo = ""
    if tipo == "trappola":
        corpo += f'<span class="tr-ic">{USE["warn"]}</span>'
    if v.get("formula"):
        corpo += (f'<div class="f"><div class="f-in">{ricco(proteggi(v["formula"]))}</div>'
                  f'<button class="cp" type="button" aria-label="Copia la formula" title="Copia la formula">{USE["copia"]}</button></div>')
    if v.get("testo"):
        testo = colonne_tabella(v["testo"]) if "tab-comb" in extra else v["testo"]
        corpo += f'<div class="tx">{ricco(testo)}</div>'
    if v.get("esempio"):
        corpo += (f'<button class="es-b" type="button" aria-expanded="false" aria-controls="es-{vid}">{USE["giu"]}<span>Esempio</span></button>'
                  f'<div class="es-w" id="es-{vid}"><div class="es-in"><div class="es">{ricco(v["esempio"])}</div></div></div>')
    piede = link_cap(v["_cap"])
    return (f'<article class="voce t-{tipo}{extra}" id="voce-{vid}" data-id="{vid}" data-sez="{sez["_id"]}" data-tipo="{tipo}" data-esame="{es}" data-cerca="{att(cerca)}">'
            f'<header class="v-h"><span class="badge b-{tipo}">{TIPI[tipo]}</span>{pips}'
            f'<button class="star" type="button" aria-pressed="false" aria-label="Segna «{att(v.get("titolo", ""))}» da ripassare" title="Da ripassare">{USE["stella"]}</button></header>'
            f'<h3>{ricco(v.get("titolo", ""))}</h3>{corpo}'
            + (f'<footer class="v-f">{piede}</footer>' if piede else "") + '</article>')


CELLE_COMB = [  # (regex sul titolo della voce, nome, formula breve nella notazione del Quaderno)
    (r"disposizioni con ripetizion", "Disposizioni con ripetizione", "D<sup>r</sup><sub>n,k</sub> = n<sup>k</sup>"),
    (r"disposizioni(?! con)", "Disposizioni semplici", "D<sub>n,k</sub> = n!/(n − k)!"),
    (r"combinazioni con ripetizion", "Combinazioni con ripetizione", "C<sup>r</sup><sub>n,k</sub> = (k + n − 1 su k)"),
    (r"combinazioni(?! con)", "Combinazioni semplici", "C<sub>n,k</sub> = (n su k) = n!/(k!(n − k)!)"),
]


def tabella_combinatoria(s):
    """Tabella riassuntiva ordine × ripetizioni. Ogni casella rimanda alla scheda della sezione con lo stesso nome
    (e ai suoi capitoli), così i numeri di capitolo vengono sempre dal JSON."""
    def cella(k):
        rx, nome, f = CELLE_COMB[k]
        v = next((v for v in s["voci"] if v["tipo"] in ("formula", "definizione", "teorema") and re.search(rx, solo_testo(v.get("titolo", "")), re.I)), None)
        link = ""
        if v:
            link = f'<a class="cap" href="#voce-{v["_id"]}">Scheda</a>' + link_cap(v["_cap"])
        return f'<td><span class="nm">{nome}</span><span class="fm">{f}</span><span class="lk">{link}</span></td>'
    cerca = "tabella riassuntiva combinatoria ordine conta ripetizioni disposizioni combinazioni con ripetizione semplici quale formula"
    return (f'<article class="voce t-tabella tab-comb extra" id="voce-tabella-combinatoria" data-id="tabella-combinatoria" data-sez="{s["_id"]}" data-tipo="tabella" data-esame="3" data-cerca="{cerca}">'
            '<header class="v-h"><span class="badge b-tabella">Tabella</span>'
            '<span class="ex" title="Esce quasi sempre all\'esame"><span class="pips" aria-hidden="true"><i class="on"></i><i class="on"></i><i class="on"></i></span><span class="ex-t">esame</span><span class="sr">Esce quasi sempre all\'esame</span></span>'
            f'<button class="star" type="button" aria-pressed="false" aria-label="Segna la tabella da ripassare" title="Da ripassare">{IC["stella"]}</button></header>'
            '<h3>Quale formula? Ordine × ripetizioni</h3>'
            '<p class="tx">Si scelgono k oggetti da n. Prima domanda: <b>l’ordine conta?</b> Seconda: <b>si può ripetere?</b></p>'
            '<div class="tsc"><table class="tcomb"><thead><tr><th scope="col"><span class="sr">Ordine</span></th><th scope="col">con ripetizioni</th><th scope="col">senza ripetizioni</th></tr></thead><tbody>'
            f'<tr><th scope="row">l’ordine <b>conta</b></th>{cella(0)}{cella(1)}</tr>'
            f'<tr><th scope="row">l’ordine <b>non conta</b></th>{cella(2)}{cella(3)}</tr>'
            '</tbody></table></div>'
            '<p class="tx nota-tab"><a href="#decisore">Non sei sicuro? Usa «Quale formula uso?»</a></p></article>')


def titolo_html(t):
    """«ℤ_N^×» nei titoli (testo semplice nel JSON) diventa ℤ<sub>N</sub><sup>×</sup>."""
    t = html.escape(str(t))
    t = re.sub(r"_([A-Za-z0-9]+)", r"<sub>\1</sub>", t)
    return re.sub(r"\^([×*A-Za-z0-9+−-]+)", r"<sup>\1</sup>", t)


def sezione_html(s, i):
    n = f"{i + 1:02d}"
    quadro = None
    if "combin" in s["_id"] or "combin" in ident(s.get("titolo", "")):
        # la tabella ordine × ripetizioni del JSON va in testa e a tutta larghezza; se manca, la si costruisce
        quadro = next((v for v in s["voci"] if v["tipo"] == "tabella" and re.search(r"ordine", solo_testo(v.get("testo")), re.I)
                       and re.search(r"ripetizion", solo_testo(v.get("testo")), re.I)), None)
    voci = "".join(voce_html(v, s, " tab-comb" if v is quadro else "") for v in s["voci"] if v is not quadro)
    if quadro is not None:
        voci = voce_html(quadro, s, " tab-comb") + voci
    elif "combin" in s["_id"] or "combin" in ident(s.get("titolo", "")):
        voci = tabella_combinatoria(s) + voci
    caps = s["_cap"]
    capt = ""
    if caps:
        capt = f"Cap. {caps[0]}" if len(caps) == 1 else (f"Cap. {min(caps)}–{max(caps)}" if caps == list(range(min(caps), max(caps) + 1)) else "Cap. " + ", ".join(map(str, caps)))
    nv = len(s["voci"])
    return (f'<section class="sez" id="sez-{s["_id"]}" data-sez="{s["_id"]}" aria-labelledby="h-{s["_id"]}">'
            f'<header class="sez-h"><span class="num" aria-hidden="true">{n}</span><span class="sym" aria-hidden="true">{html.escape(simbolo(s))}</span>'
            f'<div class="sez-t"><h2 id="h-{s["_id"]}">{titolo_html(s["titolo"])}</h2>'
            f'<p>{nv} {"voce" if nv == 1 else "voci"}{" · " + capt if capt else ""}</p></div></header>'
            f'<div class="voci">{voci}</div></section>')


def metodo_html(m, sez_per_cap):
    passi = "".join(f"<li>{ricco(p)}</li>" for p in m["passi"])
    sez = sorted({sez_per_cap[c] for c in m["_cap"] if c in sez_per_cap})
    cerca = "metodo passo passo procedimento"
    mid = m["_id"]
    es = ""
    if m.get("esempio_svolto"):
        es = (f'<button class="es-b" type="button" aria-expanded="false" aria-controls="es-m-{mid}">{USE["giu"]}<span>Esempio svolto</span></button>'
              f'<div class="es-w" id="es-m-{mid}"><div class="es-in"><div class="es">{ricco(m["esempio_svolto"])}</div></div></div>')
    return (f'<article class="voce metodo" id="metodo-{mid}" data-id="m-{mid}" data-sez="{" ".join(sez)}" data-tipo="metodo" data-esame="2" data-cerca="{att(cerca)}">'
            f'<header class="v-h"><span class="badge b-metodo">Metodo</span>'
            f'<button class="star" type="button" aria-pressed="false" aria-label="Segna «{att(m["titolo"])}» da ripassare" title="Da ripassare">{USE["stella"]}</button></header>'
            f'<h3>{ricco(m["titolo"])}</h3><ol class="passi">{passi}</ol>{es}'
            + (f'<footer class="v-f">{link_cap(m["_cap"])}</footer>' if m["_cap"] else "") + '</article>')


# ---------------------------------------------------------------- strumenti di calcolo (moduli)
def campo(nome, etichetta, ph, segno=False, largo=False, area=False):
    im = "" if segno else ' inputmode="numeric"'
    if area:
        return (f'<label class="fld wide"><span>{etichetta}</span><textarea name="{nome}" rows="3" placeholder="{att(ph)}" '
                f'autocomplete="off" autocapitalize="off" spellcheck="false"></textarea></label>')
    return (f'<label class="fld{" wide" if largo else ""}"><span>{etichetta}</span><input name="{nome}" type="text"{im} placeholder="{att(ph)}" '
            f'autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="go"></label>')


STRUMENTI = [
    dict(id="mcd", nome="MCD e Bézout", sim="∣", cerca="mcd massimo comun divisore euclide esteso bezout identita divisioni successive risalita",
         descr="Algoritmo di Euclide: divisioni successive, poi la risalita fino all’identità di Bézout a·x + b·y = d.",
         forme=[dict(fn="mcd", campi=[campo("a", "a", "1156", True), campo("b", "b", "75", True)], esempi=[["1156", "75"], ["26125", "17043"], ["240", "46"]])]),
    dict(id="diofantea", nome="Equazione diofantea", sim="ax+by", cerca="equazione diofantea ax by c soluzioni intere particolare generale bezout",
         descr="ax + by = c: ha soluzioni intere se e solo se MCD(a, b) divide c. Trovo una soluzione particolare e quella generale.",
         forme=[dict(fn="diofantea", campi=[campo("a", "a", "1156", True), campo("b", "b", "75", True), campo("c", "c", "3", True)], esempi=[["1156", "75", "3"], ["6", "4", "10"], ["6", "4", "3"]])]),
    dict(id="inverso", nome="Inverso modulo N", sim="a⁻¹", cerca="inverso modulo n invertibile classe zn bezout",
         descr="[a] è invertibile in ℤ<sub>N</sub> se e solo se MCD(a, N) = 1. L’inverso è il coefficiente di a nell’identità di Bézout.",
         forme=[dict(fn="inverso", campi=[campo("a", "a", "35", True), campo("n", "modulo N", "97")], esempi=[["35", "97"], ["17", "60"], ["6", "9"]])]),
    dict(id="congruenza", nome="Congruenza lineare", sim="≡", cerca="congruenza lineare ax b mod n equazione classi soluzione",
         descr="ax ≡ b (mod N): con d = MCD(a, N), ci sono soluzioni se e solo se d divide b, e allora sono d classi.",
         forme=[dict(fn="congruenza", campi=[campo("a", "a", "12", True), campo("b", "b", "16", True), campo("n", "modulo N", "500")], esempi=[["12", "16", "500"], ["7", "3", "15"], ["4", "3", "6"]])]),
    dict(id="sistema", nome="Sistema di congruenze", sim="{≡", cerca="sistema congruenze teorema cinese del resto tcr moduli coprimi",
         descr="Teorema cinese del resto, con i moduli coprimi a due a due. Una congruenza per riga; vanno bene anche righe come «3x ≡ 2 (mod 5)».",
         forme=[dict(fn="sistema", campi=[campo("s", "Congruenze, una per riga", "x ≡ 2 (mod 3)\nx ≡ 3 (mod 5)\nx ≡ 2 (mod 7)", area=True)],
                     esempi=[["x ≡ 2 (mod 3)\nx ≡ 3 (mod 5)\nx ≡ 2 (mod 7)"], ["3x ≡ 2 (mod 5)\nx ≡ 1 (mod 4)"], ["x ≡ 1 (mod 4)\nx ≡ 3 (mod 6)"]])]),
    dict(id="phi", nome="φ di Eulero", sim="φ", cerca="phi fi eulero funzione totiente fattorizzazione zn elementi invertibili gruppo moltiplicativo",
         descr="Fattorizzo N e applico la formula del prodotto. Se N è piccolo elenco anche gli elementi di ℤ<sub>N</sub><sup>×</sup>.",
         forme=[dict(fn="phi", campi=[campo("n", "N", "90")], esempi=[["90"], ["97"], ["1000"]])]),
    dict(id="potenza", nome="Potenza modulare", sim="aᵏ", cerca="potenza modulare esponente resto mod quadrati ripetuti eulero fermat riduzione",
         descr="a<sup>k</sup> mod N con i quadrati ripetuti. Se MCD(a, N) = 1 prima riduco l’esponente modulo φ(N) (teorema di Eulero).",
         forme=[dict(fn="potenza", campi=[campo("a", "base a", "7", True), campo("k", "esponente k", "344"), campo("n", "modulo N", "18")], esempi=[["7", "344", "18"], ["3", "3199", "125"], ["6", "100", "9"]])]),
    dict(id="periodo", nome="Periodo in ℤ<sub>N</sub><sup>×</sup>", sim="o(a)", cerca="periodo ordine elemento gruppo moltiplicativo zn tabella potenze generatore sottogruppo ciclico lagrange",
         descr="Il più piccolo k ≥ 1 con a<sup>k</sup> ≡ 1. Il periodo divide φ(N): provo i divisori in ordine.",
         forme=[dict(fn="periodo", campi=[campo("a", "a", "3", True), campo("n", "modulo N", "7")], esempi=[["3", "7"], ["2", "15"], ["5", "18"]])]),
    dict(id="permutazione", nome="Permutazioni", sim="σ", cerca="permutazioni cicli disgiunti tipo periodo parita scambi inversa potenza sn trasposizioni",
         descr="Scrivi un prodotto di cicli, per esempio (1 3 5)(2 4)(1 2), oppure la riga delle immagini, per esempio 3 4 5 2 1. "
               "Composizione <b>da destra a sinistra</b>, come nel Quaderno.",
         forme=[dict(fn="permutazione", campi=[campo("s", "σ", "(1 2 4)(2 7)(4 5)", True, largo=True), campo("n", "n di Sₙ (facoltativo)", "7"), campo("k", "potenza σᵏ (facoltativo)", "3", True)],
                     esempi=[["(1 2 4)(2 7)(4 5)", "7", ""], ["(1 3 5)(2 4)(1 2)", "6", "2"], ["3 4 5 2 1", "", "-1"]]),
                dict(fn="contaTipo", titolo="Quante permutazioni di Sₙ hanno un certo tipo?", campi=[campo("n", "n", "8"), campo("t", "tipo", "3, 2, 2", True)],
                     esempi=[["8", "3, 2, 2"], ["6", "4"], ["7", "2, 2"]])]),
    dict(id="combinatoria", nome="Combinatoria", sim="n!", cerca="combinatoria fattoriale disposizioni combinazioni con ripetizione anagrammi binomiale coefficiente",
         descr="Il numero esatto (anche enorme) con la formula scritta accanto.",
         forme=[dict(fn="combinatoria", campi=[], esempi=[["combinazioni-r", "5", "7"], ["anagrammi", "MATEMATICA", ""], ["combinazioni", "90", "6"], ["disposizioni", "8", "3"]])]),
    dict(id="basi", nome="Basi numeriche", sim="₂↔₁₀", cerca="basi numeriche conversione binario esadecimale base 2 16 divisioni successive",
         descr="Da una base all’altra (da 2 a 16) con le divisioni successive.",
         forme=[dict(fn="basi", campi=[campo("x", "numero", "718", True), campo("da", "dalla base", "10"), campo("a", "alla base", "6")],
                     esempi=[["718", "10", "6"], ["11110", "2", "10"], ["FF", "16", "2"]])]),
]
OPZ_COMB = [("fattoriale", "n! (fattoriale)"), ("disposizioni", "Disposizioni D(n,k)"), ("disposizioni-r", "Disposizioni con ripetizione Dʳ(n,k)"),
            ("combinazioni", "Combinazioni C(n,k)"), ("combinazioni-r", "Combinazioni con ripetizione Cʳ(n,k)"), ("anagrammi", "Anagrammi di una parola")]


def forma_html(t, f, k):
    campi = "".join(f["campi"])
    if f["fn"] == "combinatoria":
        campi = ('<label class="fld wide"><span>Che cosa calcolo?</span><select name="cosa" class="sel">' +
                 "".join(f'<option value="{v}">{html.escape(e)}</option>' for v, e in OPZ_COMB) + '</select></label>' +
                 campo("n", "n", "5") + campo("k", "k", "7") + campo("parola", "parola", "MATEMATICA", True, largo=True))
    esempi = ""
    for e in f["esempi"]:
        if f["fn"] == "combinatoria":
            corto = {"fattoriale": "n!", "disposizioni": "D", "disposizioni-r": "Dʳ", "combinazioni": "C", "combinazioni-r": "Cʳ"}
            et = f"anagrammi di {e[1]}" if e[0] == "anagrammi" else f"{corto[e[0]]} con n = {e[1]}, k = {e[2]}"
        else:
            et = ", ".join(x.replace("\n", "; ") for x in e if x != "")
        esempi += f'<button class="prova" type="button" data-v="{att(json.dumps(e, ensure_ascii=False))}">{html.escape(et)}</button>'
    tit = f'<h4 class="f-tit">{f["titolo"]}</h4>' if f.get("titolo") else ""
    return (f'<form class="tool" data-fn="{f["fn"]}" novalidate>{tit}<div class="campi">{campi}</div>'
            f'<div class="azioni"><button class="go" type="submit">Calcola</button><span class="prove"><span class="pl">Prova:</span>{esempi}</span></div>'
            f'<div class="out" id="out-{t["id"]}-{k}" aria-live="polite"></div></form>')


def strumenti_html():
    tabs = "".join(f'<button class="tab" type="button" role="tab" id="tab-{t["id"]}" aria-controls="strumento-{t["id"]}" aria-selected="false" tabindex="-1" data-cerca="{att(t["cerca"] + " " + solo_testo(t["nome"]))}">'
                   f'<span class="tsym" aria-hidden="true">{t["sim"]}</span><span>{t["nome"]}</span></button>' for t in STRUMENTI)
    pann = "".join(f'<div class="pan" role="tabpanel" id="strumento-{t["id"]}" aria-labelledby="tab-{t["id"]}" hidden>'
                   f'<h3>{t["nome"]}</h3><p class="descr">{t["descr"]}</p>' + "".join(forma_html(t, f, k) for k, f in enumerate(t["forme"])) + '</div>'
                   for t in STRUMENTI)
    return (f'<section class="blocco" id="strumenti" aria-labelledby="h-strumenti"><header class="blk-h"><span class="sym" aria-hidden="true">{IC["calc"]}</span>'
            '<div><h2 id="h-strumenti">Strumenti di calcolo</h2><p>Fanno il conto e scrivono i passaggi come all’esame. Usali per controllare, non al posto tuo.</p></div></header>'
            f'<div class="tools"><div class="tabs" role="tablist" aria-label="Strumenti">{tabs}</div><div class="pans">{pann}</div></div>'
            '<noscript><p class="vuoto">Gli strumenti di calcolo hanno bisogno di JavaScript.</p></noscript></section>')


# ---------------------------------------------------------------- stile
CSS = r"""
:root{--bg:#f4f6fb;--bar:rgba(244,246,251,.92);--surface:#fff;--surface-2:#eef1f7;--ink:#151b2e;--muted:#5a6479;--line:#dbe1ec;--accent:#2744a8;
--warn:#b54708;--warn-bg:#fff4e6;--code:#f3f5fa;--shadow:0 1px 0 rgba(28,37,66,.05),0 10px 26px -16px rgba(28,37,66,.3);
--ok:#16703f;--ko:#b42318;--grid:rgba(39,68,168,.055);--grid-2:rgba(184,48,44,.07);
--font-display:'Bricolage Grotesque','Segoe UI Variable Display','Segoe UI',system-ui,sans-serif;--font-body:'Source Sans 3','Segoe UI',system-ui,'Cambria Math','Segoe UI Symbol',sans-serif;
--font-mono:'JetBrains Mono',ui-monospace,'Cascadia Mono',Consolas,monospace;
--font-math:'Cambria Math','STIX Two Math','STIX Two Text','Latin Modern Math',Cambria,'Noto Serif','Times New Roman',serif}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0f131b;--bar:rgba(15,19,27,.92);--surface:#181d28;--surface-2:#1f2633;--ink:#e9edf5;--muted:#9ba6ba;--line:#2b3444;--accent:#8fadff;--warn:#ffb066;--warn-bg:#2a2117;--code:#121721;--shadow:0 1px 0 rgba(0,0,0,.3),0 12px 28px -16px rgba(0,0,0,.65);--ok:#70dca2;--ko:#ff8a80;--grid:rgba(143,173,255,.05);--grid-2:rgba(255,145,136,.07)}}
:root[data-theme=dark]{--bg:#0f131b;--bar:rgba(15,19,27,.92);--surface:#181d28;--surface-2:#1f2633;--ink:#e9edf5;--muted:#9ba6ba;--line:#2b3444;--accent:#8fadff;--warn:#ffb066;--warn-bg:#2a2117;--code:#121721;--shadow:0 1px 0 rgba(0,0,0,.3),0 12px 28px -16px rgba(0,0,0,.65);--ok:#70dca2;--ko:#ff8a80;--grid:rgba(143,173,255,.05);--grid-2:rgba(255,145,136,.07)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-padding-top:84px}
body{margin:0;color:var(--ink);font:16px/1.55 var(--font-body);background-color:var(--bg);
 background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:22px 22px;background-attachment:fixed}
body{--mc:var(--mcl)}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) body{--mc:var(--mcd)}}
:root[data-theme=dark] body{--mc:var(--mcd)}
a{color:var(--accent)}button,input,select,textarea{font:inherit;color:inherit}
sup,sub{font-size:.7em;line-height:0}
sup+sub{margin-left:-.38em}
svg{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
:focus-visible{outline:3px solid color-mix(in srgb,var(--mc) 70%,transparent);outline-offset:2px;border-radius:8px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.skip{position:absolute;left:.5rem;top:-3rem;z-index:60;background:var(--surface);padding:.6rem 1rem;border-radius:10px;border:1px solid var(--line)}
.skip:focus{top:.5rem}
/* barra in alto */
.top{position:sticky;top:0;z-index:30;background:var(--bar);backdrop-filter:saturate(1.4) blur(10px);-webkit-backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid var(--line)}
.top-in{max-width:100rem;margin:0 auto;padding:.6rem 1.25rem;display:flex;align-items:center;gap:.75rem}
.back{display:inline-flex;align-items:center;justify-content:center;gap:.3rem;text-decoration:none;font-weight:600;color:var(--muted);white-space:nowrap;min-height:44px;min-width:44px;padding-right:.2rem}
.back:hover{color:var(--ink)}
.ttl{display:flex;flex-direction:column;line-height:1.1;min-width:0}
.ttl small{font:700 .7rem var(--font-body);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.ttl b{font:700 1.15rem var(--font-display);color:var(--mc);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.search{flex:1;max-width:34rem;margin-left:auto;display:flex;align-items:center;gap:.5rem;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:0 .4rem 0 .75rem;min-height:44px;box-shadow:var(--shadow);transition:border-color .2s}
.search:focus-within{border-color:var(--mc)}
.search>svg{width:19px;height:19px;color:var(--muted);flex:none}
.search input{border:0;background:none;outline:0;flex:1;min-width:0;padding:.55rem 0;font-size:1rem}
.search input::-webkit-search-cancel-button{display:none}
.search .n{color:var(--muted);font-size:.8rem;white-space:nowrap}
.search kbd{font:600 .72rem var(--font-mono);color:var(--muted);border:1px solid var(--line);border-bottom-width:2px;border-radius:6px;padding:.05rem .4rem}
.search:focus-within kbd,.search.piena kbd{display:none}
.qx{display:none;width:44px;height:44px;margin-right:-.4rem;border:0;background:none;border-radius:9px;cursor:pointer;color:var(--muted);place-items:center}
.search.piena .qx{display:inline-grid}.qx svg{width:18px;height:18px}.qx:hover{color:var(--ink);background:var(--surface-2)}
.ib{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:12px;border:1px solid var(--line);background:var(--surface);cursor:pointer;color:var(--muted);flex:none}
.ib:hover{color:var(--ink)}.ib svg{width:20px;height:20px}
.idx-btn{display:none}
.side-h{display:none}
.velo{position:fixed;inset:0;z-index:39;background:rgba(5,8,14,.45)}
.velo[hidden]{display:none}
.lg+.sh,.tg .sh{display:none}
/* struttura */
.wrap{max-width:100rem;margin:0 auto;display:grid;grid-template-columns:16rem minmax(0,1fr);gap:2.2rem;padding:0 1.25rem}
.side{position:sticky;top:76px;align-self:start;max-height:calc(100vh - 92px);overflow:auto;padding:1.4rem 0 2rem;scrollbar-width:none}
.side::-webkit-scrollbar{display:none}
.side h4{margin:1.1rem 0 .45rem .6rem;font:700 .72rem var(--font-body);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.side h4:first-child{margin-top:0}
.side a{display:grid;grid-template-columns:1.7rem 2.1rem 1fr auto;align-items:center;gap:.25rem;padding:.32rem .5rem;border-radius:10px;text-decoration:none;color:var(--muted);font-weight:600;font-size:.93rem;line-height:1.2;min-height:44px}
.side a .sn{font:700 .72rem var(--font-mono);opacity:.7}
.side a .sy{font:500 1.05rem/1 var(--font-math);color:var(--mc);text-align:center}
.side a .cnt{font:600 .72rem var(--font-mono);opacity:.7}
.side a:hover{color:var(--ink);background:var(--surface-2)}
.side a.on{color:var(--ink);background:color-mix(in srgb,var(--mc) 13%,transparent);box-shadow:inset 3px 0 0 var(--mc)}
.side a.off{opacity:.38}
.side .t2{grid-template-columns:2.1rem 1fr}
.side .t2 svg{width:19px;height:19px;color:var(--mc);justify-self:center}
main{padding:1.4rem 0 5rem;min-width:0}
/* intestazione della pagina */
.hero{position:relative;margin:0 0 1.1rem;padding:1.15rem 1.4rem 1.15rem;border:1px solid var(--line);border-radius:20px;background:var(--surface);box-shadow:var(--shadow);overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;pointer-events:none;
 background-image:linear-gradient(var(--grid-2) 1px,transparent 1px),linear-gradient(90deg,var(--grid-2) 1px,transparent 1px),linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);
 background-size:110px 110px,110px 110px,22px 22px,22px 22px;-webkit-mask-image:linear-gradient(115deg,#000 10%,transparent 75%);mask-image:linear-gradient(115deg,#000 10%,transparent 75%)}
.hero>*{position:relative}
.kick{display:flex;flex-wrap:wrap;gap:.4rem .9rem;margin:0 0 .5rem;font:700 .74rem var(--font-body);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.kick b{color:var(--mc)}
.hero h1{margin:0;font:800 clamp(1.6rem,3.2vw,2.45rem)/1.04 var(--font-display);letter-spacing:-.02em}
body.filtrando .hero{display:none}
.hero h1 em{font-style:normal;color:var(--mc)}
.hero .sub{margin:.55rem 0 0;color:var(--muted);max-width:44rem}
.start{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.6rem;margin:.9rem 0 0}
.go-btn{display:flex;align-items:center;gap:.7rem;min-height:56px;padding:.7rem .9rem;border-radius:14px;border:1px solid var(--line);background:var(--bg);text-decoration:none;color:var(--ink);font-weight:600;line-height:1.2;cursor:pointer;text-align:left;transition:border-color .2s,transform .15s}
.go-btn:hover{border-color:var(--mc);transform:translateY(-1px)}
.go-btn:active{transform:none}
.go-btn .gi{display:grid;place-items:center;width:38px;height:38px;flex:none;border-radius:11px;background:color-mix(in srgb,var(--mc) 13%,var(--surface));color:var(--mc)}
.go-btn .gi svg{width:21px;height:21px}
.go-btn small{display:block;font-weight:500;color:var(--muted);font-size:.84rem;margin-top:.1rem}
.riprendi{margin:.5rem 0 -.3rem;font-size:.92rem;color:var(--muted)}
.riprendi a{display:inline-flex;align-items:center;min-height:44px;font-weight:700;color:var(--mc)}
/* filtri */
.filtri{margin:0 0 .6rem;display:grid;gap:.55rem}
.chips{display:flex;gap:.4rem;overflow-x:auto;padding:.15rem .1rem .45rem;scrollbar-width:thin;scrollbar-color:color-mix(in srgb,var(--mc) 35%,transparent) transparent;-webkit-overflow-scrolling:touch;scroll-snap-type:x proximity}
.chip{flex:none;display:inline-flex;align-items:center;gap:.4rem;min-height:44px;padding:0 .85rem;border-radius:99px;border:1px solid var(--line);background:var(--surface);cursor:pointer;font-weight:600;font-size:.9rem;color:var(--muted);white-space:nowrap;scroll-snap-align:start;transition:background .15s,border-color .15s,color .15s}
.chip .cs{font:500 1rem/1 var(--font-math);color:var(--mc)}
.chip:hover{color:var(--ink);border-color:color-mix(in srgb,var(--mc) 50%,var(--line))}
.chip[aria-pressed=true]{background:var(--mc);border-color:var(--mc);color:#fff}
.chip[aria-pressed=true] .cs{color:inherit}
:root[data-theme=dark] .chip[aria-pressed=true]{color:#1a0b0a}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .chip[aria-pressed=true]{color:#1a0b0a}}
.fil2{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center}
.seg{display:inline-flex;flex-wrap:wrap;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:0;gap:0;overflow:hidden}
.seg button{min-height:44px;padding:0 .75rem;border:0;border-radius:9px;background:none;cursor:pointer;font-weight:600;font-size:.88rem;color:var(--muted)}
.seg button:hover{color:var(--ink)}
.seg button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-radius:11px}
.tg{display:inline-flex;align-items:center;gap:.4rem;min-height:44px;padding:0 .8rem;border-radius:12px;border:1px solid var(--line);background:var(--surface);cursor:pointer;font-weight:600;font-size:.88rem;color:var(--muted)}
.tg svg{width:17px;height:17px}
.tg:hover{color:var(--ink)}
.tg[aria-pressed=true]{color:var(--mc);border-color:var(--mc);background:color-mix(in srgb,var(--mc) 9%,var(--surface))}
.tg[aria-pressed=true] svg{fill:currentColor}
.tg .pips i{width:4px}
.tg .sh{display:none}
.stato{display:flex;flex-wrap:wrap;align-items:center;gap:.3rem .8rem;margin:0 0 1rem;min-height:1.5rem;font-size:.9rem;color:var(--muted)}
.stato button{border:0;background:none;padding:.2rem 0;color:var(--mc);font-weight:700;cursor:pointer;text-decoration:underline;text-underline-offset:3px;min-height:44px}
.stato .stampa{margin-left:auto;display:inline-flex;align-items:center;gap:.35rem;min-height:44px;text-decoration:none;color:var(--muted);font-weight:600}
.stato .stampa svg{width:17px;height:17px}
/* sezioni */
.sez{margin:0 0 2.6rem}
.sez-h{display:flex;align-items:center;gap:.9rem;margin:0 0 1rem;padding-bottom:.7rem;border-bottom:1px solid var(--line)}
.num{font:800 3.4rem/.8 var(--font-display);letter-spacing:-.04em;color:transparent;-webkit-text-stroke:1.4px var(--mc);min-width:4.2rem}
.sym{display:grid;place-items:center;width:3.4rem;height:3.4rem;flex:none;border-radius:14px;font:400 1.75rem/1 var(--font-math);color:var(--mc);background:var(--surface);border:1px solid color-mix(in srgb,var(--mc) 35%,var(--line));
 background-image:linear-gradient(var(--grid-2) 1px,transparent 1px),linear-gradient(90deg,var(--grid-2) 1px,transparent 1px);background-size:9px 9px;background-position:-1px -1px}
.sym svg{width:26px;height:26px}
.sez-t h2{margin:0;font:800 1.55rem/1.1 var(--font-display);letter-spacing:-.01em}
.sez-t p{margin:.2rem 0 0;font:600 .8rem var(--font-mono);color:var(--muted)}
.voci{display:grid;grid-template-columns:repeat(auto-fill,minmax(19.5rem,1fr));gap:1rem;align-items:start}
/* scheda */
.voce{position:relative;min-width:0;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:.8rem 1rem 1rem;box-shadow:var(--shadow);transition:box-shadow .3s}
.voce.flash{box-shadow:0 0 0 3px var(--mc),var(--shadow)}
.voce[hidden]{display:none}
.v-h{display:flex;align-items:center;gap:.5rem;margin:0 -.5rem .35rem 0;min-height:36px}
.badge{display:inline-flex;align-items:center;gap:.3rem;font:700 .68rem/1 var(--font-body);letter-spacing:.07em;text-transform:uppercase;padding:.32rem .5rem;border-radius:7px;background:var(--surface-2);color:var(--muted)}
.b-formula,.b-tabella{background:color-mix(in srgb,var(--mc) 12%,var(--surface));color:var(--mc)}
.b-teorema{background:color-mix(in srgb,var(--accent) 12%,var(--surface));color:var(--accent)}
.b-metodo{background:color-mix(in srgb,var(--ok) 13%,var(--surface));color:var(--ok)}
.b-trappola{background:var(--warn-bg);color:var(--warn);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--warn) 35%,transparent)}
.ex{display:inline-flex;align-items:center;gap:.3rem}
.pips{display:inline-flex;gap:2px;align-items:flex-end;height:12px}
.pips i{display:block;width:5px;border-radius:2px;background:var(--line)}
.pips i:nth-child(1){height:6px}.pips i:nth-child(2){height:9px}.pips i:nth-child(3){height:12px}
.pips i.on{background:var(--mc)}
.ex-t{font:700 .68rem var(--font-body);letter-spacing:.06em;text-transform:uppercase;color:var(--mc)}
.star{margin-left:auto;display:grid;place-items:center;width:44px;height:44px;margin-top:-6px;margin-bottom:-6px;border:0;border-radius:12px;background:none;cursor:pointer;color:var(--muted)}
.star svg{width:21px;height:21px;transition:transform .2s}
.star:hover{color:var(--ink);background:var(--surface-2)}
.star[aria-pressed=true]{color:#d99a00}
.star[aria-pressed=true] svg{fill:currentColor;transform:scale(1.08)}
.voce h3{margin:0 0 .5rem;font:700 1.12rem/1.25 var(--font-display);letter-spacing:-.005em}
.f{position:relative;margin:.15rem 0 .6rem;border-left:3px solid var(--mc);background:color-mix(in srgb,var(--mc) 5%,var(--surface));border-radius:0 12px 12px 0}
.f-in{padding:.65rem 3rem .65rem .85rem;font:400 1.4rem/1.5 var(--font-math);overflow-x:auto;scrollbar-width:thin}
.f-in sup,.f-in sub,.fm sup,.fm sub,.m sup,.m sub{font-size:.68em;line-height:0}
.f-in sup,.fm sup,.m sup{vertical-align:.55em}.f-in sub,.fm sub,.m sub{vertical-align:-.3em}
.cp{position:absolute;right:0;top:0;display:grid;place-items:center;width:44px;height:44px;border:0;border-radius:10px;background:none;cursor:pointer;color:var(--muted)}
.cp svg{width:18px;height:18px}.cp:hover{color:var(--ink);background:var(--surface-2)}
.cp.ok{color:var(--ok)}
.tx{line-height:1.5;overflow-wrap:break-word}
.tx p{margin:.35rem 0}.tx ul,.tx ol{margin:.35rem 0;padding-left:1.2rem}
.tx code,.es code{font:500 .86em var(--font-mono);background:var(--code);border:1px solid var(--line);border-radius:5px;padding:0 .25em}
.tx table,.es table{border-collapse:collapse;margin:.6rem 0 .2rem;font-size:.94rem;display:block;overflow-x:auto;max-width:100%;scrollbar-width:thin}
.tx td,.tx th,.es td,.es th{border:1px solid var(--line);padding:.35rem .6rem;text-align:left;vertical-align:top}
.tx th,.es th{background:var(--surface-2);font-weight:700;font-size:.86rem}
.tx td:first-child{font-weight:600}
.t-tabella{grid-column:1/-1}
.tab-comb .tx table{display:table;width:100%;font-size:1rem}
.tab-comb .tx td{font-family:var(--font-math);font-size:1.08rem;padding:.6rem .75rem}
.tab-comb .tx td:first-child{font-family:var(--font-body);font-size:.95rem;background:var(--surface-2)}

.t-trappola{background:var(--warn-bg);border-color:color-mix(in srgb,var(--warn) 30%,var(--line))}
.t-trappola .tr-ic{position:absolute;right:1rem;bottom:.8rem;color:var(--warn);opacity:.22}
.t-trappola .tr-ic svg{width:44px;height:44px}
.t-trappola .f{border-left-color:var(--warn);background:color-mix(in srgb,var(--warn) 7%,var(--surface))}
.t-trappola h3{color:var(--ink)}
.v-f{display:flex;flex-wrap:wrap;gap:.35rem;margin-top:.75rem}
.cap{position:relative;display:inline-flex;align-items:center;min-height:32px;font:600 .74rem var(--font-mono);text-decoration:none;color:var(--mc);border:1px solid color-mix(in srgb,var(--mc) 45%,transparent);border-radius:99px;padding:0 .65rem;white-space:nowrap}
.cap:hover{background:color-mix(in srgb,var(--mc) 12%,transparent)}
.cap::after{content:"";position:absolute;left:0;right:0;top:-6px;bottom:-6px}
.v-f{row-gap:.75rem}
/* esempio che si apre */
.es-b{display:inline-flex;align-items:center;gap:.3rem;min-height:44px;margin:.5rem 0 0 -.45rem;padding:0 .6rem 0 .35rem;border:0;border-radius:10px;background:none;cursor:pointer;font-weight:700;font-size:.9rem;color:var(--mc)}
.es-b svg{width:19px;height:19px;transition:transform .25s}
.es-b[aria-expanded=true] svg{transform:rotate(180deg)}
.es-b:hover{background:color-mix(in srgb,var(--mc) 9%,transparent)}
.es-w{display:grid;grid-template-rows:1fr;transition:grid-template-rows .28s ease,visibility .28s}
.js .es-w{grid-template-rows:0fr;visibility:hidden}
.js .es-w.open{grid-template-rows:1fr;visibility:visible}
.es-in{overflow:hidden;min-height:0}
.es{margin-top:.35rem;padding:.6rem .8rem;border-radius:11px;background:var(--surface-2);font-size:.95rem;line-height:1.5;overflow-x:auto}
/* tabella della combinatoria */
.tab-comb{grid-column:1/-1}
.tsc{overflow-x:auto;scrollbar-width:thin;margin:.5rem 0}
.tcomb{width:100%;border-collapse:separate;border-spacing:6px;min-width:30rem}
.tcomb thead th{font:700 .74rem var(--font-body);letter-spacing:.07em;text-transform:uppercase;color:var(--muted);padding:.2rem .4rem;text-align:left}
.tcomb tbody th{font-weight:500;text-align:left;color:var(--muted);padding:.3rem .4rem;width:8.5rem;vertical-align:middle}
.tcomb tbody th b{color:var(--ink)}
.tcomb td{vertical-align:top;padding:.65rem .75rem;border-radius:12px;border:1px solid var(--line);background:color-mix(in srgb,var(--mc) 4%,var(--surface))}
.tcomb .nm{display:block;font-weight:700;font-size:.9rem}
.tcomb .fm{display:block;margin:.25rem 0 .4rem;font:400 1.22rem/1.4 var(--font-math)}
.tcomb .lk{display:flex;flex-wrap:wrap;gap:.3rem}
.nota-tab{font-size:.92rem;color:var(--muted)}
/* metodi */
.passi{list-style:none;counter-reset:p;margin:.2rem 0 0;padding:0;display:grid;gap:.5rem}
.passi li{counter-increment:p;position:relative;padding-left:2.3rem;line-height:1.45;min-height:1.7rem}
.passi li::before{content:counter(p);position:absolute;left:0;top:-.05rem;display:grid;place-items:center;width:1.7rem;height:1.7rem;border-radius:50%;background:color-mix(in srgb,var(--ok) 14%,var(--surface));color:var(--ok);font:700 .85rem var(--font-mono)}
/* blocchi: decisore, metodi, strumenti */
.blocco{margin:0 0 2.8rem}
.blk-h{display:flex;align-items:center;gap:.9rem;margin:0 0 1rem;padding-bottom:.7rem;border-bottom:1px solid var(--line)}
.blk-h h2{margin:0;font:800 1.55rem/1.1 var(--font-display);letter-spacing:-.01em}
.blk-h p{margin:.25rem 0 0;color:var(--muted);font-size:.95rem}
.dec{background:var(--surface);border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);padding:1.1rem 1.2rem 1.3rem;max-width:46rem}
.perc{list-style:none;margin:0 0 .9rem;padding:0;display:flex;flex-wrap:wrap;gap:.35rem;align-items:center}
.perc li{display:flex;align-items:center;gap:.35rem}
.perc li+li::before{content:"›";color:var(--muted);font-weight:700}
.perc button{min-height:44px;padding:.2rem .65rem;border-radius:10px;border:1px dashed color-mix(in srgb,var(--mc) 50%,var(--line));background:color-mix(in srgb,var(--mc) 6%,var(--surface));cursor:pointer;font-size:.85rem;text-align:left;line-height:1.25}
.perc button:hover{border-style:solid}
.perc button small{display:block;color:var(--muted);font-size:.74rem}
.passo-n{font:700 .74rem var(--font-body);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0}
.dec h3{margin:.2rem 0 .85rem;font:800 1.35rem/1.2 var(--font-display)}
.dec h3:focus{outline:none}
.risp{display:grid;gap:.5rem}
.risp button{display:flex;align-items:center;gap:.7rem;width:100%;min-height:52px;padding:.65rem .9rem;border-radius:13px;border:1px solid var(--line);background:var(--bg);cursor:pointer;text-align:left;font-weight:600;line-height:1.3;transition:border-color .15s,background .15s}
.risp button:hover{border-color:var(--mc);background:color-mix(in srgb,var(--mc) 6%,var(--surface))}
.risp button .k{display:grid;place-items:center;flex:none;width:28px;height:28px;border-radius:8px;background:var(--surface-2);font:700 .8rem var(--font-mono);color:var(--muted)}
.ris-dec .f-in{font-size:1.5rem}
.ris-dec .lbl{margin:0;font:700 .74rem var(--font-body);letter-spacing:.08em;text-transform:uppercase;color:var(--ok)}
.dec-az{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1rem}
.btn2{display:inline-flex;align-items:center;gap:.4rem;min-height:44px;padding:0 .95rem;border-radius:12px;border:1px solid var(--line);background:var(--surface);cursor:pointer;font-weight:600;text-decoration:none;color:var(--ink)}
.btn2:hover{border-color:var(--mc)}
.anim{animation:su .32s ease both}
@keyframes su{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
#metodi .voci{grid-template-columns:repeat(auto-fill,minmax(22rem,1fr))}
/* strumenti */
.tools{display:grid;grid-template-columns:15rem minmax(0,1fr);gap:1rem;align-items:start}
.tabs{display:grid;gap:.3rem;position:sticky;top:84px}
.tab{display:flex;align-items:center;gap:.6rem;min-height:44px;padding:.35rem .6rem;border-radius:12px;border:1px solid transparent;background:none;cursor:pointer;text-align:left;font-weight:600;font-size:.93rem;color:var(--muted)}
.tab:hover{color:var(--ink);background:var(--surface)}
.tab .tsym{display:grid;place-items:center;min-width:2.6rem;height:1.9rem;border-radius:8px;background:var(--surface);border:1px solid var(--line);font:400 .95rem/1 var(--font-math);color:var(--mc);padding:0 .25rem;white-space:nowrap}
.tab[aria-selected=true]{color:var(--ink);background:var(--surface);border-color:var(--line);box-shadow:var(--shadow)}
.tab[aria-selected=true] .tsym{background:var(--mc);border-color:var(--mc);color:#fff}
:root[data-theme=dark] .tab[aria-selected=true] .tsym{color:#1a0b0a}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .tab[aria-selected=true] .tsym{color:#1a0b0a}}
.tab[hidden]{display:none}
.pan{background:var(--surface);border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);padding:1.1rem 1.2rem 1.3rem;min-width:0}
.pan h3{margin:0;font:800 1.35rem/1.2 var(--font-display)}
.descr{margin:.3rem 0 .9rem;color:var(--muted)}
.tool+.tool{margin-top:1.4rem;padding-top:1.1rem;border-top:1px dashed var(--line)}
.f-tit{margin:0 0 .6rem;font:700 1.02rem var(--font-display)}
.campi{display:flex;flex-wrap:wrap;gap:.6rem}
.fld{display:grid;gap:.2rem;flex:1 1 7.5rem;min-width:0}
.fld.wide{flex-basis:100%}
.fld[hidden]{display:none}
.fld span{font-weight:600;font-size:.85rem;color:var(--muted)}
.fld input,.fld textarea,.fld select{width:100%;min-height:46px;padding:.5rem .7rem;border-radius:11px;border:1px solid var(--line);background:var(--bg);font:500 1.05rem var(--font-mono);color:var(--ink)}
.fld select{font:600 .98rem var(--font-body)}
.fld textarea{resize:vertical;line-height:1.5}
.fld input:focus,.fld textarea:focus,.fld select:focus{outline:0;border-color:var(--mc);box-shadow:0 0 0 3px color-mix(in srgb,var(--mc) 22%,transparent)}
.fld input[aria-invalid=true]{border-color:var(--ko)}
.azioni{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem .8rem;margin-top:.75rem}
.go{min-height:46px;padding:0 1.3rem;border-radius:12px;border:0;background:var(--mc);color:#fff;font-weight:700;cursor:pointer;letter-spacing:.01em}
:root[data-theme=dark] .go{color:#1a0b0a}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .go{color:#1a0b0a}}
.go:hover{filter:brightness(1.07)}.go:active{transform:translateY(1px)}
.prove{display:flex;flex-wrap:wrap;align-items:center;gap:.35rem}
.pl{font-size:.85rem;color:var(--muted);font-weight:600}
.prova{position:relative;min-height:36px;padding:0 .65rem;border-radius:99px;border:1px dashed var(--line);background:none;cursor:pointer;font:500 .8rem var(--font-mono);color:var(--ink)}
.prova:hover{border-style:solid;border-color:var(--mc);color:var(--mc)}
.prova::after{content:"";position:absolute;left:0;right:0;top:-4px;bottom:-4px}
.prove{row-gap:.5rem}
.out:empty{display:none}
.out{margin-top:1rem;padding:.9rem 1rem;border-radius:14px;background:var(--bg);border:1px solid var(--line);overflow-wrap:anywhere;min-width:0}
.out h4{margin:1rem 0 .35rem;font:700 .98rem var(--font-display);color:var(--mc)}
.out h4:first-child{margin-top:0}
.out p{margin:.4rem 0}
.out .m,.out .esito{font-family:var(--font-math)}
.out .m{font-size:1.06rem}
.out .esito{font-size:1.15rem;padding:.45rem .7rem;border-radius:10px;background:var(--surface);border-left:3px solid var(--mc)}
.out .esito.no{border-left-color:var(--ko)}
.out .esito b{color:var(--mc)}
.out .esito.no b{color:var(--ko)}
.out .check{font-size:.9rem;color:var(--ok);font-weight:600}
.out .check.ko{color:var(--ko)}
.out .nota{font-size:.88rem;color:var(--muted)}
.out .avviso{margin:.5rem 0;padding:.6rem .8rem;border-radius:11px;background:var(--warn-bg);border:1px solid color-mix(in srgb,var(--warn) 35%,transparent)}
.out .errore{margin:0;padding:.65rem .8rem;border-radius:11px;background:var(--warn-bg);color:var(--ink);border:1px solid color-mix(in srgb,var(--warn) 40%,transparent)}
.out .errore b{color:var(--warn)}
.out table{border-collapse:collapse;font:500 .95rem var(--font-mono)}
.out th,.out td{padding:.28rem .55rem;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}
.out thead th{font:700 .8rem var(--font-body);color:var(--muted);text-align:right}
.out .tdiv td:nth-child(2),.out .tdiv td:nth-child(4),.out .tdiv td:nth-child(6){color:var(--muted);padding:0 .1rem}
.out tr.ultimo td,.out tr.si td{background:color-mix(in srgb,var(--mc) 9%,transparent);font-weight:700}
.out .tpot.riga td,.out .tpot.riga th{text-align:center}
.out .due td{text-align:center;min-width:2rem;border:1px solid var(--line)}
.out .due tr:first-child td{color:var(--muted)}
.out .due td.fisso{color:var(--muted)}
.out .resto{color:var(--mc);font-weight:700}
.out ol.risalita{margin:.3rem 0;padding-left:1.3rem;display:grid;gap:.3rem}
.out ul.segui,.out ul.sis{list-style:none;margin:.3rem 0;padding:0;display:flex;flex-wrap:wrap;gap:.3rem .9rem}
.out .lista{line-height:1.7}
.out dl.ris{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:.45rem 1rem;margin:.9rem 0;padding:.8rem .9rem;border-radius:12px;background:var(--surface);border:1px solid var(--line)}
.out dl.ris dt{font-weight:700;color:var(--muted);font-size:.9rem}
.out dl.ris dd{margin:0}
.out dl.ris b{color:var(--mc)}
.out .anim-in{animation:su .3s ease both}
/* vuoto e avvisi */
.vuoto{color:var(--muted);padding:2.5rem 1rem;text-align:center;border:1px dashed var(--line);border-radius:16px;background:var(--surface)}
.vuoto b{color:var(--ink)}
.toast{position:fixed;left:50%;bottom:1.2rem;z-index:70;transform:translate(-50%,1rem);opacity:0;pointer-events:none;background:var(--ink);color:var(--bg);padding:.6rem 1rem;border-radius:12px;font-weight:600;font-size:.92rem;transition:opacity .2s,transform .2s}
.toast.on{opacity:1;transform:translate(-50%,0)}
@media (max-width:999px){
 .wrap{grid-template-columns:minmax(0,1fr);gap:0}
 .idx-btn{display:inline-grid}
 .side{position:fixed;top:0;bottom:0;left:0;z-index:40;width:min(21rem,88vw);max-height:none;padding:.6rem .7rem 2rem;background:var(--surface);border-right:1px solid var(--line);box-shadow:0 0 40px rgba(0,0,0,.25);transform:translateX(-105%);visibility:hidden;transition:transform .25s ease,visibility .25s;scrollbar-width:thin}
 body.indice-on .side{transform:none;visibility:visible}
 .side-h{display:flex;align-items:center;justify-content:space-between;margin:0 0 .6rem;padding:0 0 .5rem .5rem;border-bottom:1px solid var(--line)}
 .side-h b{font:800 1.15rem var(--font-display)}
 .back span{display:none}.ttl{flex:0 1 auto;min-width:0}.search{min-width:0}
 .tools{grid-template-columns:minmax(0,1fr)}
 .tabs{position:static;display:flex;overflow-x:auto;gap:.35rem;padding-bottom:.3rem;scrollbar-width:none;scroll-behavior:smooth}.tabs::-webkit-scrollbar{display:none}
 .tab{flex:none;border-color:var(--line);background:var(--surface)}
}
@media (max-width:719px){
 .top-in{padding:.4rem .6rem;gap:.35rem}
 .ttl{display:none}.back span{display:none}.back{min-width:44px;padding:0}
 .search{margin:0;max-width:none;padding-left:.6rem}.search kbd{display:none}
 .ib{width:44px;height:44px}
 .wrap{padding:0 .8rem}main{padding-top:.8rem}
 html{scroll-padding-top:70px}
 .hero{padding:.9rem .9rem .85rem;border-radius:16px}
 .kick{font-size:.68rem;margin-bottom:.35rem}
 .hero h1{font-size:1.55rem}
 .start{gap:.4rem;margin-top:.75rem}
 .go-btn{flex-direction:column;align-items:flex-start;gap:.4rem;min-height:0;padding:.55rem .6rem;font-size:.86rem;border-radius:12px}
 .go-btn .gi{width:32px;height:32px;border-radius:9px}.go-btn .gi svg{width:18px;height:18px}
 .go-btn small,.go-btn .lg{display:none}.go-btn .lg+.sh{display:inline}
 .voci,#metodi .voci{grid-template-columns:minmax(0,1fr)}
 .num{font-size:2.6rem;min-width:3.1rem}
 .sym{width:2.9rem;height:2.9rem;font-size:1.45rem}
 .sez-t h2,.blk-h h2{font-size:1.3rem}
 .f-in{font-size:1.18rem}
 .pan,.dec{padding:.95rem .9rem 1.1rem;border-radius:16px}
 .out{padding:.75rem .7rem}
 .out dl.ris{grid-template-columns:minmax(0,1fr);gap:.1rem}
 .out dl.ris dd{margin-bottom:.45rem}
 .chips{scrollbar-width:none;margin:0 -.8rem;padding:.15rem .8rem .2rem}.chips::-webkit-scrollbar{display:none}
 .fil2{display:grid;grid-template-columns:1fr 1fr;gap:.45rem}
 .seg{grid-column:1/-1;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}.seg::-webkit-scrollbar{display:none}.seg button{flex:none;padding:0 .75rem}
 .tg{justify-content:center}.tg .lg{display:none}.tg .sh{display:inline}
 .hero .sub{display:none}
 .f-in{font-size:1.38rem}
 .risp button{min-height:46px;padding:.5rem .7rem;font-size:.95rem}
}
@media (max-width:620px){
 /* il quadro dei quattro conteggi diventa quattro blocchi impilati */
 .tab-comb .tx table,.tab-comb .tx tbody,.tab-comb .tx tr,.tab-comb .tx td,.tab-comb .tx th{display:block;width:auto;border:0}
 .tab-comb .tx table{margin:.6rem 0 .2rem}
 .tab-comb .tx tr.tit{display:none}
 .tab-comb .tx tr{margin:0 0 .7rem;border:1px solid var(--line);border-radius:12px;overflow:hidden}
 .tab-comb .tx td:first-child{background:var(--surface-2);padding:.45rem .75rem}
 .tab-comb .tx td+td{padding:.5rem .75rem .6rem;border-top:1px solid var(--line);font-size:1.12rem}
 .tab-comb .tx td[data-col]:not(:first-child)::before{content:attr(data-col);display:block;margin-bottom:.15rem;font:700 .7rem var(--font-body);letter-spacing:.07em;text-transform:uppercase;color:var(--mc)}
 .tcomb tbody th{width:6rem}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}}
@media print{
 @page{size:A4;margin:11mm 10mm}
 body{background:#fff!important;color:#000;font-size:9pt;line-height:1.35;--mc:#8f1f1b!important;--surface:#fff;--surface-2:#f3f3f3;--line:#bbb;--ink:#000;--muted:#444;--warn-bg:#fff6ea;--bg:#fff}
 .top,.side,.velo,.filtri,.stato,.start,.riprendi,#decisore,#strumenti,.star,.cp,.es-b,.toast,.skip,.tr-ic,.vuoto{display:none!important}
 .wrap{display:block;padding:0}main{padding:0}
 .hero{border:0;box-shadow:none;padding:0 0 3mm;margin:0 0 3mm;border-bottom:1.5pt solid #000;border-radius:0}.hero::before{display:none}
 .hero h1{font-size:17pt}.hero .sub{font-size:8.5pt;margin-top:1mm}.kick{font-size:7pt;margin-bottom:1mm}
 .sez,.blocco{margin:0 0 3mm}
 .sez-h,.blk-h{margin:0 0 2mm;padding-bottom:1mm;break-after:avoid;gap:2.5mm}
 .num{font-size:15pt;min-width:0;-webkit-text-stroke:0;color:#8f1f1b}.sym{width:7mm;height:7mm;font-size:11pt;border-radius:2mm;background-image:none}
 .sez-t h2,.blk-h h2{font-size:12pt}.sez-t p,.blk-h p{font-size:7pt}
 .voci,#metodi .voci{display:block;column-count:2;column-gap:6mm}
 .voce{break-inside:avoid;box-shadow:none;border-radius:2mm;padding:1.6mm 2.2mm;margin:0 0 2mm;border-color:#ccc}
 .tab-comb{column-span:all}
 .v-h{min-height:0;margin:0 0 .6mm}.badge{font-size:6pt;padding:.4mm 1mm}.ex-t{font-size:6pt}
 .voce h3{font-size:9.5pt;margin:0 0 .8mm}
 .f{margin:.5mm 0 1mm;border-left-width:1.5pt}.f-in{font-size:10.5pt;padding:.8mm 1.6mm;overflow:visible;white-space:normal}
 .tx{font-size:8.5pt}
 .js .es-w,.es-w{display:block;visibility:visible!important}.es-in{overflow:visible}
 .es{margin-top:.8mm;padding:.8mm 1.6mm;font-size:8pt;background:#f4f4f4}
 .es::before{content:"Esempio: ";font-weight:700}
 .tcomb .lk a[href^="#"]{display:none}
 .v-f{margin-top:.8mm}.cap{min-height:0;font-size:6.5pt;padding:0 1.2mm;border-color:#999;color:#000}
 .passi{gap:.6mm}.passi li{padding-left:5mm;min-height:0}.passi li::before{width:3.6mm;height:3.6mm;font-size:6.5pt}
 .tcomb{min-width:0;border-spacing:1.5mm}.tcomb .fm{font-size:10pt}.tcomb td{padding:1mm 1.6mm}
 a{color:inherit;text-decoration:none}
}
"""

FONTI = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=JetBrains+Mono:wght@500;600&family=Source+Sans+3:wght@400;500;600;700&display=swap">')
JS_TEMA = ("(function(){var r=document.documentElement;r.classList.add('js');try{var t=localStorage.getItem('quaderno-tema');"
           "if(t==='light'||t==='dark')r.setAttribute('data-theme',t)}catch(e){}})();")

JS = r"""
(function(){
'use strict';
var doc=document,root=doc.documentElement,CH='formulario-mate',CHS='formulario-mate-stelle';
function $(s,c){return (c||doc).querySelector(s)}function $$(s,c){return [].slice.call((c||doc).querySelectorAll(s))}
function leggi(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}}
function scrivi(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var filtrandoPrima=false;
var stato=Object.assign({sez:'',tipo:'',esame:false,stelle:false,ultima:'',strumento:'mcd'},leggi(CH,{}));
var stelle=leggi(CHS,[]);if(!Array.isArray(stelle))stelle=[];
function salva(){scrivi(CH,stato)}
var toastT;function toast(t){var el=$('#toast');el.textContent=t;el.classList.add('on');clearTimeout(toastT);toastT=setTimeout(function(){el.classList.remove('on')},1800)}

/* ---------- tema (stessa chiave del Quaderno) ---------- */
(function(){var tb=$('#theme');if(!tb)return;
 function get(){try{return localStorage.getItem('quaderno-tema')||'auto'}catch(e){return 'auto'}}
 function lab(){var t=get();tb.title={auto:'Tema: automatico',light:'Tema: chiaro',dark:'Tema: scuro'}[t];tb.setAttribute('aria-label',tb.title+' (cambia)')}
 lab();tb.addEventListener('click',function(){var n={auto:'light',light:'dark',dark:'auto'}[get()]||'auto';try{localStorage.setItem('quaderno-tema',n)}catch(e){}
 if(n==='auto')root.removeAttribute('data-theme');else root.setAttribute('data-theme',n);lab();toast(tb.title)})})();

/* ---------- ricerca che ignora gli accenti ---------- */
var SIN={'φ':' phi fi eulero ','ℤ':' z zn ','≡':' congruo congruenza mod ','σ':' sigma ','∪':' unione ','∩':' intersezione ','⊆':' sottoinsieme incluso ','∅':' vuoto ','∈':' appartiene ','↦':' funzione ','∏':' produttoria prodotto ','∑':' sommatoria somma ','!':' fattoriale ','⁻¹':' inverso inversa '};
function norm(s){s=String(s||'');for(var k in SIN)if(s.indexOf(k)>=0)s+=SIN[k];
 return s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[’'`]/g,' ').replace(/ii/g,'i').replace(/\s+/g,' ')}
var voci=$$('.voce'),sezioni=$$('.sez'),q=$('#q'),cnt=$('#cnt'),sb=$('.search');
voci.forEach(function(v){v._t=norm(v.getAttribute('data-cerca')+' '+v.textContent);v._s=(v.getAttribute('data-sez')||'').split(' ')});
var tabs=$$('.tab');tabs.forEach(function(t){t._t=norm(t.getAttribute('data-cerca'))});
var TIPO={formula:['formula','tabella'],teorema:['teorema'],definizione:['definizione','esempio'],metodo:['metodo'],trappola:['trappola']};

function filtra(scorri){
 var parole=norm(q.value.trim()).split(' ').filter(Boolean),n=0,tot=0,cerca=parole.length>0;
 sb.classList.toggle('piena',q.value.length>0);
 voci.forEach(function(v){
  var metodo=v.classList.contains('metodo')||v.classList.contains('extra');if(!metodo)tot++;
  var ok=parole.every(function(p){return v._t.indexOf(p)>=0});
  if(ok&&stato.sez&&v._s.indexOf(stato.sez)<0)ok=false;
  if(ok&&stato.tipo&&TIPO[stato.tipo].indexOf(v.getAttribute('data-tipo'))<0)ok=false;
  if(ok&&stato.esame&&+v.getAttribute('data-esame')<2)ok=false;
  if(ok&&stato.stelle&&stelle.indexOf(v.getAttribute('data-id'))<0)ok=false;
  v.hidden=!ok;if(ok&&!metodo)n++});
 sezioni.forEach(function(s){s.hidden=!s.querySelector('.voce:not([hidden])')});
 var met=$('#metodi');if(met)met.hidden=!met.querySelector('.voce:not([hidden])');
 var dec=$('#decisore');if(dec)dec.hidden=cerca||stato.stelle||(stato.tipo&&stato.tipo!=='formula')||(stato.sez&&!/combin/.test(stato.sez));
 /* strumenti: con la ricerca restano solo quelli che corrispondono */
 var vis=tabs.filter(function(t){var ok=!cerca||parole.every(function(p){return t._t.indexOf(p)>=0});t.hidden=!ok;return ok});
 var st=$('#strumenti');st.hidden=cerca&&!vis.length;
 if(vis.length&&!vis.some(function(t){return t.getAttribute('aria-selected')==='true'}))scegli(vis[0].id.slice(4),false);
 var filtri=!!(stato.sez||stato.tipo||stato.esame||stato.stelle);
 cnt.textContent=cerca?(n===1?'1 voce':n+' voci'):'';
 var msg=(cerca||filtri)?('Mostro <b>'+n+'</b> '+(n===1?'voce':'voci')+' su '+tot+(cerca&&vis.length?' · '+vis.length+(vis.length===1?' strumento':' strumenti'):'')+'. <button type="button" data-azzera>Azzera filtri e ricerca</button>'):(tot+' voci in '+sezioni.length+' sezioni.');
 $('#stato-t').innerHTML=msg;
 var vu=$('#vuoto');vu.hidden=n>0||(met&&!met.hidden);
 if(!vu.hidden)$('#vuoto-t').innerHTML=stato.stelle&&!stelle.length?'Non hai ancora segnato nessuna voce. Tocca la <b>stella</b> su una scheda per metterla tra quelle da ripassare.':
   (cerca?'Nessuna voce contiene «<b>'+esc(q.value.trim())+'</b>»'+(filtri?' con questi filtri':'')+'. Prova con un’altra parola (per esempio «inverso», «cicli», «binomiale»).':'Nessuna voce con questi filtri.');
 $$('.side a[data-sez]').forEach(function(a){var s=doc.getElementById(a.getAttribute('href').slice(1));a.classList.toggle('off',!!(s&&s.hidden))});
 /* con una ricerca o un filtro l'intestazione sparisce e i risultati vengono sotto la barra */
 var attivo=cerca||filtri;doc.body.classList.toggle('filtrando',attivo);
 if(scorri==='risultati'&&cerca){var primo=$('.voce:not([hidden])')||(!st.hidden&&st);
  /* su schermi larghi si vede anche il titolo della sezione; sul telefono il primo risultato va subito sotto la barra */
  if(primo&&innerWidth>=720&&primo.closest('.sez'))primo=primo.closest('.sez');if(primo)subito(primo,12)}
 else if(scorri==='filtri'&&attivo)subito($('.filtri'),8);
 else if(filtrandoPrima&&!attivo&&scorri)window.scrollTo(0,0);
 filtrandoPrima=attivo;
 spia();
}
function altezzaBarra(){return $('.top').getBoundingClientRect().height}
function subito(el,extra){var y=el.getBoundingClientRect().top+window.scrollY-altezzaBarra()-(extra||0);window.scrollTo(0,Math.max(0,y))}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var qT;q.addEventListener('input',function(){clearTimeout(qT);qT=setTimeout(function(){filtra(q.value.trim()?'risultati':'vuota')},120)});
q.addEventListener('keydown',function(e){if(e.key==='Enter'){var v=$('.voce:not([hidden])');if(v){e.preventDefault();q.blur();v.scrollIntoView({block:'start',behavior:liscio()})}}});
$('.qx').addEventListener('click',function(){q.value='';filtra('vuota');q.focus()});
function liscio(){return matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}

/* ---------- filtri ---------- */
function aggiornaFiltri(scorri){
 $$('.chip').forEach(function(c){c.setAttribute('aria-pressed',String(c.getAttribute('data-sez')===stato.sez))});
 $$('.seg button').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-tipo')===stato.tipo))});
 $('#f-esame').setAttribute('aria-pressed',String(stato.esame));
 $('#f-stelle').setAttribute('aria-pressed',String(stato.stelle));
 $('#n-stelle').textContent=stelle.length?' ('+stelle.length+')':'';
 salva();filtra(scorri)}
doc.addEventListener('click',function(e){
 var c=e.target.closest('.chip');if(c){stato.sez=c.getAttribute('data-sez');aggiornaFiltri('filtri');return}
 var b=e.target.closest('.seg button');if(b){stato.tipo=b.getAttribute('data-tipo');aggiornaFiltri('filtri');return}
 if(e.target.closest('#f-esame')){stato.esame=!stato.esame;aggiornaFiltri('filtri');return}
 if(e.target.closest('#f-stelle')){stato.stelle=!stato.stelle;aggiornaFiltri('filtri');return}
 if(e.target.closest('[data-azzera]')){azzera();return}
 if(e.target.closest('#stampa')){e.preventDefault();window.print();return}
 if(e.target.closest('#cerco')){e.preventDefault();q.focus();return}
 if(e.target.closest('#idx')){indice(!doc.body.classList.contains('indice-on'));return}
 if(e.target.closest('#idx-x,#velo')){indice(false);return}
 var s=e.target.closest('.star');if(s){var v=s.closest('.voce'),id=v.getAttribute('data-id'),i=stelle.indexOf(id);
  if(i>=0)stelle.splice(i,1);else stelle.push(id);scrivi(CHS,stelle);s.setAttribute('aria-pressed',String(i<0));
  toast(i<0?'Segnata da ripassare':'Tolta dalle stelle');$('#n-stelle').textContent=stelle.length?' ('+stelle.length+')':'';if(stato.stelle)filtra();return}
 var x=e.target.closest('.es-b');if(x){apriEsempio(x,x.getAttribute('aria-expanded')!=='true');return}
 var cp=e.target.closest('.cp');if(cp){copia(cp);return}
 var a=e.target.closest('a[href^="#"]');if(a&&!a.classList.contains('skip')&&a.getAttribute('href').length>1){var id2=a.getAttribute('href').slice(1),el=doc.getElementById(id2);
  if(el){e.preventDefault();if(a.closest('.side'))indice(false,true);vai(id2,true)}}
});
function azzera(){stato.sez='';stato.tipo='';stato.esame=false;stato.stelle=false;q.value='';aggiornaFiltri('vuota')}
function apriEsempio(btn,on){btn.setAttribute('aria-expanded',String(on));var w=doc.getElementById(btn.getAttribute('aria-controls'));if(w)w.classList.toggle('open',on);
 var sp=btn.querySelector('span');if(sp)sp.textContent=(on?'Nascondi ':'')+(btn.closest('.metodo')?'esempio svolto':'esempio').replace(/^e/,on?'e':'E')}
$$('.star').forEach(function(s){s.setAttribute('aria-pressed',String(stelle.indexOf(s.closest('.voce').getAttribute('data-id'))>=0))});

/* ---------- copia la formula (apici e pedici diventano ^ e _) ---------- */
function testoFormula(n){var t='';n.childNodes.forEach(function(c){if(c.nodeType===3)t+=c.nodeValue;else if(c.nodeType===1){var tag=c.tagName,x=testoFormula(c);
 if(tag==='SUP')t+='^'+(x.length>1?'('+x+')':x);else if(tag==='SUB')t+='_'+(x.length>1?'{'+x+'}':x);else if(tag==='BR')t+='\n';else t+=x}});return t}
function copia(btn){var t=testoFormula(btn.parentNode.querySelector('.f-in')).replace(/\s+/g,' ').trim();
 function fatto(){btn.classList.add('ok');toast('Formula copiata');setTimeout(function(){btn.classList.remove('ok')},1400)}
 function vecchio(){var ta=doc.createElement('textarea');ta.value=t;ta.setAttribute('readonly','');ta.style.position='fixed';ta.style.opacity='0';doc.body.appendChild(ta);ta.select();
  var ok=false;try{ok=doc.execCommand('copy')}catch(e){}doc.body.removeChild(ta);if(ok)fatto();else toast('Non riesco a copiare: seleziona la formula a mano')}
 if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(t).then(fatto,vecchio);else vecchio()}

/* ---------- navigazione, deep link, sezione attiva ---------- */
function vai(id,storia){var el=doc.getElementById(id);if(!el)return;
 if(el.hidden||(el.closest('[hidden]'))){ /* un filtro la nasconde: tolgo i filtri, senza perdere la ricerca solo se la contiene */
  stato.sez='';stato.tipo='';stato.esame=false;stato.stelle=false;q.value='';aggiornaFiltri()}
 if(el.classList.contains('voce')){var b=el.querySelector('.es-b');if(b)apriEsempio(b,true);el.classList.add('flash');setTimeout(function(){el.classList.remove('flash')},1800)}
 if(id.indexOf('strumento-')===0)scegli(id.slice(10),true);
 el.scrollIntoView({block:'start',behavior:liscio()});
 if(storia)try{history.replaceState(null,'','#'+id)}catch(e){}}
var links=$$('.side a[data-sez]'),blocchi=sezioni.concat($$('.blocco')),spiaT=0;
function spia(){var y=Math.min(260,innerHeight*.35),cur=null;blocchi.forEach(function(g){if(!g.hidden&&g.getBoundingClientRect().top<=y)cur=g.id});
 $$('.side a').forEach(function(l){l.classList.toggle('on',l.getAttribute('href')==='#'+cur)});
 if(cur&&cur.indexOf('sez-')===0&&cur!==stato.ultima){stato.ultima=cur;clearTimeout(spiaT);spiaT=setTimeout(salva,400)}}
var rq=0;window.addEventListener('scroll',function(){if(!rq){rq=requestAnimationFrame(function(){rq=0;spia()})}},{passive:true});
/* indice a cassetto (telefono e tablet) */
var idxB=$('#idx'),velo=$('#velo');
function indice(on,senzaFocus){doc.body.classList.toggle('indice-on',on);idxB.setAttribute('aria-expanded',String(on));velo.hidden=!on;
 if(on){var a=$('.side a.on')||$('.side a'),sd=$('.side');if(a)setTimeout(function(){a.focus({preventScroll:true});sd.scrollTop=Math.max(0,a.offsetTop-sd.clientHeight/3)},30)}else if(!senzaFocus)idxB.focus({preventScroll:true})}
doc.addEventListener('keydown',function(e){
 var t=e.target,scrive=t&&(/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)||t.isContentEditable);
 if(e.key==='/'&&!scrive&&!e.ctrlKey&&!e.metaKey){e.preventDefault();q.focus();q.select()}
 else if(e.key==='Escape'&&doc.body.classList.contains('indice-on')){indice(false)}
 else if(e.key==='Escape'){if(t===q){if(q.value){q.value='';filtra('vuota')}else q.blur()}
  else{var aperti=$$('.es-b[aria-expanded=true]');var dentro=t.closest&&t.closest('.voce');if(dentro){var bb=dentro.querySelector('.es-b[aria-expanded=true]');if(bb){apriEsempio(bb,false);bb.focus()}}else if(scrive)t.blur();else aperti.forEach(function(b){apriEsempio(b,false)})}}});

/* ---------- conto alla rovescia per l'esame ---------- */
(function(){var el=$('#giorni');if(!el)return;var oggi=new Date();oggi.setHours(0,0,0,0);var d=Math.round((new Date(2027,0,19)-oggi)/864e5);
 el.textContent=d>1?'mancano '+d+' giorni':d===1?'è domani':d===0?'è oggi':'';})();

/* ---------- riprendi dall'ultima sezione ---------- */
(function(){var r=$('#riprendi'),s=stato.ultima&&doc.getElementById(stato.ultima);if(!r||!s||location.hash)return;
 var a=r.querySelector('a');a.href='#'+stato.ultima;a.textContent=s.querySelector('h2').textContent;r.hidden=false})();

/* ---------- decisore «Quale formula uso?» ---------- */
(function(){
 var box=$('#dec-box');if(!box)return;var dati=JSON.parse($('#dati-decisore').textContent),nodi={},percorso=[];
 dati.forEach(function(n){nodi[n.id]=n});
 var RIASS=box.getAttribute('data-riass');
 function caps(c){if(c==null||c==='')return[];return(Array.isArray(c)?c:String(c).match(/\d+/g)||[]).map(String)}
 function capLink(c){return caps(c).map(function(n){return '<a class="cap" href="'+RIASS+'#cap'+n+'">Cap. '+n+'</a>'}).join('')}
 function disegna(focus){
  var h='',ult=percorso[percorso.length-1],nodo=ult&&ult.r?null:nodi[ult?ult.va:dati[0].id];
  if(percorso.length){h+='<ol class="perc" aria-label="Le tue risposte">';percorso.forEach(function(p,i){
   h+='<li><button type="button" data-torna="'+i+'" title="Torna a questa domanda"><small>'+p.d+'</small>'+p.t+'</button></li>'});h+='</ol>'}
  if(nodo){
   h+='<div class="anim"><p class="passo-n">Domanda '+(percorso.length+1)+'</p><h3 tabindex="-1">'+nodo.domanda+'</h3><div class="risp">';
   nodo.risposte.forEach(function(r,i){h+='<button type="button" data-r="'+i+'"><span class="k">'+String.fromCharCode(65+i)+'</span><span>'+r.testo+'</span></button>'});
   h+='</div></div>';
  }else if(ult&&ult.r){var r=ult.r;
   h+='<div class="ris-dec anim"><p class="lbl">La formula giusta</p><h3 tabindex="-1">'+(r._voce?r._voce.titolo:'Ecco la formula da usare')+'</h3>';
   if(r.formula)h+='<div class="f"><div class="f-in">'+r.formula+'</div><button class="cp" type="button" aria-label="Copia la formula" title="Copia la formula">'+$('#ic-copia').innerHTML+'</button></div>';
   if(r.esempio)h+='<div class="es">'+r.esempio+'</div>';
   if(r.spiegazione)h+='<p class="tx">'+r.spiegazione+'</p>';
   var cl=(r._voce&&doc.getElementById('voce-'+r._voce.id)?'<a class="cap" href="#voce-'+r._voce.id+'">Apri la scheda</a>':'')+capLink(r.cap);if(cl)h+='<div class="v-f">'+cl+'</div>';h+='</div>'}
  if(percorso.length)h+='<div class="dec-az"><button class="btn2" type="button" data-indietro>← Indietro</button><button class="btn2" type="button" data-ricomincia>Ricomincia</button></div>';
  box.innerHTML=h;if(focus){var f=box.querySelector('h3');if(f)f.focus({preventScroll:true})}}
 box.addEventListener('click',function(e){
  var b=e.target.closest('[data-r]');if(b){var ult=percorso[percorso.length-1],nodo=nodi[ult?ult.va:dati[0].id],r=nodo.risposte[+b.getAttribute('data-r')];
   percorso.push({d:nodo.domanda,t:r.testo,va:r.va_a,r:r.va_a?null:r});disegna(true);return}
  var t=e.target.closest('[data-torna]');if(t){percorso=percorso.slice(0,+t.getAttribute('data-torna'));disegna(true);return}
  if(e.target.closest('[data-indietro]')){percorso.pop();disegna(true);return}
  if(e.target.closest('[data-ricomincia]')){percorso=[];disegna(true)}});
 disegna(false)})();

/* ---------- strumenti di calcolo ---------- */
var T=window.Strumenti.strumenti;
function scegli(id,focus){var ok=false;tabs.forEach(function(t){var on=t.id==='tab-'+id;if(on)ok=true;t.setAttribute('aria-selected',String(on));t.tabIndex=on?0:-1;
  var p=doc.getElementById(t.getAttribute('aria-controls'));if(p)p.hidden=!on;if(on&&focus)t.focus({preventScroll:true});
  if(on){var bar=t.parentNode;if(bar.scrollWidth>bar.clientWidth)bar.scrollLeft=t.offsetLeft-bar.offsetLeft-12}});
 if(ok){stato.strumento=id;salva()}}
$('.tabs').addEventListener('click',function(e){var t=e.target.closest('.tab');if(t){scegli(t.id.slice(4),false);try{history.replaceState(null,'','#strumento-'+t.id.slice(4))}catch(x){}}});
$('.tabs').addEventListener('keydown',function(e){var vis=tabs.filter(function(t){return!t.hidden}),i=vis.indexOf(doc.activeElement);if(i<0)return;
 var k={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(e.key==='Home')k=-i;if(e.key==='End')k=vis.length-1-i;
 if(k){e.preventDefault();var n=vis[(i+k+vis.length)%vis.length];scegli(n.id.slice(4),true)}});
function valori(f){return $$('input,textarea,select',f).filter(function(x){return!x.closest('[hidden]')}).map(function(x){return x.value})}
function esegui(f){var fn=f.getAttribute('data-fn'),out=f.querySelector('.out'),r;
 $$('[aria-invalid]',f).forEach(function(x){x.removeAttribute('aria-invalid')});
 if(fn==='combinatoria'){var c=f.elements.cosa.value;r=T.combinatoria(c,c==='anagrammi'?f.elements.parola.value:f.elements.n.value,f.elements.k.value)}
 else r=T[fn].apply(null,valori(f));
 if(r.errore){out.innerHTML='<p class="errore anim-in"><b>Controlla i dati.</b> '+esc(r.errore)+'</p>';
  var vuoto=$$('input,textarea',f).filter(function(x){return!x.closest('[hidden]')&&!x.value.trim()&&!/facoltativo/.test(x.closest('label').textContent)})[0];if(vuoto){vuoto.setAttribute('aria-invalid','true');vuoto.focus()}}
 else out.innerHTML='<div class="anim-in">'+r.html+'</div>'}
function comb(f){var c=f.elements.cosa.value,parola=c==='anagrammi',k=/disposizioni|combinazioni/.test(c);
 f.elements.parola.closest('label').hidden=!parola;f.elements.n.closest('label').hidden=parola;f.elements.k.closest('label').hidden=!k}
$$('form.tool').forEach(function(f){
 f.addEventListener('submit',function(e){e.preventDefault();esegui(f)});
 if(f.getAttribute('data-fn')==='combinatoria'){f.elements.cosa.addEventListener('change',function(){comb(f);f.querySelector('.out').innerHTML=''});comb(f)}
 f.addEventListener('click',function(e){var b=e.target.closest('.prova');if(!b)return;var v=JSON.parse(b.getAttribute('data-v'));
  if(f.getAttribute('data-fn')==='combinatoria'){f.elements.cosa.value=v[0];comb(f);if(v[0]==='anagrammi')f.elements.parola.value=v[1];else{f.elements.n.value=v[1];f.elements.k.value=v[2]}}
  else $$('input,textarea',f).forEach(function(x,i){x.value=v[i]!=null?v[i]:''});
  esegui(f)});
 f.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.tagName==='TEXTAREA'&&(e.ctrlKey||e.metaKey)){e.preventDefault();esegui(f)}})});

/* ---------- avvio ---------- */
var h=decodeURIComponent(location.hash.slice(1));
scegli(h.indexOf('strumento-')===0?h.slice(10):(doc.getElementById('strumento-'+stato.strumento)?stato.strumento:'mcd'),false);
aggiornaFiltri();
function daHash(){var h2=decodeURIComponent(location.hash.slice(1));if(h2&&doc.getElementById(h2))setTimeout(function(){vai(h2,false)},60)}
daHash();window.addEventListener('hashchange',daHash);
})();
"""


def decisore_con_schede(dati):
    """Copia del decisore in cui ogni risposta finale sa a quale scheda corrisponde (stesso membro sinistro della formula),
    così il risultato mostra il nome («Disposizioni con ripetizione») e il link alla scheda. Le formule non cambiano."""
    def lhs(f):
        t = re.sub(r"\s+", " ", solo_testo(f)).strip()
        return t.split("=")[0].strip() if "=" in t else None
    schede = {}
    for sz in dati["sezioni"]:
        for v in sz["voci"]:
            k = lhs(v.get("formula"))
            if k and len(k) >= 2:
                schede.setdefault(k, {"id": v["_id"], "titolo": solo_testo(v["titolo"]).strip()})
    out = json.loads(json.dumps(dati["decisore_combinatoria"]))
    for n in out:
        for r in n.get("risposte") or []:
            k = lhs(r.get("formula"))
            if k and k in schede:
                r["_voce"] = schede[k]
    return out


def pagina(dati):
    sezioni = dati["sezioni"]
    n_voci = sum(len(s["voci"]) for s in sezioni)
    n_esame = sum(1 for s in sezioni for v in s["voci"] if v["_esame"] >= 2)
    sez_per_cap = {}
    for s in sezioni:
        for c in s["_cap"]:
            sez_per_cap.setdefault(c, s["_id"])
    for s in sezioni:  # anche i capitoli citati dalle voci
        for v in s["voci"]:
            for c in v["_cap"]:
                sez_per_cap.setdefault(c, s["_id"])

    side = ('<div class="side-h"><b>Indice</b><button class="ib" id="idx-x" type="button" aria-label="Chiudi l’indice">' + IC["x"] + '</button></div>'
            "<h4>Sezioni</h4>") + "".join(
        f'<a href="#sez-{s["_id"]}" data-sez="{s["_id"]}"><span class="sn">{i + 1:02d}</span><span class="sy">{html.escape(simbolo(s))}</span>'
        f'<span>{titolo_html(s["titolo"])}</span><span class="cnt">{len(s["voci"])}</span></a>' for i, s in enumerate(sezioni))
    side += ('<h4>Per fare</h4>'
             f'<a class="t2" href="#decisore">{IC["bivio"]}<span>Quale formula uso?</span></a>'
             f'<a class="t2" href="#metodi">{IC["passi"]}<span>Metodi passo passo</span></a>'
             f'<a class="t2" href="#strumenti">{IC["calc"]}<span>Strumenti di calcolo</span></a>')
    chips = '<button class="chip" type="button" data-sez="" aria-pressed="true">Tutte</button>' + "".join(
        f'<button class="chip" type="button" data-sez="{s["_id"]}" aria-pressed="false"><span class="cs" aria-hidden="true">{html.escape(simbolo(s))}</span>{titolo_html(s["titolo"])}</button>'
        for s in sezioni)
    seg = "".join(f'<button type="button" data-tipo="{k}" aria-pressed="{"true" if not k else "false"}">{e}</button>'
                  for k, e in [("", "Tutto"), ("formula", "Formule"), ("teorema", "Teoremi"), ("definizione", "Definizioni"), ("metodo", "Metodi"), ("trappola", "Trappole")])
    filtri = (f'<div class="filtri" role="region" aria-label="Filtri"><div class="chips" role="group" aria-label="Sezione">{chips}</div>'
              f'<div class="fil2"><div class="seg" role="group" aria-label="Tipo di voce">{seg}</div>'
              '<button class="tg" id="f-esame" type="button" aria-pressed="false" aria-label="Solo ciò che esce all’esame"><span class="pips" aria-hidden="true"><i class="on"></i><i class="on"></i><i></i></span><span class="lg">Solo ciò che esce all’esame</span><span class="sh">Solo esame</span></button>'
              f'<button class="tg" id="f-stelle" type="button" aria-pressed="false">{IC["stella"]}Le mie stelle<span id="n-stelle"></span></button></div></div>'
              f'<p class="stato" aria-live="polite"><span id="stato-t">{n_voci} voci in {len(sezioni)} sezioni.</span>'
              f'<a class="stampa" id="stampa" href="#">{IC["stampa"]}Stampa il formulario</a></p>')
    sez_html = "".join(sezione_html(s, i) for i, s in enumerate(sezioni))
    metodi = "".join(metodo_html(m, sez_per_cap) for m in dati["metodi"])
    decisore = (f'<section class="blocco" id="decisore" aria-labelledby="h-decisore"><header class="blk-h"><span class="sym" aria-hidden="true">{IC["bivio"]}</span>'
                '<div><h2 id="h-decisore">Quale formula uso?</h2><p>Combinatoria: rispondi a una domanda alla volta e arrivi alla formula giusta.</p></div></header>'
                f'<div class="dec" id="dec-box" data-riass="{RIASSUNTO}" aria-live="polite"><noscript>Il decisore ha bisogno di JavaScript: usa la tabella «Ordine × ripetizioni» nella sezione di combinatoria.</noscript></div></section>')
    metodi_html = (f'<section class="blocco" id="metodi" aria-labelledby="h-metodi"><header class="blk-h"><span class="sym" aria-hidden="true">{IC["passi"]}</span>'
                   '<div><h2 id="h-metodi">Metodi passo passo</h2><p>Le ricette degli esercizi d’esame, nell’ordine in cui si scrivono.</p></div></header>'
                   f'<div class="voci">{metodi}</div></section>')
    oggi = date.today()
    giorni = (ESAME - oggi).days
    top = ('<a class="skip" href="#main">Salta al contenuto</a><header class="top"><div class="top-in"><a class="back" href="../" aria-label="Torna al Quaderno">&larr;<span>Quaderno</span></a>'
           '<div class="ttl"><small>Formulario</small><b>Matematica discreta</b></div>'
           f'<button class="ib idx-btn" id="idx" type="button" aria-controls="indice" aria-expanded="false" aria-label="Indice delle sezioni" title="Indice delle sezioni">{IC["lista"]}</button>'
           f'<label class="search">{IC["cerca"]}<input id="q" type="search" placeholder="Cerca: bézout, cicli…" aria-label="Cerca nel formulario" autocomplete="off" enterkeyhint="search" spellcheck="false">'
           f'<span class="n" id="cnt" aria-live="polite"></span><kbd>/</kbd><button class="qx" type="button" aria-label="Cancella la ricerca">{IC["x"]}</button></label>'
           f'<button class="ib" id="theme" type="button">{IC["tema"]}</button></div></header>')
    hero = ('<section class="hero" aria-labelledby="h-top">'
            f'<p class="kick"><span>Formulario · {n_voci} voci</span><span><b>Esame 19 gennaio 2027</b>{" · " if giorni > 0 else ""}<span id="giorni">{f"mancano {giorni} giorni" if giorni > 1 else ""}</span></span></p>'
            '<h1 id="h-top">Matematica discreta, <em>tutto a portata di dito</em></h1>'
            f'<p class="sub">Formule, teoremi, metodi e trappole delle {len(sezioni)} parti del corso, con il link al capitolo del riassunto. {n_esame} voci escono spesso all’esame.</p>'
            '<div class="start">'
            f'<a class="go-btn" id="cerco" href="#q"><span class="gi">{IC["cerca"]}</span><span><span class="lg">Cerco una formula</span><span class="sh">Cerco</span><small>Scrivi una parola, oppure premi /</small></span></a>'
            f'<a class="go-btn" href="#decisore"><span class="gi">{IC["bivio"]}</span><span><span class="lg">Non so quale usare</span><span class="sh">Quale formula?</span><small>Combinatoria, domanda per domanda</small></span></a>'
            f'<a class="go-btn" href="#strumenti"><span class="gi">{IC["calc"]}</span><span><span class="lg">Devo fare un conto</span><span class="sh">Fare un conto</span><small>Con i passaggi, come all’esame</small></span></a></div>'
            '<p class="riprendi" id="riprendi" hidden>L’ultima volta eri qui: <a href="#">…</a></p></section>')
    vuoto = '<div class="vuoto" id="vuoto" hidden><p id="vuoto-t"></p><button class="btn2" type="button" data-azzera>Azzera filtri e ricerca</button></div>'
    dati_dec = json.dumps(decisore_con_schede(dati), ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\!--")
    strumenti_js = STRUMENTI_JS.read_text(encoding="utf-8").replace("</script", "<\\/script")
    corpo = (f'<body style="--mcl:{COLORE[0]};--mcd:{COLORE[1]}">{top}<div class="wrap"><nav class="side" id="indice" aria-label="Indice">{side}</nav><div class="velo" id="velo" hidden></div>'
             f'<main id="main">{hero}{filtri}{sez_html}{vuoto}{decisore}{metodi_html}{strumenti_html()}</main></div>'
             f'<div class="toast" id="toast" role="status" aria-live="polite"></div>{SPRITE}<template id="ic-copia">{USE["copia"]}</template>'
             f'<script type="application/json" id="dati-decisore">{dati_dec}</script>'
             f'<script>{strumenti_js}</script><script>{JS}</script></body>')
    return ('<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            '<meta name="robots" content="noindex,nofollow,noarchive"><meta name="color-scheme" content="light dark">'
            '<meta name="theme-color" media="(prefers-color-scheme:light)" content="#f4f6fb"><meta name="theme-color" media="(prefers-color-scheme:dark)" content="#0f131b">'
            '<meta name="description" content="Formulario interattivo di Matematica discreta: formule, metodi, trappole e strumenti di calcolo con i passaggi.">'
            '<link rel="manifest" href="/manifest.webmanifest"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
            f'<title>Formulario · Matematica discreta</title>{FONTI}<script>{JS_TEMA}</script><style>{CSS}</style></head>{corpo}</html>')


def main(argv):
    subito = "--subito" in argv
    args = [a for a in argv[1:] if not a.startswith("--")]
    uscita = (Path(args[0]) / "formulario") if args else CARTELLA
    if not STRUMENTI_JS.exists():
        print(f"ERRORE: manca {STRUMENTI_JS}")
        return 2
    dati = aspetta_json(subito)
    errori, avvisi = controlla(dati)
    for a in avvisi:
        print("AVVISO:", a)
    if errori:
        for e in errori:
            print("ERRORE:", e)
        print("Il JSON dei contenuti ha errori: correggili e rilancia lo script.")
        return 1
    uscita.mkdir(parents=True, exist_ok=True)
    out = uscita / NOME_FILE
    testo = pagina(dati)
    out.write_text(testo, encoding="utf-8")
    nv = sum(len(s["voci"]) for s in dati["sezioni"])
    print(f"formulario: {len(dati['sezioni'])} sezioni, {nv} voci, {len(dati['metodi'])} metodi, "
          f"{len(dati['decisore_combinatoria'])} domande nel decisore -> {out} ({len(testo.encode('utf-8')) // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
