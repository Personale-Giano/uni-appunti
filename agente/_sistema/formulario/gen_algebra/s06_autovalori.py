from comune import *


def diag_R(M):
    return M.is_diagonalizable(reals_only=True)


def pcar(M):
    """Polinomio caratteristico del corso: det(A − tI)."""
    return sp.factor((M - t * sp.eye(M.rows)).det())


# ===================== 11. AUTOVALORI E DIAGONALIZZAZIONE =====================
S = sezione("autovalori", "Autovalori, autovettori e diagonalizzazione", "λ", [31, 32, 33, 34, 35, 36, 55])

check("autovettore Q05", Mx("1 1; 3 -1") * col(1, 1) == 2 * col(1, 1))
V(S, "aut-definizione", "definizione", "Autovalore e autovettore",
  "λ ∈ 𝕂 è autovalore di f (o di A) se esiste v <b>≠ 0</b> con f(v) = λv; v è un autovettore. "
  "L'<b>autospazio</b> V<sub>λ</sub> = Ker(A − λI) è un sottospazio (contiene anche 0, che però non è autovettore). "
  "0 è autovalore ⟺ Ker A ≠ {0} ⟺ det A = 0.",
  [31], 3, ["autovalori"],
  formula="Av = λv, v ≠ 0  ·  V<sub>λ</sub> = Ker(A − λI)",
  esempio="f(x, y) = (x + y, 3x − y): f(1, 1) = (2, 2) = 2(1, 1), quindi (1, 1) è autovettore con autovalore 2 (simulazione 2023/24).")

check("polinomio caratteristico 2x2", pcar(Mx("-2 6; -2 5")) == sp.factor(t ** 2 - 3 * t + 2))
V(S, "aut-polinomio", "formula", "Polinomio caratteristico",
  "Gli autovalori sono le radici di p<sub>A</sub>(t) = det(A − tI) (convenzione del corso). Per una 2 × 2 si scrive subito con traccia e determinante. "
  "Matrici simili hanno lo stesso p<sub>A</sub>, quindi p<sub>f</sub> non dipende dalla base.",
  [33], 3, ["autovalori"],
  formula="p<sub>A</sub>(t) = det(A − tI)  ·  2 × 2: p<sub>A</sub>(t) = t<sup>2</sup> − tr(A)·t + det A",
  esempio="A = ( −2 6 ; −2 5 ): tr = 3, det = −10 + 12 = 2, p = t<sup>2</sup> − 3t + 2 = (t − 1)(t − 2). Autovalori 1 e 2.")

check("tI-A vs A-tI", sp.expand((t * sp.eye(3) - Mx("1 0 0; 0 2 0; 0 0 3")).det() + (Mx("1 0 0; 0 2 0; 0 0 3") - t * sp.eye(3)).det()) == 0)
V(S, "aut-trap-segno", "trappola", "det(A − tI) e det(tI − A) differiscono per (−1)ⁿ",
  "Le radici sono le stesse, ma per n dispari il polinomio cambia segno: nel corso per una 3 × 3 il coefficiente di t<sup>3</sup> è <b>−1</b>. "
  "Nelle crocette che danno p<sub>A</sub> già scritto si confronta con la convenzione det(A − tI). Settembre 2024: p = −(t − k)<sup>2</sup>(t − 1).",
  [33], 2, ["autovalori", "quiz"])

V(S, "aut-proprieta", "formula", "Somma e prodotto degli autovalori",
  "Contati con molteplicità (in ℂ): somma = tr A, prodotto = det A. Per una triangolare (o diagonale) gli autovalori sono le entrate della diagonale. "
  "Se λ è autovalore di A: λ<sup>k</sup> lo è di A<sup>k</sup>, 1/λ di A<sup>−1</sup>, λ + c di A + cI (stessi autovettori).",
  [33], 2, ["autovalori", "quiz"],
  formula="λ<sub>1</sub> + … + λ<sub>n</sub> = tr A  ·  λ<sub>1</sub> ⋯ λ<sub>n</sub> = det A")

