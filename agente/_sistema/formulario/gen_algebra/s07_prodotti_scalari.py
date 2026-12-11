from comune import *


def g(S, v, w):
    return (sp.Matrix(v).T * S * sp.Matrix(w))[0]


def gram_schmidt(vs, S=None):
    S = S if S is not None else sp.eye(len(vs[0]))
    out = []
    for v in vs:
        w = sp.Matrix(v)
        for u in out:
            w = w - g(S, v, u) / g(S, u, u) * u
        out.append(sp.simplify(w))
    return out


def pr(S, v, base_ortog):
    return sum((g(S, v, u) / g(S, u, u) * u for u in base_ortog), sp.zeros(len(v), 1))


# ===================== 12. PRODOTTI SCALARI E FORME QUADRATICHE =====================
S = sezione("prodotti-scalari", "Prodotti scalari e forme quadratiche", "⟨,⟩", [37, 38, 39, 40, 56])

V(S, "ps-definizione", "definizione", "Prodotto scalare",
  "Un prodotto scalare su V reale è g : V × V → ℝ (scritto anche ⟨v, w⟩) <b>bilineare</b> e <b>simmetrico</b>. "
  "Nel corso non deve essere per forza definito positivo. È <b>definito positivo</b> se g(v, v) &gt; 0 per ogni v ≠ 0; "
  "<b>degenere</b> se esiste v ≠ 0 ortogonale a tutto V. Euclideo: v • w = v<sub>1</sub>w<sub>1</sub> + … + v<sub>n</sub>w<sub>n</sub>.",
  [37], 3, ["prodotto scalare"],
  esempio="g((x<sub>1</sub>, x<sub>2</sub>), (y<sub>1</sub>, y<sub>2</sub>)) = x<sub>1</sub>y<sub>1</sub> su ℝ<sup>2</sup> è un prodotto scalare degenere: e<sub>2</sub> è ortogonale a tutto.")

S1 = Mx("1 2; 2 3")
check("g_S esempio", g(S1, col(1, 0), col(0, 1)) == 2 and g(S1, col(1, -1), col(1, -1)) == 0)
V(S, "ps-matrice", "formula", "Prodotto scalare da una matrice simmetrica",
  "Ogni S simmetrica n × n dà g<sub>S</sub>(v, w) = ᵗvSw, e ogni prodotto scalare su ℝ<sup>n</sup> è di questo tipo con S<sub>ij</sub> = g(e<sub>i</sub>, e<sub>j</sub>). "
  "Lettura al contrario: in Σ a<sub>ij</sub>x<sub>i</sub>y<sub>j</sub> il coefficiente di x<sub>i</sub>y<sub>j</sub> è l'entrata (i, j).",
  [38], 3, ["prodotto scalare"],
  formula="g<sub>S</sub>(v, w) = ᵗv S w  ·  S<sub>ij</sub> = g(e<sub>i</sub>, e<sub>j</sub>)",
  esempio="S = ( 1 2 ; 2 3 ): g(e<sub>1</sub>, e<sub>2</sub>) = 2; g((1, −1), (1, −1)) = 1 − 4 + 3 = 0, quindi (1, −1) ≠ 0 ha «norma» 0: g<sub>S</sub> non è definito positivo.")

V(S, "ps-trap-non-simmetrica", "trappola", "Matrice non simmetrica: non è un prodotto scalare",
  "Con A non simmetrica ᵗvAw è bilineare ma non simmetrica: per A = ( 0 1 ; 0 0 ), ᵗe<sub>1</sub>Ae<sub>2</sub> = 1 ma ᵗe<sub>2</sub>Ae<sub>1</sub> = 0. "
  "E una simmetrica non dà per forza un prodotto definito positivo (voce precedente).",
  [38], 2, ["prodotto scalare", "quiz"])

M_ = Mx("0 1; 1 1")
check("Gram in nuova base", M_.T * S1 * M_ == Mx("3 5; 5 8") and M_.inv() * S1 * M_ != Mx("3 5; 5 8"))
V(S, "ps-cambio-base", "formula", "Matrice di Gram e cambio di base",
  "[g]<sub>B</sub> ha entrate g(v<sub>i</sub>, v<sub>j</sub>) ed è sempre simmetrica. Cambiando base con M = [I]<sup>B′</sup><sub>B</sub> (vettori di B′ scritti in B, in colonna) "
  "la matrice diventa ᵗMSM: si dice che S e S′ sono <b>congruenti</b>. Il segno del determinante non cambia (det S′ = (det M)<sup>2</sup> det S).",
  [39], 3, ["Gram", "cambio di base"],
  formula="S′ = ᵗM S M  (prodotti scalari)  ·  A′ = M<sup>−1</sup>AM  (endomorfismi)",
  esempio="S = ( 1 2 ; 2 3 ), B′ = {(0, 1), (1, 1)}: M = ( 0 1 ; 1 1 ), ᵗMSM = ( 3 5 ; 5 8 ). Controllo: g((0, 1), (0, 1)) = 3, g((1, 1), (1, 1)) = 8.")

