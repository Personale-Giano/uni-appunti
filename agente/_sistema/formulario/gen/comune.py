# Funzioni comuni per generare mate_contenuti.json (formulario di Matematica discreta).
from functools import reduce
from math import comb, gcd, factorial as F
import itertools

SEZIONI = []
CHECKS = []


def lcm(*xs):
    return reduce(lambda a, b: a * b // gcd(a, b), xs, 1)


def check(descr, cond):
    CHECKS.append((descr, bool(cond)))


def sezione(id_, titolo, icona, capitoli):
    s = {"id": id_, "titolo": titolo, "icona": icona, "capitoli": capitoli, "voci": []}
    SEZIONI.append(s)
    return s


def V(sez, id_, tipo, titolo, testo, cap, esame, tag=None, formula=None, esempio=None):
    assert tipo in ("definizione", "formula", "teorema", "metodo", "tabella", "trappola", "esempio"), tipo
    assert esame in (0, 1, 2, 3)
    v = {"id": id_, "tipo": tipo, "titolo": titolo, "testo": testo}
    if formula:
        v["formula"] = formula
    if esempio:
        v["esempio"] = esempio
    v["cap"] = cap
    v["esame"] = esame
    v["tag"] = tag or []
    sez["voci"].append(v)


def tab(intest, righe):
    h = "<table><tr>" + "".join("<th>%s</th>" % c for c in intest) + "</tr>"
    for r in righe:
        h += "<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>"
    return h + "</table>"


# ---------- permutazioni (composizione da destra a sinistra) ----------
def ap(c, x):
    return c[(c.index(x) + 1) % len(c)] if x in c else x


def comp(cycles, n):
    """Permutazione prodotto dei cicli, applicando prima il ciclo piu' a destra."""
    return {x: reduce(lambda v, c: ap(c, v), reversed(cycles), x) for x in range(1, n + 1)}


def comp_sx(cycles, n):
    """Composizione nel verso sbagliato (da sinistra a destra), per le trappole."""
    return {x: reduce(lambda v, c: ap(c, v), cycles, x) for x in range(1, n + 1)}


def disj(p):
    seen, res = set(), []
    for s in sorted(p):
        if s in seen or p[s] == s:
            seen.add(s)
            continue
        c, y = [s], p[s]
        seen.add(s)
        while y != s:
            c.append(y)
            seen.add(y)
            y = p[y]
        res.append(tuple(c))
    return res


def norm(cycles):
    """Forma canonica di un elenco di cicli disgiunti (ogni ciclo parte dal minimo)."""
    out = []
    for c in cycles:
        i = c.index(min(c))
        out.append(tuple(c[i:] + c[:i]))
    return sorted(out)


def pmul(p, q):  # p o q (prima q)
    return {x: p[q[x]] for x in q}


def ppow(p, k):
    n = len(p)
    r = {x: x for x in p}
    if k < 0:
        inv = {v: x for x, v in p.items()}
        p, k = inv, -k
    for _ in range(k):
        r = pmul(p, r)
    return r


def pinv(p):
    return {v: x for x, v in p.items()}


def tipo(p):
    return tuple(sorted((len(c) for c in disj(p)), reverse=True))


def periodo(p):
    return lcm(*[len(c) for c in disj(p)]) if disj(p) else 1


def pari(p):
    return sum(len(c) - 1 for c in disj(p)) % 2 == 0


def ident(n):
    return {x: x for x in range(1, n + 1)}


def conta_tipo(n, t):
    cnt = 0
    for img in itertools.permutations(range(1, n + 1)):
        p = {i + 1: img[i] for i in range(n)}
        if tipo(p) == t:
            cnt += 1
    return cnt


def formula_tipo(n, t):
    from collections import Counter
    m = Counter(t)
    m[1] = n - sum(t)
    den = 1
    for j, mj in m.items():
        den *= j ** mj * F(mj)
    return F(n) // den
