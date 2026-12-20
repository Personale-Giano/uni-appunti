# 57. Le congruenze lineari

## Che cosa si cerca
**Definizione.** Una **congruenza lineare** è un'equazione aX ≡ b (mod N) con a, b ∈ ℤ, N ≥ 2 e incognita X ∈ ℤ. Risolverla vuol dire trovare **tutti** i valori di X che la soddisfano.

(In parole povere: è un'equazione di primo grado in cui conta solo il resto della divisione per N.)

Se x_{0} è una soluzione e y ≡ x_{0} (mod N), anche y è una soluzione. Le soluzioni formano quindi classi intere modulo N: come numeri interi, o non ce ne sono o sono infinite. Per esempio 2X ≡ 1 (mod 4) non ha soluzioni, perché 2X − 1 è dispari e non può essere multiplo di 4.

## Quando ci sono soluzioni
**Teorema (risolubilità).** La congruenza aX ≡ b (mod N) ha soluzioni se e solo se MCD(a, N) divide b.

**Dimostrazione.** aX ≡ b (mod N) significa N | aX − b, cioè che esiste y ∈ ℤ con aX + Ny = b. È un'equazione diofantina lineare, che ha soluzioni intere se e solo se MCD(a, N) | b (capitolo 26). ∎

Esempi: 4X ≡ 3 (mod 6) non ha soluzioni, perché MCD(4, 6) = 2 non divide 3; 4X ≡ 2 (mod 6) ne ha, perché 2 divide 2.

## Il caso a e N coprimi
Se MCD(a, N) = 1, la classe [a] è invertibile (capitolo 32). Sia [c] l'inverso: moltiplicando per c entrambi i membri si ottiene **X ≡ cb (mod N)**. La soluzione è una sola classe.

Esempio: 5X ≡ 4 (mod 22). Poiché 5 · 9 = 45 ≡ 1, si moltiplica per 9: X ≡ 36 ≡ 14 (mod 22).

## La regola generale
**Teorema (soluzioni).** Sia d = MCD(a, N) con d | b, e siano a' = a/d, b' = b/d, N' = N/d. Allora aX ≡ b (mod N) equivale ad a'X ≡ b' (mod N'), che ha una sola soluzione s modulo N'. Modulo N le soluzioni sono **d classi**: [s], [s + N'], [s + 2N'], …, [s + (d − 1)N'].

(In parole povere: si divide tutto per d, modulo compreso, si risolve l'equazione piccola e poi si riportano le soluzioni nel modulo grande.)

**Dimostrazione.** aX − b = d(a'X − b') è multiplo di N = dN' se e solo se a'X − b' è multiplo di N'. Poiché MCD(a', N') = 1, c'è un'unica classe s modulo N', cioè X = s + kN' con k ∈ ℤ. Due di questi numeri, con k e k', sono congrui modulo N se e solo se dN' | (k − k')N', cioè d | k − k'. Le classi distinte sono quindi quelle con k = 0, …, d − 1. ∎

Il metodo in sintesi:
1. calcolare d = MCD(a, N);
2. se d non divide b, non ci sono soluzioni;
3. altrimenti dividere a, b e N per d;
4. trovare l'inverso c di a' modulo N' (con Bézout, capitolo 32) e porre s ≡ cb';
5. scrivere le d soluzioni modulo N.

Trappola d'esame: si divide **anche il modulo**. E alla fine si torna al modulo di partenza: rispondere solo «X ≡ s (mod N')» è corretto come insieme di interi, ma se si chiedono le soluzioni in ℤ_{N} vanno elencate tutte le d classi.

## Esempio: 4X ≡ 2 (mod 6)
d = MCD(4, 6) = 2 divide 2. Dividendo per 2 si ha 2X ≡ 1 (mod 3). In ℤ_{3} l'inverso di [2] è [2], quindi X ≡ 2 (mod 3). Modulo 6 le soluzioni sono due: **[2] e [5]**.

Controllo: 4 · 2 = 8 ≡ 2 e 4 · 5 = 20 ≡ 2 (mod 6).

## Esempio: 12X ≡ 8 (mod 68)
- MCD(12, 68) = 4 divide 8: ci sono 4 soluzioni in ℤ_{68}.
- Dividendo per 4: 3X ≡ 2 (mod 17).
- Euclide: 17 = 5 · 3 + 2 e 3 = 1 · 2 + 1. Risalendo, 1 = 3 − 2 = 3 − (17 − 5 · 3) = 6 · 3 − 17, quindi [3]_{17}^{−1} = [6].
- Si moltiplica per 6: X ≡ 12 (mod 17).

Soluzioni in ℤ_{68}: **[12], [29], [46], [63]** (si aggiunge 17 ogni volta).

## Esempio: 9X ≡ 12 (mod 51)
MCD(9, 51) = 3 divide 12. Si ottiene 3X ≡ 4 (mod 17), e con l'inverso [6] si ha X ≡ 24 ≡ 7 (mod 17). Soluzioni modulo 51: **7, 24, 41**.

Invece 6X ≡ 15 (mod 26) non ha soluzioni, perché MCD(6, 26) = 2 non divide 15.

## Fuori dal caso lineare
Per le congruenze di grado superiore non vale nessuna di queste regole, nemmeno sul numero di soluzioni: X^{2} ≡ 2 (mod 7) ha le soluzioni 3 e 4; X^{2} ≡ 3 (mod 4) non ne ha; X^{2} ≡ 1 (mod 8) ne ha quattro, cioè 1, 3, 5, 7. Con un modulo piccolo si provano tutte le classi.
