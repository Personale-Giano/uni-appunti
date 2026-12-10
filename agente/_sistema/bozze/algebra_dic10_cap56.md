# 56. Esercizi svolti: prodotti scalari, forme quadratiche e Gram-Schmidt

Esercizi 1-5 del quarto foglio del tutorato (9 dicembre 2026). Il foglio dà solo i testi: queste soluzioni usano i metodi dei capitoli 37-44 e non sono ufficiali. Gli esercizi 6-10, di geometria dello spazio, sono nel capitolo 57. Gli strumenti sono:

- la matrice di un prodotto scalare g nella base B = {v₁, …, vₙ} ha entrate S_{ij} = g(v_{i}, v_{j}) (capitolo 39); g_{S}(v, w) = ᵗv S w;
- la forma quadratica associata a S è q_{S}(x) = ᵗx S x: sulla diagonale di S i coefficienti dei quadrati, fuori dalla diagonale la metà dei coefficienti dei termini misti (capitolo 40);
- Gram-Schmidt e proiezione ortogonale con una base ortogonale (capitolo 44); angolo cos ϑ = g(v, w) / (‖v‖‖w‖) (capitolo 42).

## Esercizio 1: un prodotto scalare sui polinomi che non è definito positivo

Testo. Su ℝ₃[x] (grado al più 3) si definisce ⟨p, q⟩ = p(1)q(2) + p(2)q(1) + p(3)q(3). Calcolare la matrice associata nella base canonica {1, x, x², x³}. Il prodotto scalare è definito positivo?

**Matrice.** L'entrata (i, j) è S_{ij} = ⟨x^{i}, x^{j}⟩, con i, j = 0, 1, 2, 3. Per p = x^{i} e q = x^{j}: p(1) = 1, p(2) = 2^{i}, p(3) = 3^{i} e lo stesso per q, quindi

S_{ij} = 1^{i}·2^{j} + 2^{i}·1^{j} + 3^{i}·3^{j} = 2^{j} + 2^{i} + 3^{i+j}.

Per esempio S₀₀ = 1 + 1 + 1 = 3, S₀₁ = 2 + 1 + 3 = 6, S₁₁ = 2 + 2 + 9 = 13, S₂₃ = 8 + 4 + 243 = 255. La matrice è

S = ( 3 6 14 36 ; 6 13 33 91 ; 14 33 89 255 ; 36 91 255 745 ).

È simmetrica, come deve essere (la formula di S_{ij} è simmetrica in i e j).

**Definito positivo? No.** Il prodotto dipende solo dai valori di p e q nei tre punti 1, 2, 3, e ⟨p, p⟩ = 2p(1)p(2) + p(3)².

- Il polinomio p = (x − 1)(x − 2)(x − 3) = x³ − 6x² + 11x − 6 è non nullo, ma p(1) = p(2) = p(3) = 0, quindi ⟨p, p⟩ = 0, e anzi ⟨p, q⟩ = 0 per ogni q: il prodotto è **degenere** (capitolo 37). Nella matrice questo significa S · (−6, 11, −6, 1) = 0, quindi det S = 0 e rk S = 3.
- Inoltre ⟨p, p⟩ può essere negativo: il polinomio q = (3/2)x² − (13/2)x + 6 vale q(1) = 1, q(2) = −1, q(3) = 0, e ⟨q, q⟩ = 2·1·(−1) + 0 = −2 < 0. Quindi non è neppure semidefinito positivo.

Basta il primo controesempio (un vettore non nullo con ⟨p, p⟩ ≤ 0) per escludere «definito positivo»; il secondo mostra che il problema non è solo la degenerazione. Il motivo strutturale: ℝ₃[x] ha dimensione 4, ma conta solo la valutazione in 3 punti. Sui polinomi di grado ≤ 2 con tre punti distinti (esercizio 5) funziona.

## Esercizio 2: la traccia su M(2, ℝ)

Testo. Sia g(A, B) = tr(ᵗA B) su M(2, ℝ). Calcolare la matrice [g]_{B} nella base B = { E₁₁, E₁₂, E₂₁, E₂₂ } (le quattro matrici con un solo 1 e tre 0: ( 1 0 ; 0 0 ), ( 0 1 ; 0 0 ), ( 0 0 ; 1 0 ), ( 0 0 ; 0 1 )).

