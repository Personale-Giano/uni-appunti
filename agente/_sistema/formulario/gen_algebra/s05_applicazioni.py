from comune import *


def coord(base_cols, v):
    """Coordinate di v nella base data dalle colonne di base_cols."""
    return base_cols.solve(v)


def mat_assoc(f, B, C):
    """[f]^B_C: colonne = coordinate in C delle immagini dei vettori di B (B, C matrici con i vettori in colonna)."""
    return sp.Matrix.hstack(*[coord(C, f(B[:, j])) for j in range(B.cols)])


def pc(p, gr):
    p = sp.Poly(sp.expand(p), x)
    return sp.Matrix([p.coeff_monomial(x ** j) for j in range(gr + 1)])


# ===================== 9. APPLICAZIONI LINEARI, NUCLEO E IMMAGINE =====================
S = sezione("applicazioni", "Applicazioni lineari, nucleo e immagine", "f", [20, 21, 22, 25])

V(S, "app-definizione", "definizione", "Applicazione lineare",
  "f : V → W è lineare se f(v + w) = f(v) + f(w) e f(λv) = λf(v). Conseguenze: <b>f(0) = 0</b> e f manda combinazioni in combinazioni. "
  "Per 𝕂<sup>n</sup> → 𝕂<sup>m</sup>: lineare ⟺ ogni componente è un polinomio omogeneo di primo grado nelle variabili (niente costanti, quadrati, prodotti, valori assoluti). "
  "Ogni A ∈ M(m, n) dà L<sub>A</sub>(x) = Ax.",
  [20], 3, ["applicazioni"],
  esempio="f(x, y) = (x + y, 3x − y) è lineare; f(x, y) = (x + 1, y) no (f(0) ≠ 0); f(x, y) = (xy, x) no; f(x, y) = (|x|, y) no.")

check("non lineare con f(0)=0", (lambda v: v[0] * v[1])((2, 2)) != 2 * (lambda v: v[0] * v[1])((1, 1)))
V(S, "app-trap-zero", "trappola", "f(0) = 0 è necessario ma non sufficiente",
  "Se f(0) ≠ 0, f non è lineare. Ma f(0) = 0 non basta: f(x, y) = xy manda 0 in 0, eppure f(2, 2) = 4 ≠ 2f(1, 1) = 2. "
  "Per escludere la linearità basta un controesempio; per provarla si verificano le due proprietà (o si scrive f = L<sub>A</sub>).",
  [20], 2, ["applicazioni", "quiz"])

V(S, "app-base", "teorema", "Una lineare è determinata dai valori su una base",
  "Dati una base v<sub>1</sub>, …, v<sub>n</sub> di V e vettori qualsiasi w<sub>1</sub>, …, w<sub>n</sub> di W, esiste ed è <b>unica</b> f lineare con f(v<sub>i</sub>) = w<sub>i</sub>. "
  "Per calcolare f(v) si scrive v nella base e si usa la linearità. Se i v<sub>i</sub> non sono una base, f può non esistere o non essere unica.",
  [20, 22], 2, ["applicazioni"],
  esempio="f(1, 1) = (2, 0), f(1, −1) = (0, 4): (3, 1) = 2(1, 1) + (1, −1), quindi f(3, 1) = (4, 0) + (0, 4) = (4, 4).")

check("f su base", 2 * col(2, 0) + col(0, 4) == col(4, 4) and 2 * col(1, 1) + col(1, -1) == col(3, 1))

f4 = Mx("1 1 1 0; 0 1 1 1; 1 0 0 -1")
ker4 = [col(0, -1, 1, 0), col(1, -1, 0, 1)]
check("nucleo e immagine", all(f4 * v == sp.zeros(3, 1) for v in ker4) and rk(sp.Matrix.hstack(*ker4)) == 2 and rk(f4) == 2
      and rk(f4.row_join(col(1, 0, 1)).row_join(col(1, 1, 0))) == 2)
