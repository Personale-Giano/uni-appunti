from comune import *


def dim_matrici(n, condizioni):
    """Dimensione del sottospazio di M(n) definito da condizioni lineari omogenee sulle entrate a[i][j]."""
    a = sp.symbols("a0:%d" % (n * n))
    A = sp.Matrix(n, n, a)
    eqs = [c(A) for c in condizioni]
    eqs = [e for e in eqs if e != 0]
    if not eqs:
        return n * n
    M = sp.Matrix([[sp.diff(e, v) for v in a] for e in eqs])
    return n * n - M.rank()


def cond_simm(n):
    return [lambda A, i=i, j=j: A[i, j] - A[j, i] for i in range(n) for j in range(i + 1, n)]


def coeff(p, gr):
    p = sp.Poly(p, x)
    return [p.coeff_monomial(x ** j) for j in range(gr + 1)]


# ===================== 3. SPAZI VETTORIALI E SOTTOSPAZI =====================
S = sezione("spazi", "Spazi vettoriali e sottospazi", "V", [6, 7, 8, 17, 27])

V(S, "sp-spazio-vettoriale", "definizione", "Spazio vettoriale",
  "Quattro ingredienti da dichiarare: l'insieme V, il campo 𝕂, la somma, il prodotto per scalare. (V, +) è un gruppo abeliano e valgono "
  "a(bv) = (ab)v, (a + b)v = av + bv, a(v + w) = av + aw, 1v = v. Esempi: 𝕂<sup>n</sup>, 𝕂[x], ℝ<sub>k</sub>[x], M(m, n, 𝕂), le funzioni ℝ → ℝ. "
  "ℂ è spazio vettoriale anche su ℝ (stesso insieme e stessa somma, scalari solo reali: spazio diverso). Valgono 0 · v = 0<sub>V</sub> e (−1)v = −v.",
  [6, 7], 1, ["definizioni"])

check("C su R", rk(sp.Matrix([[1, 0], [0, 1]])) == 2)
V(S, "sp-campo", "definizione", "La dimensione dipende dal campo",
  "ℂ come spazio su ℂ ha dimensione 1 (base {1}); come spazio su ℝ ha dimensione 2 (base {1, i}). In generale ℂ<sup>n</sup> ha dimensione n su ℂ e 2n su ℝ. "
  "Per questo «spazio vettoriale» va sempre detto insieme al campo degli scalari.",
  [7, 10], 1, ["dimensione"],
  esempio="Su ℝ, 1 e i sono indipendenti (a + bi = 0 con a, b reali ⟹ a = b = 0); su ℂ no: i = i · 1.")

V(S, "sp-funzioni", "esempio", "Spazi di funzioni e di matrici",
  "Le funzioni ℝ → ℝ con somma e prodotto puntuali sono uno spazio vettoriale di dimensione infinita; le funzioni con f(0) = 0 sono un sottospazio, quelle con f(0) = 1 no. "
  "In M(n) sono sottospazi diagonali, triangolari, simmetriche, antisimmetriche, le matrici a traccia nulla; non lo sono le invertibili, quelle con det = 0 né quelle con det = 1.",
  [7, 8], 1, ["sottospazi"],
  esempio="det: ( 1 0 ; 0 0 ) e ( 0 0 ; 0 1 ) hanno det 0 ma la somma I ha det 1: le matrici singolari non sono chiuse per somma.")

V(S, "sp-sottospazio", "definizione", "Sottospazio: tre condizioni",
  "W ⊆ V è un sottospazio se: (1) 0 ∈ W; (2) è chiuso per somma; (3) è chiuso per prodotto per scalare. "
  "Sono sottospazi: le soluzioni di un sistema <b>omogeneo</b>, ogni Span, nuclei, immagini, autospazi, complementi ortogonali, ℝ<sub>k</sub>[x] in ℝ[x]. "
  "Per dire «no» basta un controesempio esplicito a una delle tre.",
  [8], 3, ["sottospazi"],
  formula="0 ∈ W,  w<sub>1</sub> + w<sub>2</sub> ∈ W,  λw ∈ W",
  esempio="{(a, b, 0)} è un sottospazio di ℝ<sup>3</sup> (il piano z = 0). {(x, x)} lo è; la parabola {(x, x<sup>2</sup>)} no: (1, 1) c'è ma ½(1, 1) no.")