V(S, "ps-trap-congruenza", "trappola", "ᵗMSM, non M⁻¹SM",
  "Per i prodotti scalari la matrice cambia per <b>congruenza</b> (trasposta), per gli endomorfismi per <b>similitudine</b> (inversa). "
  "Coincidono solo se M è ortogonale. Nell'esempio M<sup>−1</sup>SM ≠ ( 3 5 ; 5 8 ). "
  "Per controllare si calcola direttamente un'entrata, g(v′<sub>1</sub>, v′<sub>1</sub>).",
  [39], 3, ["Gram", "quiz"])

Sq = Mx("-1 1 2; 1 0 0; 2 0 -1")
xx = sp.Matrix(sp.symbols("x1 x2 x3"))
x1, x2, x3 = xx
check("forma quadratica", sp.expand((xx.T * Sq * xx)[0] - (-x1 ** 2 + 2 * x1 * x2 + 4 * x1 * x3 - x3 ** 2)) == 0)
V(S, "ps-forma-quadratica", "formula", "Forma quadratica e sua matrice",
  "q(x) = g<sub>S</sub>(x, x) = ᵗxSx con S simmetrica, unica. Sulla diagonale i coefficienti dei quadrati; fuori diagonale <b>metà</b> del coefficiente del termine misto "
  "(x<sub>i</sub>x<sub>j</sub> compare due volte: S<sub>ij</sub> e S<sub>ji</sub>).",
  [40], 3, ["forme quadratiche"],
  formula="q(x) = Σ S<sub>ii</sub>x<sub>i</sub><sup>2</sup> + Σ<sub>i&lt;j</sub> 2S<sub>ij</sub>x<sub>i</sub>x<sub>j</sub>",
  esempio="q = −x<sub>1</sub><sup>2</sup> + 2x<sub>1</sub>x<sub>2</sub> + 4x<sub>1</sub>x<sub>3</sub> − x<sub>3</sub><sup>2</sup>: S = ( −1 1 2 ; 1 0 0 ; 2 0 −1 ).")

V(S, "ps-trap-meta", "trappola", "Fuori diagonale va la metà",
  "Errore tipico: mettere 2 (o 4) al posto di 1 (o 2) nell'esempio precedente: la matrice con il coefficiente intero rappresenta una forma diversa (il doppio dei termini misti). "
  "Controllo: ricalcolare ᵗxSx e confrontare.",
  [40], 3, ["forme quadratiche", "quiz"])

P_ = Mx("1 2 0; 0 1 1; 1 0 1")
Sd = Mx("0 1 0; 1 0 -1; 0 -1 0")
check("degenere", Sd.det() == 0 and Sd * col(1, 0, 1) == sp.zeros(3, 1))
V(S, "ps-degenere", "teorema", "Degenere ⟺ det S = 0",
  "g<sub>S</sub> è degenere ⟺ det S = 0; i vettori ortogonali a tutto sono Ker S (il <b>radicale</b>). Un prodotto definito positivo non è mai degenere. "
  "La degenerazione non dipende dalla base (congruenza).",
  [37, 40], 2, ["prodotto scalare", "quiz"],
  esempio="Simulazione 2025/26: S = ( 0 1 0 ; 1 0 −1 ; 0 −1 0 ) ha det 0 ed è degenere: (1, 0, 1) è ortogonale a tutto (S(1, 0, 1) = 0).")

Sp = Mx("2 1 0; 1 2 1; 0 1 2")
check("definito positivo", set(Sp.eigenvals()) == {2, 2 - sqrt(2), 2 + sqrt(2)} and Sp.is_positive_definite and S1.det() == -1 and not S1.is_positive_definite)
V(S, "ps-segnatura", "teorema", "Invarianti per congruenza e segno degli autovalori",
  "Il cap. 40 enuncia senza dimostrazione che il <b>numero di autovalori positivi, negativi e nulli</b> di S non cambia per congruenza "
  "(teorema di Sylvester; la parola «segnatura» non compare nei riassunti né nelle dispense). "
  "Quindi: tutti &gt; 0 ⟺ g<sub>S</sub> definito positivo; ce n'è uno 0 ⟺ degenere; segni diversi ⟺ indefinito. "
  "Per una 2 × 2: det S &lt; 0 ⟹ indefinito; det S &gt; 0 e S<sub>11</sub> &gt; 0 ⟹ definito positivo.",
  [40], 1, ["forme quadratiche", "segnatura"],
  esempio="S = ( 2 1 0 ; 1 2 1 ; 0 1 2 ): autovalori 2, 2 ± √2, tutti positivi: definito positivo. S = ( 1 2 ; 2 3 ): det −1, indefinito.")

V(S, "ps-definito-positivo", "trappola", "Definito positivo: q(x) &gt; 0 per ogni x ≠ 0",
  "Non basta che le entrate siano positive (( 1 2 ; 2 1 ) ha det −3: indefinita) né che la diagonale sia positiva. "
  "Non basta nemmeno q(e<sub>i</sub>) &gt; 0 sui vettori della base. Serve q(x) &gt; 0 per <b>ogni</b> x ≠ 0 (simulazione 2023/24): "
  "si controllano gli autovalori o si completa il quadrato.",
  [37, 40], 2, ["forme quadratiche", "quiz"])

