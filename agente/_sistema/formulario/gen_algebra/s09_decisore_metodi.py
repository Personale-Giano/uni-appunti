from comune import *

# ===================== METODI (passi + esempio svolto verificato) =====================
METODI = []


def M(id_, titolo, passi, esempio, cap):
    METODI.append({"id": id_, "titolo": titolo, "passi": passi, "esempio_svolto": esempio, "cap": cap})


z = 1 - sqrt(3) * I
check("M complessi-polare", polare(z) == (2, 5 * pi / 3) and sp.expand(z ** 18) == 2 ** 18 and sp.expand(z ** 5) == 16 + 16 * sqrt(3) * I)
M("complessi-polare", "Da forma algebrica a forma polare (e potenze)",
  ["Calcolare r = |z| = √(a<sup>2</sup> + b<sup>2</sup>).",
   "Disegnare z per vedere il quadrante, poi θ = arctan(b/a) corretto: + π se a &lt; 0, + 2π se a &gt; 0 e b &lt; 0 (convenzione [0, 2π)); a = 0: π/2 o 3π/2.",
   "Scrivere z = r e<sup>iθ</sup> e controllare: r cos θ = a, r sen θ = b.",
   "Per z<sup>n</sup>: r<sup>n</sup>e<sup>inθ</sup>, togliere i multipli di 2π dall'argomento, tornare in forma algebrica con cos e sen.",
   "Per prodotti e quozienti: moltiplicare/dividere i moduli, sommare/sottrarre gli argomenti."],
  "z = 1 − i√3: r = √(1 + 3) = 2; arctan(−√3) = −π/3, quarto quadrante, θ = 5π/3. z = 2e<sup>i5π/3</sup>. "
  "z<sup>5</sup> = 32e<sup>i25π/3</sup> = 32e<sup>iπ/3</sup> = 16 + 16√3 i. z<sup>18</sup> = 2<sup>18</sup>e<sup>i30π</sup> = 2<sup>18</sup>.",
  [3, 29])

rad = [2 * sp.exp(I * (pi / 4 + j * pi / 2)) for j in range(4)]
check("M radici-n", all(sp.simplify(w ** 4 + 16) == 0 for w in rad)
      and {sp.expand(w, complex=True) for w in rad} == {sqrt(2) + sqrt(2) * I, -sqrt(2) + sqrt(2) * I, -sqrt(2) - sqrt(2) * I, sqrt(2) - sqrt(2) * I})
M("radici-n", "Radici n-esime e equazioni zⁿ = w",
  ["Scrivere w in forma polare: w = r<sub>0</sub>e<sup>iθ<sub>0</sub></sup>.",
   "Il modulo delle radici è ⁿ√r<sub>0</sub> (radice reale positiva).",
   "Gli argomenti sono θ<sub>0</sub>/n + 2kπ/n per k = 0, …, n − 1: sono esattamente n radici.",
   "Se richiesto, tornare in forma algebrica. Controllo: elevando alla n si ritrova w; le radici formano un poligono regolare."],
  "z<sup>4</sup> = −16 = 16e<sup>iπ</sup>: modulo ⁴√16 = 2, argomenti π/4, 3π/4, 5π/4, 7π/4. "
  "Radici ±√2 ± i√2 (quattro combinazioni di segni).",
  [3, 29])

A1 = Mx("1 1 1; 1 2 3; 2 1 1")
check("M gauss", A1.solve(col(6, 14, 7)) == col(1, 2, 3))
M("gauss", "Risolvere un sistema con Gauss",
  ["Scrivere la matrice completa (A | b).",
   "Ridurre a scalini con mosse per righe (scambi, R<sub>i</sub> · λ ≠ 0, R<sub>i</sub> + λR<sub>j</sub>).",
   "Rouché-Capelli: se compare ( 0 … 0 | c ) con c ≠ 0, nessuna soluzione.",
   "Le incognite senza pivot diventano parametri; risolvere dal basso verso l'alto.",
   "Scrivere S = x̄ + Span(…) e verificare nelle equazioni di partenza."],
  "x + y + z = 6, x + 2y + 3z = 14, 2x + y + z = 7. R<sub>2</sub> − R<sub>1</sub>: y + 2z = 8; R<sub>3</sub> − 2R<sub>1</sub>: −y − z = −5; sommando: z = 3. "
  "Poi y = 8 − 6 = 2, x = 6 − 2 − 3 = 1. Soluzione (1, 2, 3): 2 + 2 + 3 = 7, giusto.",
  [16, 17])

Mk = Mx("1 1 k; 1 k 1; k 1 1")
check("M rango", sp.expand(Mk.det() + (k - 1) ** 2 * (k + 2)) == 0 and rk(Mk.subs(k, 1)) == 1 and rk(Mk.subs(k, -2)) == 2
      and all(rk(Mk.subs(k, kk)) == 3 for kk in (-3, 0, 2, 5)))
M("rango", "Rango (anche con parametro) e indipendenza",
  ["Mettere i vettori in colonna (per l'indipendenza) o usare la matrice data.",
   "Se è quadrata: calcolare det e fattorizzarlo; dove det ≠ 0 il rango è massimo.",
   "Per i valori che annullano il det: sostituire nella matrice di partenza e ridurre a scalini.",
   "Se non è quadrata: ridurre a scalini senza dividere per espressioni con il parametro (o studiare i minori di ordine massimo).",
   "Lettura: rango = n° di vettori ⟺ indipendenti; rango = dimensione dello spazio ⟺ generano."],
  "A = ( 1 1 k ; 1 k 1 ; k 1 1 ): det A = −(k − 1)<sup>2</sup>(k + 2). Per k ≠ 1, −2: rango 3. "
  "k = 1: tutte le righe ( 1 1 1 ), rango 1. k = −2: ( 1 1 −2 ; 1 −2 1 ; −2 1 1 ), le prime due righe sono indipendenti e la terza è −(somma), rango 2.",
  [11, 18, 28])

Af = Mx("1 2 k; -1 1 -k; k k 1")
bf = col(1, 2, k - 1)
check("M sistema-parametro", sp.expand(Af.det() - 3 * (1 - k ** 2)) == 0
      and Af.subs(k, 2).solve(bf.subs(k, 2)) == col(sp.Rational(-1, 3), 1, sp.Rational(-1, 3))
      and rk(Af.subs(k, -1)) == 2 and rk(Af.subs(k, -1).row_join(bf.subs(k, -1))) == 3
      and rk(Af.subs(k, 1)) == 2 and rk(Af.subs(k, 1).row_join(bf.subs(k, 1))) == 2
      and all(Af.subs(k, 1) * col(-t - 1, 1, t) == bf.subs(k, 1) for _ in [0]))
M("sistema-parametro", "Sistema lineare con parametro",
  ["Scrivere A e (A | b). Se A è quadrata calcolare det A e trovare i valori critici (det = 0).",
   "Fuori dai valori critici: rk A = rk(A | b) = n, una sola soluzione (Rouché-Capelli).",
   "Per ogni valore critico: sostituire nella matrice completa <b>di partenza</b>, ridurre e confrontare rk A con rk(A | b).",
   "Se A non è quadrata o il det è scomodo: ridurre (A | b) a scalini tenendo da parte i casi in cui un pivot con il parametro si annulla.",
   "Scrivere la tabella finale dei casi e risolvere quelli richiesti; verificare la soluzione."],
  "Febbraio 2026: x + 2y + kz = 1, −x + y − kz = 2, kx + ky + z = k − 1. det A = 3(1 − k<sup>2</sup>). "
  "k ≠ ±1: una soluzione (per k = 2 è (−1/3, 1, −1/3)). k = −1: rk A = 2, rk(A | b) = 3, nessuna. "
  "k = 1: rk A = rk(A | b) = 2, ∞<sup>1</sup> soluzioni (−1 − t, 1, t).",
  [18, 28])