Per due matrici A = (a_{ij}) e B = (b_{ij}) si ha tr(ᵗA B) = Σ_{i,j} a_{ij}b_{ij}: è la somma dei prodotti delle entrate corrispondenti, cioè il prodotto euclideo delle due matrici viste come vettori di ℝ⁴. Quindi

- g(E_{ij}, E_{ij}) = 1;
- g(E_{ij}, E_{kl}) = 0 se (i, j) ≠ (k, l), perché non hanno nessuna entrata non nulla nella stessa posizione.

Per esempio ᵗE₁₂ E₁₂ = E₂₁E₁₂ = E₂₂ ha traccia 1; ᵗE₁₁ E₁₂ = E₁₁E₁₂ = E₁₂ ha traccia 0. Quindi

[g]_{B} = I₄ (matrice identità 4 × 4).

La base B è ortonormale per g, ed è per questo che g è definito positivo: g(A, A) = Σ a_{ij}² > 0 se A ≠ 0.

## Esercizio 3: Gram-Schmidt e proiezione per g_{S}

Testo. Sia S = ( 2 1 0 ; 1 2 1 ; 0 1 2 ) e g_{S} il prodotto scalare su ℝ³ (definito positivo). (1) Ortogonalizzare con Gram-Schmidt la base canonica rispetto a g_{S}. (2) Calcolare la proiezione ortogonale di e₃ sul piano generato da e₁ ed e₂, rispetto a g_{S}.

Il prodotto è g_{S}(v, w) = ᵗv S w, e sulla base canonica g_{S}(e_{i}, e_{j}) = S_{ij}: g(e₁, e₁) = 2, g(e₁, e₂) = 1, g(e₁, e₃) = 0, g(e₂, e₂) = 2, g(e₂, e₃) = 1. I vettori e₁, e₂ non sono ortogonali per g_{S} (g(e₁, e₂) = 1 ≠ 0), quindi vanno ortogonalizzati.

**(1) Gram-Schmidt** (capitolo 44).

1. u₁ = e₁, con g(u₁, u₁) = 2.
2. u₂ = e₂ − ( g(e₂, u₁) / g(u₁, u₁) ) u₁ = e₂ − (1/2) e₁ = (−1/2, 1, 0). La norma al quadrato: g(u₂, u₂) = g(e₂, e₂) − g(e₁, e₂) + (1/4) g(e₁, e₁) = 2 − 1 + 1/2 = 3/2.
3. u₃ = e₃ − ( g(e₃, u₁) / g(u₁, u₁) ) u₁ − ( g(e₃, u₂) / g(u₂, u₂) ) u₂. Qui g(e₃, u₁) = S₃₁ = 0 e g(e₃, u₂) = −(1/2)S₃₁ + S₃₂ = 1, quindi il coefficiente di u₂ è 1/(3/2) = 2/3 e

u₃ = (0, 0, 1) − (2/3)(−1/2, 1, 0) = (1/3, −2/3, 1), con g(u₃, u₃) = 4/3.

Base ortogonale per g_{S}: { (1, 0, 0), (−1/2, 1, 0), (1/3, −2/3, 1) }. Controllo di una coppia: g(u₁, u₃) = ᵗe₁ S u₃ = 2·(1/3) + 1·(−2/3) + 0 = 0 ✓. Per avere una base ortonormale si dividono per le norme √2, √(3/2), √(4/3).

**(2) Proiezione.** Poiché Gram-Schmidt non cambia i sottospazi generati, Span(e₁, e₂) = Span(u₁, u₂), con base ortogonale. Per la formula del capitolo 44:

pr(e₃) = ( g(e₃, u₁) / g(u₁, u₁) ) u₁ + ( g(e₃, u₂) / g(u₂, u₂) ) u₂ = 0·u₁ + (2/3) u₂ = (−1/3, 2/3, 0).

Controllo: l'errore e₃ − pr(e₃) = (1/3, −2/3, 1) (è proprio u₃) deve essere g_{S}-ortogonale a e₁ ed e₂: ᵗe₁ S u₃ = 0 (sopra) e ᵗe₂ S u₃ = 1·(1/3) + 2·(−2/3) + 1·1 = 0 ✓.