H = Mx("1 3*i; -3*i 3")
check("hermitiana", H.T == H.conjugate() and Mx("3*i 1; 1 i").T != Mx("3*i 1; 1 i").conjugate() and Mx("0 0; 0 sqrt(2)").is_hermitian)
V(S, "ps-hermitiano", "definizione", "Prodotti e matrici hermitiane (su ℂ)",
  "Su ℂ<sup>n</sup> il prodotto hermitiano è lineare nella prima variabile, <b>antilineare</b> nella seconda (⟨v, λw⟩ = λ̄⟨v, w⟩) e ⟨w, v⟩ = conj⟨v, w⟩. "
  "Con una matrice: g<sub>H</sub>(x, y) = ᵗx H ȳ con H <b>hermitiana</b>, ᵗH = H̄: diagonale reale, entrate simmetriche coniugate. "
  "Le hermitiane hanno autovalori reali. " + NR25,
  [38], 2, ["hermitiane", "non nei riassunti"],
  formula="ᵗH = H̄  ·  ⟨v, λw⟩ = λ̄⟨v, w⟩",
  esempio="Febbraio 2025: g = x<sub>1</sub>ȳ<sub>1</sub> + 3i x<sub>1</sub>ȳ<sub>2</sub> − 3i x<sub>2</sub>ȳ<sub>1</sub> + 3x<sub>2</sub>ȳ<sub>2</sub> è hermitiano: H = ( 1 3i ; −3i 3 ). "
  "Con 3i sulla diagonale non lo è.")

V(S, "ps-trap-hermitiana", "trappola", "Hermitiana non vuol dire simmetrica",
  "In una hermitiana le entrate fuori diagonale sono <b>coniugate</b>, non uguali: ( 1 3i ; 3i 3 ) è simmetrica ma non hermitiana. "
  "E la diagonale deve essere reale. Le crocette sulle hermitiane sono uscite in 8 appelli su 15, ma in nessuno delle ultime 4 sessioni.",
  [38], 2, ["hermitiane", "quiz"])

V(S, "ps-confronto", "tabella", "Endomorfismi e prodotti scalari a confronto",
  tab(["", "Endomorfismo T", "Prodotto scalare g"],
      [["matrice", "colonne = [T(v<sub>j</sub>)]<sub>B</sub>", "S<sub>ij</sub> = g(v<sub>i</sub>, v<sub>j</sub>)"], ["uso", "[T(v)] = A[v]", "g(v, w) = ᵗ[v] S [w]"],
       ["cambio di base", "M<sup>−1</sup>AM (simili)", "ᵗMSM (congruenti)"], ["invarianti", "det, tr, autovalori", "segno di det, n° autovalori &gt; 0, &lt; 0, = 0"]]),
  [39], 2, ["Gram", "cambio di base"])

S7 = Mx("2 1 0; 1 2 0; 0 0 1")
u7, v7 = col(1, 0, 1), col(1, 1, 0)
check("Lug26 A12", g(S7, u7, u7) == 3 and g(S7, v7, v7) == 6 and sp.simplify(g(S7, u7, v7) / sqrt(3 * 6) - sqrt(2) / 2) == 0
      and g(S7, col(1, -1, -1), u7) == 0 and g(S7, col(1, -1, -1), v7) == 0)
V(S, "ps-esame", "esempio", "Norme, angolo e ortogonale con g_S (luglio 2026)",
  "S = ( 2 1 0 ; 1 2 0 ; 0 0 1 ), u = (1, 0, 1), v = (1, 1, 0). g(u, u) = 3, g(v, v) = 6, g(u, v) = 3: ‖u‖ = √3, ‖v‖ = √6, "
  "cos ϑ = 3/√18 = √2/2, ϑ = π/4. Il complemento ortogonale di Span(u, v) è Span((1, −1, −1)). "
  "Attenzione: tutto con g<sub>S</sub>, non con il prodotto euclideo (con quello u • v = 1).",
  [41, 42, 43], 3, ["esame", "norma"])

# ===================== 13. NORMA, ORTOGONALITÀ, GRAM-SCHMIDT, PROIEZIONI =====================
S = sezione("ortogonalita", "Norma, angoli, ortogonalità, Gram-Schmidt e proiezioni", "⊥", [41, 42, 43, 44, 45, 56])

check("norma", norm(col(1, 2, 2)) == 3 and g(Mx("1 0; 0 9"), col(0, 1), col(0, 1)) == 9)
V(S, "ort-norma", "formula", "Norma e distanza",
  "Con g definito positivo: ‖v‖ = √g(v, v), d(v, w) = ‖v − w‖. ‖λv‖ = |λ|·‖v‖. Versore: v/‖v‖ (norma 1). "
  "Con g<sub>S</sub> la norma è √(ᵗvSv): se ᵗvSv = 9 allora ‖v‖ = 3 (non 9).",
  [41], 3, ["norma"],
  formula="‖v‖ = √g(v, v)  ·  d(v, w) = ‖v − w‖",
  esempio="‖(1, 2, 2)‖ = √9 = 3; versore (1/3, 2/3, 2/3).")

V(S, "ort-cauchy-schwarz", "teorema", "Cauchy-Schwarz, triangolare, Pitagora",
  "|g(v, w)| ≤ ‖v‖·‖w‖ (uguale solo se dipendenti); ‖v + w‖ ≤ ‖v‖ + ‖w‖. Se v ⊥ w: ‖v + w‖<sup>2</sup> = ‖v‖<sup>2</sup> + ‖w‖<sup>2</sup>. "
  "Valgono per g definito positivo.",
  [41, 42], 1, ["norma"],
  formula="|g(v, w)| ≤ ‖v‖ ‖w‖  ·  ‖v + w‖ ≤ ‖v‖ + ‖w‖")

