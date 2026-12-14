# 58. Prodotti hermitiani e matrici hermitiane

I prodotti scalari (capitolo 37) sono definiti solo su spazi vettoriali reali. Sugli spazi complessi serve una versione modificata, il **prodotto hermitiano**: è lo strumento che permette di enunciare e dimostrare il teorema spettrale (capitolo 60). Il campo è 𝕂 = ℝ oppure ℂ; il coniugato di un numero complesso z si scrive z̄ (capitolo 2) e, per le espressioni lunghe, conj(…).

## Definizione

**Definizione.** Sia V uno spazio vettoriale su 𝕂 (ℝ oppure ℂ). Un **prodotto hermitiano** su V è una funzione V × V → 𝕂, (v, w) ↦ ⟨v, w⟩, tale che per ogni v, v′, w ∈ V e λ ∈ 𝕂:
- (1) ⟨v + v′, w⟩ = ⟨v, w⟩ + ⟨v′, w⟩;
- (2) ⟨λv, w⟩ = λ⟨v, w⟩;
- (3) ⟨w, v⟩ = conj⟨v, w⟩ (scambiando i vettori si ottiene il coniugato).

(In parole povere: è un prodotto scalare in cui la simmetria viene modificata da un coniugio: scambiando l'ordine il risultato non resta uguale, diventa il suo coniugato.)

Gli assiomi (1) e (2) sono quelli dei prodotti scalari; cambia solo il (3). Se 𝕂 = ℝ il coniugio non fa niente (x̄ = x per x reale), quindi un prodotto hermitiano su uno spazio reale è proprio un prodotto scalare (registrazione 2025). Il caso interessante è quello complesso.

Dagli assiomi seguono altre proprietà, per ogni v, w, w′ ∈ V e λ ∈ 𝕂:
- (4) ⟨v, w + w′⟩ = ⟨v, w⟩ + ⟨v, w′⟩;
- (5) ⟨v, λw⟩ = λ̄⟨v, w⟩: lo scalare esce dal secondo posto **coniugato**;
- (6) ⟨0, w⟩ = ⟨v, 0⟩ = 0.

~Dimostrazione di (5).~ Si usano (3), poi (2), poi ancora (3):

⟨v, λw⟩ = conj⟨λw, v⟩ = conj(λ⟨w, v⟩) = λ̄ · conj⟨w, v⟩ = λ̄⟨v, w⟩. ∎

**Definizione.** Un prodotto hermitiano è **lineare a sinistra** (proprietà 1 e 2) e **antilineare a destra** (proprietà 4 e 5). Si dice che è **sesquilineare** invece che bilineare.

(In parole povere: «sesqui» in latino vuol dire una volta e mezza; il prodotto è lineare in una variabile e solo «mezzo lineare» nell'altra, dove gli scalari escono coniugati.)

## Perché il coniugio: ⟨v, v⟩ è reale

Il coniugio nel (3) complica i conti, ma serve a una cosa sola:
- (7) ⟨v, v⟩ è un numero **reale** per ogni v ∈ V.

Infatti con w = v il (3) dice ⟨v, v⟩ = conj⟨v, v⟩, e un complesso uguale al proprio coniugato è reale. Senza coniugio non funzionerebbe: con la formula «reale» x₁y₁ + x₂y₂ su ℂ², il vettore x = (1, i) ≠ 0 darebbe 1² + i² = 0.

Poiché ⟨v, v⟩ è reale, ha senso chiedersi se è positivo.

**Definizione.** Un prodotto hermitiano è **definito positivo** se ⟨v, v⟩ > 0 per ogni v ≠ 0.

(In parole povere: ogni vettore non nullo ha «lunghezza al quadrato» positiva, come nel caso reale.)

Con un prodotto hermitiano definito positivo si definiscono come nel caso reale (capitoli 41-44) la **norma** ‖v‖ = √⟨v, v⟩, la **distanza** d(v, w) = ‖v − w‖ (registrazione 2025), i vettori ortogonali (⟨v, w⟩ = 0), lo spazio ortogonale U^{⊥}, le basi ortonormali; anche Gram-Schmidt funziona allo stesso modo.

## Il prodotto hermitiano euclideo

Per un vettore x ∈ ℂⁿ (o una matrice A a coefficienti complessi) si scrive x̄ (o Ā) per il vettore (o la matrice) che si ottiene coniugando ogni entrata.

**Definizione.** Il **prodotto hermitiano euclideo** su ℂⁿ è

⟨x, y⟩ = ᵗx ȳ = x₁ȳ₁ + x₂ȳ₂ + … + xₙȳₙ.

(In parole povere: è il prodotto scalare euclideo di sempre, ma prima si coniugano le coordinate del secondo vettore.)

È un prodotto hermitiano: (1) e (2) si verificano come nel caso reale, e il coniugio sul secondo vettore dà il (3), perché ⟨y, x⟩ = ᵗy x̄ = conj(ᵗȳ x) = conj(ᵗx ȳ) = conj⟨x, y⟩. È anche definito positivo: se x ≠ 0 ha qualche coordinata x_{k} ≠ 0, e

⟨x, x⟩ = x₁x̄₁ + … + xₙx̄ₙ = |x₁|² + … + |xₙ|² > 0,

perché ogni addendo è ≥ 0 e |x_{k}|² > 0.

**Esempio (registrazione 2025).** u = (3 + i, i, 1 − i) e v = (1, i, 1 + i) in ℂ³. Si coniugano le coordinate di v: v̄ = (1, −i, 1 − i). Allora

⟨u, v⟩ = (3 + i)·1 + i·(−i) + (1 − i)(1 − i) = (3 + i) + 1 + (−2i) = 4 − i.

Scambiando i vettori: ⟨v, u⟩ = 1·(3 − i) + i·(−i) + (1 + i)(1 + i) = 3 − i + 1 + 2i = 4 + i, il coniugato, come vuole il (3).

Trappola d'esame: il coniugio va sul **secondo** vettore. Con g(v, w) = ᵗv̄ w (coniugio sul primo) si avrebbe g(λv, w) = λ̄ g(v, w) e la proprietà (2) non varrebbe (registrazione 2025): sarebbe lineare a destra, la convenzione opposta a quella del corso.

## Matrici hermitiane

Le matrici hermitiane fanno per i prodotti hermitiani quello che le matrici simmetriche fanno per i prodotti scalari (capitolo 38).

**Definizione.** Una matrice quadrata complessa H ∈ M(n, ℂ) è **hermitiana** se ᵗH = H̄, cioè H_{ji} = H̄_{ij} per ogni i, j.

(In parole povere: specchiando la matrice rispetto alla diagonale si trovano i coniugati delle entrate di partenza.)

Conseguenze immediate:
- le entrate sulla diagonale sono **reali**, perché H_{ii} = H̄_{ii};
- una matrice a coefficienti **reali** è hermitiana se e solo se è **simmetrica**.

Per esempio ( 2  1+i ; 1−i  1 ) è hermitiana. Una hermitiana 3 × 3 qualsiasi ha la forma (registrazione 2025)

H = ( r₁₁  z₁₂  z₁₃ ; z̄₁₂  r₂₂  z₂₃ ; z̄₁₃  z̄₂₃  r₃₃ ),   con r₁₁, r₂₂, r₃₃ ∈ ℝ e z_{ij} ∈ ℂ qualsiasi.

Come S simmetrica dà g_{S} su ℝⁿ, una matrice H ∈ M(n, ℂ) dà su ℂⁿ

g_{H}(x, y) = ᵗx H ȳ.

**Proposizione.** Per ogni H ∈ M(n, ℂ), g_{H} soddisfa (1) e (2). Soddisfa anche (3), cioè è un prodotto hermitiano, se e solo se H è hermitiana. Inoltre g_{H}(e_{i}, e_{j}) = H_{ij}.

(In parole povere: una matrice complessa dà un prodotto hermitiano esattamente quando è hermitiana, e le sue entrate sono i prodotti fra i vettori della base canonica.)

~Dimostrazione.~ (1) e (2) si verificano come per i prodotti scalari. Poiché la base canonica è reale, ē_{j} = e_{j} e g_{H}(e_{i}, e_{j}) = ᵗe_{i} H e_{j} = H_{ij}. Se H è hermitiana, usando che un numero coincide con il suo trasposto:

g_{H}(x, y) = ᵗ(ᵗx H ȳ) = ᵗȳ ᵗH x = ᵗȳ H̄ x = conj(ᵗy H x̄) = conj g_{H}(y, x).

Viceversa, se vale (3), sui vettori della base canonica H_{ji} = g_{H}(e_{j}, e_{i}) = conj g_{H}(e_{i}, e_{j}) = H̄_{ij}: H è hermitiana. ∎

**Esempio (registrazione 2025).** Con H = ( 2  1+i ; 1−i  3 ), v = (z₁, z₂) e w = (w₁, w₂):

g_{H}(v, w) = (z₁, z₂) · ( 2w̄₁ + (1+i)w̄₂ ; (1−i)w̄₁ + 3w̄₂ ) = 2z₁w̄₁ + (1+i)z₁w̄₂ + (1−i)z₂w̄₁ + 3z₂w̄₂.

Il coefficiente di z_{i}w̄_{j} è proprio H_{ij}. Questo permette anche il passaggio inverso: il prodotto

g((z₁, z₂), (w₁, w₂)) = z₁w̄₁ − 5i z₁w̄₂ + 5i z₂w̄₁ + 6z₂w̄₂

è g_{H} con H = ( 1  −5i ; 5i  6 ), che è hermitiana. Attenzione però: hermitiano non vuol dire definito positivo. Qui con v = (1, i) si trova g(v, v) = 1 − 5 − 5 + 6 = −3 < 0, quindi questo g non dà una norma.

## Matrice associata in una base

**Definizione.** Sia V complesso con un prodotto hermitiano e B = {v₁, …, vₙ} una base. La **matrice associata** è [g]_{B} = H con H_{ij} = ⟨v_{i}, v_{j}⟩.

(In parole povere: come nel caso reale, si mettono in tabella i prodotti fra i vettori della base.)

Si usa la lettera H perché la matrice non è simmetrica ma **hermitiana**: per il (3), H_{ji} = ⟨v_{j}, v_{i}⟩ = conj⟨v_{i}, v_{j}⟩ = H̄_{ij}.

**Proposizione.** Per ogni v, w ∈ V

⟨v, w⟩ = ᵗ[v]_{B} · [g]_{B} · conj([w]_{B}).

Inoltre, nella base canonica C di ℂⁿ, [g_{H}]_{C} = H: ogni prodotto hermitiano su ℂⁿ è g_{H} per un'unica matrice hermitiana H (quella con H_{ij} = g(e_{i}, e_{j})).

(In parole povere: per calcolare il prodotto si mettono le coordinate del primo vettore in riga, la matrice al centro e le coordinate coniugate del secondo in colonna.)

La dimostrazione è quella del caso reale (capitolo 39), facendo attenzione al coniugio della proprietà (5), che fa uscire coniugate le coordinate di w.

Da ricordare: nella formula si coniugano le coordinate del **secondo** vettore, non la matrice né il primo vettore.

## Il quadro delle corrispondenze

A lezione (registrazione 2025) il quadro è riassunto così:
- endomorfismi T : V → V ⟷ matrici quadrate [T]^{B}_{B} (capitoli 22-26);
- matrici simmetriche S ∈ S(n) ⟷ prodotti scalari (S ↦ g_{S}, g ↦ [g]_{B});
- matrici hermitiane H ⟷ prodotti hermitiani (H ↦ g_{H}, g ↦ [g]_{B}).

Le matrici hermitiane compariranno anche dall'altro lato, come matrici di un tipo speciale di endomorfismi, quelli **autoaggiunti** (capitolo 59).
