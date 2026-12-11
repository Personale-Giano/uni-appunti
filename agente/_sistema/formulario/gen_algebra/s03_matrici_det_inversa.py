from comune import *

# ===================== 5. MATRICI, PRODOTTO, RANGO =====================
S = sezione("matrici", "Matrici, prodotto e rango", "▦", [8, 11, 12, 16])

A = Mx("1 2; 3 4")
B = Mx("0 1; 1 0")
check("prodotto righe per colonne", A * B == Mx("2 1; 4 3") and B * A == Mx("3 4; 1 2") and Mx("1 0 -1; 2 1 3") * col(2, 1, 1) == col(1, 8))
V(S, "mat-prodotto", "formula", "Prodotto righe per colonne",
  "Si moltiplica A (m × n) per B (n × p) solo se le colonne di A sono tante quante le righe di B; il risultato è m × p. "
  "L'entrata (i, j) è la riga i di A per la colonna j di B. Ax è la combinazione delle colonne di A con coefficienti le entrate di x.",
  [12], 3, ["prodotto"],
  formula="(AB)<sub>ij</sub> = Σ<sub>k</sub> a<sub>ik</sub>b<sub>kj</sub>  ·  (m × n)(n × p) = m × p",
  esempio="( 1 0 −1 ; 2 1 3 ) · ᵗ(2, 1, 1) = ᵗ(2 − 1, 4 + 1 + 3) = ᵗ(1, 8).")

check("non commutativo", A * B != B * A and Mx("0 1; 0 0") ** 2 == sp.zeros(2) and Mx("1 0; 0 0") * Mx("0 0; 0 1") == sp.zeros(2))
V(S, "mat-trap-commutativo", "trappola", "AB ≠ BA, e AB = 0 non vuol dire A = 0",
  "Il prodotto di matrici <b>non è commutativo</b>: con A = ( 1 2 ; 3 4 ) e B = ( 0 1 ; 1 0 ), AB = ( 2 1 ; 4 3 ) (scambia le colonne) ma BA = ( 3 4 ; 1 2 ) (scambia le righe). "
  "Non vale la legge di annullamento: ( 0 1 ; 0 0 )<sup>2</sup> = 0. Quindi (A + B)<sup>2</sup> = A<sup>2</sup> + AB + BA + B<sup>2</sup>, non A<sup>2</sup> + 2AB + B<sup>2</sup>, "
  "e da AB = AC non si può semplificare A (salvo A invertibile).",
  [12], 3, ["prodotto", "quiz"])

V(S, "mat-proprieta", "formula", "Proprietà del prodotto e della trasposta",
  "Associativo, distributivo, I<sub>m</sub>A = A = AI<sub>n</sub>. La trasposta (righe ↔ colonne) inverte l'ordine dei prodotti. "
  "Una matrice è simmetrica se ᵗA = A; ᵗAA e AᵗA sono sempre simmetriche.",
  [11, 12], 2, ["prodotto", "trasposta"],
  formula="ᵗ(AB) = ᵗB ᵗA  ·  (AB)<sup>−1</sup> = B<sup>−1</sup>A<sup>−1</sup>  ·  ᵗ(ᵗA) = A")

C_ = Mx("1 2; 3 4")
D_ = Mx("0 1; 1 1")
check("traccia", (C_ * D_).trace() == (D_ * C_).trace() == 9 and C_.trace() * D_.trace() == 5
      and (Mx("1 2 0; -1 3 1") * Mx("1 2 0; -1 3 1").T).trace() == 1 + 4 + 1 + 9 + 1)
V(S, "mat-traccia", "formula", "Traccia",
  "tr A = somma della diagonale (solo per quadrate). È lineare e tr(AB) = tr(BA) anche se AB ≠ BA. "
  "tr(AᵗA) = somma dei quadrati di <b>tutte</b> le entrate. Matrici simili hanno la stessa traccia (= somma degli autovalori).",
  [12], 3, ["traccia", "quiz"],
  formula="tr(A + B) = tr A + tr B  ·  tr(λA) = λ tr A  ·  tr(AB) = tr(BA)",
  esempio="A = ( 1 2 0 ; −1 3 1 ): tr(AᵗA) = 1 + 4 + 0 + 1 + 9 + 1 = 16.")