check("molteplicità (3 1; 0 3)", Mx("3 1; 0 3").eigenvects() == [(3, 2, [col(1, 0)])])
V(S, "aut-molteplicita", "definizione", "Molteplicità algebrica e geometrica",
  "m<sub>a</sub>(λ) = molteplicità di λ come radice di p<sub>A</sub>; m<sub>g</sub>(λ) = dim V<sub>λ</sub> = n − rk(A − λI). "
  "Vale sempre <b>1 ≤ m<sub>g</sub>(λ) ≤ m<sub>a</sub>(λ)</b>: se m<sub>a</sub> = 1 allora anche m<sub>g</sub> = 1 e non serve controllarlo.",
  [35], 3, ["molteplicità"],
  formula="m<sub>g</sub>(λ) = n − rk(A − λI)  ·  1 ≤ m<sub>g</sub> ≤ m<sub>a</sub>",
  esempio="( 3 1 ; 0 3 ): m<sub>a</sub>(3) = 2, A − 3I = ( 0 1 ; 0 0 ) ha rango 1, m<sub>g</sub>(3) = 1 e V<sub>3</sub> = Span((1, 0)). Non diagonalizzabile.")

V(S, "aut-trap-mg", "trappola", "m_g ≤ m_a, e m_g si calcola davvero",
  "Una radice doppia di p<sub>A</sub> può avere autospazio di dimensione 1: non si può dedurre m<sub>g</sub> = 2 da m<sub>a</sub> = 2. "
  "Al contrario m<sub>g</sub> non supera mai m<sub>a</sub>: se un calcolo dà m<sub>g</sub> &gt; m<sub>a</sub> c'è un errore. "
  "Errore di un tutor (2024/25): calcolato m<sub>g</sub> dell'autovalore sbagliato (m<sub>g</sub>(2) al posto di m<sub>g</sub>(1)).",
  [35], 3, ["molteplicità", "tutorato"])

V(S, "aut-diagonalizzabile", "teorema", "Criterio di diagonalizzabilità",
  "f (o A) è diagonalizzabile se esiste una base di autovettori, cioè A = PDP<sup>−1</sup> con D diagonale. Succede ⟺ "
  "<b>(a)</b> p<sub>A</sub> ha n radici in 𝕂 contate con molteplicità <b>e</b> <b>(b)</b> m<sub>g</sub>(λ) = m<sub>a</sub>(λ) per ogni autovalore. "
  "Equivalente: la somma delle dim V<sub>λ</sub> è n. Gli autospazi sono in somma diretta.",
  [32, 35], 3, ["diagonalizzabilità"],
  formula="diagonalizzabile ⟺ Σ m<sub>a</sub> = n in 𝕂 e m<sub>g</sub>(λ) = m<sub>a</sub>(λ) ∀λ")

check("autovalori distinti", diag_R(Mx("1 5 7; 0 2 9; 0 0 3")))
V(S, "aut-distinti", "teorema", "n autovalori distinti ⟹ diagonalizzabile",
  "Autovettori di autovalori distinti sono indipendenti: se A n × n ha n autovalori distinti in 𝕂 è diagonalizzabile. "
  "È una condizione <b>sufficiente, non necessaria</b> (I ha l'unico autovalore 1 ed è diagonale).",
  [34], 3, ["diagonalizzabilità", "quiz"],
  esempio="( 1 5 7 ; 0 2 9 ; 0 0 3 ) è triangolare con autovalori 1, 2, 3 distinti: diagonalizzabile senza fare altri conti.")

Ad = Mx("3 0 0; -4 -1 -8; 0 0 3")
Pd = Mx("-1 -2 0; 1 0 1; 0 1 0")
check("diagonalizzazione 3x3", pcar(Ad) == sp.factor(-(t - 3) ** 2 * (t + 1)) and rk(Ad - 3 * sp.eye(3)) == 1
      and Pd.inv() * Ad * Pd == sp.diag(3, 3, -1) and Pd * sp.diag(3, 3, -1) * Pd.inv() == Ad)
