# 55. Esercizi svolti: autovalori e diagonalizzabilità

Esercizi 6-10 del terzo foglio del tutorato (17 novembre 2026); i primi cinque sono nel capitolo 54. Il foglio dà solo i testi: queste soluzioni non sono ufficiali. Il metodo è quello del capitolo 36:

1. si calcola il polinomio caratteristico p_{A}(t) = det(A − tI) con lo sviluppo di Laplace secondo una riga o colonna con molti zeri (capitolo 33);
2. le radici sono gli autovalori; se sono n distinti, A è diagonalizzabile (capitolo 34); se ci sono radici multiple, si confronta m_{a}(λ) con m_{g}(λ) = n − rk(A − λI) (capitolo 35);
3. gli autovettori sono i vettori non nulli di Ker(A − λI).

## Esercizio 6: autovalori di una matrice 4 × 4

Testo. Calcolare gli autovalori di A = ( 1 0 0 5 ; 2 1 −3 0 ; 0 0 7 0 ; 6 0 −3 −2 ). Il foglio avverte: alcuni metodi per il calcolo del determinante sono più semplici di altri, «Evitate calcolacci!».

La matrice ha molti zeri, quindi conviene sviluppare più volte secondo una riga o colonna con un solo elemento non nullo. Nella matrice A − tI:

- la terza riga è (0, 0, 7 − t, 0): ha un solo elemento non nullo, in posizione (3, 3), con segno +. Sviluppando: p_{A}(t) = (7 − t) · det ( 1 − t 0 5 ; 2 1 − t 0 ; 6 0 −2 − t );
- nella matrice 3 × 3 la seconda colonna è (0, 1 − t, 0): un solo elemento non nullo, in posizione (2, 2) (segno +). Quindi il determinante è (1 − t) · det ( 1 − t 5 ; 6 −2 − t );
- det ( 1 − t 5 ; 6 −2 − t ) = (1 − t)(−2 − t) − 30 = t² + t − 32.

p_{A}(t) = (7 − t)(1 − t)(t² + t − 32).

Gli autovalori sono 7, 1 e le radici di t² + t − 32 = 0, cioè t = (−1 ± √129)/2 (circa 5,18 e −6,18). Sono quattro numeri reali distinti, quindi A è anche diagonalizzabile (capitolo 34).

Trappola d'esame: sviluppare «a caso» (per esempio secondo la prima riga) porta a determinanti 3 × 3 pieni; è l'abitudine di cercare prima la riga o la colonna con più zeri che rende l'esercizio breve. Controllo: traccia = 1 + 1 + 7 − 2 = 7 e la somma degli autovalori 7 + 1 + (−1) = 7 ✓ (la somma delle radici di t² + t − 32 è −1).

## Esercizio 7: diagonalizzabilità con un parametro

Testo. Determinare per quali k ∈ ℝ è diagonalizzabile A = ( 1 1 k ; 0 1 0 ; 0 1 2 ).

Polinomio caratteristico: sviluppando A − tI secondo la prima colonna (1 − t, 0, 0):

p_{A}(t) = (1 − t) · det ( 1 − t 0 ; 1 2 − t ) = (1 − t)² (2 − t).

Gli autovalori sono 1, con m_{a}(1) = 2, e 2, semplice (m_{g}(2) = 1 = m_{a}(2)). Resta da calcolare m_{g}(1) = 3 − rk(A − I):

A − I = ( 0 1 k ; 0 0 0 ; 0 1 1 ).

Le righe non nulle sono (0, 1, k) e (0, 1, 1): sono indipendenti se e solo se k ≠ 1. Quindi

- se k ≠ 1: rk(A − I) = 2, m_{g}(1) = 1 < 2 = m_{a}(1), A **non** è diagonalizzabile;
- se k = 1: le due righe coincidono, rk(A − I) = 1, m_{g}(1) = 2 = m_{a}(1), A è diagonalizzabile.