V(S, "mat-trap-traccia", "trappola", "tr(AB) ≠ tr A · tr B",
  "La traccia è lineare ma <b>non moltiplicativa</b>: con ( 1 2 ; 3 4 ) e ( 0 1 ; 1 1 ), tr(AB) = 9 mentre tr A · tr B = 5 · 1 = 5. "
  "Il prodotto di matrici esce in tutti e 15 gli appelli, quasi sempre come «calcola la traccia di …»: si calcola solo la diagonale del prodotto, senza fare tutto.",
  [12], 3, ["traccia", "quiz"])

V(S, "mat-trap-dimensioni", "trappola", "Prima di moltiplicare, controllare le dimensioni",
  "(2 × 3)(2 × 3) non si può fare; (3 × 2)(2 × 3) dà una 3 × 3, (2 × 3)(3 × 2) una 2 × 2. Un vettore di ℝ<sup>n</sup> si scrive <b>in colonna</b> (n × 1), "
  "quindi ᵗvw è un numero e vᵗw una matrice n × n. Determinante, traccia e potenze esistono solo per matrici quadrate.",
  [12], 2, ["prodotto"])

E1 = Mx("1 0; 0 1")
check("rango esempi", rk(Mx("1 2 3; 2 4 6; 1 0 1")) == 2 and rk(Mx("1 2; 2 4")) == 1 and rk(Mx("1 2 3; 4 5 6; 7 8 9")) == 2)
V(S, "mat-rango", "definizione", "Rango",
  "rk(A) = numero di pivot dopo la riduzione a scalini = numero massimo di colonne indipendenti = numero massimo di righe indipendenti "
  "(rango per righe = rango per colonne) = dim Im L<sub>A</sub>. rk(A) ≤ min(m, n). Una quadrata n × n ha rango n ⟺ det ≠ 0 ⟺ è invertibile.",
  [11, 19], 3, ["rango"],
  formula="rk(A) = n° pivot = dim Span(colonne) = dim Span(righe)",
  esempio="( 1 2 3 ; 2 4 6 ; 1 0 1 ): la seconda riga è il doppio della prima, la terza no: rango 2.")

V(S, "mat-scalini", "metodo", "Mosse di Gauss e forma a scalini",
  "Tre mosse per righe: scambiare due righe; moltiplicare una riga per λ ≠ 0; sommare a una riga un multiplo di un'altra. "
  "Non cambiano rango né soluzioni del sistema. A scalini: ogni riga inizia (pivot) più a destra della precedente, le righe nulle in fondo. "
  "A scalini <b>ridotta</b>: pivot 1 e zeri sopra e sotto ogni pivot.",
  [16], 3, ["Gauss"])

V(S, "mat-trap-righe-colonne", "trappola", "Mosse per righe e per colonne: non mescolarle",
  "Per il <b>solo rango</b> si possono usare anche le mosse per colonne (rango per righe = rango per colonne). "
  "Se però servono le <b>soluzioni</b> del sistema, una base dello Span delle colonne o il nucleo, si usano solo mosse per righe: "
  "le mosse per colonne cambiano le incognite. E nella matrice completa (A | b) mai mosse per colonne che coinvolgono b.",
  [11, 16], 2, ["Gauss", "rango"])

Mk = Mx("1 1 k; 1 k 1; k 1 1")
check("rango con parametro", sp.factor(Mk.det()) == -(k - 1) ** 2 * (k + 2) and rk(Mk.subs(k, 1)) == 1 and rk(Mk.subs(k, -2)) == 2 and rk(Mk.subs(k, 0)) == 3)
V(S, "mat-rango-parametro", "esempio", "Rango con un parametro",
  "Con una quadrata: det(A) = 0 dà i valori critici; fuori da questi il rango è massimo, nei valori critici si sostituisce e si riduce. "
  "Con una non quadrata: si riduce a scalini senza dividere per espressioni che possono annullarsi, oppure si usano i minori.",
  [18, 28], 3, ["rango", "parametro"],
  esempio="A = ( 1 1 k ; 1 k 1 ; k 1 1 ): det A = −(k − 1)<sup>2</sup>(k + 2). Per k ≠ 1, −2 rango 3; k = 1: tre righe uguali, rango 1; k = −2: rango 2.")