V(S, "sp-trap-zero", "trappola", "Si impone «= 0», non «= 1»",
  "Condizioni con un termine noto non nullo escludono lo zero: {(a, b, 1)} non è un sottospazio. "
  "Simulazione 2025/26: S = {p ∈ ℝ<sub>3</sub>[x] | p(0) = 1} <b>non</b> è un sottospazio (il polinomio nullo ha p(0) = 0), quindi la «dimensione» non esiste. "
  "Anche {(1 + t)x<sup>2</sup> + tx | t ∈ ℝ} sembra uno Span ma è x<sup>2</sup> + Span(x<sup>2</sup> + x): uno Span spostato, che non passa per 0.",
  [8, 27], 3, ["sottospazi", "quiz"])

check("unione assi", (1, 0) != (1, 1) and Mx("1 1; 0 0") + Mx("0 0; 1 0") == Mx("1 1; 1 0"))
V(S, "sp-trap-unione", "trappola", "L'unione di sottospazi non è un sottospazio",
  "L'<b>intersezione</b> di sottospazi è un sottospazio; l'<b>unione</b> in generale no, perché non è chiusa per somma. "
  "Gli assi di ℝ<sup>2</sup>: (1, 0) + (0, 1) = (1, 1) non sta su nessuno dei due. Le triangolari superiori e le inferiori sono sottospazi, "
  "le triangolari «superiori oppure inferiori» no: ( 1 1 ; 0 0 ) + ( 0 0 ; 1 0 ) = ( 1 1 ; 1 0 ). Il sottospazio giusto che contiene U e W è la somma U + W.",
  [8], 2, ["sottospazi"])

V(S, "sp-trap-esempi", "trappola", "Sottoinsiemi che sembrano sottospazi",
  "<ul><li>la semiretta {(x, 0) | x ≥ 0}: (−1)(1, 0) esce;</li><li>{x<sup>2</sup> − 2x + 1 = 0} è il piano x = 1, senza origine; {x + 2yz + 3z = 7} non è lineare (yz) e non contiene 0;</li>"
  "<li>appello di giugno 2025: tra le opzioni c'era {x + 3iy + 5z = 0} ⊆ ℝ<sup>3</sup>, scartata dalla soluzione ufficiale perché «non è definita sui reali»; "
  "la risposta giusta era l'unica equazione lineare, reale e omogenea (x + y/2 − 5πz = 0);</li>"
  "<li>le matrici ortogonali O(2) non sono un sottospazio di M(2): la matrice nulla non è ortogonale (appello di luglio 2024);</li>"
  "<li>i polinomi di grado esattamente k.</li></ul>",
  [8, 47], 2, ["sottospazi", "quiz"])

dimD = dim_matrici(3, [lambda A, i=i, j=j: A[i, j] for i in range(3) for j in range(3) if i != j])
dimTs = dim_matrici(3, [lambda A, i=i, j=j: A[i, j] for i in range(3) for j in range(3) if i > j])
dimS = dim_matrici(3, cond_simm(3))
dimA = dim_matrici(3, [lambda A, i=i, j=j: A[i, j] + A[j, i] for i in range(3) for j in range(i, 3)])
check("dimensioni matrici 3x3", (dimD, dimTs, dimS, dimA) == (3, 6, 6, 3))
dimU = dim_matrici(4, cond_simm(4) + [lambda A, j=j: A[0, j] - A[0, 0] for j in range(1, 4)])
check("simmetriche 4x4 prima riga uguale", dim_matrici(4, cond_simm(4)) == 10 and dimU == 7)
V(S, "sp-matrici-speciali", "tabella", "Sottospazi di M(n) e loro dimensione",
  tab(["Sottospazio", "Condizione", "dim"],
      [["D(n) diagonali", "a<sub>ij</sub> = 0 per i ≠ j", "n"], ["T<sub>s</sub>(n) triangolari sup.", "a<sub>ij</sub> = 0 per i &gt; j", "n(n + 1)/2"],
       ["T<sub>i</sub>(n) triangolari inf.", "a<sub>ij</sub> = 0 per i &lt; j", "n(n + 1)/2"], ["S(n) simmetriche", "ᵗA = A", "n(n + 1)/2"],
       ["A(n) antisimmetriche", "ᵗA = −A (diagonale nulla)", "n(n − 1)/2"]])
  + "Le dimensioni si contano come parametri liberi (le dimensioni di S(n) e A(n) sono negli esercizi svolti, cap. 27 e 30).",
  [8, 27, 30], 2, ["dimensione", "matrici"],
  esempio="n = 3: diagonali 3, triangolari 6, simmetriche 6, antisimmetriche 3. Simmetriche 4 × 4 con la prima riga fatta di entrate uguali: 10 − 3 = 7 (simulazione 2023/24).")

