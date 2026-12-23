"""Un capitolo dei riassunti è di teoria o di soli esercizi? Lo dice il titolo (richiesta del 23 dic 2026).
L'avanzamento conta solo la teoria; nelle pagine gli esercizi stanno in fondo, sotto una riga a parte.
Valgono come esercizi i titoli che cominciano con «Esercizi svolti…», «Esercizi:», «Esercizi d'esame…», «Tutorato N: esercizi…».
Un capitolo di teoria con qualche esercizio dentro («…: metodo ed esercizi») resta teoria."""
import re

_ES = re.compile(r"^\s*(?:Capitolo\s+)?\d+\s*[.:]\s*(?:Esercizi svolti|Esercizi\s*:|Esercizi d['’]esame|Tutorato\s+\d+\s*:\s*esercizi)", re.I)


def esercizi(cap):
    return bool(_ES.match(cap["titolo"]))


def teoria_poi_esercizi(caps):
    return [c for c in caps if not esercizi(c)] + [c for c in caps if esercizi(c)]