V(S, "app-ker-im", "definizione", "Nucleo e immagine",
  "<b>Ker f</b> = {v ∈ V | f(v) = 0} (sottospazio di V): per L<sub>A</sub> è S<sub>0</sub>, le soluzioni di Ax = 0. "
  "<b>Im f</b> = {f(v)} (sottospazio di W) = Span(f(v<sub>1</sub>), …, f(v<sub>n</sub>)) per una base qualsiasi; per L<sub>A</sub> è lo Span delle <b>colonne</b> di A. "
  "dim Im = rk A.",
  [21], 3, ["nucleo", "immagine"],
  formula="Ker L<sub>A</sub> = {Ax = 0}  ·  Im L<sub>A</sub> = Span(A<sup>1</sup>, …, A<sup>n</sup>)  ·  dim Im = rk A",
  esempio="f(x<sub>1</sub>, …, x<sub>4</sub>) = (x<sub>1</sub> + x<sub>2</sub> + x<sub>3</sub>, x<sub>2</sub> + x<sub>3</sub> + x<sub>4</sub>, x<sub>1</sub> − x<sub>4</sub>): rango 2, "
  "Ker = Span((0, −1, 1, 0), (1, −1, 0, 1)), Im = Span((1, 0, 1), (1, 1, 0)).")

V(S, "app-dimensione", "teorema", "Teorema della dimensione (nullità più rango)",
  "Per f : V → W lineare con V di dimensione finita. Da qui le dimensioni di nucleo e immagine si ricavano l'una dall'altra.",
  [21], 3, ["dimensione", "nucleo", "immagine"],
  formula="dim V = dim Ker f + dim Im f",
  esempio="T : ℝ<sup>6</sup> → ℝ<sub>3</sub>[x] suriettiva: dim Im = 4, quindi dim Ker = 6 − 4 = 2 (settembre 2024).")

V(S, "app-iniettiva", "teorema", "Iniettiva, suriettiva, isomorfismo",
  "f iniettiva ⟺ Ker f = {0}; suriettiva ⟺ Im f = W ⟺ dim Im = dim W. "
  "Se dim V &gt; dim W, f <b>non è mai iniettiva</b>; se dim V &lt; dim W, <b>non è mai suriettiva</b>. "
  "Se dim V = dim W: iniettiva ⟺ suriettiva ⟺ biiettiva (isomorfismo) ⟺ det della matrice associata ≠ 0. Due spazi sono isomorfi ⟺ hanno la stessa dimensione.",
  [21, 22], 3, ["iniettiva", "quiz"],
  esempio="f : ℝ<sup>4</sup> → ℝ<sup>2</sup> non è mai iniettiva (Ker ha dimensione ≥ 2); g : ℝ<sup>2</sup> → ℝ<sup>3</sup> non è mai suriettiva.")

V(S, "app-trap-dimensioni", "trappola", "Il confronto delle dimensioni decide da solo",
  "Nelle crocette «f : ℝ<sup>4</sup> → ℝ<sup>2</sup> è iniettiva?» la risposta è no <b>senza guardare la formula</b>: dim Ker ≥ 4 − 2 = 2. "
  "Al contrario, dim V ≤ dim W non garantisce l'iniettività (la funzione nulla). E «suriettiva» si misura sulla dimensione del codominio W, non di V.",
  [21], 3, ["iniettiva", "quiz"])

Tp = Mx("1 -1 0; 1 1 0; 0 0 -1")
check("Feb25 Q7 immagine", Tp.det() != 0 and rk(Tp) == 3)
V(S, "app-polinomi", "esempio", "Applicazioni tra spazi di polinomi",
  "Si lavora sulle coordinate nella base canonica: il nucleo si trova imponendo che tutti i coefficienti dell'immagine siano 0; "
  "l'immagine è lo Span delle immagini della base.",
  [21, 23], 3, ["polinomi", "esame"],
  esempio="Febbraio 2025: T(ax<sup>2</sup> + bx + c) = (a − b)x<sup>2</sup> + (a + b)x − c. Ker: a − b = a + b = c = 0, solo 0. "
  "Quindi dim Im = 3 e Im T = ℝ<sub>2</sub>[x] (non Span(x<sup>2</sup>, x)).")

