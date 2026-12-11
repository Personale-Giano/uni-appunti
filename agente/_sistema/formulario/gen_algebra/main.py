"""Genera ../algebra_contenuti.json (formulario di Algebra lineare e Geometria). Uso: python -X utf8 main.py (dalla cartella gen_algebra)."""
import json
import os
import sys

import comune
import s01_complessi_polinomi  # noqa: F401
import s02_spazi_basi  # noqa: F401
import s03_matrici_det_inversa  # noqa: F401
import s04_sistemi  # noqa: F401
import s05_applicazioni  # noqa: F401
import s06_autovalori  # noqa: F401
import s07_prodotti_scalari  # noqa: F401
import s08_geometria  # noqa: F401
import s09_decisore_metodi as dm

falliti = [d for d, ok in comune.CHECKS if not ok]
print("controlli:", len(comune.CHECKS), "- falliti:", falliti)
assert not falliti, falliti

TIPI = {"definizione", "formula", "teorema", "metodo", "tabella", "trappola", "esempio"}
ids = [v["id"] for s in comune.SEZIONI for v in s["voci"]] + [s["id"] for s in comune.SEZIONI] + [m["id"] for m in dm.METODI]
doppi = {i for i in ids if ids.count(i) > 1}
assert not doppi, doppi


def senza_minore(testo, dove):
    assert " < " not in testo and "<=" not in testo, dove


for s in comune.SEZIONI:
    assert sum(v["tipo"] == "trappola" for v in s["voci"]) >= 2, s["id"]
    for v in s["voci"]:
        assert v["tipo"] in TIPI and 0 <= v["esame"] <= 3 and v["cap"], v["id"]
        assert all(1 <= c <= 57 for c in v["cap"]), v["id"]
        for campo in ("testo", "formula", "esempio"):
            senza_minore(v.get(campo, ""), (v["id"], campo))

metodi = {m["id"] for m in dm.METODI}
for m in dm.METODI:
    assert m["passi"] and m["esempio_svolto"] and m["cap"], m["id"]
    for p in m["passi"] + [m["esempio_svolto"]]:
        senza_minore(p, m["id"])

nodi = {n["id"] for n in dm.DECISORE}
assert "inizio" in nodi
raggiunti = {"inizio"}
for n in dm.DECISORE:
    for r in n["risposte"]:
        assert ("va_a" in r) != ("formula" in r), r
        assert r.get("va_a", "inizio") in nodi, r
        raggiunti.add(r.get("va_a", "inizio"))
        if "formula" in r:
            assert r.get("cap"), r
            for campo in ("formula", "esempio"):
                senza_minore(r.get(campo, ""), r["testo"])
        if "metodo" in r:
            assert r["metodo"] in metodi, r
assert raggiunti == nodi, nodi - raggiunti
usati = {r["metodo"] for n in dm.DECISORE for r in n["risposte"] if "metodo" in r}
print("metodi non richiamati dal decisore:", sorted(metodi - usati))

dati = {"sezioni": comune.SEZIONI, "decisore": dm.DECISORE, "metodi": dm.METODI}
uscita = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "algebra_contenuti.json")
with open(uscita, "w", encoding="utf-8") as f:
    json.dump(dati, f, ensure_ascii=False, indent=1)

tot = 0
for s in comune.SEZIONI:
    n = len(s["voci"]); tot += n
    print(f"{s['id']:20s} {n:3d} voci ({sum(v['tipo'] == 'trappola' for v in s['voci'])} trappole)")
print("totale voci:", tot, "- trappole:", sum(v["tipo"] == "trappola" for s in comune.SEZIONI for v in s["voci"]),
      "- nodi decisore:", len(dm.DECISORE), "- metodi:", len(dm.METODI))
print("scritto:", os.path.normpath(uscita))
sys.exit(0)