V3 = [col(1, 5, 3), col(1, -1, 1), col(3, 3, 5)]
check("M base-span", rk(sp.Matrix.hstack(*V3)) == 2 and V3[2] == V3[0] + 2 * V3[1])
M("base-span", "Base e dimensione di uno Span",
  ["Mettere i generatori in colonna in una matrice.",
   "Ridurre a scalini (solo righe) e individuare le colonne con pivot.",
   "Una base è formata dai generatori <b>originali</b> nelle colonne pivot; la dimensione è il rango.",
   "Le colonne senza pivot sono combinazioni delle precedenti (relazioni dal sistema omogeneo)."],
  "Span((1, 5, 3), (1, −1, 1), (3, 3, 5)): ( 1 1 3 ; 5 −1 3 ; 3 1 5 ) → ( 1 1 3 ; 0 −6 −12 ; 0 0 0 ). Pivot nelle colonne 1 e 2: "
  "base {(1, 5, 3), (1, −1, 1)}, dimensione 2; (3, 3, 5) = (1, 5, 3) + 2(1, −1, 1).",
  [19, 27])

a, b, c = sp.symbols("a b c")
pU = a + b * x + c * x ** 2
cond = sp.expand(pU.subs(x, 1) - 2 * pU.subs(x, 0))
check("M base-equazioni", cond == -a + b + c
      and all(sp.expand(q.subs(x, 1) - 2 * q.subs(x, 0)) == 0 for q in (1 + x, 1 + x ** 2, x - x ** 2))
      and sp.Matrix([[1, 1, 0], [1, 0, 1]]).rank() == 2)
M("base-equazioni", "Base di un sottospazio dato da equazioni",
  ["Tradurre le condizioni in equazioni lineari omogenee sulle coordinate (coefficienti di polinomi, entrate di matrici).",
   "Risolvere il sistema: dim = n − rango delle condizioni.",
   "Scrivere la soluzione generale raccogliendo i parametri: i vettori che moltiplicano i parametri sono una base.",
   "Controllo: ogni vettore trovato soddisfa le condizioni ed è indipendente dagli altri."],
  "U = {p ∈ ℝ<sub>2</sub>[x] | p(1) = 2p(0)}, p = a + bx + cx<sup>2</sup>: a + b + c = 2a ⟹ a = b + c. "
  "p = (b + c) + bx + cx<sup>2</sup> = b(1 + x) + c(1 + x<sup>2</sup>): base {1 + x, 1 + x<sup>2</sup>}, dim U = 2. "
  "Anche {x − x<sup>2</sup>, 1 + x<sup>2</sup>} (simulazione 2023/24) è una base: le basi non sono uniche.",
  [10, 19, 27])

Ms = Mx("1 0; 2 1; 0 1")
xs, ys, zs = sp.symbols("x y z")
check("M equazioni-span", cross(col(1, 2, 0), col(0, 1, 1)) == col(2, -1, 1)
      and rk(Ms.row_join(col(1, 3, 1))) == 2 and 2 * 1 - 3 + 1 == 0)
M("equazioni-span", "Equazioni cartesiane di uno Span",
  ["Mettere i generatori in colonna e aggiungere la colonna del vettore generico (x<sub>1</sub>, …, x<sub>n</sub>).",
   "Ridurre a scalini: le righe in cui la parte dei generatori si annulla danno le condizioni (espressioni in x<sub>i</sub> = 0).",
   "Il numero di equazioni indipendenti è n − dim Span.",
   "In ℝ<sup>3</sup>, per un piano per l'origine basta la normale v × w."],
  "Span((1, 2, 0), (0, 1, 1)): ( 1 0 | x ; 2 1 | y ; 0 1 | z ) → R<sub>2</sub> − 2R<sub>1</sub>: ( 0 1 | y − 2x ), R<sub>3</sub> − R<sub>2</sub>: ( 0 0 | z − y + 2x ). "
  "Equazione: 2x − y + z = 0 (come la normale (1, 2, 0) × (0, 1, 1) = (2, −1, 1)). Controllo: (1, 3, 1) = (1, 2, 0) + (0, 1, 1) la soddisfa.",
  [19, 27])

U = Mx("1 1; 1 0; 0 -1")
W = Mx("1 0; 0 1; 1 -1")
check("M grassmann", rk(U.row_join(W)) == 3 and cross(U[:, 0], U[:, 1]) == col(-1, 1, -1) and dot(col(-1, 1, -1), col(1, 1, 0)) == 0
      and W[:, 0] + W[:, 1] == col(1, 1, 0))
M("grassmann", "Somma e intersezione di sottospazi (Grassmann)",
  ["U + W: unire i generatori e estrarre una base (rango).",
   "U ∩ W: scrivere entrambi con equazioni cartesiane e risolvere il sistema unito; oppure imporre a<sub>1</sub>u<sub>1</sub> + … = b<sub>1</sub>w<sub>1</sub> + … e risolvere.",
   "Controllo con Grassmann: dim(U ∩ W) = dim U + dim W − dim(U + W).",
   "Verificare che il vettore trovato stia sia in U sia in W. Somma diretta ⟺ U ∩ W = {0}."],
  "U = Span((1, 1, 0), (1, 0, −1)), W = Span((1, 0, 1), (0, 1, −1)). I 4 generatori hanno rango 3: U + W = ℝ<sup>3</sup>, dim(U ∩ W) = 2 + 2 − 3 = 1. "
  "U : −x + y − z = 0 (normale (1, 1, 0) × (1, 0, −1)); in W: a(1, 0, 1) + b(0, 1, −1) = (a, b, a − b) ∈ U ⟺ −a + b − a + b = 0 ⟺ a = b: "
  "U ∩ W = Span((1, 1, 0)). Non nei riassunti né nelle dispense.",
  [34, 43])
check("M grassmann intersezione", sp.expand(-a + b - (a - b)).subs(b, a) == 0)

check("M determinante", Mx("1 3 7; 1 5 5; 1 4 10").det() == 8 and Mx("1 3 7; 0 2 -2; 0 1 3").det() == 8)
M("calcolo-determinante", "Calcolare un determinante",
  ["2 × 2: ad − bc. 3 × 3: Sarrus o Laplace.",
   "Prima guardare: righe/colonne nulle, uguali o proporzionali ⟹ 0; triangolare ⟹ prodotto della diagonale.",
   "Laplace lungo la riga o colonna con più zeri, segni a scacchiera (−1)<sup>i+j</sup>.",
   "Gauss: fare zeri con R<sub>i</sub> + λR<sub>j</sub> (non cambia det), contare gli scambi (segno) e i fattori raccolti.",
   "Con parametro: fattorizzare il risultato e controllare sostituendo un valore semplice."],
  "( 1 3 7 ; 1 5 5 ; 1 4 10 ): R<sub>2</sub> − R<sub>1</sub>, R<sub>3</sub> − R<sub>1</sub> → ( 1 3 7 ; 0 2 −2 ; 0 1 3 ); "
  "Laplace sulla prima colonna: 1 · (2 · 3 − (−2) · 1) = 8.",
  [13, 14])