D = sp.Matrix.hstack(*[pc(sp.diff(x ** j, x), 2) for j in range(4)])
check("matrice derivata", D == Mx("0 1 0 0; 0 0 2 0; 0 0 0 3") and rk(D) == 3)
V(S, "app-derivata", "esempio", "La derivata",
  "D : ℝ<sub>3</sub>[x] → ℝ<sub>2</sub>[x], D(p) = p′ è lineare e suriettiva; Ker D = costanti (dimensione 1), e infatti 4 = 1 + 3. "
  "Nelle basi canoniche (1, x, x<sup>2</sup>, x<sup>3</sup>) e (1, x, x<sup>2</sup>) la matrice ha per colonne le coordinate di D(1) = 0, D(x) = 1, D(x<sup>2</sup>) = 2x, D(x<sup>3</sup>) = 3x<sup>2</sup>.",
  [20, 23], 2, ["polinomi", "tutorato"],
  formula="[D] = ( 0 1 0 0 ; 0 0 2 0 ; 0 0 0 3 )")

V(S, "app-trap-ker-im", "trappola", "Ker sta nella partenza, Im nell'arrivo",
  "Per f : ℝ<sup>3</sup> → ℝ<sup>2</sup> il nucleo è fatto di vettori con 3 componenti e l'immagine di vettori con 2. "
  "L'immagine è generata dalle <b>colonne</b> di A (non dalle righe), e come base si prendono le colonne <b>originali</b> corrispondenti ai pivot, non quelle ridotte. "
  "Simulazione 2023/24: il nucleo (−2, 1, −4) si trova scrivendo le immagini in colonna.",
  [21], 3, ["nucleo", "immagine", "quiz"])

check("ker segno", Mx("1 0 -2; 0 3 -4").nullspace()[0] == col(2, sp.Rational(4, 3), 1))
V(S, "app-trap-segni", "trappola", "Ricontrollare il nucleo: A · v = 0",
  "Un errore di segno nel passare da y − (4/3)z = 0 a «y = −4z/3» è comune (tutorato 2024/25). "
  "Ogni vettore trovato nel nucleo si moltiplica per A: deve dare 0. Con A = ( 1 0 −2 ; 0 3 −4 ) il nucleo è Span((2, 4/3, 1)).",
  [21], 2, ["nucleo", "tutorato"])

V(S, "app-composizione", "formula", "Composizione e inversa",
  "La composizione di lineari è lineare e corrisponde al prodotto delle matrici <b>nell'ordine della composizione</b>. "
  "f è invertibile ⟺ la sua matrice (quadrata) lo è, e la matrice dell'inversa è l'inversa.",
  [25], 2, ["composizione"],
  formula="[g ∘ f]<sup>B</sup><sub>D</sub> = [g]<sup>C</sup><sub>D</sub> [f]<sup>B</sup><sub>C</sub>  ·  [f<sup>−1</sup>]<sup>C</sup><sub>B</sub> = ([f]<sup>B</sup><sub>C</sub>)<sup>−1</sup>")

# ===================== 10. MATRICE ASSOCIATA E CAMBI DI BASE =====================
S = sezione("matrice-associata", "Matrice associata e cambi di base", "[f]", [22, 23, 24, 26, 54])

fT = lambda v: sp.Matrix([v[0] + v[1], 3 * v[0] - v[1]])
check("matrice in base canonica", mat_assoc(fT, sp.eye(2), sp.eye(2)) == Mx("1 1; 3 -1"))
V(S, "ma-definizione", "definizione", "Matrice associata [f]ᴮ_C",
  "B = {v<sub>1</sub>, …, v<sub>n</sub>} base di V (partenza, <b>in alto</b>), C base di W (arrivo, <b>in basso</b>). "
  "La colonna j è il vettore delle coordinate in C di f(v<sub>j</sub>). È una matrice dim W × dim V (righe = dimensione d'arrivo). "
  "Serve a calcolare f in coordinate.",
  [22, 23], 3, ["matrice associata"],
  formula="[f]<sup>B</sup><sub>C</sub> = ( [f(v<sub>1</sub>)]<sub>C</sub> | … | [f(v<sub>n</sub>)]<sub>C</sub> )  ·  [f(v)]<sub>C</sub> = [f]<sup>B</sup><sub>C</sub> [v]<sub>B</sub>",
  esempio="f(x, y) = (x + y, 3x − y) nelle basi canoniche: f(e<sub>1</sub>) = (1, 3), f(e<sub>2</sub>) = (1, −1), quindi [f] = ( 1 1 ; 3 −1 ).")

