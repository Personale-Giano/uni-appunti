# 54. Esercizi svolti: cambi di base e matrici associate

Esercizi 1-5 del terzo foglio del tutorato (17 novembre 2026). Il foglio dà solo i testi: queste soluzioni usano i metodi dei capitoli precedenti e non sono ufficiali. Gli esercizi 6-10 dello stesso foglio sono nel capitolo 55. Gli strumenti sono:

- la matrice del cambio di base [I]^{B}_{C} ha per colonne le coordinate dei vettori di B nella base C; se C è la canonica, si scrivono i vettori di B in colonna; la matrice da C a B è l'inversa (capitolo 24);
- la matrice associata [T]^{B}_{C} ha per colonna j le coordinate in C di T(v_{j}), con v_{j} j-esimo vettore di B (capitolo 22);
- cambio di base per un'applicazione: [T]^{B′}_{C′} = [I]^{C}_{C′} · [T]^{B}_{C} · [I]^{B′}_{B} (capitolo 26).

## Esercizio 1: base di ℝ³ e matrici del cambio di base

Testo. Siano v₁ = (1, 0, 2), v₂ = (2, 0, 1), v₃ = (0, 1, 1). Verificare che B = {v₁, v₂, v₃} è una base di ℝ³; trovare la matrice del cambio di base da B alla base canonica E e viceversa.

**Base.** Tre vettori di ℝ³ sono una base se la matrice che li ha per colonne è invertibile (capitolo 15). Sia

M = ( 1 2 0 ; 0 0 1 ; 2 1 1 ).

Sviluppando secondo la prima riga: det M = 1·(0·1 − 1·1) − 2·(0·1 − 1·2) + 0 = −1 + 4 = 3 ≠ 0. Quindi B è una base.

**Da B a E.** Poiché la base di arrivo è la canonica, [I]^{B}_{E} = (v₁ | v₂ | v₃) = M.

**Da E a B.** È l'inversa: [I]^{E}_{B} = M^{−1} = (1/det M) · ᵗcof(M). I cofattori sono C₁₁ = −1, C₁₂ = 2, C₁₃ = 0, C₂₁ = −2, C₂₂ = 1, C₂₃ = 3, C₃₁ = 2, C₃₂ = −1, C₃₃ = 0, quindi

[I]^{E}_{B} = (1/3) ( −1 −2 2 ; 2 1 −1 ; 0 3 0 ).

Controllo: la prima riga di M per le colonne di M^{−1} dà (−1 + 4)/3 = 1, (−2 + 2)/3 = 0, (2 − 2)/3 = 0. E per il significato: la prima colonna (−1/3, 2/3, 0) dice che e₁ = −(1/3)v₁ + (2/3)v₂, ed è vero: (−1/3 + 4/3, 0, −2/3 + 2/3) = (1, 0, 0).

## Esercizio 2: cambio di base fra polinomi

Testo. In ℝ₃[x] (polinomi di grado al più 3) calcolare la matrice del cambio di base da B = {1, x − 1, (x − 1)², (x − 1)³} alla base canonica C = {1, x, x², x³}, e viceversa.

**Da B a C.** Ogni colonna contiene le coordinate in C del polinomio di B. Si sviluppano le potenze di x − 1:

- 1 = (1, 0, 0, 0);
- x − 1 = (−1, 1, 0, 0);
- (x − 1)² = 1 − 2x + x² = (1, −2, 1, 0);
- (x − 1)³ = −1 + 3x − 3x² + x³ = (−1, 3, −3, 1).

[I]^{B}_{C} = ( 1 −1 1 −1 ; 0 1 −2 3 ; 0 0 1 −3 ; 0 0 0 1 ).

**Da C a B.** Si può invertire la matrice, oppure scrivere direttamente 1, x, x², x³ in potenze di x − 1, ponendo x = (x − 1) + 1:

- 1 = (1, 0, 0, 0);
- x = 1 + (x − 1) = (1, 1, 0, 0);
- x² = 1 + 2(x − 1) + (x − 1)² = (1, 2, 1, 0);
- x³ = 1 + 3(x − 1) + 3(x − 1)² + (x − 1)³ = (1, 3, 3, 1).

[I]^{C}_{B} = ( 1 1 1 1 ; 0 1 2 3 ; 0 0 1 3 ; 0 0 0 1 ).

Controllo: i due prodotti danno I₄ (per esempio la seconda riga della prima per la terza colonna della seconda: 0 + 1·2 − 2·1 + 3·0 = 0 e per la quarta colonna 0 + 3 − 6 + 3 = 0). Le entrate sono coefficienti binomiali, con segni alterni nella prima matrice.

## Esercizio 3: matrice di un endomorfismo di ℝ³ in basi diverse

Testo. In V = ℝ³ siano A la base canonica, B = {v₁, v₂, v₃} e C = {w₁, w₂, w₃} con v₁ = (1, −1, 1), v₂ = (0, 3, 1), v₃ = (0, 2, 1) e w₁ = (1, 2, 3), w₂ = (0, 2, 1), w₃ = (0, 1, 1). Sia T : V → V, T(x₁, x₂, x₃) = (3x₁ + x₂, x₁ + x₃, x₂ − x₃). Trovare [T]^{A}_{A} e [T]^{B}_{C}.

**[T]^{A}_{A}.** La colonna j è T(e_{j}): T(e₁) = (3, 1, 0), T(e₂) = (1, 0, 1), T(e₃) = (0, 1, −1). Quindi

[T]^{A}_{A} = ( 3 1 0 ; 1 0 1 ; 0 1 −1 ).

