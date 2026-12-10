# 45. Minimi quadrati

In tutto il capitolo ℝⁿ e ℝ^{m} hanno il prodotto scalare euclideo (•) e la norma ‖v‖ = √(v • v) del capitolo 41.

## Il problema

Sia A ∈ M(m, n, ℝ) e b ∈ ℝ^{m}. Se il sistema Ax = b non ha soluzioni (cosa tipica quando le equazioni sono più delle incognite, m > n), non si può avere Ax = b: ci si accontenta di cercare l'x per cui Ax è il più vicino possibile a b.

**Definizione.** Una **soluzione ai minimi quadrati** di Ax = b è un vettore x₀ ∈ ℝⁿ tale che

‖Ax₀ − b‖ ≤ ‖Ax − b‖   per ogni x ∈ ℝⁿ.

(In parole povere: se il sistema non si può risolvere esattamente, si prende l'x che sbaglia meno, cioè che rende più piccola la lunghezza dell'errore b − Ax. Se il sistema ha soluzioni, queste sono le soluzioni ai minimi quadrati, con errore 0.)

Il nome viene dal fatto che ‖Ax − b‖² è la somma dei quadrati degli errori commessi sulle singole equazioni.

## Dalla proiezione alle equazioni normali

Sia W = Im L_{A} = Span(A¹, …, Aⁿ) ≤ ℝ^{m}, lo spazio generato dalle colonne di A. I vettori Ax, al variare di x, sono esattamente i vettori di W. Quindi cercare x₀ significa cercare il vettore di W più vicino a b, e per il capitolo 43 questo è la proiezione ortogonale pr_{W}(b). Allora

x₀ è soluzione ai minimi quadrati   ⟺   Ax₀ = pr_{W}(b)   ⟺   b − Ax₀ ∈ W^{⊥}.

Ora si traduce l'ortogonalità a W con una equazione sulle matrici. Per un y ∈ ℝ^{m}:

y ∈ W^{⊥}   ⟺   y • Ax = 0 per ogni x   ⟺   ᵗx ᵗA y = 0 per ogni x   ⟺   ᵗA y = 0.

Si usa ᵗ(Ax) = ᵗx ᵗA (capitolo 12); l'ultima equivalenza vale perché un vettore ᵗA y ∈ ℝⁿ perpendicolare a ogni x è perpendicolare anche a se stesso (x = ᵗA y), quindi è nullo. Applicando questo a y = b − Ax₀ si ottiene:

**Teorema (equazioni normali).** Un vettore x₀ ∈ ℝⁿ è una soluzione ai minimi quadrati di Ax = b se e solo se

ᵗA A x₀ = ᵗA b.

(In parole povere: per trovare la «quasi-soluzione» si moltiplica il sistema, a sinistra, per ᵗA: il nuovo sistema ᵗA A x = ᵗA b, quadrato n × n, si risolve davvero.)

Le equazioni normali hanno **sempre almeno una soluzione**, perché pr_{W}(b) ∈ W = Im L_{A}, quindi è della forma Ax₀. Il sistema ᵗA A x = ᵗA b ha n equazioni in n incognite, e ᵗA A è simmetrica n × n.

**Proposizione.** Se le colonne di A sono linearmente indipendenti (rk A = n), la matrice ᵗA A è invertibile, la soluzione ai minimi quadrati è unica e vale

x₀ = (ᵗA A)^{−1} ᵗA b.