A3 = Mx("1 0 1; 0 2 1; 3 0 0")
check("M inversa", A3.det() == -6 and A3.inv() == Mx("0 0 1/3; -1/2 1/2 1/6; 1 0 -1/3") and A3.cofactor_matrix() == Mx("0 3 -6; 0 -3 0; -2 -1 2"))
M("calcolo-inversa", "Calcolare l'inversa",
  ["Calcolare det A: se è 0, A non è invertibile.",
   "2 × 2: scambiare la diagonale, cambiare segno agli altri, dividere per det.",
   "Cofattori: cof<sub>ij</sub> = (−1)<sup>i+j</sup> det C<sub>ij</sub>; A<sup>−1</sup> = ᵗcof(A)/det A (attenzione alla trasposta).",
   "In alternativa (A | I) → (I | A<sup>−1</sup>) con mosse per righe.",
   "Verificare A · A<sup>−1</sup> = I almeno su una riga e una colonna."],
  "A = ( 1 0 1 ; 0 2 1 ; 3 0 0 ): det A = −6 (Laplace sulla terza riga: 3 · (0 − 2)). cof(A) = ( 0 3 −6 ; 0 −3 0 ; −2 −1 2 ). "
  "A<sup>−1</sup> = −(1/6) ᵗcof(A) = ( 0 0 1/3 ; −1/2 1/2 1/6 ; 1 0 −1/3 ). Controllo: riga 1 di A per colonna 1 di A<sup>−1</sup> = 0 + 0 + 1 = 1.",
  [15])

f4 = Mx("1 1 1 0; 0 1 1 1; 1 0 0 -1")
check("M nucleo-immagine", f4.rref()[0] == Mx("1 0 0 -1; 0 1 1 1; 0 0 0 0") and f4 * col(0, -1, 1, 0) == sp.zeros(3, 1) and f4 * col(1, -1, 0, 1) == sp.zeros(3, 1))
M("nucleo-immagine", "Nucleo e immagine di un'applicazione lineare",
  ["Scrivere la matrice A (nelle basi canoniche: le immagini dei vettori della base in colonna).",
   "Ker: risolvere Ax = 0 con Gauss; i vettori che moltiplicano i parametri sono una base.",
   "Im: le colonne di A corrispondenti ai pivot (colonne originali) sono una base; dim Im = rk A.",
   "Controllo: dim Ker + dim Im = dim V. Iniettiva ⟺ Ker = {0}; suriettiva ⟺ rk A = dim W."],
  "f(x<sub>1</sub>, …, x<sub>4</sub>) = (x<sub>1</sub> + x<sub>2</sub> + x<sub>3</sub>, x<sub>2</sub> + x<sub>3</sub> + x<sub>4</sub>, x<sub>1</sub> − x<sub>4</sub>). "
  "Ridotta: ( 1 0 0 −1 ; 0 1 1 1 ; 0 0 0 0 ), rango 2. Ker: x<sub>1</sub> = x<sub>4</sub>, x<sub>2</sub> = −x<sub>3</sub> − x<sub>4</sub>: base (0, −1, 1, 0), (1, −1, 0, 1). "
  "Im = Span((1, 0, 1), (1, 1, 0)) (colonne 1 e 2). Controllo 4 = 2 + 2; f non è iniettiva (Ker ≠ {0}) né suriettiva (rk 2 &lt; 3).",
  [21])

BG = Mx("0 1; 1 2")
check("M matrice-associata", BG.solve(col(1, 2)) == col(0, 1) and BG.solve(col(4, 5)) == col(-3, 4))
M("matrice-in-basi", "Matrice associata in basi date",
  ["Calcolare l'immagine f(v<sub>j</sub>) di ogni vettore della base di partenza B.",
   "Scrivere ogni f(v<sub>j</sub>) nella base di arrivo C (risolvere un sistema, o a occhio).",
   "Mettere le coordinate trovate <b>in colonna</b>, nell'ordine dei v<sub>j</sub>: è [f]<sup>B</sup><sub>C</sub> (dim W righe, dim V colonne).",
   "Controllo: [f]<sup>B</sup><sub>C</sub>[v]<sub>B</sub> = [f(v)]<sub>C</sub> su un vettore facile."],
  "Gennaio 2024: T(x, y) = (2x + y, x + 2y), B = {v<sub>1</sub> = (0, 1), v<sub>2</sub> = (1, 2)}. T(v<sub>1</sub>) = (1, 2) = v<sub>2</sub> → (0, 1); "
  "T(v<sub>2</sub>) = (4, 5) = αv<sub>1</sub> + βv<sub>2</sub>: β = 4, α + 2β = 5 ⟹ α = −3 → (−3, 4). [T]<sup>B</sup><sub>B</sub> = ( 0 −3 ; 1 4 ).",
  [22, 23])

P_ = Mx("1 1; 1 2")
A_ = Mx("1 2; 2 1")
check("M cambio-base", Mx("0 -1; 1 3").inv() * P_ == Mx("4 5; -1 -1") and P_.inv() * A_ * P_ == Mx("3 6; 0 -1"))
M("cambio-base", "Cambio di base e matrice in un'altra base",
  ["[I]<sup>B</sup><sub>E</sub> = (vettori di B in colonna); [I]<sup>E</sup><sub>B</sub> = la sua inversa.",
   "Tra due basi: [I]<sup>B</sup><sub>B′</sub> = ([I]<sup>B′</sup><sub>E</sub>)<sup>−1</sup>[I]<sup>B</sup><sub>E</sub>, oppure scrivere ogni vettore di B in B′ e metterlo in colonna.",
   "Coordinate: [v]<sub>B′</sub> = [I]<sup>B</sup><sub>B′</sub>[v]<sub>B</sub>.",
   "Endomorfismo con matrice A in canonica: [f]<sup>B</sup><sub>B</sub> = M<sup>−1</sup>AM con M = (vettori di B in colonna).",
   "In generale [f]<sup>B′</sup><sub>C′</sub> = Q[f]<sup>B</sup><sub>C</sub>P<sup>−1</sup>, P = [I]<sup>B</sup><sub>B′</sub>, Q = [I]<sup>C</sup><sub>C′</sub>. Controllare quali vettori stanno in colonna."],
  "B = {(1, 1), (1, 2)}, B′ = {(0, 1), (−1, 3)}: ( 0 −1 ; 1 3 )<sup>−1</sup> = ( 3 1 ; −1 0 ), [I]<sup>B</sup><sub>B′</sub> = ( 3 1 ; −1 0 )( 1 1 ; 1 2 ) = ( 4 5 ; −1 −1 ). "
  "Con A = ( 1 2 ; 2 1 ) e M = ( 1 1 ; 1 2 ): M<sup>−1</sup>AM = ( 3 6 ; 0 −1 ) = [L<sub>A</sub>]<sup>B</sup><sub>B</sub>.",
  [24, 26, 54])

Ad = Mx("3 0 0; -4 -1 -8; 0 0 3")
Pd = Mx("-1 -2 0; 1 0 1; 0 1 0")
check("M diagonalizzazione", sp.expand((Ad - t * sp.eye(3)).det() + (t - 3) ** 2 * (t + 1)) == 0 and rk(Ad - 3 * sp.eye(3)) == 1
      and (Ad + sp.eye(3)).nullspace()[0] == col(0, 1, 0) and Pd.inv() * Ad * Pd == sp.diag(3, 3, -1))