M4 = Mx("1 2 3 4; 5 6 7 8; 9 10 11 12; 13 14 15 16")
check("rango 1..16", rk(M4) == 2 and rk(Mx("1 2 3; 4 5 6; 7 8 9")) == 2)
V(S, "mat-trap-progressioni", "trappola", "Righe in progressione aritmetica: rango 2",
  "Matrici come ( 1 2 3 ; 4 5 6 ; 7 8 9 ) o quella con 1, …, 16 hanno rango <b>2</b> (det = 0): R<sub>3</sub> − R<sub>2</sub> = R<sub>2</sub> − R<sub>1</sub>. "
  "Lo stesso con entrate 10i + j. Riconoscerle subito fa risparmiare un determinante (crocetta frequente). "
  "Errore di un tutor sul foglio 2 (es. 8): rango 4 invece di 3, per un pivot letto male.",
  [11, 30], 2, ["rango", "quiz", "tutorato"])

V(S, "mat-speciali", "definizione", "Matrici speciali",
  "<b>Diagonale</b>: zeri fuori dalla diagonale. <b>Triangolare superiore</b>: zeri sotto la diagonale. <b>Simmetrica</b>: ᵗA = A. "
  "<b>Antisimmetrica</b>: ᵗA = −A (diagonale nulla). <b>Identità</b> I<sub>n</sub>. <b>Invertibile</b>: esiste A<sup>−1</sup> con AA<sup>−1</sup> = A<sup>−1</sup>A = I. "
  "<b>Ortogonale</b>: ᵗAA = I. <b>Hermitiana</b> (complessa): ᵗA = Ā.",
  [8, 15, 47], 2, ["definizioni"])

check("potenze diagonali", Mx("2 0; 0 -1") ** 5 == Mx("32 0; 0 -1") and Mx("1 1; 0 1") ** 7 == Mx("1 7; 0 1"))
V(S, "mat-potenze", "esempio", "Potenze di matrici",
  "Diagonali: si elevano le entrate. ( 1 1 ; 0 1 )<sup>n</sup> = ( 1 n ; 0 1 ) (si vede calcolando le prime e poi per induzione). "
  "In generale, se A è diagonalizzabile, A<sup>n</sup> = PD<sup>n</sup>P<sup>−1</sup>.",
  [12, 32], 1, ["potenze"],
  esempio="( 2 0 ; 0 −1 )<sup>5</sup> = ( 32 0 ; 0 −1 ); ( 1 1 ; 0 1 )<sup>7</sup> = ( 1 7 ; 0 1 ).")

V(S, "mat-somma-scalare", "definizione", "M(m, n, 𝕂) come spazio vettoriale",
  "Somma e prodotto per scalare entrata per entrata; dim M(m, n) = mn con la base E<sub>ij</sub>. "
  "Un prodotto AB richiede dimensioni compatibili, la somma A + B dimensioni uguali.",
  [8], 1, ["matrici"])

# ===================== 6. DETERMINANTE =====================
S = sezione("determinante", "Determinante", "det", [13, 14, 15, 30])

check("det 2x2", Mx("1 2; 3 4").det() == -2)
V(S, "det-2x2", "formula", "Determinante 2 × 2",
  "Diagonale principale meno diagonale secondaria. det A ≠ 0 ⟺ le colonne sono una base ⟺ A invertibile.",
  [13], 3, ["determinante"],
  formula="det ( a b ; c d ) = ad − bc",
  esempio="det ( 1 2 ; 3 4 ) = 4 − 6 = −2.")

check("Sarrus", Mx("1 2 1; 2 1 2; -1 0 1").det() == -6)
V(S, "det-sarrus", "formula", "Sarrus (solo 3 × 3)",
  "Si ricopiano le prime due colonne a destra: tre diagonali verso il basso con il +, tre verso l'alto con il −. <b>Vale solo per le 3 × 3.</b>",
  [13], 3, ["determinante"],
  formula="det = a<sub>11</sub>a<sub>22</sub>a<sub>33</sub> + a<sub>12</sub>a<sub>23</sub>a<sub>31</sub> + a<sub>13</sub>a<sub>21</sub>a<sub>32</sub> − a<sub>13</sub>a<sub>22</sub>a<sub>31</sub> − a<sub>11</sub>a<sub>23</sub>a<sub>32</sub> − a<sub>12</sub>a<sub>21</sub>a<sub>33</sub>",
  esempio="( 1 2 1 ; 2 1 2 ; −1 0 1 ): (1 − 4 + 0) − (−1 + 0 + 4) = −3 − 3 = −6.")