V(S, "sp-dimensioni", "tabella", "Dimensioni da sapere",
  tab(["Spazio", "Base canonica", "dim"],
      [["𝕂<sup>n</sup>", "e<sub>1</sub>, …, e<sub>n</sub>", "n"], ["ℝ<sub>k</sub>[x]", "1, x, …, x<sup>k</sup>", "k + 1"],
       ["M(m, n, 𝕂)", "E<sub>ij</sub> (un 1 al posto (i, j))", "mn"], ["Hom(V, W)", "(isomorfo a M(m, n))", "dim V · dim W"],
       ["ℂ su ℝ", "1, i", "2"]]),
  [10, 23], 3, ["dimensione"])

check("dim con condizioni", 4 - sp.Matrix([[1, 6, 36, 216]]).rank() == 3 and 4 - sp.Matrix([[1, 2, 4, 8], [1, -2, 4, -8]]).rank() == 2)
V(S, "sp-dim-condizioni", "formula", "Dimensione di un sottospazio dato da condizioni",
  "Se W ⊆ V è descritto da r condizioni lineari omogenee <b>indipendenti</b>, dim W = dim V − r (è Rouché-Capelli: n − rango). "
  "Le condizioni si scrivono sui coefficienti (polinomi) o sulle entrate (matrici).",
  [10, 18, 27], 3, ["dimensione", "quiz"],
  formula="dim W = dim V − (numero di condizioni indipendenti)",
  esempio="{p ∈ ℝ<sub>3</sub>[x] | p(6) = 0}: una condizione su 4 coefficienti, dim 3 (luglio 2025). {p ∈ ℝ<sub>3</sub>[x] | p(2) = p(−2) = 0}: due condizioni indipendenti, dim 2 (luglio 2026).")

check("dim R4[x] e R3[x]", 5 - 5 == 0 and 6 - 4 == 2)
V(S, "sp-trap-dim-polinomi", "trappola", "ℝ₄[x] ha dimensione 5",
  "La dimensione di ℝ<sub>k</sub>[x] è k + <b>1</b>. Simulazione 2025/26: T : ℝ<sup>5</sup> → ℝ<sub>4</sub>[x] suriettiva ⟹ dim Ker T = 5 − 5 = <b>0</b> (non 1). "
  "Settembre 2024: T : ℝ<sup>6</sup> → ℝ<sub>3</sub>[x] suriettiva ⟹ dim Ker T = 6 − 4 = <b>2</b>.",
  [10, 21], 3, ["dimensione", "quiz"])

check("soluzione affine", all((3 - y_ + (y_ - 2)) == 1 and (y_ - (y_ - 2)) == 2 for y_ in range(-3, 4)))
V(S, "sp-affine", "definizione", "Sottospazio affine",
  "S = x + W = {x + w | w ∈ W}, con W sottospazio (la <b>giacitura</b>) e x un punto qualunque di S. dim S = dim W. "
  "Le soluzioni di Ax = b, se esistono, sono x̄ + S<sub>0</sub> (soluzione particolare più soluzioni dell'omogeneo): sottospazio affine, "
  "vettoriale solo se b = 0. x + W = x′ + W′ ⟺ W = W′ e x − x′ ∈ W.",
  [17, 50], 2, ["affine"],
  esempio="x − y + z = 1, y − z = 2: S<sub>0</sub> = {(0, t, t)}, particolare (3, 0, −2), S = {(3, t, t − 2)}: una retta che non passa per l'origine.")

