"""Esporta capitoli del sito in sintassi bozza (per il rifacimento in versione corta).

uso: python esporta_capitoli_bozza.py <materia> <da> <a> <file_uscita>
Le figure diventano ![didascalia](riuso:NOME.png|cm): il costruttore le riusa senza copiarle.
"""
import html
import json
import re
import sys
from pathlib import Path

REPO = Path.home() / "Documents" / "GitHub" / "quaderno-privato" / "contenuti"


def md(h):
    s = h
    s = re.sub(r"</?strong>", "**", s)
    s = re.sub(r"</?em>", "~", s)
    s = re.sub(r"<sup>(.*?)</sup>", r"^{\1}", s)
    s = re.sub(r"<sub>(.*?)</sub>", r"_{\1}", s)
    s = re.sub(r"</?code>", "`", s)
    s = re.sub(r"</td>\s*<td[^>]*>", " | ", s)
    s = re.sub(r"</tr>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s)


def esporta(slug, da, a):
    d = json.loads((REPO / f"{slug}.json").read_text(encoding="utf-8"))
    out = []
    for c in sorted(d["capitoli"], key=lambda c: c["num"] or 0):
        if not (da <= (c["num"] or 0) <= a):
            continue
        out.append(f"\n<!-- ===== VECCHIO CAPITOLO {c['num']} ===== -->\n# {c['titolo']}\n")
        for b in c["blocks"]:
            t = b["t"]
            if t == "fig":
                cm = round(b.get("w", 400) * 2.54 / 96, 1)
                out.append(f"![{b.get('cap', '')}](riuso:{b['src']}|{cm})")
            elif t == "pre":
                out.append("```\n" + html.unescape(re.sub(r"<[^>]+>", "", b["h"])) + "\n```")
            elif t in ("h3", "h4", "h5"):
                out.append({"h3": "## ", "h4": "### ", "h5": "#### "}[t] + md(b["h"]))
            elif t == "li":
                out.append("  " * b.get("l", 0) + "- " + md(b["h"]))
            elif t == "tab":
                out.append("[TABELLA]\n" + md(b["h"]))
            else:
                testo = md(b["h"])
                if b.get("c") == "pp" and not testo.startswith("(In parole povere"):
                    testo = "(In parole povere: " + testo + ")"
                out.append(testo)
    return "\n\n".join(out)


if __name__ == "__main__":
    slug, da, a, fout = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    Path(fout).parent.mkdir(parents=True, exist_ok=True)
    Path(fout).write_text(esporta(slug, da, a), encoding="utf-8")
    print(fout, len(Path(fout).read_text(encoding="utf-8").split()), "parole")