BG = Mx("0 1; 1 2")
TG = lambda v: sp.Matrix([2 * v[0] + v[1], v[0] + 2 * v[1]])
check("Gen24 Q3", mat_assoc(TG, BG, BG) == Mx("0 -3; 1 4"))
V(S, "ma-trap-colonne", "trappola", "Le immagini vanno in colonna",
  "Errore più frequente: scrivere le coordinate delle immagini <b>in riga</b>, ottenendo la trasposta. "
  "Gennaio 2024: T(x, y) = (2x + y, x + 2y), B = {(0, 1), (1, 2)}: T(0, 1) = (1, 2) = 0·v<sub>1</sub> + 1·v<sub>2</sub>, T(1, 2) = (4, 5) = −3v<sub>1</sub> + 4v<sub>2</sub>, "
  "quindi [T]<sup>B</sup><sub>B</sub> = ( 0 −3 ; 1 4 ); la trasposta ( 0 1 ; −3 4 ) era tra le opzioni.",
  [22], 3, ["matrice associata", "quiz"])

V(S, "ma-trap-base", "trappola", "Coordinate nella base d'arrivo, non nella canonica",
  "Le colonne di [f]<sup>B</sup><sub>C</sub> sono le coordinate di f(v<sub>j</sub>) <b>in C</b>: scrivere direttamente f(v<sub>j</sub>) (cioè le coordinate canoniche) "
  "dà [f]<sup>B</sup><sub>E</sub>, un'altra matrice. Nell'esempio di gennaio 2024 la colonna «(1, 2)» è sbagliata: in B diventa (0, 1).",
  [22], 3, ["matrice associata", "quiz"])

Bs = Mx("1 1 1; 1 0 1; 0 1 1")
Ts = lambda v: sp.Matrix([2 * v[0] + v[2], v[0] + v[1], -v[0] + v[1] + 3 * v[2]])
check("Set26 A11", mat_assoc(Ts, Bs, Bs) == Mx("2 1 0; 0 2 1; 0 0 2"))
V(S, "ma-esempio-esame", "esempio", "Matrice in una base data (settembre 2026)",
  "B = {(1, 1, 0), (1, 0, 1), (1, 1, 1)}, T(a, b, c) = (2a + c, a + b, −a + b + 3c). "
  "T(v<sub>1</sub>) = (2, 2, 0) = 2v<sub>1</sub>; T(v<sub>2</sub>) = (3, 1, 2) = v<sub>1</sub> + 2v<sub>2</sub>; T(v<sub>3</sub>) = (3, 2, 3) = v<sub>2</sub> + 2v<sub>3</sub>. "
  "Quindi [T]<sup>B</sup><sub>B</sub> = ( 2 1 0 ; 0 2 1 ; 0 0 2 ).",
  [23, 54], 3, ["matrice associata", "esame"])

PB = Mx("1 1; 1 2")
PBp = Mx("0 -1; 1 3")
IBBp = mat_assoc(lambda v: v, PB, PBp)
check("cambio base B -> B'", IBBp == Mx("4 5; -1 -1") and IBBp == PBp.inv() * PB)
V(S, "ma-cambio-base", "definizione", "Matrice del cambio di base [I]ᴮ_B′",
  "È la matrice associata all'identità: le colonne sono le coordinate dei vettori della base di partenza B nella base di arrivo B′. "
  "Trasforma coordinate: [v]<sub>B′</sub> = [I]<sup>B</sup><sub>B′</sub>[v]<sub>B</sub> («da B a B′»). "
  "Se l'arrivo è la canonica E, le colonne sono i vettori di B stessi.",
  [24], 3, ["cambio di base"],
  formula="[I]<sup>B</sup><sub>B′</sub> = ( [v<sub>1</sub>]<sub>B′</sub> | … | [v<sub>n</sub>]<sub>B′</sub> )  ·  [I]<sup>B</sup><sub>E</sub> = ( v<sub>1</sub> | … | v<sub>n</sub> )  ·  ([I]<sup>B</sup><sub>B′</sub>)<sup>−1</sup> = [I]<sup>B′</sup><sub>B</sub>",
  esempio="B = {(1, 1), (1, 2)}, B′ = {(0, 1), (−1, 3)}: (1, 1) = 4(0, 1) − (−1, 3), (1, 2) = 5(0, 1) − (−1, 3), quindi [I]<sup>B</sup><sub>B′</sub> = ( 4 5 ; −1 −1 ).")