check("angolo triangolo 60", sp.acos(dot(col(-1, 1, 0), col(-1, 0, 1)) / (norm(col(-1, 1, 0)) * norm(col(-1, 0, 1)))) == pi / 3)
V(S, "ort-angolo", "formula", "Angolo tra due vettori",
  "Per v, w ≠ 0 l'angolo ϑ ∈ [0, π] è dato dal coseno. Ortogonali ⟺ g(v, w) = 0 (ϑ = π/2). Coseno negativo ⟺ angolo ottuso.",
  [42], 3, ["angoli"],
  formula="cos ϑ = g(v, w) / (‖v‖ ‖w‖),  ϑ ∈ [0, π]",
  esempio="Triangolo di vertici e<sub>1</sub>, e<sub>2</sub>, e<sub>3</sub>: in e<sub>1</sub> i lati sono e<sub>2</sub> − e<sub>1</sub> = (−1, 1, 0) e e<sub>3</sub> − e<sub>1</sub> = (−1, 0, 1), cos = 1/2, angolo π/3.")

check("angolo testa-coda", sp.acos(dot(col(-1, 1, 0), col(0, -1, 1)) / 2) == 2 * pi / 3)
V(S, "ort-trap-angolo-interno", "trappola", "Angolo interno di un triangolo: lati uscenti dallo stesso vertice",
  "Per l'angolo in A si usano B − A e C − A (entrambi uscenti da A). Prendendo due lati «testa-coda», come B − A e C − B, si trova il supplementare: "
  "nel triangolo e<sub>1</sub>, e<sub>2</sub>, e<sub>3</sub> esce 2π/3 = 120° invece di 60° (errore di un tutor 2024/25; il triangolo è equilatero).",
  [42], 2, ["angoli", "tutorato"])

check("ortogonali", dot(col(1, 1, -1), col(2, 0, 2)) == 0)
V(S, "ort-complemento", "definizione", "Complemento ortogonale",
  "U<sup>⊥</sup> = {v | g(v, u) = 0 per ogni u ∈ U}: basta imporre l'ortogonalità ai <b>generatori</b> di U (un sistema omogeneo). "
  "Con g definito positivo: V = U ⊕ U<sup>⊥</sup>, dim U<sup>⊥</sup> = n − dim U, (U<sup>⊥</sup>)<sup>⊥</sup> = U.",
  [43], 3, ["complemento ortogonale"],
  formula="dim U<sup>⊥</sup> = dim V − dim U",
  esempio="U = Span((1, 1, −1)) in ℝ<sup>3</sup>: U<sup>⊥</sup> = {x + y − z = 0}, di dimensione 2; (2, 0, 2) ci sta (2 + 0 − 2 = 0).")

check("proiezione su vettore", (dot(col(3, 4), col(1, 0)) / dot(col(1, 0), col(1, 0))) * col(1, 0) == col(3, 0)
      and (dot(col(1, 2, 3), col(1, 1, 1)) / 3) * col(1, 1, 1) == col(2, 2, 2))
V(S, "ort-proiezione-vettore", "formula", "Proiezione su un vettore",
  "La componente di v lungo u ≠ 0. Al denominatore c'è ‖u‖<sup>2</sup> = g(u, u), non ‖u‖. v − pr<sub>u</sub>(v) è ortogonale a u.",
  [43], 3, ["proiezione"],
  formula="pr<sub>u</sub>(v) = ( g(v, u) / g(u, u) ) · u",
  esempio="pr<sub>(1, 1, 1)</sub>(1, 2, 3) = (6/3)(1, 1, 1) = (2, 2, 2); resto (−1, 0, 1) ⊥ (1, 1, 1).")

V(S, "ort-trap-norma-quadrato", "trappola", "Si divide per ‖u‖², non per ‖u‖",
  "Nella proiezione il denominatore è g(u, u) = ‖u‖<sup>2</sup>. Errore di un tutor (2024/25): «distanza 1» invece di √2/2, per una proiezione senza dividere per la norma al quadrato. "
  "Controllo: v − pr(v) deve essere ortogonale a u.",
  [43], 3, ["proiezione", "tutorato"])

GS = gram_schmidt([col(1, 1, 0), col(0, 1, 1), col(1, 0, 1)])
check("Gram-Schmidt", GS == [col(1, 1, 0), col(-sp.Rational(1, 2), sp.Rational(1, 2), 1), col(sp.Rational(2, 3), -sp.Rational(2, 3), sp.Rational(2, 3))])
V(S, "ort-gram-schmidt", "metodo", "Gram-Schmidt",
  "Da una base v<sub>1</sub>, …, v<sub>k</sub> si costruisce una base ortogonale dello stesso Span sottraendo a ogni vettore le proiezioni sui precedenti <b>già ortogonalizzati</b>; "
  "poi, se serve, si normalizza. Moltiplicare un w<sub>i</sub> per una costante (per togliere le frazioni) non cambia nulla.",
  [44], 3, ["Gram-Schmidt"],
  formula="w<sub>1</sub> = v<sub>1</sub>,  w<sub>k</sub> = v<sub>k</sub> − Σ<sub>i&lt;k</sub> ( g(v<sub>k</sub>, w<sub>i</sub>) / g(w<sub>i</sub>, w<sub>i</sub>) ) w<sub>i</sub>",
  esempio="(1, 1, 0), (0, 1, 1), (1, 0, 1) ⟶ w<sub>1</sub> = (1, 1, 0), w<sub>2</sub> = (0, 1, 1) − ½(1, 1, 0) = (−1/2, 1/2, 1), "
  "w<sub>3</sub> = (1, 0, 1) − ½w<sub>1</sub> − ⅓w<sub>2</sub> = (2/3, −2/3, 2/3).")

