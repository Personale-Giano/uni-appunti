# 48. Il prodotto vettoriale

Il prodotto scalare prende due vettori e dà un numero. Il **prodotto vettoriale**, che in questo corso è definito solo in ℝ³, prende due vettori e dà un vettore: quello perpendicolare a entrambi. Serve per descrivere piani, aree, volumi e distanze nello spazio. Anche qui ℝ³ ha il prodotto scalare euclideo (•).

## Definizione

**Definizione.** Siano v = (v₁, v₂, v₃) e w = (w₁, w₂, w₃) in ℝ³. Il **prodotto vettoriale** di v e w è il vettore

v × w = ( v₂w₃ − v₃w₂ ,  v₃w₁ − v₁w₃ ,  v₁w₂ − v₂w₁ ) ∈ ℝ³.

(In parole povere: a ogni coppia di vettori dello spazio si associa un terzo vettore, calcolato con una formula fissa; si vedrà che è perpendicolare a entrambi e lungo quanto l'area del parallelogramma che essi formano.)

Per ricordare la formula conviene guardare la matrice 3 × 2 che ha v e w per colonne. Detto dᵢ il determinante della sottomatrice 2 × 2 che si ottiene cancellando la riga i-esima:

- d₁ = det ( v₂ w₂ ; v₃ w₃ ), d₂ = det ( v₁ w₁ ; v₃ w₃ ), d₃ = det ( v₁ w₁ ; v₂ w₂ );

si ha v × w = (d₁, −d₂, d₃). Il segno meno al centro è il segno a scacchiera dei cofattori (capitolo 13).

**Regola mnemonica.** Si ottiene lo stesso vettore sviluppando, secondo la terza colonna, il «determinante»

v × w = det ( v₁ w₁ e₁ ; v₂ w₂ e₂ ; v₃ w₃ e₃ ) = d₁ e₁ − d₂ e₂ + d₃ e₃.

È solo una regola per ricordare la formula: quella non è una vera matrice, perché la terza colonna è fatta di vettori (e₁, e₂, e₃ sono i vettori della base canonica) e non di numeri.

**Esempio.** Si calcola (1, 1, 0) × (2, 0, 1). Qui v = (1, 1, 0) e w = (2, 0, 1), quindi:

- d₁ = det ( 1 0 ; 0 1 ) = 1;
- d₂ = det ( 1 2 ; 0 1 ) = 1, che entra col segno meno;
- d₃ = det ( 1 2 ; 1 0 ) = −2.

Allora (1, 1, 0) × (2, 0, 1) = (1, −1, −2). Con la formula diretta: v₂w₃ − v₃w₂ = 1·1 − 0·0 = 1; v₃w₁ − v₁w₃ = 0·2 − 1·1 = −1; v₁w₂ − v₂w₁ = 1·0 − 1·2 = −2. Altro esempio: e₁ × e₂ = (0, 0, 1) = e₃.

Scambiando i fattori il risultato cambia segno: (2, 0, 1) × (1, 1, 0) = (−1, 1, 2). Il prodotto vettoriale non è commutativo (la formula sopra mostra v × w = −w × v; il capitolo 49 raccoglie le proprietà).

## Perpendicolare a entrambi

**Proposizione.** Il vettore v × w è ortogonale sia a v sia a w.

(In parole povere: il vettore v × w punta «fuori» dal piano in cui stanno v e w, come un palo piantato sul pavimento.)

~Dimostrazione.~ Si calcola il prodotto scalare con v:

(v × w) • v = d₁v₁ − d₂v₂ + d₃v₃ = det ( v₁ w₁ v₁ ; v₂ w₂ v₂ ; v₃ w₃ v₃ ).

L'ultima uguaglianza è lo sviluppo di Laplace secondo la terza colonna (i cofattori sono d₁, −d₂, d₃). Quel determinante è nullo perché la matrice ha due colonne uguali. Analogamente (v × w) • w = 0, con la matrice che ha la seconda e la terza colonna uguali a w. ∎

**Corollario.** v × w è ortogonale a tutto Span(v, w): per bilinearità del prodotto scalare, se è perpendicolare a v e a w lo è a ogni loro combinazione lineare.

Con l'esempio: (1, −1, −2) • (1, 1, 0) = 1 − 1 = 0 e (1, −1, −2) • (2, 0, 1) = 2 − 2 = 0. Un modo veloce per controllare un prodotto vettoriale è fare questi due prodotti scalari.

## Quando il prodotto vettoriale è zero

**Proposizione.** v × w = 0 se e solo se v e w sono linearmente dipendenti.

(In parole povere: il vettore perpendicolare «sparisce» solo quando i due vettori stanno sulla stessa retta, perché allora non c'è un piano da cui uscire.)

~Dimostrazione.~ Se v = 0 o w = 0 la formula dà 0. Se w = λv, ogni componente di v × w si annulla (per esempio v₂w₃ − v₃w₂ = λ(v₂v₃ − v₃v₂) = 0). Viceversa supponiamo d₁ = d₂ = d₃ = 0 e v ≠ 0, per esempio v₁ ≠ 0 (gli altri casi sono analoghi). Da d₃ = v₁w₂ − v₂w₁ = 0 si ricava w₂ = (w₁/v₁) v₂; da d₂ = v₁w₃ − v₃w₁ = 0 si ricava w₃ = (w₁/v₁) v₃; e w₁ = (w₁/v₁) v₁. Quindi w = (w₁/v₁) v: i due vettori sono dipendenti. ∎

La dispensa dimostra la stessa cosa osservando che d₁ = d₂ = d₃ = 0 equivale a rk(v | w) ≤ 1.

Trappola d'esame: la condizione è «dipendenti» (uno dei due è multiplo dell'altro, compreso il caso di un vettore nullo); la formula «multipli l'uno dell'altro» scritta alla lavagna (registrazione 2025) è imprecisa: per v = 0 e w ≠ 0 si ha v × w = 0, ma w non è un multiplo di v. Inoltre v × w = 0 non vuol dire che uno dei due sia nullo: (1, 2, 3) × (2, 4, 6) = 0.

## Una base di ℝ³ dal prodotto vettoriale

**Corollario.** Se v e w sono linearmente indipendenti, la terna v, w, v × w è una base di ℝ³.

(In parole povere: dati due vettori indipendenti, il prodotto vettoriale fornisce subito il terzo vettore che manca per fare una base.)

~Dimostrazione.~ Poiché v e w sono indipendenti, v × w ≠ 0. Inoltre v × w è ortogonale a Span(v, w), quindi non appartiene a questo piano (un vettore non nullo non è ortogonale a se stesso); perciò v, w, v × w sono tre vettori indipendenti, cioè una base di ℝ³ (capitolo 10). ∎

Esempio: (1, 1, 0), (2, 0, 1), (1, −1, −2) è una base di ℝ³; il determinante della matrice che ha questi vettori per colonne vale 6, diverso da zero (il capitolo 49 mostra perché vale proprio ‖v × w‖² = 6 e perché è positivo).

## Uso: una direzione perpendicolare a un piano

Quando serve un vettore perpendicolare al piano Span(v, w) si calcola v × w. Esempio: il piano generato da (1, 1, 0) e (2, 0, 1) ha come vettore perpendicolare (1, −1, −2), e la sua equazione cartesiana è x − y − 2z = 0 (capitolo 50).