(In parole povere: se nessuna colonna è «di troppo», le equazioni normali hanno una sola risposta e c'è una formula per trovarla.)

~Dimostrazione.~ Si mostra che ᵗA A x = 0 implica x = 0. Se ᵗA A x = 0, moltiplicando a sinistra per ᵗx si ha 0 = ᵗx ᵗA A x = ᵗ(Ax) Ax = ‖Ax‖², quindi Ax = 0; per l'indipendenza delle colonne x = 0. Dunque L_{ᵗA A} è iniettiva; essendo ᵗA A quadrata n × n, per il teorema della dimensione (capitolo 21) è anche suriettiva, quindi ᵗA A è invertibile. ∎

Il vettore che si approssima è A x₀ = pr_{W}(b) e l'**errore** b − Ax₀ è perpendicolare a tutte le colonne di A. Questo dà un controllo comodo di ogni calcolo: ᵗA (b − Ax₀) = 0.

## Esempio: la retta che approssima tre punti

Si cerca la retta y = a + ct che meglio approssima, nel senso dei minimi quadrati, i punti (0, 1), (1, 2), (2, 2). La retta passerebbe per i tre punti se a + c·0 = 1, a + c·1 = 2, a + c·2 = 2, cioè Ax = b con

A = ( 1 0 ; 1 1 ; 1 2 ),  x = (a, c),  b = (1, 2, 2).

I tre punti non sono allineati, quindi il sistema non ha soluzioni. Le colonne di A sono indipendenti. Equazioni normali:

- ᵗA A = ( 3 3 ; 3 5 ), ᵗA b = (5, 6);
- il sistema 3a + 3c = 5, 3a + 5c = 6 dà 2c = 1, quindi c = 1/2 e a = 5/3 − 1/2 = 7/6.

La retta è **y = 7/6 + (1/2) t**. Controllo: A x₀ = (7/6, 5/3, 13/6) e l'errore è b − Ax₀ = (−1/6, 1/3, −1/6). Si verifica che è perpendicolare alle colonne: (−1/6) + 1/3 − 1/6 = 0 e 0 + 1/3 − 2/6 = 0. L'errore minimo è ‖b − Ax₀‖² = 1/36 + 1/9 + 1/36 = 1/6.

## Esempio: sistema di tre equazioni in due incognite

Trovare la soluzione ai minimi quadrati di x = 1, y = 1, x + y = 3. Si scrive Ax = b, con incognita il vettore (x, y), A = ( 1 0 ; 0 1 ; 1 1 ) e b = (1, 1, 3). Le colonne sono indipendenti.

- ᵗA A = ( 2 1 ; 1 2 ) e ᵗA b = (4, 4);
- il sistema 2x + y = 4, x + 2y = 4 dà x = y = 4/3 (sommando: 3x + 3y = 8, e per simmetria x = y).

Quindi x₀ = (4/3, 4/3). Errore: b − Ax₀ = (1 − 4/3, 1 − 4/3, 3 − 8/3) = (−1/3, −1/3, 1/3), perpendicolare alla prima colonna ((−1/3) + 1/3 = 0) e alla seconda ((−1/3) + 1/3 = 0), come deve essere.

## Quando le colonne sono dipendenti

Se rk A < n, ᵗA A non è invertibile e le soluzioni ai minimi quadrati sono infinite: formano un insieme affine, perché sono le soluzioni di un sistema lineare. Resta però unico il vettore Ax₀ = pr_{W}(b): cambiano gli x₀ ma non l'approssimazione.

**Esempio.** A = ( 1 1 ; 1 1 ; 0 0 ), b = (1, 3, 5). Qui W = Span((1, 1, 0)) e pr_{W}(b) = (4/2)(1, 1, 0) = (2, 2, 0). Le equazioni normali sono ( 2 2 ; 2 2 ) x = (4, 4), cioè la sola equazione x₁ + x₂ = 2: infinite soluzioni, tutte con Ax₀ = (2, 2, 0).

Trappola d'esame: la formula x₀ = (ᵗA A)^{−1} ᵗA b si può usare solo se le colonne di A sono indipendenti; altrimenti ᵗA A non ha inversa e si risolvono le equazioni normali come un normale sistema lineare (capitolo 17). Non va inoltre confusa ᵗA A (n × n) con A ᵗA (m × m).

## Regressione lineare (informatica)

L'esempio della retta è una **regressione lineare** con una variabile. I dati osservati formano il vettore b, la matrice A contiene le caratteristiche usate per prevedere, e il modello produce il vettore Ax: i parametri x si scelgono minimizzando ‖Ax − b‖². Con più variabili esplicative si aggiungono altre colonne ad A. Le colonne indipendenti corrispondono a variabili non ridondanti: se due colonne sono proporzionali, come sopra, i parametri non sono unici, anche se le previsioni lo sono. Proiezioni ortogonali e sistemi lineari diventano così un metodo per apprendere un modello dai dati.