check("formula composizione cambio base", PBp.inv() * PB == IBBp)
V(S, "ma-cambio-canonica", "formula", "Cambio di base passando dalla canonica",
  "Tra due basi qualsiasi si passa per E: prima B → E (vettori di B in colonna), poi E → B′ (inversa della matrice dei vettori di B′).",
  [24], 3, ["cambio di base"],
  formula="[I]<sup>B</sup><sub>B′</sub> = ([I]<sup>B′</sup><sub>E</sub>)<sup>−1</sup> [I]<sup>B</sup><sub>E</sub>",
  esempio="Con le basi della voce precedente: ( 0 −1 ; 1 3 )<sup>−1</sup>( 1 1 ; 1 2 ) = ( 3 1 ; −1 0 )( 1 1 ; 1 2 ) = ( 4 5 ; −1 −1 ).")

W2 = Mx("1 1; 1 2")
check("coordinate con [I]^E_B'", W2.inv() == Mx("2 -1; -1 1") and W2.inv() * col(3, 7) == col(-1, 4))
V(S, "ma-coordinate", "esempio", "Coordinate con la matrice di cambio",
  "Per avere le coordinate in B′ di un vettore dato in canonica si usa [I]<sup>E</sup><sub>B′</sub> = (matrice dei vettori di B′)<sup>−1</sup>.",
  [24], 2, ["cambio di base", "coordinate"],
  esempio="B′ = {(1, 1), (1, 2)}: [I]<sup>E</sup><sub>B′</sub> = ( 1 1 ; 1 2 )<sup>−1</sup> = ( 2 −1 ; −1 1 ), e (3, 7) ha coordinate (−1, 4): −(1, 1) + 4(1, 2) = (3, 7).")

Bset = Mx("2 4; 4 2")
Cset = Mx("2 0; 0 -2")
check("Set24 Q5", mat_assoc(lambda v: v, Bset, Cset) == Mx("1 2; -2 -1"))
V(S, "ma-trap-verso", "trappola", "Il verso del cambio di base",
  "Nel Quaderno [I]<sup>B</sup><sub>B′</sub> porta coordinate in B a coordinate in B′ e ha in colonna i vettori di <b>B</b> scritti in <b>B′</b>. "
  "Molti testi (e il tutor del foglio 2) chiamano «matrice di passaggio da B a B′» quella con i vettori di B′ scritti in B, cioè l'inversa: "
  "prima di usare una formula si controlla <b>quali vettori stanno in colonna</b>. Settembre 2024: B = {(2, 4), (4, 2)}, C = {(2, 0), (0, −2)}, "
  "[id]<sup>B</sup><sub>C</sub> = ( 1 2 ; −2 −1 ); la chiave ufficiale indicava la trasposta.",
  [24, 54], 3, ["cambio di base", "quiz", "tutorato"])