S3 = Mx("2 1 0; 1 2 1; 0 1 2")
GS3 = gram_schmidt([col(1, 0, 0), col(0, 1, 0), col(0, 0, 1)], S3)
check("GS con g_S", GS3 == [col(1, 0, 0), col(-sp.Rational(1, 2), 1, 0), col(sp.Rational(1, 3), -sp.Rational(2, 3), 1)]
      and pr(S3, col(0, 0, 1), GS3[:2]) == col(-sp.Rational(1, 3), sp.Rational(2, 3), 0))
V(S, "ort-trap-gs-prodotto", "trappola", "Gram-Schmidt con il prodotto giusto",
  "Se il testo dà g<sub>S</sub>, tutte le proiezioni si fanno con g<sub>S</sub>: la base canonica non è ortogonale. "
  "Con S = ( 2 1 0 ; 1 2 1 ; 0 1 2 ), da e<sub>1</sub>, e<sub>2</sub>, e<sub>3</sub> si ottiene (1, 0, 0), (−1/2, 1, 0), (1/3, −2/3, 1). "
  "Errori dei tutor: usare un vettore originale v<sub>i</sub> al posto del w<sub>i</sub> già ortogonalizzato (simulazione 2025/26).",
  [44, 56], 2, ["Gram-Schmidt", "tutorato"])

U1, U2 = col(1, 1, 0), col(0, 1, 1)
w1, w2 = gram_schmidt([U1, U2])
p = pr(sp.eye(3), col(1, 1, 1), [w1, w2])
check("proiezione su U", p == col(sp.Rational(2, 3), sp.Rational(4, 3), sp.Rational(2, 3)) and norm(col(1, 1, 1) - p) == 1 / sqrt(3)
      and dot(col(1, 1, 1) - p, U1) == 0 and dot(col(1, 1, 1) - p, U2) == 0)
V(S, "ort-proiezione-sottospazio", "formula", "Proiezione ortogonale su un sottospazio",
  "Con una base <b>ortogonale</b> w<sub>1</sub>, …, w<sub>k</sub> di U si sommano le proiezioni sui singoli vettori. Con una base non ortogonale prima Gram-Schmidt, "
  "oppure si risolve il sistema «v − p ⊥ generatori di U». pr<sub>U</sub>(v) è il punto di U più vicino a v e d(v, U) = ‖v − pr<sub>U</sub>(v)‖.",
  [43, 44], 3, ["proiezione"],
  formula="pr<sub>U</sub>(v) = Σ ( g(v, w<sub>i</sub>) / g(w<sub>i</sub>, w<sub>i</sub>) ) w<sub>i</sub>  ·  d(v, U) = ‖v − pr<sub>U</sub>(v)‖",
  esempio="v = (1, 1, 1), U = Span((1, 1, 0), (0, 1, 1)): base ortogonale (1, 1, 0), (−1/2, 1/2, 1); pr<sub>U</sub>(v) = (2/3, 4/3, 2/3), d(v, U) = 1/√3.")

V(S, "ort-trap-base-non-ortogonale", "trappola", "La somma delle proiezioni vale solo con base ortogonale",
  "Con U = Span((1, 1, 0), (0, 1, 1)), sommando le proiezioni sui due generatori (non ortogonali) si ottiene (1, 2, 1), che non è pr<sub>U</sub>(1, 1, 1) = (2/3, 4/3, 2/3): "
  "infatti (1, 1, 1) − (1, 2, 1) = (0, −1, 0) non è ortogonale a U.",
  [43, 44], 3, ["proiezione", "quiz"])
check("somma proiezioni non ortogonali", pr(sp.eye(3), col(1, 1, 1), [U1]) + pr(sp.eye(3), col(1, 1, 1), [U2]) == col(1, 2, 1))

V(S, "ort-ortonormale", "definizione", "Basi ortonormali",
  "Una base è ortogonale se i vettori sono a due a due ortogonali, ortonormale se in più hanno norma 1. Vettori non nulli a due a due ortogonali sono indipendenti. "
  "In una base ortonormale le coordinate sono i prodotti scalari: v = Σ g(v, u<sub>i</sub>)u<sub>i</sub>.",
  [44], 2, ["Gram-Schmidt"],
  formula="[v]<sub>B</sub> = ( g(v, u<sub>1</sub>), …, g(v, u<sub>n</sub>) )  (B ortonormale)")