Risposta: **A è diagonalizzabile se e solo se k = 1.** Il parametro non cambia gli autovalori (nel polinomio caratteristico k non compare), ma cambia la molteplicità geometrica: è il caso tipico in cui bisogna calcolare i ranghi.

## Esercizio 8: autovalori e autovettori di due applicazioni lineari

Testo. Trovare autovalori e autovettori di (1) T : M(2, ℝ) → M(2, ℝ), T(A) = ᵗA; (2) T : ℝ₂[x] → ℝ₂[x], T(p(x)) = p(0) + p(1)x + p(−1)x². In entrambi i casi stabilire se T è diagonalizzabile.

**(1) La trasposta.** Si applica due volte la trasposta: T(T(A)) = ᵗ(ᵗA) = A, cioè T² = I. Se T(A) = λA con A ≠ 0, allora A = T²(A) = λ²A, quindi λ² = 1 e λ = ±1.

- λ = 1: ᵗA = A, le matrici **simmetriche**. Autospazio di dimensione 3, con base ( 1 0 ; 0 0 ), ( 0 0 ; 0 1 ), ( 0 1 ; 1 0 );
- λ = −1: ᵗA = −A, le matrici **antisimmetriche** ( 0 b ; −b 0 ). Autospazio di dimensione 1, con base ( 0 1 ; −1 0 ).

Le dimensioni degli autospazi sommano 3 + 1 = 4 = dim M(2, ℝ): T è diagonalizzabile, e nella base formata dagli autovettori elencati la matrice è diag(1, 1, 1, −1).

**(2) La valutazione.** Sulla base canonica {1, x, x²}:

- T(1) = 1 + x + x², coordinate (1, 1, 1);
- T(x) = 0 + 1·x + (−1)·x² = x − x², coordinate (0, 1, −1);
- T(x²) = 0 + 1·x + 1·x² = x + x², coordinate (0, 1, 1).

M = [T] = ( 1 0 0 ; 1 1 1 ; 1 −1 1 ). Sviluppando secondo la prima riga:

p_{M}(t) = (1 − t) · det ( 1 − t 1 ; −1 1 − t ) = (1 − t)((1 − t)² + 1) = (1 − t)(t² − 2t + 2).

Le radici di t² − 2t + 2 sono t = 1 ± i, non reali. Quindi:

- su ℝ, l'unico autovalore è 1 (m_{a} = 1): non ci sono tre autovalori reali contati con molteplicità, quindi T **non è diagonalizzabile su ℝ**; l'autovettore è (1, 1, −1), cioè il polinomio 1 + x − x². Controllo: T(1 + x − x²) = (1 + x + x²) + (x − x²) − (x + x²) = 1 + x − x² ✓;
- su ℂ, i tre autovalori 1, 1 + i, 1 − i sono distinti, quindi T è diagonalizzabile. Per λ = 1 + i: scrivendo v = (a, b, c), (M − λI)v = 0 dà a = 0, c = ib, cioè v = (0, 1, i), il polinomio x + i x². Controllo: T(x + i x²) = (x − x²) + i(x + x²) = (1 + i)x + (−1 + i)x² = (1 + i)(x + i x²) ✓. Per λ = 1 − i: v = (0, 1, −i), il polinomio x − i x².

Trappola d'esame: «diagonalizzabile» dipende dal campo. Questo T non lo è su ℝ ma lo è su ℂ: il testo dell'esercizio dice ℝ₂[x], i polinomi con coefficienti reali, quindi la risposta richiesta è «no su ℝ», con il commento sui complessi.

## Esercizio 9: matrice 3 × 3 con parametro complesso

Testo. Sia A = ( k 1 0 ; 0 0 1 ; 0 −1 0 ) con k ∈ ℂ. (1) Per k = i calcolare gli autovalori, con molteplicità algebrica e geometrica, e stabilire se A è diagonalizzabile. (2) Per quali k ∈ ℂ A è diagonalizzabile?

Sviluppando A − tI secondo la prima colonna (k − t, 0, 0):

p_{A}(t) = (k − t) · det ( −t 1 ; −1 −t ) = (k − t)(t² + 1) = (k − t)(t − i)(t + i).