M("diagonalizzazione", "Autovalori, autospazi, diagonalizzabilità, P e D",
  ["p<sub>A</sub>(t) = det(A − tI): fattorizzare (cercare una riga o colonna con zeri; 2 × 2: t<sup>2</sup> − tr·t + det).",
   "Autovalori = radici in 𝕂, con m<sub>a</sub>. Se non sono n (contate) in 𝕂: non diagonalizzabile.",
   "Per ogni λ con m<sub>a</sub> ≥ 2: m<sub>g</sub> = n − rk(A − λI). Se m<sub>g</sub> &lt; m<sub>a</sub> per uno: non diagonalizzabile.",
   "Base di ogni autospazio V<sub>λ</sub> = Ker(A − λI) e verifica Av = λv.",
   "P = autovettori in colonna, D = autovalori nello stesso ordine: A = PDP<sup>−1</sup>.",
   "Con parametro: studiare a parte i valori in cui due autovalori coincidono o diventano non reali."],
  "A = ( 3 0 0 ; −4 −1 −8 ; 0 0 3 ): sviluppando sulla prima riga p = (3 − t)[(−1 − t)(3 − t)] = −(t − 3)<sup>2</sup>(t + 1). "
  "λ = 3: A − 3I = ( 0 0 0 ; −4 −4 −8 ; 0 0 0 ), rango 1, m<sub>g</sub> = 2 = m<sub>a</sub>; V<sub>3</sub> : x + y + 2z = 0 = Span((−1, 1, 0), (−2, 0, 1)). "
  "λ = −1: V<sub>−1</sub> = Span((0, 1, 0)). P = ( −1 −2 0 ; 1 0 1 ; 0 1 0 ), D = diag(3, 3, −1).",
  [33, 35, 36])

check("M gram-schmidt", sp.Rational(1, 2) == dot(col(0, 1, 1), col(1, 1, 0)) / 2
      and col(0, 1, 1) - sp.Rational(1, 2) * col(1, 1, 0) == col(-sp.Rational(1, 2), sp.Rational(1, 2), 1)
      and col(1, 0, 1) - sp.Rational(1, 2) * col(1, 1, 0) - sp.Rational(1, 3) * col(-sp.Rational(1, 2), sp.Rational(1, 2), 1) == col(sp.Rational(2, 3), -sp.Rational(2, 3), sp.Rational(2, 3)))
M("gram-schmidt", "Base ortogonale/ortonormale con Gram-Schmidt",
  ["Fissare il prodotto scalare (euclideo o g<sub>S</sub>) e una base v<sub>1</sub>, …, v<sub>k</sub>.",
   "w<sub>1</sub> = v<sub>1</sub>.",
   "w<sub>k</sub> = v<sub>k</sub> − Σ<sub>i&lt;k</sub> (g(v<sub>k</sub>, w<sub>i</sub>)/g(w<sub>i</sub>, w<sub>i</sub>)) w<sub>i</sub>; si può moltiplicare w<sub>k</sub> per una costante.",
   "Controllare g(w<sub>i</sub>, w<sub>j</sub>) = 0; per l'ortonormale dividere ognuno per la sua norma."],
  "v<sub>1</sub> = (1, 1, 0), v<sub>2</sub> = (0, 1, 1), v<sub>3</sub> = (1, 0, 1). w<sub>1</sub> = (1, 1, 0). w<sub>2</sub> = v<sub>2</sub> − (1/2)w<sub>1</sub> = (−1/2, 1/2, 1). "
  "w<sub>3</sub> = v<sub>3</sub> − (1/2)w<sub>1</sub> − ((1/2)/(3/2))w<sub>2</sub> = (2/3, −2/3, 2/3). Ortonormale: w<sub>1</sub>/√2, w<sub>2</sub>/√(3/2), w<sub>3</sub>/(2/√3).",
  [44, 56])

check("M proiezione", sp.Rational(2, 2) * col(1, 1, 0) + sp.Rational(1, 1) * sp.Rational(2, 3) * col(-sp.Rational(1, 2), sp.Rational(1, 2), 1) == col(sp.Rational(2, 3), sp.Rational(4, 3), sp.Rational(2, 3))
      and dot(col(1, 1, 1), col(-sp.Rational(1, 2), sp.Rational(1, 2), 1)) == 1 and dot(col(-sp.Rational(1, 2), sp.Rational(1, 2), 1), col(-sp.Rational(1, 2), sp.Rational(1, 2), 1)) == sp.Rational(3, 2)
      and norm(col(sp.Rational(1, 3), -sp.Rational(1, 3), sp.Rational(1, 3))) == 1 / sqrt(3))
M("proiezione", "Proiezione ortogonale e distanza da un sottospazio",
  ["Trovare una base ortogonale di U (Gram-Schmidt) rispetto al prodotto dato.",
   "pr<sub>U</sub>(v) = Σ (g(v, w<sub>i</sub>)/g(w<sub>i</sub>, w<sub>i</sub>)) w<sub>i</sub>.",
   "Alternativa: se U<sup>⊥</sup> = Span(n) ha dimensione 1, pr<sub>U</sub>(v) = v − pr<sub>n</sub>(v).",
   "Controllo: v − pr<sub>U</sub>(v) è ortogonale ai generatori di U. Distanza d(v, U) = ‖v − pr<sub>U</sub>(v)‖."],
  "v = (1, 1, 1), U = Span((1, 1, 0), (0, 1, 1)), base ortogonale w<sub>1</sub> = (1, 1, 0), w<sub>2</sub> = (−1/2, 1/2, 1). "
  "pr = (2/2)w<sub>1</sub> + (1/(3/2))w<sub>2</sub> = (2/3, 4/3, 2/3). Resto (1/3, −1/3, 1/3), ortogonale a entrambi i generatori; d(v, U) = 1/√3. "
  "Con la normale: U<sup>⊥</sup> = Span((1, −1, 1)), pr<sub>n</sub>(v) = (1/3)(1, −1, 1), stesso risultato.",
  [43, 44])

xq, yq = sp.symbols("x y")
Sp = Mx("2 1 0; 1 2 1; 0 1 2")
check("M segnatura", sp.expand((xq + 2 * yq) ** 2 - yq ** 2 - (xq ** 2 + 4 * xq * yq + 3 * yq ** 2)) == 0 and Mx("1 2; 2 3").det() == -1
      and sp.expand((Sp - t * sp.eye(3)).det() + (t - 2) * (t ** 2 - 4 * t + 2)) == 0)
M("segnatura", "Definito positivo, degenere o indefinito",
  ["Scrivere la matrice simmetrica S (fuori diagonale metà dei termini misti).",
   "det S = 0 ⟹ degenere (radicale = Ker S).",
   "Calcolare gli autovalori di S (S simmetrica reale: sono tutti reali) e contarne i segni: tutti &gt; 0 definito positivo, tutti &lt; 0 definito negativo, segni diversi indefinito.",
   "Alternativa: completare i quadrati in q(x) = ᵗxSx; il numero di quadrati positivi e negativi è lo stesso (invarianza, cap. 40).",
   "2 × 2: det &lt; 0 ⟹ indefinito; det &gt; 0 e S<sub>11</sub> &gt; 0 ⟹ definito positivo."],
  "q = x<sup>2</sup> + 4xy + 3y<sup>2</sup>, S = ( 1 2 ; 2 3 ), det −1: indefinito; infatti q = (x + 2y)<sup>2</sup> − y<sup>2</sup> (un quadrato positivo, uno negativo). "
  "S = ( 2 1 0 ; 1 2 1 ; 0 1 2 ): p = −(t − 2)(t<sup>2</sup> − 4t + 2), autovalori 2, 2 ± √2, tutti positivi: definito positivo. "
  "La parola «segnatura» non compare nei riassunti né nelle dispense; agli appelli 2024-2026 non è mai uscita.",
  [40])

