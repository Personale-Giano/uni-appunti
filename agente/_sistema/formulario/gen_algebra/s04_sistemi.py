from comune import *

y, z = sp.symbols("y z")
X3 = sp.symbols("x y z")


def soluzioni(A, b):
    """Soluzioni di Ax = b con SymPy (insieme parametrico) o None se incompatibile."""
    try:
        sol, par = A.gauss_jordan_solve(b)
        return sol, par
    except ValueError:
        return None


# ===================== 8. SISTEMI LINEARI E ROUCHÉ-CAPELLI =====================
S = sezione("sistemi", "Sistemi lineari e Rouché-Capelli", "≡", [16, 17, 18, 28])

V(S, "sis-forma", "definizione", "Sistema in forma matriciale",
  "m equazioni in n incognite: Ax = b con A ∈ M(m, n) matrice dei coefficienti, (A | b) matrice <b>completa</b>. "
  "Omogeneo se b = 0: ha sempre la soluzione nulla e le soluzioni S<sub>0</sub> = Ker A formano un sottospazio. "
  "Le soluzioni di Ax = b sono x̄ + S<sub>0</sub> (particolare più omogeneo).",
  [16, 17], 3, ["sistemi"],
  formula="Ax = b,  S = x̄ + S<sub>0</sub>,  S<sub>0</sub> = Ker A")

check("Rouché esempi", rk(Mx("1 1; 1 1")) == 1 and rk(Mx("1 1 1; 1 1 2")) == 2)
V(S, "sis-rouche", "teorema", "Teorema di Rouché-Capelli",
  "Ax = b ha soluzioni ⟺ rk(A) = rk(A | b). In tal caso le soluzioni dipendono da <b>n − rk(A)</b> parametri liberi (n = numero di <b>incognite</b>): "
  "una sola se rk(A) = n, infinite (∞<sup>n − r</sup>) se rk(A) &lt; n. Se rk(A) &lt; rk(A | b) nessuna soluzione: compare una riga ( 0 … 0 | c ) con c ≠ 0.",
  [18], 3, ["Rouché-Capelli"],
  formula="compatibile ⟺ rk A = rk(A | b);  n° parametri = n − rk A",
  esempio="x + y = 1, x + y = 2: rk A = 1, rk(A | b) = 2, nessuna soluzione (due rette parallele).")

V(S, "sis-tabella", "tabella", "Quante soluzioni",
  tab(["Situazione", "Soluzioni"], [["rk A &lt; rk(A | b)", "nessuna"], ["rk A = rk(A | b) = n", "una sola"],
                                   ["rk A = rk(A | b) = r &lt; n", "∞<sup>n − r</sup> (n − r parametri)"],
                                   ["A quadrata, det A ≠ 0", "una sola, per ogni b"], ["omogeneo, det A = 0", "infinite"]])
  + "Con più incognite che equazioni (m &lt; n) non c'è mai una soluzione unica.",
  [18], 3, ["Rouché-Capelli", "quiz"])

check("parametri = incognite - rango", 4 - rk(Mx("1 2 0 1; 0 1 1 0; 1 3 1 1")) == 2)
V(S, "sis-trap-parametri", "trappola", "Parametri = incognite − rango, non equazioni − rango",
  "Il numero di parametri liberi è n − rk A con n = numero di <b>incognite</b> (colonne di A, senza b). "
  "Se la matrice completa è 3 × 5, le incognite sono <b>4</b> (l'ultima colonna è b): con rango 3 la soluzione ha 1 parametro (appello). "
  "Equazioni ripetute o combinazione delle altre non contano: conta il rango.",
  [18], 3, ["Rouché-Capelli", "quiz"])

A1 = Mx("1 1 1; 1 2 3; 2 1 1")
check("sistema 11.11", A1.solve(col(6, 14, 7)) == col(1, 2, 3))
V(S, "sis-gauss", "metodo", "Risolvere con Gauss",
  "<ol><li>Matrice completa (A | b).</li><li>Riduzione a scalini con mosse <b>per righe</b>.</li><li>Rouché: se compare ( 0 … 0 | c ), c ≠ 0, nessuna soluzione.</li>"
  "<li>Le incognite senza pivot sono parametri liberi; si risolve dal basso verso l'alto (sostituzione all'indietro).</li><li>Si verifica nella prima equazione.</li></ol>",
  [16], 3, ["Gauss", "sistemi"],
  esempio="x + y + z = 6, x + 2y + 3z = 14, 2x + y + z = 7: R<sub>2</sub> − R<sub>1</sub>, R<sub>3</sub> − 2R<sub>1</sub> e poi R<sub>3</sub> + R<sub>2</sub> danno z = 3, y = 2, x = 1.")

