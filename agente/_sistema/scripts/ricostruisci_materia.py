"""Ricostruisce un'intera materia del sito dalle bozze della versione corta (rifacimento dic 2026).

uso: python ricostruisci_materia.py <materia> [--scrivi]

Bozze in _sistema/bozze_corte/<materia>/Bxx_y.md, in ordine di nome. Ogni bozza:
    <!-- vecchi: 16,17 -->          capitoli vecchi che riassume (per la mappa vecchio → nuovo)
    # X. Titolo                     (Programmazione/Laboratorio: # Capitolo X: Titolo); X = numero assegnato qui
    ... {{cap:14}} ...              rimando a un capitolo VECCHIO della stessa materia → numero nuovo
    ... {{prog:30}} ...             (laboratorio) rimando a un capitolo vecchio di Programmazione
    ![didascalia](riuso:abc.png|9)  figura già sul sito (contenuti/img), riusata così com'è
Senza --scrivi controlla soltanto. Con --scrivi salva il JSON vecchio in _sistema/archivio/riassunti_lunghi/,
scrive il nuovo e la mappa _sistema/bozze_corte/<materia>/mappa.json.
"""
import json
import re
import shutil
import sys
import tempfile
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import aggiungi_capitolo_sito as acs  # noqa: E402
from lint_bozza import controlla  # noqa: E402

BASE = acs.BASE
CONT = acs.REPO / "contenuti"
_figura_orig = acs.figura


def figura(percorso, larg_cm, repo, prova=False):
    if percorso.startswith("riuso:"):
        nome = percorso[6:]
        img = CONT / "img" / nome
        if not img.exists():
            raise ValueError(f"figura da riusare non trovata: {nome}")
        from PIL import Image
        with Image.open(img) as im:
            w, h = im.size
        px = int(round(float(larg_cm or 11) * 96 / 2.54))
        return {"t": "fig", "src": nome, "w": px, "cx": w, "cy": h}
    return _figura_orig(percorso, larg_cm, repo, prova)


acs.figura = figura


def chiave(p):
    m = re.match(r"B(\d+)_(\d+)", p.stem)
    return (int(m.group(1)), int(m.group(2))) if m else (999, p.stem)


def main():
    slug = acs.ALIAS.get(sys.argv[1].lower(), sys.argv[1].lower())
    scrivi = "--scrivi" in sys.argv
    cartella = BASE / "bozze_corte" / slug
    bozze = sorted(cartella.glob("B*_*.md"), key=chiave)
    if not bozze:
        sys.exit(f"nessuna bozza in {cartella}")
    stile_prog = slug in ("programmazione", "laboratorio")
    vecchio = json.loads((CONT / f"{slug}.json").read_text(encoding="utf-8"))
    vecchi_num = {c["num"] for c in vecchio["capitoli"]}
    mappa, testi = {}, []
    for n, f in enumerate(bozze, 1):
        t = f.read_text(encoding="utf-8")
        m = re.search(r"<!--\s*vecchi:\s*([\d,\s-]+)-->", t)
        if not m:
            sys.exit(f"{f.name}: manca la riga <!-- vecchi: ... -->")
        for pezzo in m.group(1).split(","):
            pezzo = pezzo.strip()
            if "-" in pezzo:
                a, b = map(int, pezzo.split("-"))
                nums = range(a, b + 1)
            elif pezzo:
                nums = [int(pezzo)]
            else:
                nums = []
            for v in nums:
                mappa.setdefault(v, n)
        testi.append((f, n, t))
    mancano = sorted(vecchi_num - set(mappa))
    prog_mappa = {}
    pm = BASE / "bozze_corte" / "programmazione" / "mappa.json"
    if pm.exists():
        prog_mappa = {int(k): v for k, v in json.loads(pm.read_text(encoding="utf-8")).items()}
    capitoli, problemi, parole = [], [], 0
    for f, n, t in testi:
        t = re.sub(r"<!--.*?-->", "", t, flags=re.S)

        def rif(mm):
            v = int(mm.group(2))
            if mm.group(1) == "prog":
                if v in prog_mappa:
                    return str(prog_mappa[v])
                problemi.append(f"{f.name}: {{{{prog:{v}}}}} senza mappa di Programmazione (lasciato {v})")
                return str(v)
            if v not in mappa:
                problemi.append(f"{f.name}: rimando al vecchio capitolo {v}, che non è nella mappa")
                return str(v)
            return str(mappa[v])
        t = re.sub(r"\{\{(cap|prog):(\d+)\}\}", rif, t)
        righe = t.splitlines()
        i = next((k for k, r in enumerate(righe) if r.startswith("# ")), None)
        if i is None:
            problemi.append(f"{f.name}: manca il titolo '# '")
            continue
        tit = re.sub(r"^#\s*(Capitolo\s+)?[X\d]+[.:]\s*", "", righe[i]).strip()
        righe[i] = f"# Capitolo {n}: {tit}" if stile_prog else f"# {n}. {tit}"
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tmp:
            tmp.write("\n".join(righe) + "\n")
        try:
            titolo, blocks = acs.blocchi_da_bozza(Path(tmp.name), acs.REPO, f"cap{n}", prova=not scrivi)
        except (ValueError, SystemExit) as e:
            problemi.append(f"{f.name}: non convertibile: {e}")
            continue
        parole += len(t.split())
        capitoli.append({"id": f"cap{n}", "num": n, "titolo": righe[i][2:].strip(), "blocks": blocks, "_src": tmp.name, "_f": f.name})
    nuovo = {**vecchio, "capitoli": [{k: v for k, v in c.items() if not k.startswith("_")} for c in capitoli]}
    for c in capitoli:
        err, _avv = controlla(Path(c["_src"]), slug, c["blocks"], nuovo, acs.REPO)
        problemi += [f"{c['_f']} (cap. {c['num']}): {e}" for e in err]
        Path(c["_src"]).unlink(missing_ok=True)
    print(f"{slug}: {len(bozze)} bozze → {len(capitoli)} capitoli, circa {parole} parole")
    if mancano:
        print("Capitoli vecchi non coperti da nessuna bozza:", mancano)
    for p in problemi:
        print("PROBLEMA:", p)
    if not scrivi:
        return
    if problemi or mancano:
        sys.exit("Non scrivo: prima risolvi i problemi.")
    arch = BASE / "archivio" / "riassunti_lunghi"
    arch.mkdir(parents=True, exist_ok=True)
    shutil.copy2(CONT / f"{slug}.json", arch / f"{slug}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
    fj = CONT / f"{slug}.json"
    indentato = fj.read_text(encoding="utf-8").startswith("{\n")
    fj.write_text(json.dumps(nuovo, ensure_ascii=False, indent=2, separators=(",", ": ")) if indentato
                  else json.dumps(nuovo, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (cartella / "mappa.json").write_text(json.dumps({str(k): v for k, v in sorted(mappa.items())}, indent=1), encoding="utf-8")
    print(f"Scritto {fj} e la mappa vecchio → nuovo.")


if __name__ == "__main__":
    main()