# ===================== 4. SPAN, INDIPENDENZA, BASI, DIMENSIONE =====================
S = sezione("basi", "Span, indipendenza, basi e dimensione", "∑", [9, 10, 19, 27, 34, 43])

V(S, "b-span", "definizione", "Combinazioni lineari e Span",
  "Span(v<sub>1</sub>, …, v<sub>k</sub>) = {λ<sub>1</sub>v<sub>1</sub> + … + λ<sub>k</sub>v<sub>k</sub> | λ<sub>i</sub> ∈ 𝕂}: è un sottospazio, il più piccolo che contiene i v<sub>i</sub>. "
  "Vettori ridondanti non lo allargano. In una scrittura parametrica (a + 2b, 2a + 4b) si raccolgono i parametri per leggere i generatori.",
  [9], 3, ["Span"],
  formula="Span(v<sub>1</sub>, …, v<sub>k</sub>) = {λ<sub>1</sub>v<sub>1</sub> + … + λ<sub>k</sub>v<sub>k</sub>}",
  esempio="Span((1, 2), (2, 4)) = Span((1, 2)): la retta y = 2x. Le matrici ( a b ; b a ) sono Span(I<sub>2</sub>, ( 0 1 ; 1 0 )).")

A_ = Mx("1 0; 0 1; 1 1")
check("appartenenza span", rk(A_.row_join(col(1, 2, 3))) == 2 and rk(A_.row_join(col(1, 2, 4))) == 3)
V(S, "b-appartiene", "metodo", "v ∈ Span(…)?",
  "v ∈ Span(v<sub>1</sub>, …, v<sub>k</sub>) ⟺ il sistema con matrice completa (v<sub>1</sub> | … | v<sub>k</sub> | v) è compatibile, "
  "cioè rk(v<sub>1</sub> | … | v<sub>k</sub>) = rk(v<sub>1</sub> | … | v<sub>k</sub> | v). Con v generico si ottengono le equazioni cartesiane dello Span.",
  [9, 18, 19], 2, ["Span"],
  esempio="Span((1, 0, 1), (0, 1, 1)) = {(a, b, a + b)} = {z = x + y}: (1, 2, 3) appartiene (1 + 2 = 3), (1, 2, 4) no.")

V(S, "b-indipendenza", "definizione", "Indipendenza lineare",
  "v<sub>1</sub>, …, v<sub>k</sub> sono linearmente indipendenti se l'unica combinazione nulla è quella con tutti i coefficienti 0. "
  "Criterio: nella matrice che li ha <b>in colonna</b>, ridotta a scalini, <b>ogni colonna ha un pivot</b> (rango = k). "
  "Con k = n vettori di 𝕂<sup>n</sup>: indipendenti ⟺ det ≠ 0. Dipendenti ⟺ uno è combinazione degli altri.",
  [9, 19], 3, ["indipendenza"],
  formula="λ<sub>1</sub>v<sub>1</sub> + … + λ<sub>k</sub>v<sub>k</sub> = 0 ⟹ λ<sub>1</sub> = … = λ<sub>k</sub> = 0",
  esempio="v<sub>1</sub> = (1, 1, 2), v<sub>2</sub> = (−1, 1, −1), v<sub>4</sub> = (0, 1, 1): solo la soluzione banale, indipendenti e base di ℝ<sup>3</sup>.")

v1, v2, v3 = col(1, 1, 0), col(0, 1, 1), col(1, 0, -1)
check("a coppie non multipli ma dipendenti", v1 - v2 == v3 and rk(v1.row_join(v2).row_join(v3)) == 2 and Mx("1 0 1; 1 1 0; 0 1 -1").det() == 0)
V(S, "b-trap-coppie", "trappola", "«Nessuno è multiplo di un altro» non basta",
  "Con tre o più vettori l'indipendenza a coppie non dice nulla. (1, 1, 0), (0, 1, 1), (1, 0, −1) non sono multipli a due a due, "
  "ma v<sub>1</sub> − v<sub>2</sub> = v<sub>3</sub>: det = 0, rango 2, dipendenti. Per due vettori invece basta: dipendenti ⟺ uno è multiplo dell'altro.",
  [9, 19], 3, ["indipendenza", "quiz"])

