"""Un capitolo dei riassunti è di teoria o di soli esercizi? Lo dice il titolo (richiesta del 23 dic 2026).
L'avanzamento conta solo la teoria; nelle pagine gli esercizi stanno in fondo, sotto una riga a parte.
Valgono come esercizi i titoli che cominciano con «Esercizi svolti…», «Esercizi:», «Esercizi d'esame…», «Tutorato N: esercizi…».
Un capitolo di teoria con qualche esercizio dentro («…: metodo ed esercizi») resta teoria.

Numeri mostrati (richiesta del 23 dic 2026): i capitoli di esercizi hanno un elenco a parte che ricomincia da 1.
Nei contenuti restano id e numero INTERNI (cap46, 46): servono ai link, alle evidenziazioni e ai segni di «studiato».
Il numero mostrato si calcola qui, quando si costruiscono le pagine, anche nei rimandi dentro i testi
(«capitolo 46» diventa «capitolo 4 degli Esercizi»). Nelle bozze si scrive quindi sempre il numero interno."""
import json
import re
from pathlib import Path

_ES = re.compile(r"^\s*(?:Capitolo\s+)?\d+\s*[.:]\s*(?:Esercizi svolti|Esercizi\s*:|Esercizi d['’]esame|Tutorato\s+\d+\s*:\s*esercizi)", re.I)


def esercizi(cap):
    return bool(_ES.match(cap["titolo"]))


def mappa_esercizi(caps):
    """{numero interno: numero mostrato} dei soli capitoli di esercizi, nell'ordine in cui compaiono."""
    return {c["num"]: k for k, c in enumerate((c for c in caps if esercizi(c) and c.get("num") is not None), 1)}


def mappa_del_sito(slug, contenuti=None):
    f = Path(contenuti or Path.home() / "Documents" / "GitHub" / "quaderno-privato" / "contenuti") / f"{slug}.json"
    return mappa_esercizi(json.loads(f.read_text(encoding="utf-8"))["capitoli"]) if f.exists() else {}


def titolo_mostrato(cap, mappa):
    k = mappa.get(cap.get("num"))
    return cap["titolo"] if k is None else f"{k}. " + re.sub(r"^\s*(?:Capitolo\s+)?\d+\s*[.:]\s*", "", cap["titolo"])


def intervalli(nums, trattino="-"):
    """[21, 22, 23, 26] -> '21-23, 26'"""
    parti, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        parti.append(str(nums[i]) if i == j else f"{nums[i]}{trattino}{nums[j]}")
        i = j + 1
    return ", ".join(parti)


def elenco_mostrato(nums, mappa, trattino="-"):
    """Numeri interni -> 'cap. 21-23, 26; esercizi 2'"""
    te, es = [n for n in nums if n not in mappa], sorted(mappa[n] for n in nums if n in mappa)
    return "; ".join(([f"cap. {intervalli(te, trattino)}"] if te else []) + ([f"esercizi {intervalli(es, trattino)}"] if es else []))


_NUMERI = r"\d+(?:(?:\s*[-–]\s*|\s*,\s*|\s+(?:e|o)\s+)\d+)*"
_RIMANDO = re.compile(r"\b(capitol[oi]|capp?\.)((?:\s|&nbsp;)+)(" + _NUMERI + r")(?!\d)(\s+(?:di|del|dell['’]|dell&#x27;|della)\s*(\w+))?", re.I)
_MATERIE = {"programmazione": "programmazione", "laboratorio": "laboratorio", "algebra": "algebra", "matematica": "matematica-discreta",
            "mate": "matematica-discreta", "fondamenti": "fondamenti"}


def traduci_rimandi(h, mappa, altre=None):
    """Nei testi: «capitolo 46» -> «capitolo 4 degli Esercizi». altre(slug) dà la mappa di un'altra materia («capitolo 26 di Programmazione»)."""
    def uno(m):
        parola, spazio, numeri, coda, di = m.groups()
        mp = mappa
        if di:
            slug = _MATERIE.get(di.lower())
            if slug is None and di.lower() in ("libro", "testo", "manuale"):
                return m.group(0)
            if slug:
                mp = altre(slug) if altre else {}
        nums = [int(x) for x in re.findall(r"\d+", numeri)]
        if not any(n in mp for n in nums):
            return m.group(0)
        if all(n in mp for n in nums):
            return parola + spazio + re.sub(r"\d+", lambda x: str(mp[int(x.group())]), numeri) + " degli Esercizi" + (coda or "")
        assert not re.search(r"[-–]", numeri), f"rimando misto teoria/esercizi da scrivere meglio: {m.group(0)}"
        te, es = [str(n) for n in nums if n not in mp], [str(mp[n]) for n in nums if n in mp]
        return parola + spazio + ", ".join(te) + " e " + ", ".join(es) + " degli Esercizi" + (coda or "")
    # solo il testo fuori dai tag
    return "".join(x if x.startswith("<") else _RIMANDO.sub(uno, x) for x in re.split(r"(<[^>]+>)", h))


def teoria_poi_esercizi(caps):
    return [c for c in caps if not esercizi(c)] + [c for c in caps if esercizi(c)]