check("Laplace", Mx("1 3 7; 1 5 5; 1 4 10").det() == 8 and 1 * (50 - 20) - 3 * (10 - 5) + 7 * (4 - 5) == 8)
V(S, "det-laplace", "teorema", "Sviluppo di Laplace",
  "Si sviluppa lungo una riga o una colonna qualsiasi (meglio quella con più zeri): ogni entrata per il suo cofattore. "
  "C<sub>ij</sub> è la sottomatrice senza riga i e colonna j; i segni (−1)<sup>i+j</sup> formano una scacchiera che parte da + in alto a sinistra.",
  [13], 3, ["determinante"],
  formula="det A = Σ<sub>j</sub> (−1)<sup>i+j</sup> a<sub>ij</sub> det C<sub>ij</sub>  ·  cof<sub>ij</sub> = (−1)<sup>i+j</sup> det C<sub>ij</sub>",
  esempio="( 1 3 7 ; 1 5 5 ; 1 4 10 ) lungo la prima riga: 1·(50 − 20) − 3·(10 − 5) + 7·(4 − 5) = 30 − 15 − 7 = 8.")

V(S, "det-mosse", "tabella", "Come le mosse di Gauss cambiano il determinante",
  tab(["Mossa", "Effetto su det"], [["scambio di due righe (o colonne)", "cambia segno"], ["riga moltiplicata per λ", "det moltiplicato per λ"],
                                    ["riga + λ · altra riga", "invariato"], ["matrice triangolare", "prodotto della diagonale"]])
  + "Strategia: si riduce a triangolare tenendo conto degli scambi e dei fattori, poi si moltiplica la diagonale.",
  [14], 3, ["determinante", "Gauss"])

G0 = Mx("0 1 2; 1 0 3; 2 1 0")
G1 = Mx("1 0 3; 0 1 2; 2 1 0")
G2 = G1.copy(); G2[2, :] = G2[2, :] - 2 * G2[0, :]; G2[2, :] = G2[2, :] - G2[1, :]
check("det Gauss", G0.det() == 8 and G2 == Mx("1 0 3; 0 1 2; 0 0 -8") and G2.det() == -8)
V(S, "det-trap-gauss", "trappola", "Gauss non conserva il determinante",
  "Dopo una riduzione a scalini il determinante è quello della matrice ridotta <b>corretto</b> per gli scambi (segno) e per le righe moltiplicate per λ (si divide per λ). "
  "( 0 1 2 ; 1 0 3 ; 2 1 0 ): scambio R<sub>1</sub> ↔ R<sub>2</sub>, poi R<sub>3</sub> − 2R<sub>1</sub> e R<sub>3</sub> − R<sub>2</sub> danno ( 1 0 3 ; 0 1 2 ; 0 0 −8 ), "
  "con det −8. Per lo scambio det A = <b>+8</b>: chi dimentica lo scambio scrive −8. Controllo con Sarrus: 0 + 6 + 2 − 0 − 0 − 0 = 8.",
  [14], 3, ["determinante", "Gauss"])

check("Binet", sp.Integer(-2) ** 4 == 16 and (Mx("1 2; 3 4") * Mx("2 0; 1 -7")).det() == (-2) * (-14)
      and (2 * Mx("1 2 1; 2 1 2; -1 0 1")).det() == 8 * (-6))
V(S, "det-binet", "teorema", "Binet e proprietà",
  "det(AB) = det A · det B (Binet); det ᵗA = det A; det A<sup>−1</sup> = 1/det A; det(A<sup>k</sup>) = (det A)<sup>k</sup>; "
  "per A n × n, <b>det(λA) = λ<sup>n</sup> det A</b>. Righe (o colonne) uguali, proporzionali o una riga nulla ⟹ det = 0.",
  [14, 15], 3, ["determinante", "quiz"],
  formula="det(AB) = det A · det B  ·  det(λA) = λ<sup>n</sup> det A  ·  det A<sup>−1</sup> = 1/det A",
  esempio="det A = −2 ⟹ det A<sup>4</sup> = 16 (appello e simulazione). A 3 × 3 con det −6: det(2A) = 8 · (−6) = −48, non −12.")

