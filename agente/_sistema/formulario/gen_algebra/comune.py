# Funzioni comuni per generare algebra_contenuti.json (formulario di Algebra lineare e Geometria).
import sympy as sp

SEZIONI = []
CHECKS = []

I = sp.I
pi = sp.pi
sqrt = sp.sqrt
R = sp.Rational
t, k, h, x = sp.symbols("t k h x")

# Note fisse per gli argomenti d'esame che mancano dai riassunti del Quaderno.
NR25 = "<i>Non nei riassunti (dispense §25).</i>"
NR26 = "<i>Non nei riassunti (dispense §25-26: teorema 26.1, corollario 26.2).</i>"
NR_GRASS = "<i>Non nei riassunti né nelle dispense: è uscito solo in una simulazione del tutorato 2023/24.</i>"
NR_GJ = "<i>Non nei riassunti: il Quaderno inverte con i cofattori (cap. 15); (A | I) è il metodo standard, utile anche come controllo.</i>"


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
    h_ = "<table><tr>" + "".join("<th>%s</th>" % c for c in intest) + "</tr>"
    for r in righe:
        h_ += "<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>"
    return h_ + "</table>"


def Mx(s):
    """Matrice dalla scrittura del Quaderno: righe separate da ';', entrate da spazi ('i' = unità immaginaria)."""
    righe = [r.split() for r in s.replace("−", "-").split(";")]
    return sp.Matrix([[sp.sympify(e, locals={"i": sp.I, "pi": sp.pi, "k": k, "h": h, "t": t}) for e in r] for r in righe])


def col(*a):
    return sp.Matrix([sp.sympify(e) for e in a])


def eq(a, b):
    """Uguaglianza esatta (matrici o numeri), dopo semplificazione."""
    d = sp.simplify(sp.Matrix(a) - sp.Matrix(b)) if isinstance(a, sp.MatrixBase) else sp.simplify(a - b)
    return d == sp.zeros(*d.shape) if isinstance(d, sp.MatrixBase) else d == 0


def cross(v, w):
    return sp.Matrix(v).cross(sp.Matrix(w))


def dot(v, w):
    return (sp.Matrix(v).T * sp.Matrix(w))[0]


def norm(v):
    return sp.sqrt(dot(v, v))


def rk(M):
    return sp.Matrix(M).rank()


def polare(z):
    """(modulo, argomento in [0, 2π)) di un complesso non nullo."""
    z = sp.nsimplify(z)
    r = sp.simplify(sp.Abs(z))
    a = sp.arg(z)
    if a.is_negative:
        a = a + 2 * sp.pi
    return sp.simplify(r), sp.simplify(a)
