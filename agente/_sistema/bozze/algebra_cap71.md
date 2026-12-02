# 71. Distanza, Metriche e Angoli
## Dalla norma alla distanza
Come nel cap. 70, V è uno spazio vettoriale reale con un prodotto scalare g definito positivo e la sua norma ‖ ‖. Una volta che si sa misurare la lunghezza dei vettori, si può misurare la distanza fra due punti: è la lunghezza della freccia che va dall'uno all'altro.

Dati due punti P, Q ∈ V, il vettore che va da P a Q si indica con

PQ⃗ = Q − P

(alla lavagna, registrazione 2025, c'è un disegno con gli assi, i punti P e Q e la freccia da P a Q).

**Definizione (Def. 20.10).** La **distanza** fra P e Q è

d(P, Q) = ‖Q − P‖,   quindi d : V × V → ℝ.

(In parole povere: la distanza fra due punti è la lunghezza del vettore che li unisce. Con il prodotto euclideo è la solita distanza "col righello".)

**Esempio (aggiunto, controllato).** In ℝ² con il prodotto euclideo, siano P = (1, 2) e Q = (4, 6). Allora PQ⃗ = Q − P = (3, 4) e d(P, Q) = √(9 + 16) = 5.

Come la norma, anche la distanza dipende dal prodotto scalare. Con S = ( 2 1 ; 1 1 ) (Esempio 20.9, cap. 70) la distanza fra 0 e (1, −1) è ‖(1, −1)‖ = 1, mentre con il prodotto euclideo è √2.

![A sinistra la disuguaglianza triangolare ‖v + w‖ ≤ ‖v‖ + ‖w‖; a destra la distanza d(P, Q) = ‖Q − P‖ per P = (1, 2) e Q = (4, 6).](figure/alg/triangolare_distanza.png|15)

## Le proprietà della distanza
**Proposizione (Prop. 20.11).** Per ogni P, Q, R ∈ V:
1. d(P, P) = 0 e d(P, Q) > 0 se P ≠ Q;
2. **simmetria**: d(P, Q) = d(Q, P);
3. **disuguaglianza triangolare**: d(P, Q) ≤ d(P, R) + d(R, Q).

(In parole povere: un punto ha distanza zero solo da se stesso; andare da P a Q è lungo quanto andare da Q a P; passare da un terzo punto R non accorcia mai la strada.)

La 3) è scritta come alla lavagna (registrazione 2025), con R come tappa intermedia; le dispense la scrivono d(P, R) ≤ d(P, Q) + d(Q, R), che è la stessa cosa con i nomi dei punti scambiati.

**Dimostrazione (dalle dispense; alla lavagna non è svolta).** Si usano le proprietà della norma del cap. 70.
1. d(P, P) = ‖P − P‖ = ‖0‖ = 0; se P ≠ Q, allora Q − P ≠ 0 e d(P, Q) = ‖Q − P‖ > 0 per la positività.
2. P − Q = (−1)(Q − P), quindi per l'omogeneità d(Q, P) = ‖P − Q‖ = |−1| · ‖Q − P‖ = d(P, Q).
3. Si spezza il vettore passando da R: Q − P = (R − P) + (Q − R). Per la disuguaglianza triangolare della norma

d(P, Q) = ‖(R − P) + (Q − R)‖ ≤ ‖R − P‖ + ‖Q − R‖ = d(P, R) + d(R, Q). ∎

## Che cos'è una metrica
Il docente chiude la lezione dando un nome a tutte le funzioni che si comportano come una distanza (registrazione 2025; nelle dispense questa definizione non c'è).

**Definizione.** Una funzione d : V × V → ℝ che soddisfa le proprietà 1), 2) e 3) della Prop. 20.11 si chiama **metrica** (o **distanza**).

(In parole povere: "metrica" è il nome generale per qualunque modo ragionevole di misurare distanze, cioè che dà zero solo fra un punto e se stesso, è simmetrico e rispetta la disuguaglianza triangolare. La distanza d(P, Q) = ‖Q − P‖ che viene da un prodotto scalare definito positivo è un esempio.)

## Angoli fra vettori
Questa parte e la successiva sono nelle dispense (§20.E e §20.F) ma non nella lezione: nella registrazione 2025 il video finisce con la definizione di metrica.

La disuguaglianza di Cauchy-Schwarz dice che, per v, w ≠ 0,

−1 ≤ g(v, w) / (‖v‖ · ‖w‖) ≤ 1,

e un numero fra −1 e 1 è il coseno di uno e un solo angolo fra 0 e π. Questo permette di definire l'angolo con un prodotto scalare qualsiasi.