V(S, "aut-esempio", "esempio", "Diagonalizzare una 3 × 3",
  "A = ( 3 0 0 ; −4 −1 −8 ; 0 0 3 ): p<sub>A</sub> = −(t − 3)<sup>2</sup>(t + 1). A − 3I = ( 0 0 0 ; −4 −4 −8 ; 0 0 0 ) ha rango 1: m<sub>g</sub>(3) = 2 = m<sub>a</sub>. "
  "V<sub>3</sub> = Span((−1, 1, 0), (−2, 0, 1)), V<sub>−1</sub> = Span((0, 1, 0)). "
  "P = ( −1 −2 0 ; 1 0 1 ; 0 1 0 ), D = diag(3, 3, −1) e A = PDP<sup>−1</sup>.",
  [36], 3, ["diagonalizzabilità"])

check("ordine P e D", Pd.inv() * Ad * Pd != sp.diag(-1, 3, 3))
V(S, "aut-trap-ordine", "trappola", "Colonne di P nello stesso ordine di D",
  "La colonna j di P è un autovettore dell'autovalore in posizione j di D. Cambiando l'ordine in una delle due bisogna cambiarlo anche nell'altra: "
  "nell'esempio precedente, con le stesse P, D = diag(−1, 3, 3) è sbagliata. Le colonne di P devono essere indipendenti (P invertibile).",
  [32, 36], 2, ["diagonalizzabilità"])

check("autovettori verificati", Ad * col(-1, 1, 0) == 3 * col(-1, 1, 0) and Ad * col(-2, 0, 1) == 3 * col(-2, 0, 1))
V(S, "aut-trap-verifica", "trappola", "Verificare gli autovettori: Av = λv",
  "Ogni autovettore si controlla moltiplicando: un segno sbagliato nel risolvere (A − λI)v = 0 dà un vettore che non è autovettore. "
  "Simulazione 2023/24 (AGSIM1-P3): il tutor propone (1, 1, 0) per l'autovalore 3, ma A(1, 1, 0) = (3, −5, 0); "
  "gli autovettori giusti sono (−1, 1, 0) e (−2, 0, 1), quelli della voce precedente.",
  [31, 36], 2, ["autovettori", "tutorato"])

V(S, "aut-trap-polinomio", "trappola", "Il polinomio caratteristico non basta",
  "Sapere p<sub>A</sub> non decide la diagonalizzabilità se ci sono radici multiple: I<sub>2</sub> e ( 1 1 ; 0 1 ) hanno lo stesso p = (t − 1)<sup>2</sup>, "
  "la prima è diagonale, la seconda non è diagonalizzabile. Crocetta tipica: «p<sub>A</sub> = −t(t − 3)<sup>2</sup>»: gli autovalori sono {0, 3} "
  "ma la diagonalizzabilità dipende da m<sub>g</sub>(3).",
  [33, 35], 3, ["diagonalizzabilità", "quiz"])

check("rotazione", Mx("0 -1; 1 0").charpoly(t).as_expr() == t ** 2 + 1 and not diag_R(Mx("0 -1; 1 0")) and Mx("0 -1; 1 0").is_diagonalizable())
V(S, "aut-trap-reali", "trappola", "Su ℝ servono radici reali",
  "La rotazione di π/2, ( 0 −1 ; 1 0 ), ha p = t<sup>2</sup> + 1: nessun autovalore reale, <b>non</b> diagonalizzabile su ℝ, "
  "ma diagonalizzabile su ℂ (autovalori ±i distinti). Si dichiara sempre il campo.",
  [35], 2, ["diagonalizzabilità"])

Ak = Mx("3 k+4 1; -1 -3 -1; 0 0 2")
check("parametro k<5", sp.factor(pcar(Ak) - (2 - t) * (t ** 2 + k - 5)) == 0
      and all(diag_R(Ak.subs(k, kk)) == (kk < 5) for kk in range(-6, 10)))