A_ = Mx("1 2; 2 1")
P_ = Mx("1 1; 1 2")
check("L_A in base B", P_.inv() * A_ * P_ == Mx("3 6; 0 -1") and mat_assoc(lambda v: A_ * v, P_, P_) == Mx("3 6; 0 -1"))
V(S, "ma-formula-cambio", "teorema", "Matrice associata in altre basi",
  "Con P = [I<sub>V</sub>]<sup>B</sup><sub>B′</sub> e Q = [I<sub>W</sub>]<sup>C</sup><sub>C′</sub>: si torna alle vecchie basi (P<sup>−1</sup>), si applica f, si passa alle nuove (Q). "
  "Per un endomorfismo (stessa base in partenza e arrivo) B ↦ B′ dà una matrice <b>simile</b>. In pratica, partendo dalla canonica: "
  "[f]<sup>B</sup><sub>B</sub> = M<sup>−1</sup>AM con M = (vettori di B in colonna).",
  [26], 3, ["cambio di base", "matrice associata"],
  formula="[f]<sup>B′</sup><sub>C′</sub> = Q [f]<sup>B</sup><sub>C</sub> P<sup>−1</sup>  ·  [f]<sup>B′</sup><sub>B′</sub> = P [f]<sup>B</sup><sub>B</sub> P<sup>−1</sup>  ·  [L<sub>A</sub>]<sup>B</sup><sub>B</sub> = M<sup>−1</sup>AM",
  esempio="A = ( 1 2 ; 2 1 ), B = {(1, 1), (1, 2)}: M<sup>−1</sup>AM = ( 2 −1 ; −1 1 )( 3 4 ; 3 5 ) = ( 3 6 ; 0 −1 ).")

check("simili non viceversa", sp.eye(2).charpoly(t) == Mx("1 1; 0 1").charpoly(t) and rk(sp.eye(2) - sp.eye(2)) != rk(Mx("1 1; 0 1") - sp.eye(2)))
V(S, "ma-simili", "teorema", "Matrici simili",
  "A e B sono simili se B = PAP<sup>−1</sup> con P invertibile: rappresentano lo stesso endomorfismo in due basi. "
  "Simili ⟹ stessi det, traccia, rango, polinomio caratteristico, autovalori con m<sub>a</sub> e m<sub>g</sub>. <b>Non vale il viceversa</b>.",
  [26], 2, ["simili"],
  esempio="I<sub>2</sub> e ( 1 1 ; 0 1 ) hanno stesso det, traccia e polinomio caratteristico (t − 1)<sup>2</sup>, ma non sono simili: l'unica simile a I è I stessa (PIP<sup>−1</sup> = I).")

V(S, "ma-trap-ordine", "trappola", "Ordine dei prodotti e delle basi",
  "Le matrici si leggono da destra a sinistra: in Q[f]P<sup>−1</sup> prima si applica P<sup>−1</sup>. "
  "Scambiare P e P<sup>−1</sup> dà una matrice simile ma sbagliata. Anche l'<b>ordine dei vettori</b> nella base conta: scambiandoli si permutano righe e colonne.",
  [24, 26], 2, ["cambio di base"])

V(S, "ma-hom", "teorema", "Hom(V, W) e matrici",
  "Fissate le basi, f ↦ [f]<sup>B</sup><sub>C</sub> è un isomorfismo tra Hom(V, W) e M(m, n): dim Hom(V, W) = dim V · dim W. "
  "rk [f] = dim Im f in qualsiasi base; f è un isomorfismo ⟺ [f] è quadrata e invertibile.",
  [23], 1, ["matrice associata"])

pp = [x + 2, 1 + 0 * x]
check("matrice su polinomi", sp.Matrix.hstack(pc((x + 2) ** 0 + (-x) ** 0, 2), pc((x + 2) + (-x), 2), pc((x + 2) ** 2 + x ** 2, 2)) == Mx("2 2 4; 0 0 4; 0 0 2"))
V(S, "ma-polinomi", "esempio", "Matrice di un'applicazione sui polinomi",
  "Si calcola l'immagine di ogni polinomio della base e se ne scrivono i coefficienti <b>in colonna</b>, nell'ordine 1, x, x<sup>2</sup>.",
  [23, 54], 2, ["polinomi", "matrice associata"],
  esempio="T : ℝ<sub>2</sub>[x] → ℝ<sub>2</sub>[x], T(p) = p(x + 2) + p(−x): T(1) = 2, T(x) = 2, T(x<sup>2</sup>) = 2x<sup>2</sup> + 4x + 4. "
  "Matrice nella base canonica ( 2 2 4 ; 0 0 4 ; 0 0 2 ).")