A_ = Mx("1 0; 1 1; 1 2")
b_ = col(1, 2, 2)
x0 = (A_.T * A_).solve(A_.T * b_)
check("minimi quadrati", A_.T * A_ == Mx("3 3; 3 5") and x0 == col(sp.Rational(7, 6), sp.Rational(1, 2)) and A_.T * (b_ - A_ * x0) == sp.zeros(2, 1))
V(S, "ort-minimi-quadrati", "metodo", "Minimi quadrati",
  "Se Ax = b non ha soluzioni si cerca x<sub>0</sub> che rende minimo ‖Ax − b‖: Ax<sub>0</sub> = pr<sub>Im A</sub>(b). Si risolvono le <b>equazioni normali</b> "
  "(sempre compatibili). Se le colonne di A sono indipendenti la soluzione è unica, x<sub>0</sub> = (ᵗAA)<sup>−1</sup>ᵗAb. Controllo: ᵗA(b − Ax<sub>0</sub>) = 0. "
  "Mai uscito negli appelli 2024-2026.",
  [45], 0, ["minimi quadrati"],
  formula="ᵗA A x<sub>0</sub> = ᵗA b",
  esempio="Retta y = a + ct per (0, 1), (1, 2), (2, 2): A = ( 1 0 ; 1 1 ; 1 2 ), b = (1, 2, 2), ᵗAA = ( 3 3 ; 3 5 ), ᵗAb = (5, 6): y = 7/6 + t/2.")

Sg = Mx("2 1 0; 1 2 0; 0 0 1")
check("ortogonale con g_S vs euclideo", g(Sg, col(1, -1, 0), col(1, 1, 0)) == 0 and dot(col(1, -1, 0), col(1, 1, 0)) == 0
      and g(Sg, col(1, 0, 0), col(1, -2, 0)) == 0 and dot(col(1, 0, 0), col(1, -2, 0)) != 0)
V(S, "ort-trap-prodotto-giusto", "trappola", "Ortogonale rispetto a quale prodotto?",
  "Con g<sub>S</sub> l'ortogonalità cambia: con S = ( 2 1 0 ; 1 2 0 ; 0 0 1 ), (1, 0, 0) e (1, −2, 0) sono ortogonali per g<sub>S</sub> (2 − 2 = 0) ma non per il prodotto euclideo. "
  "Complementi ortogonali, proiezioni, norme e angoli si calcolano sempre con il prodotto dato dal testo.",
  [42, 43], 3, ["prodotto scalare", "quiz"])

# ===================== 14. ISOMETRIE E MATRICI ORTOGONALI =====================
S = sezione("isometrie", "Rotazioni, riflessioni, isometrie e matrici ortogonali", "↻", [46, 47])

th = sp.symbols("theta", real=True)
Rot = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
Rif = sp.Matrix([[sp.cos(th), sp.sin(th)], [sp.sin(th), -sp.cos(th)]])
check("Rot e Rif", sp.simplify(Rot.det()) == 1 and sp.simplify(Rif.det()) == -1 and sp.simplify(Rif * Rif) == sp.eye(2)
      and sp.simplify(Rif * sp.Matrix([sp.cos(th / 2), sp.sin(th / 2)]) - sp.Matrix([sp.cos(th / 2), sp.sin(th / 2)])) == sp.zeros(2, 1))
V(S, "iso-rotazioni", "formula", "Rotazioni e riflessioni del piano",
  "Rot<sub>ϑ</sub> ruota di ϑ in senso antiorario (det 1). Rif<sub>ϑ</sub> è la riflessione rispetto alla retta che forma un angolo <b>ϑ/2</b> con l'asse x (det −1, Rif<sup>2</sup> = I).",
  [46], 2, ["rotazioni"],
  formula="Rot<sub>ϑ</sub> = ( cos ϑ −sen ϑ ; sen ϑ cos ϑ )  ·  Rif<sub>ϑ</sub> = ( cos ϑ sen ϑ ; sen ϑ −cos ϑ )",
  esempio="Rot<sub>π/2</sub> = ( 0 −1 ; 1 0 ); Rif<sub>π/2</sub> = ( 0 1 ; 1 0 ) scambia le coordinate: riflessione rispetto a y = x (angolo π/4).")

check("composizioni", sp.simplify(Rot * Rot.subs(th, sp.Symbol("phi", real=True)) - Rot.subs(th, th + sp.Symbol("phi", real=True))) == sp.zeros(2))
V(S, "iso-composizione", "formula", "Comporre rotazioni e riflessioni",
  "Rot<sub>α</sub>Rot<sub>β</sub> = Rot<sub>α+β</sub>; Rot<sub>ϑ</sub><sup>−1</sup> = Rot<sub>−ϑ</sub> = ᵗRot<sub>ϑ</sub>; il prodotto di due riflessioni è una rotazione, "
  "rotazione per riflessione è una riflessione. Gli autovalori di Rif sono 1 (la retta) e −1 (la perpendicolare).",
  [46], 1, ["rotazioni"])

V(S, "iso-trap-angolo-meta", "trappola", "Rif_ϑ riflette rispetto alla retta di angolo ϑ/2",
  "Rif<sub>ϑ</sub> non è la riflessione rispetto alla retta di angolo ϑ: ( 0 1 ; 1 0 ) = Rif<sub>π/2</sub> riflette rispetto a y = x, cioè l'angolo π/4. "
  "E Rot<sub>ϑ</sub> non ha autovalori reali se ϑ non è multiplo di π.",
  [46], 1, ["rotazioni"])