V(S, "aut-parametro", "esempio", "Diagonalizzabilità con parametro",
  "Si fattorizza p<sub>A</sub>, si trovano i valori del parametro per cui due autovalori coincidono o diventano non reali, e solo per quelli si controlla m<sub>g</sub>.",
  [36, 55], 3, ["diagonalizzabilità", "parametro"],
  esempio="A = ( 3 k + 4 1 ; −1 −3 −1 ; 0 0 2 ): p<sub>A</sub> = (2 − t)(t<sup>2</sup> + k − 5). Per k &gt; 5 radici non reali: no. "
  "k = 5: 0 doppio con m<sub>g</sub> = 1: no. k = 1: autovalori 2, 2, −2 ma m<sub>g</sub>(2) = 2: sì. Quindi diagonalizzabile su ℝ ⟺ k &lt; 5.")

As = Mx("0 1 0; -k k+1 0; -k 1 k")
check("Set24 A11", sp.factor(pcar(As) + (t - k) ** 2 * (t - 1)) == 0 and all(diag_R(As.subs(k, kk)) == (kk != 1) for kk in range(-4, 6)))
V(S, "aut-esame-set24", "esempio", "Autovalore doppio che dipende da k (settembre 2024)",
  "A = ( 0 1 0 ; −k k + 1 0 ; −k 1 k ): p<sub>A</sub> = −(t − k)<sup>2</sup>(t − 1). Per k ≠ 1 l'autovalore k è doppio ma m<sub>g</sub>(k) = 2: diagonalizzabile. "
  "Per k = 1 l'unico autovalore 1 ha m<sub>a</sub> = 3 e m<sub>g</sub> &lt; 3: non diagonalizzabile.",
  [36, 55], 3, ["parametro", "esame"])

Ag = Mx("1+k -k 0; 1 0 0; 0 0 2")
Pg = Mx("0 1 0; 0 1 1; 1 0 0")
check("Gen25 A11", sp.factor(pcar(Ag) + (t - k) * (t - 1) * (t - 2)) == 0 and all(diag_R(Ag.subs(k, kk)) == (kk != 1) for kk in range(-3, 6))
      and Pg.inv() * Ag.subs(k, 0) * Pg == sp.diag(2, 1, 0))
V(S, "aut-esame-gen25", "esempio", "Autovalori 2, 1, k (gennaio 2025)",
  "A = ( 1 + k −k 0 ; 1 0 0 ; 0 0 2 ): autovalori 2, 1, k. Distinti per k ≠ 1, 2. Per k = 2 m<sub>g</sub>(2) = 2: sì. Per k = 1 m<sub>g</sub>(1) = 1 &lt; 2: no. "
  "Diagonalizzabile ⟺ k ≠ 1. Per k = 0: P = ( 0 1 0 ; 0 1 1 ; 1 0 0 ), D = diag(2, 1, 0).",
  [36, 55], 3, ["parametro", "esame"])

Al = Mx("4 1 0; 0 -2*k 1; 0 0 k**2")
check("Lug25 A11", all(diag_R(Al.subs(k, kk)) == (kk not in (0, 2, -2)) for kk in range(-5, 6)))
V(S, "aut-esame-triangolare", "esempio", "Triangolare con parametro (luglio 2025)",
  "A = ( 4 1 0 ; 0 −2k 1 ; 0 0 k<sup>2</sup> ): autovalori 4, −2k, k<sup>2</sup> (diagonale). Coincidono per k = 0 (0 doppio), k = 2 (4 doppio), k = −2 (4 triplo): "
  "in tutti e tre i casi m<sub>g</sub> &lt; m<sub>a</sub> (gli 1 sopra la diagonale). Diagonalizzabile ⟺ k ∉ {0, 2, −2}.",
  [36, 55], 2, ["parametro", "esame"])