A2 = Mx("1 -1 1; 2 1 -1; 1 2 -2")
sol2 = soluzioni(A2, col(1, 0, -1))
check("soluzione con parametro", sol2 is not None and all(eq(A2 * (col(sp.Rational(1, 3), sp.Rational(-2, 3), 0) + t * col(0, 1, 1)), col(1, 0, -1)) for _ in [0]))
V(S, "sis-parametrica", "esempio", "Soluzione in forma parametrica",
  "Con ∞<sup>1</sup> soluzioni si scrive S = x̄ + Span(v): una retta (affine). Il vettore v genera S<sub>0</sub>; x̄ si ottiene ponendo il parametro uguale a 0.",
  [17], 3, ["sistemi"],
  esempio="x − y + z = 1, 2x + y − z = 0, x + 2y − 2z = −1: rango 2, S = (1/3, −2/3, 0) + Span((0, 1, 1)). "
  "Controllo: (1/3, −2/3 + t, t) soddisfa le tre equazioni per ogni t.")

check("x+ky=4-k", all(rk(Mx("1 kk; kk 4".replace("kk", str(kk)))) == (1 if kk in (2, -2) else 2) for kk in range(-4, 5))
      and rk(Mx("1 -2 6; -2 4 4")) == 2 and rk(Mx("1 2 2; 2 4 4")) == 1)
V(S, "sis-parametro-2x2", "esempio", "Sistema 2 × 2 con parametro",
  "x + ky = 4 − k, kx + 4y = 4. det A = 4 − k<sup>2</sup>. Per k ≠ ±2 una sola soluzione. "
  "k = 2: le due equazioni sono x + 2y = 2 (uguali): ∞<sup>1</sup> soluzioni. k = −2: x − 2y = 6 e −2x + 4y = 4, cioè x − 2y = −2: incompatibili, nessuna soluzione.",
  [18, 28], 2, ["parametro"])

Ak = Mx("1 2 0; -1 k k; 2 -2*k 0")
check("Feb25 A11", sp.factor(Ak.det()) == 2 * k * (k + 2)
      and eq(Ak * col(2, 0, (k + 1) / k), col(2, k - 1, 4))
      and rk(Ak.subs(k, 0)) == 2 and rk(Ak.subs(k, 0).row_join(col(2, -1, 4))) == 3
      and rk(Ak.subs(k, -2)) == 2 and rk(Ak.subs(k, -2).row_join(col(2, -3, 4))) == 2
      and Ak.subs(k, -2) * col(2, 0, sp.Rational(1, 2)) == col(2, -3, 4) and Ak.subs(k, -2) * col(-2, 1, 0) == col(0, 0, 0))
V(S, "sis-parametro-esame", "esempio", "Sistema 3 × 3 con parametro (febbraio 2025)",
  "x + 2y = 2, −x + ky + kz = k − 1, 2x − 2ky = 4. det A = 2k(k + 2).<ul>"
  "<li>k ≠ 0, −2: una sola soluzione, (2, 0, (k + 1)/k);</li><li>k = 0: rk A = 2, rk(A | b) = 3, nessuna soluzione;</li>"
  "<li>k = −2: rk A = rk(A | b) = 2, ∞<sup>1</sup> soluzioni (2, 0, 1/2) + Span((−2, 1, 0)).</li></ul>",
  [28], 3, ["parametro", "esame"])

Al = Mx("1 k 1; k+1 k+1 2; 1 1 k")
bl = col(1, k + 1, k ** 2)
check("Lug26 A11", sp.factor(Al.det()) == -(k - 1) ** 2 * (k + 2)
      and rk(Al.subs(k, 1)) == 1 and rk(Al.subs(k, 1).row_join(bl.subs(k, 1))) == 1
      and rk(Al.subs(k, -2)) == 2 and rk(Al.subs(k, -2).row_join(bl.subs(k, -2))) == 3
      and Al.subs(k, 0).solve(bl.subs(k, 0)) == col(sp.Rational(1, 2), sp.Rational(-1, 2), sp.Rational(1, 2)))