V(S, "b-casi", "formula", "Casi da riconoscere a colpo d'occhio",
  "<ul><li>contiene il vettore nullo ⟹ dipendenti (un insieme con 0 non è mai una base);</li><li>{v} indipendente ⟺ v ≠ 0;</li>"
  "<li>più di dim V vettori ⟹ dipendenti; meno di dim V ⟹ non generano;</li><li>sottoinsieme di indipendenti è indipendente; soprainsieme di generatori genera;</li>"
  "<li>x e x<sup>2</sup> non sono multipli («multiplo» vuol dire per uno scalare).</li></ul>",
  [9, 11], 3, ["indipendenza", "generatori"])

V(S, "b-generatori", "teorema", "Generatori: pivot in ogni riga",
  "v<sub>1</sub>, …, v<sub>k</sub> ∈ 𝕂<sup>n</sup> generano 𝕂<sup>n</sup> ⟺ nella matrice con i vettori in colonna, ridotta a scalini, <b>ogni riga ha un pivot</b> "
  "(rango = n). Funziona anche se la matrice non è quadrata.",
  [9, 19], 3, ["generatori"],
  esempio="(3, 2), (1, 5), (−1, 7): ( 3 1 −1 ; 2 5 7 ) → ( 3 1 −1 ; 0 13 23 ), pivot in tutte e due le righe: generano ℝ<sup>2</sup> (ma sono dipendenti).")

check("4 vettori in R3", rk(Mx("1 0 1 1; 2 -1 2 0; 0 1 3 0")) == 3)
V(S, "b-trap-pivot", "trappola", "Colonne o righe?",
  "Da ricordare in coppia: pivot in ogni <b>colonna</b> = indipendenti; pivot in ogni <b>riga</b> = generatori. "
  "Simulazione 2023/24: (1, 2, 0), (0, −1, 1), (1, 2, 3), (1, 0, 0) in ℝ<sup>3</sup> hanno rango 3: <b>generano</b> ℝ<sup>3</sup> ma, essendo 4, sono dipendenti (non sono una base).",
  [19], 3, ["generatori", "indipendenza", "quiz"])

V(S, "b-base", "teorema", "Base e dimensione",
  "Base = indipendenti <b>e</b> generatori. Tutte le basi hanno lo stesso numero di elementi: dim V. "
  "Se si hanno <b>esattamente dim V</b> vettori basta controllare una delle due proprietà. Ogni insieme indipendente si completa a una base; "
  "da ogni insieme di generatori si estrae una base.",
  [10, 11, 19], 3, ["basi"],
  esempio="(−1, 1) e (2, 1) non sono multipli: indipendenti, quindi base di ℝ<sup>2</sup> (due vettori in dimensione 2).")

check("genera ma non base", rk(sp.Matrix([coeff(p, 2) for p in (1, x, x ** 2, 1 + 2 * x + x ** 2)]).T) == 3)
V(S, "b-trap-una-condizione", "trappola", "Una sola condizione basta solo con dim V vettori",
  "Tre vettori indipendenti in ℝ<sup>4</sup> non sono una base (non generano). 1, x, x<sup>2</sup>, 1 + 2x + x<sup>2</sup> generano ℝ<sub>2</sub>[x] "
  "ma sono 4 in dimensione 3: dipendenti, quindi non base (esame vero, ripreso al tutorato 2024/25).",
  [10], 2, ["basi", "quiz"])