**Definizione (Def. 20.12).** Sia g un prodotto scalare definito positivo su V. L'**angolo** fra due vettori non nulli v, w ∈ V è il numero ϑ ∈ [0, π] tale che

cos ϑ = g(v, w) / (‖v‖ · ‖w‖),   cioè   ϑ = arccos( g(v, w) / (‖v‖ · ‖w‖) ).

(In parole povere: si divide il prodotto scalare per le due lunghezze e si ottiene il coseno dell'angolo. Cauchy-Schwarz garantisce che il risultato stia fra −1 e 1, quindi l'angolo esiste sempre.)

Poiché ‖v‖ e ‖w‖ sono positivi, il segno di cos ϑ è quello di g(v, w):
- g(v, w) > 0: angolo **acuto**;
- g(v, w) = 0: angolo **retto**;
- g(v, w) < 0: angolo **ottuso**.

**Esempio (aggiunto, controllato).** In ℝ² con il prodotto euclideo, per v = (1, 2) e w = (3, −1) (cap. 70) si ha g(v, w) = 1, ‖v‖ = √5, ‖w‖ = √10, quindi cos ϑ = 1/√50 = √2/10 ≈ 0,141 e ϑ ≈ 81,9°: un angolo acuto, quasi retto.

**Collegamento con l'informatica: la similarità coseno (dalle dispense).** In molte applicazioni di intelligenza artificiale una parola, un documento o un'immagine viene rappresentato da un vettore x ∈ ℝⁿ, detto ~embedding~. Per confrontare due rappresentazioni x e y si usa spesso la **similarità coseno**

sim(x, y) = g(x, y) / (‖x‖ · ‖y‖) = cos ϑ,

con g il prodotto euclideo. Dipende solo dall'angolo, non dalle lunghezze dei due vettori. Se gli embedding sono normalizzati (‖x‖ = ‖y‖ = 1) la similarità coseno è semplicemente il prodotto scalare g(x, y). Vettori che puntano in direzioni simili hanno similarità vicina a 1.

## Esercizio (Esercizio 20.13 delle dispense; svolgimento aggiunto, controllato)
Su ℝ² si considera il prodotto scalare g(x, y) = 2x_{1}y_{1} + x_{1}y_{2} + x_{2}y_{1} + 2x_{2}y_{2}.

**1. Matrice e forma quadratica.** La matrice nella base canonica ha come entrate g(e_{i}, e_{j}) (cap. 67): g(e_{1}, e_{1}) = 2, g(e_{1}, e_{2}) = g(e_{2}, e_{1}) = 1, g(e_{2}, e_{2}) = 2, quindi

S = ( 2 1 ; 1 2 ),   q_{S}(x) = 2x_{1}^{2} + 2x_{1}x_{2} + 2x_{2}^{2}

(regola del cap. 69: il 2 davanti a x_{1}x_{2} è 1 + 1).

**2. g è definito positivo.** Completando il quadrato:

q_{S}(x) = 2(x_{1} + ½ x_{2})^{2} + (3/2) x_{2}^{2}.

È una somma di termini ≥ 0, nulla solo se x_{2} = 0 e x_{1} + ½ x_{2} = 0, cioè solo per x = 0. Quindi q_{S}(x) > 0 per ogni x ≠ 0 e g è definito positivo (cap. 69).

**3. Norme di e_{1}, e_{2} e angolo.** ‖e_{1}‖ = √g(e_{1}, e_{1}) = √2 e ‖e_{2}‖ = √2. Poi g(e_{1}, e_{2}) = 1, quindi

cos ϑ = 1 / (√2 · √2) = 1/2,   ϑ = π/3.

Con questo prodotto scalare e_{1} ed e_{2} non sono perpendicolari: formano un angolo di 60°.

**4. Matrice nella base B = {(1, 1), (1, −1)}.** La matrice del cambio di base verso la canonica ha in colonna i vettori di B: M = ( 1 1 ; 1 −1 ). Con la formula del cap. 68:

[g]_{B} = ᵗM S M = ( 1 1 ; 1 −1 ) · ( 2 1 ; 1 2 ) · ( 1 1 ; 1 −1 ) = ( 1 1 ; 1 −1 ) · ( 3 1 ; 3 −1 ) = ( 6 0 ; 0 2 ).

Controllo diretto: g((1, 1), (1, 1)) = q_{S}(1, 1) = 2 + 2 + 2 = 6, g((1, −1), (1, −1)) = q_{S}(1, −1) = 2 − 2 + 2 = 2, g((1, 1), (1, −1)) = 0. In questa base la matrice è diagonale: per g i due vettori di B formano un angolo retto.