Trappola d'esame: con la proiezione euclidea si otterrebbe 0 (e₃ è perpendicolare a e₁ ed e₂ per il prodotto euclideo): per g_{S} il risultato è diverso, perché la perpendicolarità e la «proiezione» dipendono dal prodotto scalare. Inoltre non si possono sommare le proiezioni sui generatori e₁, e₂, perché non sono g_{S}-ortogonali (capitolo 44).

## Esercizio 4: forme quadratiche e matrici

Testo. (1) Per ogni forma quadratica calcolare la matrice associata: q₁(x₁, x₂) = x₁² + 4x₁x₂, q₂(x₁, x₂, x₃) = x₁² + 4x₁x₂, q₃(x₁, x₂, x₃) = x₁² + x₂² + x₃². (2) Per ogni matrice calcolare la forma quadratica: ( 2 2 ; 2 2 ), ( 1 0 −1 ; 0 1 0 ; −1 0 1 ), ( 1 2 3 ; 2 3 4 ; 3 4 5 ).

**(1)** Sulla diagonale va il coefficiente di x_{i}²; il coefficiente di x_{i}x_{j} (i ≠ j) si divide a metà fra S_{ij} e S_{ji}.

- q₁: x₁² ha coefficiente 1, x₂² coefficiente 0, 4x₁x₂ si divide in 2 + 2: S₁ = ( 1 2 ; 2 0 ).
- q₂: stessi termini, ma in tre variabili (x₃ non compare): S₂ = ( 1 2 0 ; 2 0 0 ; 0 0 0 ). Non è la stessa matrice di q₁, perché cambia lo spazio (ℝ³ e non ℝ²).
- q₃: S₃ = I₃, la forma quadratica del prodotto euclideo.

**(2)** Si calcola ᵗx S x = Σ S_{ij}x_{i}x_{j}: i termini misti compaiono due volte (S_{ij} e S_{ji}).

- ( 2 2 ; 2 2 ): 2x² + 2xy + 2yx + 2y² = 2x² + 4xy + 2y² = 2(x + y)². È ≥ 0 e vale 0 per x = −y: non definito positivo, solo semidefinito.
- ( 1 0 −1 ; 0 1 0 ; −1 0 1 ): x² + y² + z² − 2xz = (x − z)² + y². Anch'essa semidefinita (nulla per x = z, y = 0).
- ( 1 2 3 ; 2 3 4 ; 3 4 5 ): x² + 3y² + 5z² + 4xy + 6xz + 8yz (i termini misti sono il doppio delle entrate fuori diagonale).

## Esercizio 5: angolo fra due polinomi

Testo. In ℝ₂[x] sia ⟨p, q⟩ = p(0)q(0) + p(1)q(1) + p(−1)q(−1). Calcolare l'angolo fra p(x) = x e q(x) = x².

Prima si controlla che il prodotto sia definito positivo, altrimenti l'angolo non è definito (capitolo 42): ⟨p, p⟩ = p(0)² + p(1)² + p(−1)² ≥ 0 e vale 0 solo se p(0) = p(1) = p(−1) = 0; ma un polinomio non nullo di grado ≤ 2 ha al più due radici, quindi p = 0. Il prodotto è definito positivo (come l'esempio del capitolo 37).

I vettori dei valori nei punti (0, 1, −1) sono:

- p = x: (0, 1, −1);
- q = x²: (0, 1, 1).

⟨p, q⟩ = 0·0 + 1·1 + (−1)·1 = 0; ‖p‖² = 0 + 1 + 1 = 2 e ‖q‖² = 0 + 1 + 1 = 2. Quindi cos ϑ = 0/(√2 · √2) = 0 e

**ϑ = π/2**: x e x² sono ortogonali per questo prodotto (come se fossero perpendicolari).

Trappola d'esame: l'angolo dipende dal prodotto scalare, non dai polinomi «a occhio». Con un altro prodotto, per esempio ⟨p, q⟩ = p(1)q(1) + p(2)q(2) + p(3)q(3), x e x² avrebbero prodotto 1 + 8 + 27 = 36 > 0: angolo acuto.