check("coordinate (7,3)", Mx("2 3; 3 2").solve(col(7, 3)) == col(-1, 3))
B_ = sp.Matrix([coeff(p, 2) for p in (-x + x ** 2, x, 1 + x + 2 * x ** 2)]).T
check("coordinate polinomi", B_.solve(col(6, 0, 1)) == col(-11, -17, 6))
V(S, "b-coordinate", "definizione", "Coordinate in una base",
  "In una base B = {v<sub>1</sub>, …, v<sub>n</sub>} ogni v si scrive <b>in un solo modo</b> come λ<sub>1</sub>v<sub>1</sub> + … + λ<sub>n</sub>v<sub>n</sub>; "
  "[v]<sub>B</sub> = (λ<sub>1</sub>, …, λ<sub>n</sub>) in colonna. Si trovano risolvendo il sistema (v<sub>1</sub> | … | v<sub>n</sub> | v); "
  "per i polinomi si confrontano i coefficienti partendo dal grado più alto (o dal termine noto se è isolato).",
  [10, 19, 22], 3, ["coordinate"],
  esempio="(7, 3) nella base {(2, 3), (3, 2)}: (−1, 3). 6 + x<sup>2</sup> nella base {−x + x<sup>2</sup>, x, 1 + x + 2x<sup>2</sup>}: termine noto γ = 6, x<sup>2</sup>: α + 2γ = 1 ⟹ α = −11, "
  "x: −α + β + γ = 0 ⟹ β = −17. Coordinate (−11, −17, 6).")

B2 = sp.Matrix([coeff(p, 2) for p in (x ** 2 + x - 1, x ** 2 - 1, x + 2)]).T
check("coordinate (1,1,1)", B2.solve(sp.Matrix(coeff(2 * x * (x + 1), 2))) == col(1, 1, 1))
V(S, "b-trap-coordinate", "trappola", "Le coordinate sono numeri, nell'ordine della base",
  "Le coordinate seguono l'ordine dei vettori della base, non quello delle potenze; sono numeri, non polinomi. "
  "Simulazione 2024/25: q = 2x(x + 1) nella base x<sup>2</sup> + x − 1, x<sup>2</sup> − 1, x + 2 ha coordinate <b>(1, 1, 1)</b>; "
  "«(p<sub>1</sub>, p<sub>2</sub>, p<sub>3</sub>)» o «(4p<sub>1</sub>, …)» sono distrattori. Solo nella base canonica coordinate ed entrate coincidono.",
  [10, 22, 27], 3, ["coordinate", "quiz"])

w1, w2, w3 = col(1, 5, 3), col(1, -1, 1), col(3, 3, 5)
M_ = w1.row_join(w2).row_join(w3)
check("estrarre base", rk(M_) == 2 and w3 == w1 + 2 * w2)
V(S, "b-estrarre", "metodo", "Estrarre una base da generatori",
  "Si mettono i vettori in colonna e si riduce a scalini: i vettori <b>originali</b> corrispondenti alle colonne con pivot sono una base dello Span. "
  "Le relazioni si leggono risolvendo il sistema omogeneo.",
  [19], 2, ["basi"],
  esempio="(1, 5, 3), (1, −1, 1), (3, 3, 5): pivot nelle prime due colonne, base {(1, 5, 3), (1, −1, 1)}; relazione v<sub>3</sub> = v<sub>1</sub> + 2v<sub>2</sub>.")

cands = {"1": 1, "3x+3": 3 * x + 3, "q+x^2": x ** 2 + x + 1, "r+1": x ** 3 + x + 2}
okc = [n for n, s_ in cands.items() if rk(sp.Matrix([coeff(p, 3) for p in (1, x + 1, x ** 3 + x + 1, s_)]).T) == 4]
check("completare base R3[x]", okc == ["q+x^2"])
V(S, "b-completare", "metodo", "Completare a una base",
  "Si aggiungono vettori (di solito della base canonica) che non stanno nello Span di quelli che si hanno, controllando ogni volta il rango; "
  "con n vettori in dimensione n basta det ≠ 0.",
  [10, 19], 2, ["basi", "quiz"],
  esempio="Giugno 2026: 1, x + 1, x<sup>3</sup> + x + 1 si completano a una base di ℝ<sub>3</sub>[x] con q(x) + x<sup>2</sup> = x<sup>2</sup> + x + 1 (porta l'unico x<sup>2</sup>); "
  "1, 3x + 3 e r(x) + 1 sono già nello Span.")