check("det somma", (Mx("1 0; 0 0") + Mx("0 0; 0 1")).det() == 1 and Mx("1 0; 0 0").det() + Mx("0 0; 0 1").det() == 0)
V(S, "det-trap-somma", "trappola", "det(A + B) ≠ det A + det B; det(2A) ≠ 2 det A",
  "Il determinante è moltiplicativo ma <b>non additivo</b>: ( 1 0 ; 0 0 ) e ( 0 0 ; 0 1 ) hanno det 0 ma la somma è I con det 1. "
  "Ed è lineare in <b>ciascuna riga</b> separatamente, non nella matrice intera: moltiplicando tutta A (n × n) per λ il det si moltiplica per λ<sup>n</sup>.",
  [14], 3, ["determinante", "quiz"])

check("AtA 3x2", (Mx("1 2; 3 4; 5 6") * Mx("1 2; 3 4; 5 6").T).det() == 0 and (Mx("1 2; 3 4; 5 6").T * Mx("1 2; 3 4; 5 6")).det() == 24)
V(S, "det-trap-non-quadrata", "trappola", "Determinante solo per matrici quadrate",
  "Il determinante di una 2 × 3 <b>non esiste</b> (opzione frequente nelle crocette). Se A è 3 × 2, AᵗA è 3 × 3 ma ha rango ≤ 2, quindi det(AᵗA) = 0; "
  "ᵗAA è 2 × 2 e può avere det ≠ 0 (per A = ( 1 2 ; 3 4 ; 5 6 ) vale 24). Binet non si applica: A non ha determinante.",
  [13], 3, ["determinante", "quiz"])

check("det 1..9 e 10i+j", Mx("1 2 3; 4 5 6; 7 8 9").det() == 0 and sp.Matrix(4, 4, lambda i, j: 10 * (i + 1) + (j + 1)).det() == 0)
V(S, "det-zero-colpo-occhio", "esempio", "Determinanti nulli da riconoscere",
  "Righe in progressione aritmetica (1…9, 10i + j), una riga somma di altre, due righe proporzionali: det = 0 senza calcoli. "
  "Simulazione 2023/24: una 4 × 4 con la quarta riga somma delle prime tre, det = 0.",
  [14, 30], 2, ["determinante", "quiz"])

T4 = Mx("2 1 0 3; 0 -1 5 2; 0 0 3 1; 0 0 0 1")
check("triangolare", T4.det() == -6)
V(S, "det-triangolare", "formula", "Triangolari e diagonali a blocchi",
  "Il determinante di una triangolare (o diagonale) è il prodotto della diagonale. Per una matrice a blocchi triangolare ( A B ; 0 D ) vale det A · det D.",
  [13, 14], 2, ["determinante"],
  formula="det = a<sub>11</sub>a<sub>22</sub>…a<sub>nn</sub>",
  esempio="( 2 1 0 3 ; 0 −1 5 2 ; 0 0 3 1 ; 0 0 0 1 ): 2 · (−1) · 3 · 1 = −6.")

Mp = Mx("1 2 k; -1 1 -k; k k 1")
check("det parametro Feb26", sp.expand(Mp.det() - 3 * (1 - k ** 2)) == 0 and Mx("1 2 0; -1 1 0; 0 0 1").det() == 3)
V(S, "det-parametro", "metodo", "Determinante con parametro",
  "Sviluppare lungo la riga o colonna più comoda, raccogliere e <b>fattorizzare</b> subito: gli zeri del det sono i valori critici del parametro. "
  "Controllo veloce: si sostituisce un valore semplice (k = 0) nella matrice e nel risultato.",
  [14, 28], 3, ["determinante", "parametro"],
  esempio="Febbraio 2026: ( 1 2 k ; −1 1 −k ; k k 1 ) ha det = 3(1 − k<sup>2</sup>); per k = 0 vale 3 = det ( 1 2 0 ; −1 1 0 ; 0 0 1 ). Valori critici k = ±1.")

check("det e volume", abs(Mx("1 0 0; 1 2 0; 0 0 3").det()) == 6)
V(S, "det-geometrico", "teorema", "Significato: area, volume, invertibilità",
  "|det(v<sub>1</sub> | … | v<sub>n</sub>)| è l'area (n = 2) o il volume (n = 3) del parallelogramma o parallelepipedo generato. "
  "det = 0 ⟺ vettori dipendenti ⟺ volume nullo. In ℝ<sup>3</sup> det(u | v | w) = ⟨u × v, w⟩ (prodotto misto).",
  [14, 49], 1, ["determinante"],
  esempio="det(e<sub>1</sub> + e<sub>2</sub> | 2e<sub>2</sub> | 3e<sub>3</sub>) = 1 · 2 · 3 = 6.")