O = Mx("3/5 -4/5; 4/5 3/5")
check("matrice ortogonale", O.T * O == sp.eye(2) and O.det() == 1 and O.inv() == O.T)
V(S, "iso-ortogonale", "definizione", "Matrici ortogonali",
  "A ∈ M(n, ℝ) è ortogonale se ᵗAA = I, cioè A<sup>−1</sup> = ᵗA ⟺ le colonne (e le righe) sono una base ortonormale. "
  "det A = ±1. Formano il gruppo O(n): il prodotto di ortogonali è ortogonale. In dimensione 2 sono esattamente le Rot e le Rif.",
  [47], 2, ["ortogonali"],
  formula="ᵗAA = I  ·  det A = ±1",
  esempio="( 3/5 −4/5 ; 4/5 3/5 ): colonne di norma 1 e ortogonali (−12/25 + 12/25 = 0): è Rot<sub>ϑ</sub> con cos ϑ = 3/5.")

V(S, "iso-isometria", "definizione", "Isometrie",
  "f : V → W lineare è un'isometria se conserva il prodotto scalare: g′(f(v), f(w)) = g(v, w); conserva norme, distanze e angoli ed è iniettiva. "
  "In matrici (basi qualsiasi, Gram S e S′): ᵗAS′A = S. Con prodotti euclidei e basi ortonormali: A ortogonale. "
  "In ℝ<sup>3</sup> le isometrie con det 1 sono rotazioni attorno a un asse, quelle con det −1 antirotazioni.",
  [47], 1, ["isometrie"],
  formula="ᵗA S′ A = S")

check("O(2) non sottospazio", (sp.eye(2) + sp.eye(2)).T * (sp.eye(2) + sp.eye(2)) != sp.eye(2) and not (sp.zeros(2).T * sp.zeros(2) == sp.eye(2)))
V(S, "iso-trap-sottospazio", "trappola", "O(n) è un gruppo, non un sottospazio",
  "Le matrici ortogonali non formano un sottospazio di M(n): la matrice nulla non è ortogonale e I + I = 2I non lo è (ᵗ(2I)(2I) = 4I). "
  "Appello di luglio 2024. Nemmeno le matrici con det 1 sono un sottospazio.",
  [47], 1, ["ortogonali", "quiz"])

check("colonne ortogonali non normalizzate", Mx("1 1; 1 -1").T * Mx("1 1; 1 -1") == 2 * sp.eye(2))
V(S, "iso-trap-normalizzare", "trappola", "Colonne ortogonali non bastano: servono di norma 1",
  "( 1 1 ; 1 −1 ) ha colonne ortogonali ma ᵗAA = 2I: non è ortogonale. Lo diventa dividendo per √2. "
  "Nel teorema spettrale la M deve avere colonne <b>ortonormali</b>: si normalizzano gli autovettori.",
  [47], 2, ["ortogonali"])

V(S, "iso-autovalori", "teorema", "Autovalori di un'isometria",
  "Se λ è autovalore reale di una matrice ortogonale, |λ| = 1 (‖Av‖ = ‖v‖), quindi λ = ±1. "
  "Una rotazione di ℝ<sup>3</sup> diversa dall'identità ha l'autovalore 1 con autospazio di dimensione 1: l'asse.",
  [47], 0, ["isometrie"])

# ===================== 15. PRODOTTO VETTORIALE =====================
S = sezione("prodotto-vettoriale", "Prodotto vettoriale", "×", [48, 49, 57])

check("prodotto vettoriale", cross(col(1, 1, 0), col(2, 0, 1)) == col(1, -1, -2) and dot(col(1, -1, -2), col(1, 1, 0)) == 0 and dot(col(1, -1, -2), col(2, 0, 1)) == 0)
V(S, "pv-formula", "formula", "Prodotto vettoriale in ℝ³",
  "Si ricorda come determinante «formale» con e<sub>1</sub>, e<sub>2</sub>, e<sub>3</sub> nella prima riga. Il risultato è <b>perpendicolare</b> a v e a w. "
  "Controllo veloce: prodotto scalare con v e con w uguale a 0.",
  [48], 3, ["prodotto vettoriale"],
  formula="v × w = (v<sub>2</sub>w<sub>3</sub> − v<sub>3</sub>w<sub>2</sub>, v<sub>3</sub>w<sub>1</sub> − v<sub>1</sub>w<sub>3</sub>, v<sub>1</sub>w<sub>2</sub> − v<sub>2</sub>w<sub>1</sub>)",
  esempio="(1, 1, 0) × (2, 0, 1) = (1·1 − 0·0, 0·2 − 1·1, 1·0 − 1·2) = (1, −1, −2).")

check("antisimmetria", cross(col(1, 0, 0), col(0, 1, 0)) == col(0, 0, 1) and cross(col(0, 1, 0), col(1, 0, 0)) == col(0, 0, -1)
      and cross(cross(col(1, 0, 0), col(1, 0, 0)), col(0, 1, 0)) != cross(col(1, 0, 0), cross(col(1, 0, 0), col(0, 1, 0))))
V(S, "pv-proprieta", "teorema", "Proprietà",
  "Bilineare; <b>antisimmetrico</b>: w × v = −(v × w), quindi v × v = 0; <b>non è associativo</b>. v × w = 0 ⟺ v, w dipendenti (paralleli). "
  "e<sub>1</sub> × e<sub>2</sub> = e<sub>3</sub>, e<sub>2</sub> × e<sub>3</sub> = e<sub>1</sub>, e<sub>3</sub> × e<sub>1</sub> = e<sub>2</sub> (regola della mano destra).",
  [48, 49], 2, ["prodotto vettoriale"],
  esempio="(e<sub>1</sub> × e<sub>1</sub>) × e<sub>2</sub> = 0, ma e<sub>1</sub> × (e<sub>1</sub> × e<sub>2</sub>) = e<sub>1</sub> × e<sub>3</sub> = −e<sub>2</sub>.")

