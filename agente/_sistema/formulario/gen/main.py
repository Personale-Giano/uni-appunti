"""Genera ../mate_contenuti.json. Uso: python main.py (dalla cartella gen)."""
import json
import os
import sys

import comune
import s01_insiemi  # noqa: F401
import s02_relazioni_funzioni  # noqa: F401
import s03_combinatoria  # noqa: F401
import s04_permutazioni  # noqa: F401
import s05_aritmetica  # noqa: F401
import s06_eulero  # noqa: F401
import s07_strutture  # noqa: F401
import s08_decisore_metodi as dm

falliti = [d for d, ok in comune.CHECKS if not ok]
print("controlli:", len(comune.CHECKS), "- falliti:", falliti)
assert not falliti, falliti

TIPI = {"definizione", "formula", "teorema", "metodo", "tabella", "trappola", "esempio"}
ids = [v["id"] for s in comune.SEZIONI for v in s["voci"]] + [s["id"] for s in comune.SEZIONI] + [m["id"] for m in dm.METODI]
doppi = {i for i in ids if ids.count(i) > 1}
assert not doppi, doppi
for s in comune.SEZIONI:
    assert sum(v["tipo"] == "trappola" for v in s["voci"]) >= 2, s["id"]
    for v in s["voci"]:
        assert v["tipo"] in TIPI and 0 <= v["esame"] <= 3 and v["cap"], v["id"]
        for campo in ("testo", "formula", "esempio"):
            assert " < " not in v.get(campo, ""), (v["id"], campo)
nodi = {n["id"] for n in dm.DECISORE}
for n in dm.DECISORE:
    for r in n["risposte"]:
        assert ("va_a" in r) != ("formula" in r), r
        assert r.get("va_a", "inizio") in nodi, r

dati = {"sezioni": comune.SEZIONI, "decisore_combinatoria": dm.DECISORE, "metodi": dm.METODI}
uscita = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mate_contenuti.json")
with open(uscita, "w", encoding="utf-8") as f:
    json.dump(dati, f, ensure_ascii=False, indent=1)

tot = 0
for s in comune.SEZIONI:
    n = len(s["voci"]); tot += n
    print(f"{s['id']:14s} {n:3d} voci ({sum(v['tipo'] == 'trappola' for v in s['voci'])} trappole)")
print("totale voci:", tot, "- nodi decisore:", len(dm.DECISORE), "- metodi:", len(dm.METODI))
print("scritto:", os.path.normpath(uscita))
sys.exit(0)