Gli autovalori sono k, i, −i.

**(1) k = i.** Gli autovalori sono i con m_{a}(i) = 2 e −i con m_{a}(−i) = 1. Per l'autovalore doppio:

A − iI = ( 0 1 0 ; 0 −i 1 ; 0 −1 −i ).

La prima colonna è nulla; la seconda (1, −i, −1) e la terza (0, 1, −i) non sono proporzionali, quindi rk = 2 e m_{g}(i) = 3 − 2 = 1 < 2. L'autospazio di i è Span((1, 0, 0)). Per −i, semplice, m_{g} = m_{a} = 1. Poiché m_{g}(i) < m_{a}(i), **A non è diagonalizzabile**: ci sono solo 2 autovettori indipendenti, uno per autovalore.

**(2) Al variare di k.**

- Se k ≠ i e k ≠ −i, i tre autovalori k, i, −i sono distinti: A è diagonalizzabile (capitolo 34).
- Se k = i, non lo è (punto 1).
- Se k = −i, l'autovalore doppio è −i e A + iI = ( 0 1 0 ; 0 i 1 ; 0 −1 i ) ha rango 2 (prima colonna nulla, le altre due indipendenti), quindi m_{g}(−i) = 1 < 2: non è diagonalizzabile.

Risposta: **A è diagonalizzabile se e solo se k ≠ ±i.**

## Esercizio 10: matrice con parametro, autovalori e diagonalizzazione

Testo. Sia A = ( 2k 0 0 ; 1 0 1 ; 0 k² 0 ), k ∈ ℂ. (1) Trovare gli autovalori al variare di k. (2) Per quali k è diagonalizzabile? (3) Per k = i trovare V con V^{−1}AV diagonale.

**(1)** Sviluppando secondo la prima riga:

p_{A}(t) = (2k − t) · det ( −t 1 ; k² −t ) = (2k − t)(t² − k²) = (2k − t)(t − k)(t + k).

Gli autovalori sono 2k, k, −k.

**(2)** I tre autovalori sono distinti se 2k ≠ k, 2k ≠ −k e k ≠ −k, cioè ognuna equivale a k ≠ 0. Quindi per k ≠ 0 la matrice è diagonalizzabile (autovalori distinti). Per k = 0:

A = ( 0 0 0 ; 1 0 1 ; 0 0 0 ),

con unico autovalore 0, m_{a}(0) = 3; il rango di A è 1 (una sola riga non nulla), quindi m_{g}(0) = 3 − 1 = 2 < 3: non diagonalizzabile. Risposta: **A è diagonalizzabile se e solo se k ≠ 0.**

**(3)** Per k = i si ha 2k = 2i e k² = −1:

A = ( 2i 0 0 ; 1 0 1 ; 0 −1 0 ),

con autovalori 2i, i, −i. Si cerca un autovettore per ciascuno, risolvendo (A − λI)v = 0 con v = (x, y, z).

- λ = 2i: le righe sono 0 = 0, x − 2i y + z = 0 e −y − 2i z = 0; da y = −2iz segue x = 2iy − z = 4z − z = 3z. Autovettore (3, −2i, 1).
- λ = i: la prima riga dà i x = 0, quindi x = 0; la terza −y − i z = 0 dà y = −i z. Autovettore (0, −i, 1).
- λ = −i: la prima riga dà 3i x = 0, quindi x = 0; la terza −y + i z = 0 dà y = iz. Autovettore (0, i, 1).

Si mettono gli autovettori in colonna e gli autovalori nello stesso ordine in D:

V = ( 3 0 0 ; −2i −i i ; 1 1 1 ),   D = V^{−1}AV = diag(2i, i, −i).

Controllo di un autovettore: per v = (3, −2i, 1), A v = (6i, 3 + 1, 2i) = (6i, 4, 2i) = 2i·(3, −2i, 1) perché 2i·(−2i) = 4 ✓. V è invertibile perché gli autovettori relativi ad autovalori distinti sono indipendenti (capitolo 34).