fgh = sp.Matrix([coeff(p, 3) for p in (2 * x ** 3 - x ** 2 + x - 1, x ** 2 + x, x ** 3 + x - 2)]).T
check("f g h indipendenti", rk(fgh) == 3 and coeff(x ** 3 + x - 2, 3) == [-2, 1, 0, 1])
V(S, "b-polinomi-matrici", "esempio", "Polinomi e matrici come vettori di coordinate",
  "Con la base canonica un polinomio di ℝ<sub>k</sub>[x] diventa il vettore dei coefficienti, una matrice il vettore delle entrate: "
  "indipendenza, generatori e basi si studiano con la matrice dei coefficienti.",
  [19, 22, 27], 2, ["indipendenza", "tutorato"],
  esempio="f = 2x<sup>3</sup> − x<sup>2</sup> + x − 1, g = x<sup>2</sup> + x, h = x<sup>3</sup> + x − 2 in ℝ<sub>3</sub>[x]: rango 3, indipendenti ma non base. "
  "Le coordinate di h sono (−2, 1, 0, 1) (un tutor scrive −1 come termine noto).")

U = Mx("1 1; 1 0; 0 -1")
W = Mx("1 0; 0 1; 1 -1")
nU, nW = cross(U[:, 0], U[:, 1]), cross(W[:, 0], W[:, 1])
inter = sp.Matrix.vstack(nU.T, nW.T).nullspace()
check("Grassmann esempio", rk(U.row_join(W)) == 3 and len(inter) == 1 and rk(inter[0].row_join(col(1, 1, 0))) == 1
      and W[:, 0] + W[:, 1] == col(1, 1, 0) and rk(U.row_join(col(0, 1, -1))) == 3)
V(S, "b-grassmann", "teorema", "Somma, intersezione e formula di Grassmann",
  "U + W = {u + w} = Span(generatori di U e di W insieme); U ∩ W è un sottospazio. La somma è <b>diretta</b> (U ⊕ W) se U ∩ W = {0} (cap. 34 e 43). "
  "Formula di Grassmann: si usa per avere dim(U ∩ W) senza calcolarla. " + NR_GRASS,
  [34, 43], 1, ["Grassmann", "non nei riassunti"],
  formula="dim(U + W) = dim U + dim W − dim(U ∩ W)",
  esempio="U = Span((1, 1, 0), (1, 0, −1)), W = Span((1, 0, 1), (0, 1, −1)): i 4 generatori hanno rango 3, quindi dim(U + W) = 3 e dim(U ∩ W) = 2 + 2 − 3 = 1: "
  "non diretta. Infatti (1, 0, 1) + (0, 1, −1) = (1, 1, 0) ∈ U, e U ∩ W = Span((1, 1, 0)).")

V(S, "b-trap-intersezione", "trappola", "Intersezione: il vettore deve stare in tutti e due",
  "Nella simulazione del 2 febbraio 2024 il tutor trova U ∩ W = Span((0, 1, −1)) per gli spazi della voce precedente: è sbagliato, perché (0, 1, −1) ∉ U. "
  "Prima di concludere si controlla che il vettore trovato stia in entrambi. Ricordare anche: U ∩ W contiene sempre 0, quindi non è mai vuota, "
  "e U + W è sempre un sottospazio.",
  [34], 1, ["Grassmann", "tutorato"])

V(S, "b-somma-diretta", "trappola", "Somma diretta di tre o più sottospazi",
  "Per due sottospazi: diretta ⟺ U ∩ W = {0}. Con tre o più non basta che le intersezioni a due a due siano nulle: "
  "in ℝ<sup>2</sup> le rette Span(e<sub>1</sub>), Span(e<sub>2</sub>), Span((1, 1)) si intersecano a coppie in 0, ma (1, 0) + (0, 1) + (−1, −1) = 0 è una scrittura non banale. "
  "Se la somma è diretta, unendo le basi si ottiene una base della somma.",
  [34], 1, ["somma diretta"])
