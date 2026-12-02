# 68. Cambio di Base per i Prodotti Scalari e Matrici Congruenti
## Da dove si riparte
La lezione 20 si apre (registrazione 2025) con la tabella dei paralleli fra endomorfismi e prodotti scalari costruita alla fine della lezione precedente (cap. 67): un endomorfismo T e una base B danno la matrice [T]^{B}_{B}, un prodotto scalare g e una base B danno la matrice simmetrica [g]_{B}; nella base canonica si ritrovano A e S; con le coordinate si calcolano [T(v)]_{B} = [T]^{B}_{B} [v]_{B} e g(v, w) = ᵗ[v]_{B} [g]_{B} [w]_{B}.

Nella teoria degli endomorfismi c'era un'altra riga importante: come cambia la matrice quando si cambia base. Il docente la ricorda accanto alla tabella (registrazione 2025). Siano B e B′ due basi di V, sia T : V → V lineare e sia

M = [I_{V}]^{B′}_{B}

la matrice del cambio di base da B′ a B (cap. 52): la sua colonna i-esima è il vettore delle coordinate [v′_{i}]_{B} dell'i-esimo vettore di B′ nella base B. Allora le matrici A = [T]^{B}_{B} e A′ = [T]^{B′}_{B′} soddisfano

A′ = M^{−1} A M,

cioè A e A′ sono simili (cap. 54). La domanda della lezione è: che cosa succede alla matrice di un prodotto scalare?

## La formula del cambio di base
Siano g : V × V → ℝ un prodotto scalare, B = {v_{1}, …, v_{n}} e B′ = {v′_{1}, …, v′_{n}} due basi di V, e siano S = [g]_{B} e S′ = [g]_{B′} le due matrici associate allo stesso g. Con M = [I_{V}]^{B′}_{B} come sopra, indichiamo con M^{i} la colonna i-esima di M, cioè M^{i} = [v′_{i}]_{B} (notazione per colonne del cap. 27).

**Proposizione (Prop. 20.1).** Le matrici di uno stesso prodotto scalare in due basi B e B′ sono legate da

S′ = ᵗM · S · M,   dove M = [I_{V}]^{B′}_{B}.

(In parole povere: per avere la matrice del prodotto scalare nella base nuova si mette la matrice del cambio di base a destra e la sua trasposta a sinistra.)

**Dimostrazione (alla lavagna, registrazione 2025).** Si calcola l'entrata (i, j) di S′ con la formula delle coordinate del cap. 67, usando la base B:
1. S′_{ij} = g(v′_{i}, v′_{j}), per definizione di matrice associata nella base B′;
2. g(v′_{i}, v′_{j}) = ᵗ[v′_{i}]_{B} · [g]_{B} · [v′_{j}]_{B}, per la formula g(v, w) = ᵗ[v]_{B} [g]_{B} [w]_{B} (cap. 67);
3. ᵗ[v′_{i}]_{B} · S · [v′_{j}]_{B} = ᵗ(M^{i}) · S · M^{j}, perché le coordinate di v′_{i} in B sono proprio la colonna i di M;
4. ᵗ(M^{i}) è la riga i-esima di ᵗM: trasporre scambia righe e colonne. Quindi ᵗ(M^{i}) · S · M^{j} = (ᵗM)_{i} · S · M^{j};
5. (riga i di ᵗM) · S · (colonna j di M) è, per la definizione del prodotto righe per colonne, l'entrata (i, j) della matrice ᵗM S M.

Quindi S′ e ᵗM S M hanno le stesse entrate, cioè S′ = ᵗM S M. ∎