check("M posizione-rette", Mx("1 -1 -2; 3 0 0; 2 1 0").det() == -6
      and Mx("1 0 1; 0 1 1; 0 0 0").det() == 0 and cross(col(1, 0, 0), col(0, 1, 0)) != sp.zeros(3, 1))
M("posizione-rette", "Posizione reciproca di due rette nello spazio",
  ["Scrivere r = P<sub>1</sub> + tv<sub>1</sub> e s = P<sub>2</sub> + uv<sub>2</sub> (da cartesiana: risolvere il sistema; direzione = n<sub>1</sub> × n<sub>2</sub>).",
   "v<sub>1</sub> e v<sub>2</sub> proporzionali? Sì: parallele (coincidenti se P<sub>2</sub> ∈ r).",
   "No: calcolare det(v<sub>1</sub> | v<sub>2</sub> | P<sub>2</sub> − P<sub>1</sub>). = 0: incidenti, il punto si trova risolvendo P<sub>1</sub> + tv<sub>1</sub> = P<sub>2</sub> + uv<sub>2</sub>. ≠ 0: sghembe.",
   "Per le sghembe di solito segue la distanza (metodo distanze)."],
  "r : (3 + t, 1 + 3t, 2t), s : (1 − u, 1, u). v<sub>1</sub> = (1, 3, 2), v<sub>2</sub> = (−1, 0, 1) non proporzionali; P<sub>2</sub> − P<sub>1</sub> = (−2, 0, 0); "
  "det( 1 −1 −2 ; 3 0 0 ; 2 1 0 ) = −6 ≠ 0: sghembe. Invece r = t(1, 0, 0) e s = (1, 0, 0) + u(0, 1, 0) hanno det = 0: incidenti in (1, 0, 0).",
  [51, 57])

check("M distanze", sp.Rational(3, 1) / sqrt(6) == sqrt(6) / 2 and cross(col(1, 0, 1), col(1, 1, 0)) == col(-1, 1, 1)
      and abs(dot(col(0, 0, 1), col(-1, 1, 1))) / norm(col(-1, 1, 1)) == 1 / sqrt(3))
M("distanze", "Distanze: punto-piano, punto-retta, tra rette",
  ["Punto-piano: |ax<sub>0</sub> + by<sub>0</sub> + cz<sub>0</sub> − d| / ‖(a, b, c)‖ (equazione portata nella forma ax + by + cz − d).",
   "Punto-retta: ‖v × (P − P<sub>0</sub>)‖ / ‖v‖.",
   "Rette: stabilire prima la posizione. Incidenti: 0. Parallele: distanza di un punto di una dall'altra. Sghembe: |⟨P<sub>2</sub> − P<sub>1</sub>, v<sub>1</sub> × v<sub>2</sub>⟩| / ‖v<sub>1</sub> × v<sub>2</sub>‖.",
   "Retta parallela a un piano, o due piani paralleli: distanza punto-piano di un punto qualsiasi."],
  "P = (2, 1, −2), π : 2x − y + z = 4: |4 − 1 − 2 − 4|/√6 = √6/2. "
  "r = (0, 1, 0) + t(1, 0, 1), s = (0, 1, 1) + u(1, 1, 0): v<sub>1</sub> × v<sub>2</sub> = (−1, 1, 1), P<sub>2</sub> − P<sub>1</sub> = (0, 0, 1), d = 1/√3.",
  [53, 57])

check("M angoli", cross(col(1, 2, -1), col(2, -1, 1)) == col(1, -3, -5) and abs(dot(col(1, 2, -1), col(2, -1, 1))) == 1
      and norm(col(1, 2, -1)) * norm(col(2, -1, 1)) == 6 and abs(dot(col(1, -3, -5), col(1, 1, 1))) == 7 and norm(col(1, -3, -5)) == sqrt(35))
M("angoli", "Angoli tra rette e piani",
  ["Rette: direzioni v<sub>1</sub>, v<sub>2</sub>, cos ϑ = |⟨v<sub>1</sub>, v<sub>2</sub>⟩|/(‖v<sub>1</sub>‖‖v<sub>2</sub>‖).",
   "Piani: normali n<sub>1</sub>, n<sub>2</sub>, cos ϑ = |⟨n<sub>1</sub>, n<sub>2</sub>⟩|/(‖n<sub>1</sub>‖‖n<sub>2</sub>‖).",
   "Retta-piano: sen ϑ = |⟨v, n⟩|/(‖v‖‖n‖) (seno, perché n è perpendicolare al piano).",
   "Il risultato è sempre in [0, π/2]; scrivere arccos o arcsen se non è un angolo noto."],
  "π<sub>1</sub> : x + 2y − z = 1, π<sub>2</sub> : 2x − y + z = 3: |2 − 2 − 1|/(√6·√6) = 1/6, ϑ = arccos(1/6). "
  "La retta π<sub>1</sub> ∩ π<sub>2</sub> ha direzione (1, −3, −5); con il piano x + y + z = 0: sen ϑ = |1 − 3 − 5|/(√35·√3) = 7/√105.",
  [52, 57])
check("7/√105", 7 / (sqrt(35) * sqrt(3)) == 7 / sqrt(105))

