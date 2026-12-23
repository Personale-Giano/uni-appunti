"""Un capitolo dei riassunti è di teoria o di soli esercizi? Lo dice il titolo (richiesta del 23 dic 2026).
L'avanzamento conta solo la teoria; nelle pagine gli esercizi stanno in fondo, sotto una riga a parte.
Valgono come esercizi i titoli che cominciano con «Esercizi svolti…», «Esercizi:», «Esercizi d'esame…», «Tutorato N: esercizi…».
Un capitolo di teoria con qualche esercizio dentro («…: metodo ed esercizi») resta teoria.

Numeri mostrati (richieste del 23 dic 2026): teoria ed esercizi hanno ciascuno il suo elenco, da 1 e senza buchi.
Nei contenuti restano id e numero INTERNI (cap46, 46): servono ai link, alle evidenziazioni e ai segni di «studiato».
Il numero mostrato si calcola qui, quando si costruiscono le pagine, anche nei rimandi dentro i testi
(Mate: «capitolo 46» diventa «capitolo 4 degli Esercizi», «capitolo 35» diventa «capitolo 33»).
Nelle bozze si scrive quindi sempre il numero interno."""
import json
import re
from pathlib import Path

_ES = re.compile(r"^\s*(?:Capitolo\s+)?\d+\s*[.:]\s*(?:Esercizi svolti|Esercizi\s*:|Esercizi d['’]esame|Tutorato\s+\d+\s*:\s*esercizi)", re.I)


def esercizi(cap):
    return bool(_ES.match(cap["titolo"]))


class Numeri:
    """Dal numero interno a quello mostrato. Senza capitoli di esercizi (Laboratorio, spazi) non cambia nulla."""

    def __init__(self, caps=()):
        caps = [c for c in caps if c.get("num") is not None]
        teo = [c["num"] for c in caps if not esercizi(c)]
        self.es = {c["num"]: k for k, c in enumerate((c for c in caps if esercizi(c)), 1)}
        self.te = {n: k for k, n in enumerate(teo, min(teo[0], 1))} if self.es and teo else {}

    def mostra(self, n):
        return self.es.get(n, self.te.get(n, n))

    def cambia(self, n):
        return n in self.es or self.te.get(n, n) != n

    def corta(self, n):
        return f"Es. {self.es[n]}" if n in self.es else f"Cap. {self.mostra(n)}"


def numeri_del_sito(slug, contenuti=None):
    f = Path(contenuti or Path.home() / "Documents" / "GitHub" / "quaderno-privato" / "contenuti") / f"{slug}.json"
    return Numeri(json.loads(f.read_text(encoding="utf-8"))["capitoli"]) if f.exists() else Numeri()


def titolo_mostrato(cap, numeri):
    n = cap.get("num")
    if n is None or not numeri.cambia(n):
        return cap["titolo"]
    if n in numeri.es:
        return f"{numeri.es[n]}. " + re.sub(r"^\s*(?:Capitolo\s+)?\d+\s*[.:]\s*", "", cap["titolo"])
    return re.sub(r"\d+", str(numeri.mostra(n)), cap["titolo"], count=1)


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


def elenco_mostrato(nums, numeri, trattino="-"):
    """Numeri interni -> 'cap. 21-23, 26; esercizi 2'"""
    te, es = sorted(numeri.mostra(n) for n in nums if n not in numeri.es), sorted(numeri.es[n] for n in nums if n in numeri.es)
    return "; ".join(([f"cap. {intervalli(te, trattino)}"] if te else []) + ([f"esercizi {intervalli(es, trattino)}"] if es else []))


_NUMERI = r"\d+(?:(?:\s*[-–]\s*|\s*,\s*|\s+(?:e|o)\s+)\d+)*"
_RIMANDO = re.compile(r"\b(capitol[oi]|capp?\.)((?:\s|&nbsp;)+)(" + _NUMERI + r")(?!\d)(\s+(?:di|del|dell['’]|dell&#x27;|della)\s*(\w+))?", re.I)
_MATERIE = {"programmazione": "programmazione", "laboratorio": "laboratorio", "algebra": "algebra", "matematica": "matematica-discreta",
            "mate": "matematica-discreta", "fondamenti": "fondamenti"}


def traduci_rimandi(h, numeri, altre=None):
    """Nei testi: «capitolo 46» -> «capitolo 4 degli Esercizi», «capitolo 35» -> «capitolo 33». altre(slug) dà i Numeri di
    un'altra materia («capitolo 26 di Programmazione»). Va applicata UNA volta sola a ogni testo."""
    def uno(m):
        parola, spazio, elenco, coda, di = m.groups()
        N = numeri
        if di:
            slug = _MATERIE.get(di.lower())
            if di.lower() in ("libro", "testo", "manuale"):
                return m.group(0)
            if slug:
                N = altre(slug) if altre else numeri_del_sito(slug)
        nums = [int(x) for x in re.findall(r"\d+", elenco)]
        if not any(N.cambia(n) for n in nums):
            return m.group(0)
        nes = sum(n in N.es for n in nums)
        if nes in (0, len(nums)):
            return parola + spazio + re.sub(r"\d+", lambda x: str(N.mostra(int(x.group()))), elenco) + (" degli Esercizi" if nes else "") + (coda or "")
        assert not re.search(r"[-–]", elenco), f"rimando misto teoria/esercizi da scrivere meglio: {m.group(0)}"
        te, es = [str(N.mostra(n)) for n in nums if n not in N.es], [str(N.es[n]) for n in nums if n in N.es]
        return parola + spazio + ", ".join(te) + " e " + ", ".join(es) + " degli Esercizi" + (coda or "")
    # solo il testo fuori dai tag
    return "".join(x if x.startswith("<") else _RIMANDO.sub(uno, x) for x in re.split(r"(<[^>]+>)", h))


def teoria_poi_esercizi(caps):
    return [c for c in caps if not esercizi(c)] + [c for c in caps if esercizi(c)]


def traduci_tutto(x, numeri, salta=("id",), chiave=None):
    """traduci_rimandi su tutti i testi di un dato JSON, tranne le chiavi in salta."""
    if isinstance(x, dict):
        return {k: traduci_tutto(v, numeri, salta, k) for k, v in x.items()}
    if isinstance(x, list):
        return [traduci_tutto(v, numeri, salta, chiave) for v in x]
    return traduci_rimandi(x, numeri) if isinstance(x, str) and chiave not in salta else x