V(S, "det-trap-laplace-segni", "trappola", "Segni dei cofattori",
  "Il segno è (−1)<sup>i+j</sup>, cioè la scacchiera + − + / − + − / + − +: sviluppando lungo la <b>seconda</b> riga si parte con il −. "
  "Errore tipico: usare sempre + − + qualunque sia la riga scelta.",
  [13], 2, ["determinante"])

# ===================== 7. INVERSA =====================
S = sezione("inversa", "Matrice inversa", "A⁻¹", [15, 30])

check("inversa 2x2", Mx("1 2; 3 4").inv() == Mx("-2 1; 3/2 -1/2") and Mx("2 1; 5 3").inv() == Mx("3 -1; -5 2"))
V(S, "inv-2x2", "formula", "Inversa 2 × 2",
  "Si scambiano gli elementi della diagonale, si cambia segno agli altri due e si divide per il determinante.",
  [15], 3, ["inversa"],
  formula="( a b ; c d )<sup>−1</sup> = (1/(ad − bc)) · ( d −b ; −c a )",
  esempio="( 2 1 ; 5 3 ): det 1, inversa ( 3 −1 ; −5 2 ). ( 1 2 ; 3 4 )<sup>−1</sup> = ( −2 1 ; 3/2 −1/2 ).")

A3 = Mx("1 0 1; 0 2 1; 3 0 0")
check("inversa cofattori", A3.inv() == Mx("0 0 1/3; -1/2 1/2 1/6; 1 0 -1/3") and A3.det() == -6 and A3.adjugate() == Mx("0 0 -2; 3 -3 -1; -6 0 2"))
V(S, "inv-cofattori", "formula", "Inversa con i cofattori",
  "A è invertibile ⟺ det A ≠ 0. L'inversa è la <b>trasposta</b> della matrice dei cofattori, divisa per det A. "
  "Attenzione all'ordine: l'entrata (i, j) di A<sup>−1</sup> usa il cofattore (j, i).",
  [15], 3, ["inversa"],
  formula="A<sup>−1</sup> = (1/det A) · ᵗcof(A),  (A<sup>−1</sup>)<sub>ij</sub> = (−1)<sup>i+j</sup> det C<sub>ji</sub> / det A",
  esempio="A = ( 1 0 1 ; 0 2 1 ; 3 0 0 ), det A = −6: A<sup>−1</sup> = ( 0 0 1/3 ; −1/2 1/2 1/6 ; 1 0 −1/3 ).")

B3 = Mx("2 -1 0; -2 1 1; 1 -1 3")
check("inversa Gauss-Jordan", B3.det() == 1 and B3.inv() == Mx("4 3 -1; 7 6 -2; 1 1 0")
      and (B3.row_join(sp.eye(3))).rref()[0][:, 3:] == Mx("4 3 -1; 7 6 -2; 1 1 0"))
V(S, "inv-gauss-jordan", "metodo", "Inversa con Gauss-Jordan (A | I)",
  "Si affianca l'identità e si riduce (solo mosse per righe) finché a sinistra compare I: a destra c'è A<sup>−1</sup>. "
  "Se a sinistra compare una riga nulla, A non è invertibile. " + NR_GJ,
  [15], 1, ["inversa", "non nei riassunti"],
  formula="(A | I) → … → (I | A<sup>−1</sup>)",
  esempio="B = ( 2 −1 0 ; −2 1 1 ; 1 −1 3 ), det B = 1: B<sup>−1</sup> = ( 4 3 −1 ; 7 6 −2 ; 1 1 0 ) (anche con i cofattori).")

V(S, "inv-verifica", "metodo", "Verificare sempre: A · A⁻¹ = I",
  "Basta controllare una riga e una colonna del prodotto per scoprire quasi tutti gli errori (segni dei cofattori, trasposta dimenticata). "
  "Per una quadrata basta AB = I per avere anche BA = I.",
  [15], 2, ["inversa"],
  esempio="( 2 −1 0 ) · colonna 1 di B<sup>−1</sup> = 2·4 − 7 + 0 = 1; per la colonna 2: 2·3 − 6 = 0. Giusto.")