**[T]^{B}_{C}** (B in partenza, C in arrivo). La colonna j contiene le coordinate in C di T(v_{j}). Prima si calcolano le immagini:

- T(v₁) = (3·1 + (−1), 1 + 1, −1 − 1) = (2, 2, −2);
- T(v₂) = (3·0 + 3, 0 + 1, 3 − 1) = (3, 1, 2);
- T(v₃) = (2, 0 + 1, 2 − 1) = (2, 1, 1).

Poi si scrive ciascuna come a w₁ + b w₂ + c w₃ = (a, 2a + 2b + c, 3a + b + c).

- (2, 2, −2): a = 2, 2b + c = −2, b + c = −8, quindi b = 6, c = −14;
- (3, 1, 2): a = 3, 2b + c = −5, b + c = −7, quindi b = 2, c = −9;
- (2, 1, 1): a = 2, 2b + c = −3, b + c = −5, quindi b = 2, c = −7.

[T]^{B}_{C} = ( 2 3 2 ; 6 2 2 ; −14 −9 −7 ).

Secondo modo, con la formula: [T]^{B}_{C} = [I]^{A}_{C} · [T]^{A}_{A} · [I]^{B}_{A}, dove [I]^{B}_{A} = (v₁ | v₂ | v₃) e [I]^{A}_{C} = (w₁ | w₂ | w₃)^{−1}. Il prodotto, eseguito con le matrici, dà lo stesso risultato.

Controllo: B e C sono davvero basi, perché (v₁ | v₂ | v₃) e (w₁ | w₂ | w₃) hanno determinante 1; e la prima colonna (2, 6, −14) dà 2w₁ + 6w₂ − 14w₃ = (2, 4 + 12 − 14, 6 + 6 − 14) = (2, 2, −2) = T(v₁).

Trappola d'esame: qui le basi di partenza e di arrivo sono diverse, quindi [T]^{B}_{C} non è simile a [T]^{A}_{A} e traccia e determinante non sono garantiti uguali: la traccia vale 2 + 2 − 7 = −3, mentre tr [T]^{A}_{A} = 3 + 0 − 1 = 2 (il determinante coincide qui solo perché det (v₁ | v₂ | v₃) = det (w₁ | w₂ | w₃) = 1). L'uguaglianza è garantita solo quando si usa la stessa base in partenza e in arrivo (capitolo 26).

## Esercizio 4: da M(2, ℝ) ai polinomi

Testo. Calcolare la matrice di T : M(2, ℝ) → ℝ₂[x], T( a b ; c d ) = a x² + (b + c) x + d, dalla base A = { ( 1 0 ; 0 −1 ), ( 0 1 ; 1 0 ), ( 0 1 ; −1 0 ), ( 1 0 ; 0 1 ) } alla base B = {1, x, x²}.

Si calcola T su ogni matrice di A e si scrivono le coordinate nella base B = {1, x, x²} (prima il termine noto):

- ( 1 0 ; 0 −1 ): a = 1, b = c = 0, d = −1, quindi T = x² − 1 = −1 + 0·x + 1·x²: coordinate (−1, 0, 1);
- ( 0 1 ; 1 0 ): b = c = 1, quindi T = 2x: coordinate (0, 2, 0);
- ( 0 1 ; −1 0 ): b = 1, c = −1, quindi T = 0: coordinate (0, 0, 0);
- ( 1 0 ; 0 1 ): a = d = 1, quindi T = x² + 1: coordinate (1, 0, 1).

La matrice ha 3 righe (dim ℝ₂[x] = 3) e 4 colonne (dim M(2, ℝ) = 4):

[T]^{A}_{B} = ( −1 0 0 1 ; 0 2 0 0 ; 1 0 0 1 ).

Controllo con il teorema della dimensione (capitolo 21): il rango è 3 (le colonne 1, 2 e 4 sono indipendenti) e il nucleo ha dimensione 4 − 3 = 1, generato dalla terza matrice ( 0 1 ; −1 0 ): è giusto, perché T = 0 richiede a = d = 0 e b + c = 0, cioè le matrici ( 0 b ; −b 0 ).

## Esercizio 5: endomorfismo di ℝ² in una base non canonica

Testo. Calcolare la matrice di T : ℝ² → ℝ², T(x, y) = (2x + y, x + 2y), rispetto alla base B = { (0, 1), (1, 2) }.

La base è la stessa in partenza e arrivo. Prima colonna: T(0, 1) = (1, 2), che è esattamente il secondo vettore di B, quindi le sue coordinate sono (0, 1). Seconda colonna: T(1, 2) = (4, 5) = a(0, 1) + b(1, 2) dà b = 4 e a + 2b = 5, cioè a = −3: coordinate (−3, 4). Quindi

[T]^{B}_{B} = ( 0 −3 ; 1 4 ).

Secondo modo (capitolo 26, scrittura delle dispense). Con A = ( 2 1 ; 1 2 ) e M = [I]^{B}_{E} = ( 0 1 ; 1 2 ) (vettori di B in colonna), det M = −1 e M^{−1} = ( −2 1 ; 1 0 ), si ha [T]^{B}_{B} = M^{−1} A M: prima A M = ( 1 4 ; 2 5 ), poi M^{−1}(A M) = ( −2 + 2   −8 + 5 ; 1   4 ) = ( 0 −3 ; 1 4 ).

Controllo: determinante 0·4 − (−3)(1) = 3 = det A e traccia 4 = tr A, come deve essere per matrici simili (capitolo 26).