**Trabocchetto d'esame.** Le due formule si somigliano ma sono diverse:
- endomorfismi: A′ = M^{−1} A M (a sinistra c'è l'**inversa** di M);
- prodotti scalari: S′ = ᵗM S M (a sinistra c'è la **trasposta** di M).

La M è la stessa nei due casi (colonne = coordinate dei vettori nuovi nella base vecchia). In generale ᵗM ≠ M^{−1}, quindi le due formule danno risultati diversi. Un modo per ricordarlo (osservazione aggiunta): ᵗM S M è di nuovo simmetrica, perché ᵗ(ᵗM S M) = ᵗM ᵗS M = ᵗM S M; con M^{−1} S M questo in generale non succede, e la matrice di un prodotto scalare deve essere simmetrica (cap. 67).

## Un esempio già incontrato
**Esempio dalla lavagna (registrazione 2025).** Sia S = ( 1 2 ; 2 3 ) e sia g_{S} il suo prodotto scalare su ℝ². Si vuole la matrice di g_{S} nella base B′ = {(0, 1), (1, 1)}.

Si parte dalla base canonica B = {e_{1}, e_{2}}, dove [g_{S}]_{B} = S (cap. 67). La matrice del cambio di base da B′ alla canonica ha in colonna i vettori di B′ (cap. 52):

M = [I_{V}]^{B′}_{B} = ( 0 1 ; 1 1 ).

Qui M è simmetrica, quindi ᵗM = M. Il docente calcola prima S · M e poi moltiplica a sinistra:

S · M = ( 1 2 ; 2 3 ) · ( 0 1 ; 1 1 ) = ( 2 3 ; 3 5 ),

S′ = ᵗM · (S M) = ( 0 1 ; 1 1 ) · ( 2 3 ; 3 5 ) = ( 3 5 ; 5 8 ).

È la stessa matrice trovata nel cap. 67 calcolando a mano i tre prodotti g_{S}(v_{1}, v_{1}) = 3, g_{S}(v_{1}, v_{2}) = 5, g_{S}(v_{2}, v_{2}) = 8: la formula dà lo stesso risultato in un colpo solo.

**Esempio (Esempio 20.2 delle dispense).** Per il prodotto scalare euclideo di ℝ² la matrice nella base canonica è I_{2}. Nella base B = {(1, 0), (1, 1)} la matrice del cambio di base verso la canonica è M = ( 1 1 ; 0 1 ) e quindi

[g]_{B} = ᵗM · I_{2} · M = ᵗM M = ( 1 0 ; 1 1 ) · ( 1 1 ; 0 1 ) = ( 1 1 ; 1 2 ),

come trovato nel cap. 67 con i prodotti scalari dei vettori della base.

## Matrici congruenti
Per gli endomorfismi, la formula A′ = M^{−1}AM aveva portato a dare un nome alle matrici legate in quel modo: matrici simili (cap. 54). Il docente fa lo stesso per i prodotti scalari (registrazione 2025; nelle dispense la parola non compare).

**Definizione.** Due matrici simmetriche S, S′ ∈ S(n) si dicono **congruenti** se esiste una matrice invertibile M ∈ M(n) tale che

S′ = ᵗM · S · M.

(In parole povere: due matrici simmetriche sono congruenti quando descrivono lo stesso prodotto scalare visto da due basi diverse. È come fotografare lo stesso oggetto da due angolazioni: le foto sono diverse, l'oggetto è uno solo.)

Il collegamento con il cambio di base va in entrambe le direzioni: due matrici dello stesso prodotto scalare in due basi sono congruenti (Prop. 20.1, perché la matrice del cambio di base è invertibile, cap. 52); viceversa, se S′ = ᵗMSM con M invertibile, le colonne di M formano una base B′ di ℝⁿ e S′ è la matrice di g_{S} in quella base (osservazione aggiunta, è la stessa dimostrazione letta al contrario).

**Osservazione (alla lavagna, registrazione 2025).** La congruenza è una **relazione di equivalenza** su S(n):
1. **riflessiva**: S è congruente a S;
2. **simmetrica**: se S è congruente a S′, allora S′ è congruente a S;
3. **transitiva**: se S è congruente a S′ e S′ è congruente a S″, allora S è congruente a S″.

Alla lavagna le tre proprietà sono solo elencate. La verifica è breve (aggiunta, controllata):
1. basta M = I_{n}: ᵗI_{n} S I_{n} = S;
2. se S′ = ᵗM S M, moltiplicando a sinistra per ᵗ(M^{−1}) = (ᵗM)^{−1} e a destra per M^{−1} si ottiene S = ᵗ(M^{−1}) S′ M^{−1}, e M^{−1} è invertibile;
3. se S′ = ᵗM S M e S″ = ᵗN S′ N, allora S″ = ᵗN ᵗM S M N = ᵗ(MN) S (MN), e MN è invertibile, con inversa N^{−1}M^{−1} (lo stesso conto della transitività della similitudine, cap. 54).

## Congruenti ma non simili
Simili e congruenti sono due relazioni diverse, e il docente lo mostra con un esempio (registrazione 2025).

**Esempio dalla lavagna.** Siano S = I_{2} = ( 1 0 ; 0 1 ) e S′ = ( 4 0 ; 0 1 ).
- **Sono congruenti.** Con M = ( 2 0 ; 0 1 ), che è invertibile, si ha ᵗM S M = M · I_{2} · M = ( 2 0 ; 0 1 ) · ( 2 0 ; 0 1 ) = ( 4 0 ; 0 1 ) = S′.
- **Non sono simili.** Matrici simili hanno lo stesso determinante, la stessa traccia, lo stesso rango e gli stessi autovalori (cap. 54 e cap. 61). Qui det S = 1 mentre det S′ = 4; anche le tracce (2 e 5) e gli autovalori ({1} e {1, 4}) sono diversi.

In termini di prodotti scalari: I_{2} è il prodotto euclideo; S′ è lo stesso prodotto euclideo letto nella base {(2, 0), (0, 1)}, cioè le colonne di M (si ha g((2, 0), (2, 0)) = 4 e g((0, 1), (0, 1)) = 1). Raddoppiare un vettore della base cambia la matrice del prodotto scalare in un modo che la similitudine non permette.

## Che cosa hanno in comune due matrici congruenti
Il determinante non si conserva, ma qualcosa sì. Il docente lo ricava alla lavagna (registrazione 2025). Se S′ = ᵗM S M, per il teorema di Binet (cap. 36) e perché det(ᵗM) = det M (cap. 32):

det S′ = det(ᵗM S M) = det(ᵗM) · det S · det M = (det M)² · det S.

Poiché M è invertibile, det M ≠ 0 e quindi (det M)² > 0. Ne segue:

**Proposizione (alla lavagna).** Se S e S′ sono congruenti, **det S e det S′ hanno lo stesso segno**: entrambi positivi, entrambi negativi o entrambi nulli.

(In parole povere: cambiando base il determinante della matrice di un prodotto scalare può cambiare valore, ma non segno, perché viene moltiplicato per un quadrato positivo.)

Nell'esempio precedente det S = 1 e det S′ = 4 = 2² · 1: diversi, ma tutti e due positivi. Un esempio d'uso (aggiunto, controllato): la matrice ( 1 2 ; 2 3 ) ha determinante −1, la matrice I_{2} ha determinante 1, quindi le due matrici **non** sono congruenti, e g_{S} con S = ( 1 2 ; 2 3 ) non può essere il prodotto euclideo letto in un'altra base. È coerente con quanto visto nel cap. 66: quel prodotto scalare non è definito positivo (g_{S}((2, −1), (2, −1)) = −1), mentre l'euclideo lo è in qualunque base.

Il segno del determinante è solo un primo invariante della congruenza; la vera proprietà in comune, dice il docente (registrazione 2025), è che il numero di autovalori positivi e il numero di autovalori negativi non cambiano; precisa però che non la dimostrerà. Intanto il docente passa a un altro modo di guardare un prodotto scalare: il valore g(x, x) di un vettore con se stesso, cioè la forma quadratica.