check("trasposta dimenticata", A3.adjugate() / A3.det() == A3.inv() and A3.cofactor_matrix() / A3.det() != A3.inv())
V(S, "inv-trap-trasposta", "trappola", "Si traspone la matrice dei cofattori",
  "Nella formula c'è ᵗcof(A): dimenticare la trasposta dà una matrice sbagliata (salvo cofattori simmetrici). "
  "Nell'esempio A = ( 1 0 1 ; 0 2 1 ; 3 0 0 ), cof(A)/det A ≠ A<sup>−1</sup>. Secondo errore: dividere per det A con il segno sbagliato.",
  [15], 3, ["inversa", "quiz"])

V(S, "inv-trap-somma", "trappola", "(A + B)⁻¹ ≠ A⁻¹ + B⁻¹, (AB)⁻¹ = B⁻¹A⁻¹",
  "L'inversa del prodotto inverte l'ordine (come la trasposta). Per la somma non c'è formula: I + I = 2I ha inversa ½I, non 2I. "
  "Anche se A e B sono invertibili, A + B può non esserlo (I + (−I) = 0).",
  [15], 2, ["inversa"])

check("non quadrata", Mx("1 0") * Mx("1; 0") == sp.eye(1) and Mx("1; 0") * Mx("1 0") != sp.eye(2))
V(S, "inv-trap-non-quadrata", "trappola", "Solo le quadrate hanno inversa",
  "Una matrice m × n con m ≠ n non è invertibile, anche se esiste B con AB = I: ( 1 0 ) · ᵗ( 1 0 ) = ( 1 ), ma ᵗ( 1 0 ) · ( 1 0 ) = ( 1 0 ; 0 0 ) ≠ I<sub>2</sub>. "
  "Per le quadrate invece AB = I basta per avere anche BA = I.",
  [15], 2, ["inversa", "quiz"])

check("matrice non invertibile parametro", sp.solve(Mx("1 k; k 4").det(), k) == [-2, 2])
V(S, "inv-parametro", "esempio", "Invertibilità con parametro",
  "A è invertibile esattamente per i valori del parametro che non annullano det A. Domanda tipica delle crocette: «per quali k A è invertibile?».",
  [15, 30], 2, ["inversa", "parametro"],
  esempio="( 1 k ; k 4 ): det = 4 − k<sup>2</sup>, invertibile ⟺ k ≠ ±2.")

V(S, "inv-equivalenze", "teorema", "Teorema delle condizioni equivalenti",
  "Per A n × n sono equivalenti: A invertibile; det A ≠ 0; rk A = n; colonne (righe) indipendenti, cioè base di 𝕂<sup>n</sup>; "
  "Ax = b ha una e una sola soluzione per ogni b; Ax = 0 ha solo la soluzione nulla; Ker L<sub>A</sub> = {0}; L<sub>A</sub> è biiettiva; 0 non è autovalore.",
  [15, 18, 22, 31], 3, ["inversa", "teoremi"])

check("sistema con inversa", Mx("2 1; 5 3").inv() * col(1, 2) == col(1, -1))
V(S, "inv-sistemi", "esempio", "Risolvere Ax = b con l'inversa",
  "Se A è invertibile, x = A<sup>−1</sup>b. Conviene solo se l'inversa è già nota o se si risolvono più sistemi con la stessa A; "
  "altrimenti Gauss è più veloce.",
  [15, 17], 1, ["inversa", "sistemi"],
  esempio="( 2 1 ; 5 3 )x = ᵗ(1, 2): x = ( 3 −1 ; −5 2 )ᵗ(1, 2) = ᵗ(1, −1).")

V(S, "inv-ortogonale", "formula", "Inverse che non si calcolano",
  "Diagonale: si invertono le entrate. Ortogonale: A<sup>−1</sup> = ᵗA. Rotazione: Rot<sub>ϑ</sub><sup>−1</sup> = Rot<sub>−ϑ</sub>. Riflessione: è inversa di sé stessa. "
  "Matrice del cambio di base: [I]<sup>B</sup><sub>B′</sub> ha inversa [I]<sup>B′</sup><sub>B</sub>.",
  [15, 24, 46, 47], 2, ["inversa"])