V(S, "sis-parametro-luglio26", "esempio", "Tre casi diversi (luglio 2026)",
  "x + ky + z = 1, (k + 1)x + (k + 1)y + 2z = k + 1, x + y + kz = k<sup>2</sup>: det A = −(k − 1)<sup>2</sup>(k + 2).<ul>"
  "<li>k = 1: tutte le righe di (A | b) uguali a ( 1 1 1 | 1 ), rango 1: ∞<sup>2</sup> soluzioni;</li><li>k = −2: rk A = 2, rk(A | b) = 3, nessuna;</li>"
  "<li>altrimenti una sola; per k = 0 è (1/2, −1/2, 1/2).</li></ul>",
  [28], 3, ["parametro", "esame"])

V(S, "sis-trap-dividere", "trappola", "Non dividere per un'espressione che può annullarsi",
  "Riducendo con un parametro, una mossa come «R<sub>2</sub> diviso (k − 1)» vale solo per k ≠ 1: il caso k = 1 va studiato a parte sostituendo nella matrice di partenza. "
  "Stesso discorso se si sceglie come pivot un'entrata con k. Errore del foglio 1 del tutorato (es. 10): «k ≠ 3» invece di k ≠ −3.",
  [28], 3, ["parametro", "tutorato"])

check("det 0 non basta", rk(Mx("1 1; 1 1")) == rk(Mx("1 1 2; 1 1 2")) == 1 and rk(Mx("1 1 2; 1 1 3")) == 2)
V(S, "sis-trap-det-zero", "trappola", "det A = 0 non vuol dire «nessuna soluzione»",
  "Se det A = 0 il sistema ha <b>nessuna oppure infinite</b> soluzioni: bisogna confrontare rk A con rk(A | b). "
  "x + y = 2, x + y = 2 ha infinite soluzioni; x + y = 2, x + y = 3 nessuna. Un omogeneo con det = 0 ha sempre infinite soluzioni.",
  [18, 28], 3, ["Rouché-Capelli", "quiz"])

check("0 = -1", rk(Mx("1 1 1; 2 2 2")) == 1 and rk(Mx("1 1 1 1; 2 2 2 1")) == 2)
V(S, "sis-incompatibile", "esempio", "Riconoscere un sistema impossibile",
  "Se dopo la riduzione compare una riga 0 = c con c ≠ 0, non ci sono soluzioni. Simulazione 2025/26: si arriva a 0 = −1. "
  "In geometria: piani paralleli distinti, rette parallele, tre piani senza punto comune.",
  [16, 18], 2, ["Rouché-Capelli"],
  esempio="x + y + z = 1, 2x + 2y + 2z = 1: R<sub>2</sub> − 2R<sub>1</sub> dà 0 = −1, nessuna soluzione (piani paralleli).")

V(S, "sis-omogeneo", "teorema", "Sistemi omogenei",
  "Ax = 0 ha sempre la soluzione 0. Ha soluzioni non nulle ⟺ rk A &lt; n; per A quadrata ⟺ det A = 0. "
  "dim S<sub>0</sub> = n − rk A. Con più incognite che equazioni ha sempre soluzioni non nulle.",
  [17, 18], 3, ["sistemi", "nucleo"],
  formula="dim S<sub>0</sub> = n − rk(A)")

check("Cramer", Mx("2 1; 5 3").solve(col(1, 2)) == col(Mx("1 1; 2 3").det() / 1, Mx("2 1; 5 2").det() / 1))
V(S, "sis-cramer", "formula", "Regola di Cramer (solo per controllo)",
  "Se A è quadrata con det A ≠ 0, x<sub>i</sub> = det A<sub>i</sub> / det A, dove A<sub>i</sub> ha la colonna i sostituita da b. "
  "<i>Non nei riassunti né nelle dispense</i>: utile solo come controllo rapido per un sistema 2 × 2.",
  [18], 0, ["non nei riassunti"],
  esempio="2x + y = 1, 5x + 3y = 2: det A = 1, x = det ( 1 1 ; 2 3 ) = 1, y = det ( 2 1 ; 5 2 ) = −1.")

check("verifica sostituendo", Mx("1 2 3; 0 1 4; 5 6 0").solve(col(14, 14, 17)) == col(1, 2, 3))
V(S, "sis-trap-verifica", "trappola", "Verificare la soluzione in tutte le equazioni",
  "Un segno sbagliato in una mossa di Gauss dà una «soluzione» che soddisfa solo alcune equazioni. Si sostituisce sempre nelle equazioni <b>di partenza</b>, "
  "non in quelle ridotte. Con una soluzione parametrica si controlla sia x̄ (in Ax = b) sia il vettore direzione (in Ax = 0).",
  [16, 17], 2, ["sistemi"])