Ap = Mx("-2 6; -2 5")
Pp = Mx("2 3; 1 2")
check("potenze con PDP^-1", Pp.inv() * Ap * Pp == sp.diag(1, 2) and Pp * sp.diag(1, 2 ** 10) * Pp.inv() == Ap ** 10)
V(S, "aut-potenze", "formula", "Potenze con la diagonalizzazione",
  "Se A = PDP<sup>−1</sup> allora A<sup>k</sup> = PD<sup>k</sup>P<sup>−1</sup>, e D<sup>k</sup> si calcola elevando la diagonale.",
  [32], 1, ["potenze"],
  formula="A<sup>k</sup> = P D<sup>k</sup> P<sup>−1</sup>",
  esempio="A = ( −2 6 ; −2 5 ): V<sub>1</sub> = Span((2, 1)), V<sub>2</sub> = Span((3, 2)), P = ( 2 3 ; 1 2 ), D = diag(1, 2), A<sup>10</sup> = P diag(1, 1024) P<sup>−1</sup>.")

Asim = Mx("1 k**2 0; k k+1 k; 0 k 1")
A1 = Asim.subs(k, 1)
U = Mx("1 1 1; -1 0 2; 1 -1 1") * sp.diag(1 / sqrt(3), 1 / sqrt(2), 1 / sqrt(6))
check("Gen26 A11", sp.factor(Asim.det() + (k - 1) * (k + 1) ** 2) == 0 and [kk for kk in range(-3, 4) if Asim.subs(k, kk).is_symmetric()] == [0, 1]
      and sp.simplify(U.T * U) == sp.eye(3) and sp.simplify(U.T * A1 * U) == sp.diag(0, 1, 3))
V(S, "aut-spettrale", "teorema", "Teorema spettrale (simmetriche reali)",
  "Nei riassunti (cap. 34): le matrici <b>simmetriche reali</b> sono diagonalizzabili (enunciato senza dimostrazione). Nelle dispense, versione completa: "
  "A reale simmetrica ⟺ esiste una base <b>ortonormale</b> di autovettori ⟺ esiste M ortogonale con ᵗMAM = D. "
  "Autovettori di autovalori distinti sono ortogonali; basta normalizzarli (Gram-Schmidt solo dentro un autospazio di dimensione ≥ 2). " + NR26,
  [34], 2, ["teorema spettrale", "simmetriche", "non nei riassunti"],
  formula="A = ᵗA reale ⟹ ᵗMAM = D,  M ortogonale (M<sup>−1</sup> = ᵗM)",
  esempio="Gennaio 2026: A = ( 1 k<sup>2</sup> 0 ; k k + 1 k ; 0 k 1 ) è simmetrica ⟺ k ∈ {0, 1}. Per k = 1: autovalori 0, 1, 3 e base ortonormale "
  "(1, −1, 1)/√3, (−1, 0, 1)/√2, (1, 2, 1)/√6.")

check("controesempio complesso", Mx("1 i; i -1").is_symmetric() and Mx("1 i; i -1") ** 2 == sp.zeros(2) and not Mx("1 i; i -1").is_diagonalizable())
V(S, "aut-trap-simmetrica-complessa", "trappola", "Solo simmetriche reali",
  "Il teorema vale per matrici simmetriche <b>reali</b>. ( 1 i ; i −1 ) è simmetrica ma complessa: A<sup>2</sup> = 0, l'unico autovalore è 0 e A ≠ 0, quindi non è diagonalizzabile. "
  "Per le complesse il ruolo delle simmetriche lo fanno le <b>hermitiane</b> (ᵗA = Ā), che hanno autovalori reali.",
  [34], 1, ["simmetriche", "hermitiane"])

V(S, "aut-procedura-veloce", "tabella", "Diagonalizzabile? Decisione rapida",
  tab(["Situazione", "Conclusione"],
      [["radici non reali (su ℝ)", "no"], ["n autovalori distinti in 𝕂", "sì"], ["simmetrica reale", "sì (spettrale)"],
       ["autovalore con m<sub>a</sub> ≥ 2", "controllare m<sub>g</sub> = n − rk(A − λI)"], ["triangolare con diagonale costante, non diagonale", "no"]]),
  [34, 35, 36], 3, ["diagonalizzabilità"])