V(S, "pv-trap-ordine", "trappola", "v × w ≠ w × v; esiste solo in ℝ³",
  "Scambiando i fattori cambia il segno (conta per l'orientazione, non per la retta normale). Non è associativo. "
  "Il prodotto vettoriale è definito solo in ℝ<sup>3</sup>; non va confuso con il prodotto scalare (che dà un numero).",
  [48, 49], 2, ["prodotto vettoriale", "quiz"])

check("segno seconda componente", cross(col(1, 1, 0), col(2, 0, 1))[1] == 0 * 2 - 1 * 1 and cross(col(1, 1, 0), col(2, 0, 1))[1] != 1 * 1 - 0 * 2)
V(S, "pv-trap-componente", "trappola", "La seconda componente ha il segno meno",
  "Nel determinante formale la componente lungo e<sub>2</sub> prende il segno −: è v<sub>3</sub>w<sub>1</sub> − v<sub>1</sub>w<sub>3</sub>. "
  "Per (1, 1, 0) × (2, 0, 1) vale 0·2 − 1·1 = −1, non +1. Controllo sempre: il risultato deve essere ortogonale a entrambi i fattori.",
  [48], 2, ["prodotto vettoriale"])

v_, w_ = col(1, 1, -1), col(1, -1, -1)
check("area 2√2", cross(v_, w_) == col(-2, 0, -2) and norm(cross(v_, w_)) == 2 * sqrt(2)
      and norm(cross(v_, w_)) ** 2 == norm(v_) ** 2 * norm(w_) ** 2 - dot(v_, w_) ** 2)
V(S, "pv-area", "formula", "Norma, area e identità di Lagrange",
  "‖v × w‖ = ‖v‖‖w‖ sen ϑ = area del parallelogramma di lati v e w; il triangolo ha area metà. Identità di Lagrange per i conti senza seno.",
  [49], 1, ["prodotto vettoriale", "area"],
  formula="‖v × w‖<sup>2</sup> = ‖v‖<sup>2</sup>‖w‖<sup>2</sup> − ⟨v, w⟩<sup>2</sup>  ·  area triangolo = ½‖v × w‖",
  esempio="v = (1, 1, −1), w = (1, −1, −1): v × w = (−2, 0, −2), area 2√2; Lagrange: 3 · 3 − 1<sup>2</sup> = 8 = (2√2)<sup>2</sup>.")

tri = cross(col(-1, 2, 0), col(-1, 0, 3))
check("area triangolo 7/2", tri == col(6, 3, 2) and norm(tri) / 2 == sp.Rational(7, 2))
V(S, "pv-area-triangolo", "esempio", "Area di un triangolo nello spazio",
  "Con vertici A, B, C: area = ½‖(B − A) × (C − A)‖. Il vettore trovato è anche normale al piano del triangolo.",
  [49, 57], 1, ["area"],
  esempio="A = (1, 0, 0), B = (0, 2, 0), C = (0, 0, 3): (−1, 2, 0) × (−1, 0, 3) = (6, 3, 2), norma 7: area 7/2, piano 6x + 3y + 2z = 6.")

V(S, "pv-trap-area", "trappola", "Area: norma del prodotto vettoriale, non prodotto delle norme",
  "‖v‖·‖w‖ è l'area solo se v ⊥ w. Nel triangolo serve il ½. Un tutor (2024/25) ottiene √(12 − 2√3) per un'area che vale 2√2: "
  "si ricontrolla con Lagrange.",
  [49], 1, ["area", "tutorato"])

check("misto", Mx("1 0 0; 1 2 0; 0 0 3").det() == dot(cross(col(1, 0, 0), col(1, 2, 0)), col(0, 0, 3)))
V(S, "pv-misto", "formula", "Prodotto misto e volume",
  "⟨u × v, w⟩ = det(u | v | w): in valore assoluto è il volume del parallelepipedo. È 0 ⟺ u, v, w sono complanari (dipendenti). "
  "Serve per le rette sghembe (numeratore della distanza).",
  [49, 53], 1, ["prodotto vettoriale"],
  formula="⟨u × v, w⟩ = det(u | v | w)")

V(S, "pv-usi", "tabella", "A cosa serve in geometria",
  tab(["Problema", "Uso di ×"], [["normale al piano per P con giacitura Span(v, w)", "n = v × w"], ["direzione della retta π<sub>1</sub> ∩ π<sub>2</sub>", "n<sub>1</sub> × n<sub>2</sub>"],
                                 ["distanza punto-retta", "‖v × (P − P<sub>0</sub>)‖ / ‖v‖"], ["distanza tra rette sghembe", "|⟨P<sub>2</sub> − P<sub>1</sub>, v<sub>1</sub> × v<sub>2</sub>⟩| / ‖v<sub>1</sub> × v<sub>2</sub>‖"],
                                 ["rette parallele?", "v<sub>1</sub> × v<sub>2</sub> = 0"]]),
  [48, 53, 57], 3, ["prodotto vettoriale", "geometria"])