# ===================== DECISORE =====================
DECISORE = [
    {"id": "inizio", "domanda": "Che cosa devo fare?", "risposte": [
        {"testo": "Un calcolo con i numeri complessi", "va_a": "complessi"},
        {"testo": "Vettori e sottospazi: indipendenza, basi, dimensione, Span, intersezioni", "va_a": "vettori"},
        {"testo": "Una matrice: determinante, rango, inversa, traccia", "va_a": "matrici"},
        {"testo": "Un sistema lineare", "va_a": "sistemi"},
        {"testo": "Un'applicazione lineare: nucleo, immagine, matrice associata, cambio di base", "va_a": "applicazioni"},
        {"testo": "Autovalori, autovettori, diagonalizzabilità", "va_a": "autovalori"},
        {"testo": "Prodotti scalari, norme, ortogonalità, proiezioni", "va_a": "prodotti"},
        {"testo": "Rette e piani nello spazio", "va_a": "geometria"},
    ]},
    {"id": "complessi", "domanda": "Che cosa chiede l'esercizio sui complessi?", "risposte": [
        {"testo": "Un quoziente o un inverso", "formula": "z<sup>−1</sup> = z̄/|z|<sup>2</sup>: si moltiplica per il coniugato del denominatore",
         "esempio": "(1 + 3i)/(2 − i) = (1 + 3i)(2 + i)/5 = (−1 + 7i)/5", "cap": [2]},
        {"testo": "Passare alla forma polare", "formula": "r = √(a<sup>2</sup> + b<sup>2</sup>), θ = arctan(b/a) corretto con il quadrante",
         "esempio": "−3 + 3i = 3√2 e<sup>i3π/4</sup>", "cap": [3], "metodo": "complessi-polare"},
        {"testo": "Una potenza zⁿ", "formula": "De Moivre: (re<sup>iθ</sup>)<sup>n</sup> = r<sup>n</sup>e<sup>inθ</sup>",
         "esempio": "(1 − i√3)<sup>18</sup> = 2<sup>18</sup>", "cap": [3], "metodo": "complessi-polare"},
        {"testo": "Le radici n-esime o un'equazione zⁿ = w", "formula": "w<sub>k</sub> = ⁿ√r<sub>0</sub> e<sup>i(θ<sub>0</sub>/n + 2kπ/n)</sup>, k = 0, …, n − 1",
         "esempio": "z<sup>3</sup> = 8i: √3 + i, −√3 + i, −2i", "cap": [3], "metodo": "radici-n"},
        {"testo": "Un'equazione di secondo grado o biquadratica", "formula": "z = (−b ± √Δ)/(2a), con ±√Δ le due radici quadrate complesse; biquadratica: t = z<sup>2</sup>",
         "esempio": "z<sup>2</sup> + (1 − i)z − i = 0: Δ = 2i, z = i oppure z = −1", "cap": [5]},
    ]},
    {"id": "vettori", "domanda": "Che cosa devo stabilire sui vettori o sui sottospazi?", "risposte": [
        {"testo": "Se un insieme è un sottospazio", "formula": "0 ∈ W, chiuso per somma e per prodotto per scalare; per il no basta un controesempio",
         "esempio": "{p ∈ ℝ<sub>3</sub>[x] | p(0) = 1} non contiene 0: non è un sottospazio", "cap": [8]},
        {"testo": "Se dei vettori sono linearmente indipendenti", "formula": "in colonna, rango = numero di vettori (pivot in ogni colonna); n vettori di 𝕂<sup>n</sup>: det ≠ 0",
         "esempio": "(1, 1, 0), (0, 1, 1), (1, 0, −1): det = 0, dipendenti", "cap": [9, 19], "metodo": "rango"},
        {"testo": "Se generano lo spazio o se sono una base", "formula": "generano ⟺ rango = dim V (pivot in ogni riga); base ⟺ indipendenti e generatori (con dim V vettori ne basta una)",
         "esempio": "4 vettori di rango 3 in ℝ<sup>3</sup>: generano ma non sono una base", "cap": [10, 19], "metodo": "rango"},
        {"testo": "Una base e la dimensione di uno Span", "formula": "generatori in colonna, si tengono gli originali delle colonne pivot",
         "esempio": "Span((1, 5, 3), (1, −1, 1), (3, 3, 5)): base dei primi due, dim 2", "cap": [19], "metodo": "base-span"},
        {"testo": "Una base di un sottospazio dato da equazioni", "formula": "si risolve il sistema omogeneo; dim = dim V − n° condizioni indipendenti",
         "esempio": "{p(1) = 2p(0)} in ℝ<sub>2</sub>[x]: base {1 + x, 1 + x<sup>2</sup>}", "cap": [10, 27], "metodo": "base-equazioni"},
        {"testo": "Le equazioni cartesiane di uno Span", "formula": "Gauss su (generatori | vettore generico): le righe che si annullano danno le equazioni",
         "esempio": "Span((1, 2, 0), (0, 1, 1)) = {2x − y + z = 0}", "cap": [19], "metodo": "equazioni-span"},
        {"testo": "Le coordinate di un vettore in una base", "formula": "risolvere (v<sub>1</sub> | … | v<sub>n</sub> | v); le coordinate seguono l'ordine della base",
         "esempio": "(7, 3) nella base {(2, 3), (3, 2)}: (−1, 3)", "cap": [10, 19]},
        {"testo": "Intersezione e somma di due sottospazi", "formula": "dim(U + W) = dim U + dim W − dim(U ∩ W)",
         "esempio": "due piani distinti per l'origine in ℝ<sup>3</sup>: somma ℝ<sup>3</sup>, intersezione una retta", "cap": [34, 43], "metodo": "grassmann"},
    ]},
    {"id": "matrici", "domanda": "Che cosa devo calcolare sulla matrice?", "risposte": [
        {"testo": "Il determinante", "formula": "ad − bc; Sarrus; Laplace sulla riga con più zeri; Gauss tenendo conto di scambi e fattori",
         "esempio": "det ( 1 3 7 ; 1 5 5 ; 1 4 10 ) = 8", "cap": [13, 14], "metodo": "calcolo-determinante"},
        {"testo": "Il determinante di un prodotto, di una potenza, di λA", "formula": "det(AB) = det A det B, det(A<sup>k</sup>) = (det A)<sup>k</sup>, det(λA) = λ<sup>n</sup> det A",
         "esempio": "det A = −2 ⟹ det A<sup>4</sup> = 16", "cap": [14, 15]},
        {"testo": "Il rango (anche con un parametro)", "formula": "numero di pivot; con parametro: det = 0 per i valori critici, poi sostituire",
         "esempio": "( 1 1 k ; 1 k 1 ; k 1 1 ): rango 1 per k = 1, 2 per k = −2, 3 altrimenti", "cap": [11, 18], "metodo": "rango"},
        {"testo": "L'inversa", "formula": "A<sup>−1</sup> = ᵗcof(A)/det A; 2 × 2: (1/(ad − bc))( d −b ; −c a )",
         "esempio": "( 2 1 ; 5 3 )<sup>−1</sup> = ( 3 −1 ; −5 2 )", "cap": [15], "metodo": "calcolo-inversa"},
        {"testo": "Per quali valori del parametro è invertibile", "formula": "invertibile ⟺ det A ≠ 0",
         "esempio": "( 1 k ; k 4 ) invertibile ⟺ k ≠ ±2", "cap": [15]},
        {"testo": "La traccia di un prodotto", "formula": "tr(AB) = Σ<sub>i</sub>(AB)<sub>ii</sub> = tr(BA); tr(AᵗA) = somma dei quadrati delle entrate; tr(AB) ≠ tr A · tr B",
         "esempio": "( 1 2 ; 3 4 )( 0 1 ; 1 1 ): traccia 2 + 7 = 9", "cap": [12]},
    ]},
    {"id": "sistemi", "domanda": "Che tipo di sistema?", "risposte": [
        {"testo": "Numerico, da risolvere", "formula": "Gauss su (A | b), poi sostituzione all'indietro; S = x̄ + S<sub>0</sub>",
         "esempio": "x + y + z = 6, x + 2y + 3z = 14, 2x + y + z = 7: (1, 2, 3)", "cap": [16, 17], "metodo": "gauss"},
        {"testo": "Con un parametro: discutere le soluzioni", "formula": "det A = 0 per i valori critici; per ognuno confrontare rk A e rk(A | b)",
         "esempio": "febbraio 2026: det = 3(1 − k<sup>2</sup>); k = 1 infinite, k = −1 nessuna", "cap": [18, 28], "metodo": "sistema-parametro"},
        {"testo": "Solo dire quante soluzioni ha", "formula": "Rouché-Capelli: compatibile ⟺ rk A = rk(A | b); parametri = n° incognite − rk A",
         "esempio": "matrice completa 3 × 5 di rango 3 (e rk A = 3): 4 incognite, 1 parametro", "cap": [18]},
        {"testo": "Omogeneo", "formula": "sempre compatibile; dim S<sub>0</sub> = n − rk A; soluzioni non nulle ⟺ rk A &lt; n",
         "esempio": "3 equazioni in 4 incognite: almeno ∞<sup>1</sup> soluzioni", "cap": [17, 18]},
    ]},
    {"id": "applicazioni", "domanda": "Che cosa chiede l'esercizio sull'applicazione?", "risposte": [
        {"testo": "Se è lineare", "formula": "f(v + w) = f(v) + f(w), f(λv) = λf(v); componenti omogenee di primo grado; f(0) ≠ 0 ⟹ non lineare",
         "esempio": "(x + 1, y) non è lineare; (x + y, 3x − y) sì", "cap": [20]},
        {"testo": "Nucleo e immagine", "formula": "Ker = soluzioni di Ax = 0; Im = Span delle colonne; dim V = dim Ker + dim Im",
         "esempio": "f : ℝ<sup>4</sup> → ℝ<sup>3</sup> di rango 2: dim Ker = 2", "cap": [21], "metodo": "nucleo-immagine"},
        {"testo": "Se è iniettiva o suriettiva", "formula": "iniettiva ⟺ Ker = {0}; suriettiva ⟺ rk = dim W; dim V &gt; dim W ⟹ mai iniettiva",
         "esempio": "f : ℝ<sup>4</sup> → ℝ<sup>2</sup> non è mai iniettiva", "cap": [21, 22]},
        {"testo": "La matrice associata in basi date", "formula": "colonna j = coordinate in C di f(v<sub>j</sub>)",
         "esempio": "T(x, y) = (2x + y, x + 2y), B = {(0, 1), (1, 2)}: ( 0 −3 ; 1 4 )", "cap": [22, 23], "metodo": "matrice-in-basi"},
        {"testo": "Il cambio di base o le coordinate in un'altra base", "formula": "[I]<sup>B</sup><sub>B′</sub> = ([I]<sup>B′</sup><sub>E</sub>)<sup>−1</sup>[I]<sup>B</sup><sub>E</sub>, [v]<sub>B′</sub> = [I]<sup>B</sup><sub>B′</sub>[v]<sub>B</sub>",
         "esempio": "B = {(1, 1), (1, 2)}, B′ = {(0, 1), (−1, 3)}: ( 4 5 ; −1 −1 )", "cap": [24], "metodo": "cambio-base"},
        {"testo": "La matrice in un'altra base conoscendo quella in canonica", "formula": "[f]<sup>B</sup><sub>B</sub> = M<sup>−1</sup>AM, M = vettori di B in colonna",
         "esempio": "A = ( 1 2 ; 2 1 ), B = {(1, 1), (1, 2)}: ( 3 6 ; 0 −1 )", "cap": [26], "metodo": "cambio-base"},
    ]},
    {"id": "autovalori", "domanda": "Che cosa chiede l'esercizio sugli autovalori?", "risposte": [
        {"testo": "Gli autovalori e gli autospazi", "formula": "radici di det(A − tI); V<sub>λ</sub> = Ker(A − λI)",
         "esempio": "( −2 6 ; −2 5 ): t<sup>2</sup> − 3t + 2, autovalori 1 e 2", "cap": [31, 33], "metodo": "diagonalizzazione"},
        {"testo": "Se è diagonalizzabile (anche con parametro)", "formula": "n radici in 𝕂 e m<sub>g</sub>(λ) = m<sub>a</sub>(λ) per ogni λ; n autovalori distinti bastano",
         "esempio": "( 1 + k −k 0 ; 1 0 0 ; 0 0 2 ): diagonalizzabile ⟺ k ≠ 1", "cap": [35, 36], "metodo": "diagonalizzazione"},
        {"testo": "P e D con A = PDP⁻¹", "formula": "P = autovettori in colonna, D = autovalori nello stesso ordine",
         "esempio": "A = ( 3 0 0 ; −4 −1 −8 ; 0 0 3 ): P = ( −1 −2 0 ; 1 0 1 ; 0 1 0 ), D = diag(3, 3, −1)", "cap": [36], "metodo": "diagonalizzazione"},
        {"testo": "Una base ortonormale di autovettori (matrice simmetrica)", "formula": "teorema spettrale: autovettori di autovalori distinti sono ortogonali; normalizzare (Gram-Schmidt dentro gli autospazi di dimensione ≥ 2)",
         "esempio": "gennaio 2026, k = 1: (1, −1, 1)/√3, (−1, 0, 1)/√2, (1, 2, 1)/√6", "cap": [34], "metodo": "gram-schmidt"},
        {"testo": "Una potenza A^k", "formula": "A<sup>k</sup> = PD<sup>k</sup>P<sup>−1</sup>",
         "esempio": "( −2 6 ; −2 5 )<sup>10</sup> = P diag(1, 1024) P<sup>−1</sup>, P = ( 2 3 ; 1 2 )", "cap": [32]},
    ]},
    {"id": "prodotti", "domanda": "Che cosa chiede l'esercizio sul prodotto scalare?", "risposte": [
        {"testo": "Se è definito positivo, degenere o indefinito", "formula": "segni degli autovalori di S; det S = 0 ⟺ degenere",
         "esempio": "( 1 2 ; 2 3 ): det −1, indefinito", "cap": [40], "metodo": "segnatura"},
        {"testo": "La matrice di una forma quadratica", "formula": "diagonale: coefficienti dei quadrati; fuori diagonale: metà del coefficiente di x<sub>i</sub>x<sub>j</sub>",
         "esempio": "−x<sub>1</sub><sup>2</sup> + 2x<sub>1</sub>x<sub>2</sub> + 4x<sub>1</sub>x<sub>3</sub> − x<sub>3</sub><sup>2</sup>: ( −1 1 2 ; 1 0 0 ; 2 0 −1 )", "cap": [40]},
        {"testo": "La matrice di Gram in un'altra base", "formula": "S′ = ᵗMSM, M = nuovi vettori in colonna (non M<sup>−1</sup>SM)",
         "esempio": "S = ( 1 2 ; 2 3 ), B′ = {(0, 1), (1, 1)}: ( 3 5 ; 5 8 )", "cap": [39]},
        {"testo": "Norma o angolo tra due vettori", "formula": "‖v‖ = √g(v, v), cos ϑ = g(v, w)/(‖v‖‖w‖), ϑ ∈ [0, π]",
         "esempio": "luglio 2026: ‖u‖ = √3, ‖v‖ = √6, ϑ = π/4 con g<sub>S</sub>", "cap": [41, 42]},
        {"testo": "Il complemento ortogonale", "formula": "imporre g(v, u<sub>i</sub>) = 0 per i generatori u<sub>i</sub>; dim U<sup>⊥</sup> = n − dim U",
         "esempio": "Span((1, 1, −1))<sup>⊥</sup> = {x + y − z = 0}", "cap": [43]},
        {"testo": "Una base ortogonale o ortonormale", "formula": "Gram-Schmidt: w<sub>k</sub> = v<sub>k</sub> − Σ (g(v<sub>k</sub>, w<sub>i</sub>)/g(w<sub>i</sub>, w<sub>i</sub>)) w<sub>i</sub>",
         "esempio": "(1, 1, 0), (0, 1, 1), (1, 0, 1) → (1, 1, 0), (−1/2, 1/2, 1), (2/3, −2/3, 2/3)", "cap": [44], "metodo": "gram-schmidt"},
        {"testo": "Una proiezione ortogonale o la distanza da un sottospazio", "formula": "pr<sub>U</sub>(v) = Σ (g(v, w<sub>i</sub>)/g(w<sub>i</sub>, w<sub>i</sub>)) w<sub>i</sub> con base ortogonale",
         "esempio": "pr di (1, 1, 1) su Span((1, 1, 0), (0, 1, 1)) = (2/3, 4/3, 2/3)", "cap": [43], "metodo": "proiezione"},
        {"testo": "La soluzione ai minimi quadrati", "formula": "ᵗAAx<sub>0</sub> = ᵗAb",
         "esempio": "retta per (0, 1), (1, 2), (2, 2): y = 7/6 + t/2", "cap": [45]},
        {"testo": "Se una matrice è ortogonale", "formula": "ᵗAA = I: colonne ortonormali; det = ±1",
         "esempio": "( 3/5 −4/5 ; 4/5 3/5 ) sì; ( 1 1 ; 1 −1 ) no (ᵗAA = 2I)", "cap": [47]},
    ]},
    {"id": "geometria", "domanda": "Che cosa chiede l'esercizio di geometria?", "risposte": [
        {"testo": "L'equazione di un piano (per tre punti, o punto e due direzioni)", "formula": "n = v × w, d = ⟨n, P<sub>0</sub>⟩: ⟨n, X⟩ = d",
         "esempio": "(1, 2, −3) + Span((1, 0, 1), (2, −1, 0)): x + 2y − z = 8", "cap": [50]},
        {"testo": "La retta intersezione di due piani", "formula": "direzione n<sub>1</sub> × n<sub>2</sub>, un punto fissando una coordinata",
         "esempio": "x + 2y − z = 1, 2x − y + z = 3: (0, 4, 7) + t(1, −3, −5)", "cap": [51]},
        {"testo": "Il punto d'intersezione tra una retta e un piano", "formula": "sostituire la parametrica della retta nell'equazione del piano",
         "esempio": "(1 + t, 2 − t, 3t) in x + 2y + z = 1: t = −2, punto (−1, 4, −6)", "cap": [51]},
        {"testo": "La posizione reciproca", "va_a": "geo-posizione"},
        {"testo": "Un angolo", "va_a": "geo-angolo"},
        {"testo": "Una distanza", "va_a": "geo-distanza"},
    ]},
    {"id": "geo-posizione", "domanda": "Posizione reciproca di che cosa?", "risposte": [
        {"testo": "Due rette", "formula": "direzioni proporzionali: parallele/coincidenti; altrimenti det(v<sub>1</sub> | v<sub>2</sub> | P<sub>2</sub> − P<sub>1</sub>) = 0 incidenti, ≠ 0 sghembe",
         "esempio": "(3 + t, 1 + 3t, 2t) e (1 − u, 1, u): det −6, sghembe", "cap": [51], "metodo": "posizione-rette"},
        {"testo": "Una retta e un piano", "formula": "⟨v, n⟩ ≠ 0: si incontrano in un punto; = 0: parallela (contenuta se P<sub>0</sub> ∈ π)",
         "esempio": "v = (1, 1, 0), n = (1, −1, 2): ⟨v, n⟩ = 0, retta parallela al piano", "cap": [51]},
        {"testo": "Due piani", "formula": "normali proporzionali: paralleli (coincidenti se anche i d sono proporzionali); altrimenti una retta",
         "esempio": "x + y + z = 1 e 2x + 2y + 2z = 1: paralleli distinti", "cap": [51]},
        {"testo": "Tre piani", "formula": "Rouché-Capelli: det ≠ 0 un punto; altrimenti confrontare rk A e rk(A | b)",
         "esempio": "x + y + z = 2, x − y = 0, y − z = 0: punto (2/3, 2/3, 2/3)", "cap": [51]},
    ]},
    {"id": "geo-angolo", "domanda": "Angolo tra che cosa?", "risposte": [
        {"testo": "Due rette", "formula": "cos ϑ = |⟨v<sub>1</sub>, v<sub>2</sub>⟩|/(‖v<sub>1</sub>‖‖v<sub>2</sub>‖), ϑ ∈ [0, π/2]",
         "esempio": "direzioni (0, 1, 2), (1, −1, 0): arccos(1/√10)", "cap": [52], "metodo": "angoli"},
        {"testo": "Due piani", "formula": "cos ϑ = |⟨n<sub>1</sub>, n<sub>2</sub>⟩|/(‖n<sub>1</sub>‖‖n<sub>2</sub>‖), ϑ ∈ [0, π/2]",
         "esempio": "x + y − z = 3, x − y − z = 9: arccos(1/3)", "cap": [52], "metodo": "angoli"},
        {"testo": "Una retta e un piano", "formula": "sen ϑ = |⟨v, n⟩|/(‖v‖‖n‖) (seno, non coseno)",
         "esempio": "piano x + z = 3, direzione (2, 2, 0): sen ϑ = 1/2, ϑ = π/6", "cap": [52], "metodo": "angoli"},
        {"testo": "Due vettori (o l'angolo di un triangolo)", "formula": "cos ϑ = ⟨v, w⟩/(‖v‖‖w‖), ϑ ∈ [0, π]; nel triangolo lati uscenti dallo stesso vertice",
         "esempio": "triangolo e<sub>1</sub>, e<sub>2</sub>, e<sub>3</sub>: angoli di π/3", "cap": [42]},
    ]},
    {"id": "geo-distanza", "domanda": "Distanza tra che cosa?", "risposte": [
        {"testo": "Un punto e un piano", "formula": "|ax<sub>0</sub> + by<sub>0</sub> + cz<sub>0</sub> − d|/√(a<sup>2</sup> + b<sup>2</sup> + c<sup>2</sup>)",
         "esempio": "(0, 4, 3) e x + 2y + 2z = −1: 15/3 = 5", "cap": [53], "metodo": "distanze"},
        {"testo": "Un punto e una retta", "formula": "‖v × (P − P<sub>0</sub>)‖/‖v‖",
         "esempio": "(1, −2, 3) e (−1, 0, 1) + t(3, 2, 1): 2√133/7", "cap": [53], "metodo": "distanze"},
        {"testo": "Due rette sghembe", "formula": "|⟨P<sub>2</sub> − P<sub>1</sub>, v<sub>1</sub> × v<sub>2</sub>⟩|/‖v<sub>1</sub> × v<sub>2</sub>‖",
         "esempio": "(0, 1, 0) + t(1, 0, 1) e (0, 1, 1) + u(1, 1, 0): 1/√3", "cap": [53], "metodo": "distanze"},
        {"testo": "Due rette parallele", "formula": "distanza di un punto di una retta dall'altra (punto-retta)",
         "esempio": "t(1, 1, 0) e (1, 0, 0) + u(1, 1, 0): √2/2", "cap": [53], "metodo": "distanze"},
        {"testo": "Due rette incidenti", "formula": "0", "esempio": "si incontrano: la distanza è nulla", "cap": [53]},
        {"testo": "Un punto e un sottospazio (con prodotto scalare)", "formula": "‖v − pr<sub>U</sub>(v)‖",
         "esempio": "(1, 1, 1) e Span((1, 1, 0), (0, 1, 1)): 1/√3", "cap": [43], "metodo": "proiezione"},
    ]},
]

check("decisore: retta parallela al piano", dot(col(1, 1, 0), col(1, -1, 2)) == 0)
check("decisore: traccia 9", (Mx("1 2; 3 4") * Mx("0 1; 1 1")).trace() == 9)
check("decisore: Δ", sp.expand((1 - I) ** 2 + 4 * I) == 2 * I)
check("decisore: (1+3i)/(2-i)", sp.simplify((1 + 3 * I) / (2 - I) - (-1 + 7 * I) / 5) == 0)
check("decisore: -3+3i", polare(-3 + 3 * I) == (3 * sqrt(2), 3 * pi / 4))
