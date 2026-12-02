# 69. Forme Quadratiche
## Polinomi omogenei
Un prodotto scalare g prende due vettori. Se gli si dà lo stesso vettore due volte, g(x, x), si ottiene una funzione di un vettore solo, ed è un polinomio di un tipo particolare. Serve prima una parola.

Un polinomio nelle variabili x_{1}, …, x_{n} si dice **omogeneo** se tutti i suoi monomi hanno lo stesso grado (alla lavagna, registrazione 2025: «somma di monomi dello stesso grado»). Esempi dalle dispense:
- x_{1} + x_{2} − 3x_{3} è omogeneo di grado 1;
- 2x_{1}x_{2} − x_{3}^{2} + x_{1}x_{3} è omogeneo di grado 2;
- x_{1}^{3} − x_{2}x_{3}^{2} è omogeneo di grado 3.

Invece x_{1}^{2} + x_{2} non è omogeneo: un monomio ha grado 2, l'altro grado 1.

## Che cos'è una forma quadratica
**Definizione (Def. 20.3).** Una **forma quadratica** su ℝⁿ è un polinomio omogeneo di grado 2 nelle variabili x_{1}, …, x_{n}.

(In parole povere: una forma quadratica è una somma di termini "di secondo grado", cioè quadrati come x_{1}^{2} e prodotti di due variabili come x_{1}x_{2}, ognuno con il suo coefficiente. Niente termini di primo grado, niente costanti.)

**Esempi dalla lavagna (registrazione 2025).** In ℝ², con x = (x_{1}, x_{2}):
- q(x) = x_{1}^{2} + x_{2}^{2};
- q(x) = x_{1}^{2} + 3x_{1}x_{2} + 5x_{2}^{2};
- q(x) = 7x_{1}^{2} − 5x_{1}x_{2} + 6x_{2}^{2}.

**Come si scrive in generale (alla lavagna).** In ℝⁿ i monomi di grado 2 sono x_{1}^{2}, x_{1}x_{2}, …, x_{1}x_{n}, x_{2}x_{1}, x_{2}^{2}, …: sono tutti della forma x_{i}x_{j}. Quindi una forma quadratica su ℝⁿ si può sempre scrivere come

q(x) = Σ_{i=1}^{n} Σ_{j=1}^{n} a_{ij} x_{i} x_{j}

per opportuni numeri a_{ij}. Il docente la mette accanto alla formula del prodotto scalare g_{S} del cap. 66:

g_{S}(x, y) = Σ_{i=1}^{n} Σ_{j=1}^{n} S_{ij} x_{i} y_{j}.

Le due somme si somigliano: se in g_{S} si mette y = x, si ottiene proprio una somma di termini S_{ij} x_{i} x_{j}, cioè una forma quadratica.

## La forma quadratica di una matrice simmetrica
**Definizione.** Data una matrice simmetrica S ∈ S(n), la **forma quadratica associata** a S è

q_{S}(x) = g_{S}(x, x) = ᵗx S x,   per x = (x_{1}, …, x_{n}) ∈ ℝⁿ.

(In parole povere: si prende il prodotto scalare g_{S} e gli si dà lo stesso vettore in entrambi i posti. Il risultato è un numero che dipende da un vettore solo, e come funzione delle coordinate è un polinomio omogeneo di grado 2.)

**Esempio dalla lavagna (registrazione 2025).** Sia S = ( 3 2 ; 2 5 ) ∈ S(2). Si calcola prima S per x, poi la riga ᵗx per il risultato:

q_{S}(x_{1}, x_{2}) = (x_{1} x_{2}) · ( 3 2 ; 2 5 ) · ( x_{1} ; x_{2} ) = (x_{1} x_{2}) · ( 3x_{1} + 2x_{2} ; 2x_{1} + 5x_{2} )

= x_{1}(3x_{1} + 2x_{2}) + x_{2}(2x_{1} + 5x_{2}) = 3x_{1}^{2} + 4x_{1}x_{2} + 5x_{2}^{2}.

Alla lavagna il docente fa vedere da dove viene ogni coefficiente:
- il 3 davanti a x_{1}^{2} è l'entrata (1, 1) di S;
- il 5 davanti a x_{2}^{2} è l'entrata (2, 2);
- il 4 davanti a x_{1}x_{2} è la **somma delle due entrate fuori diagonale**, 2 + 2: il termine x_{1}x_{2} compare due volte, una come S_{12} x_{1}x_{2} e una come S_{21} x_{2}x_{1}.

**Esempio 3 × 3 dalla lavagna.** Sia S = ( 3 1 0 ; 1 1 5 ; 0 5 1 ). Con la stessa regola, senza fare il prodotto per esteso:
- diagonale: 3x_{1}^{2}, x_{2}^{2}, x_{3}^{2};
- entrate (1, 2) e (2, 1), entrambe 1: 2x_{1}x_{2};
- entrate (1, 3) e (3, 1), entrambe 0: nessun termine x_{1}x_{3};
- entrate (2, 3) e (3, 2), entrambe 5: 10x_{2}x_{3}.

Quindi q_{S}(x_{1}, x_{2}, x_{3}) = 3x_{1}^{2} + 2x_{1}x_{2} + x_{2}^{2} + x_{3}^{2} + 10x_{2}x_{3} (controllato con il prodotto ᵗx S x).

**Regola pratica (da S a q).** Il coefficiente di x_{i}^{2} è S_{ii}; il coefficiente di x_{i}x_{j}, con i < j, è S_{ij} + S_{ji} = 2S_{ij}.

## Dalla forma quadratica alla matrice
Si può fare anche il viaggio al contrario: data q, trovare la matrice simmetrica S con q = q_{S}. Le dispense dicono che la risposta esiste ed è unica.

**Proposizione (Prop. 20.4).** Ogni forma quadratica q su ℝⁿ si scrive in modo unico come

q(x) = g_{S}(x, x) = Σ_{i,j=1}^{n} x_{i} S_{ij} x_{j}

per un'opportuna matrice **simmetrica** S ∈ S(n).

(In parole povere: a ogni forma quadratica corrisponde una e una sola matrice simmetrica. I coefficienti dei quadrati vanno sulla diagonale; il coefficiente di ogni prodotto misto x_{i}x_{j} si divide a metà fra le due caselle (i, j) e (j, i).)

**Dimostrazione (dalle dispense).** Raccogliendo i termini uguali (x_{i}x_{j} = x_{j}x_{i}), una forma quadratica si scrive

q(x) = Σ_{1 ≤ i ≤ j ≤ n} a_{ij} x_{i} x_{j},

cioè con un solo coefficiente per ogni quadrato x_{i}^{2} (i = j) e uno solo per ogni prodotto misto x_{i}x_{j} (i < j). Si pone

S_{ii} = a_{ii},   S_{ij} = S_{ji} = ½ a_{ij} per i < j.

S è simmetrica per costruzione e, per la regola pratica, q_{S} ha coefficiente S_{ii} = a_{ii} davanti a x_{i}^{2} e 2S_{ij} = a_{ij} davanti a x_{i}x_{j}: quindi q_{S} = q. La costruzione è obbligata: se S è simmetrica e q_{S} = q, confrontando i coefficienti si deve avere S_{ii} = a_{ii} e 2S_{ij} = a_{ij}, cioè proprio la S trovata. ∎

**Esempio dalla lavagna (dopo la pausa, registrazione 2025).** Sia q(x_{1}, x_{2}, x_{3}) = −x_{1}^{2} + 2x_{1}x_{2} + 4x_{1}x_{3} − x_{3}^{2}. Si cerca S con q = q_{S}. Il docente scrive la matrice un'entrata alla volta:
1. coefficiente di x_{1}^{2}: −1, va in posizione (1, 1);
2. coefficiente di x_{1}x_{2}: 2, metà (cioè 1) in (1, 2) e metà in (2, 1);
3. coefficiente di x_{1}x_{3}: 4, metà (cioè 2) in (1, 3) e metà in (3, 1);
4. x_{2}^{2} e x_{2}x_{3} non compaiono: zeri in (2, 2), (2, 3), (3, 2);
5. coefficiente di x_{3}^{2}: −1, va in posizione (3, 3).

S = ( −1 1 2 ; 1 0 0 ; 2 0 −1 ).

Controllo: ᵗx S x = −x_{1}^{2} + 2x_{1}x_{2} + 4x_{1}x_{3} − x_{3}^{2}.

**Esempio (Esempio 20.5 delle dispense).** Le matrici simmetriche

( 1 −3 ; −3 0 ),   ( 1 0 0 ; 0 1 0 ; 0 0 −1 ),   ( 0 1 1 ; 1 0 1 ; 1 1 0 )

definiscono rispettivamente le forme quadratiche x_{1}^{2} − 6x_{1}x_{2}, x_{1}^{2} + x_{2}^{2} − x_{3}^{2} e 2x_{1}x_{2} + 2x_{2}x_{3} + 2x_{3}x_{1}. Viceversa q(x) = x_{1}^{2} + 4x_{1}x_{2} − x_{2}^{2} + 4x_{3}^{2} è descritta da S = ( 1 2 0 ; 2 −1 0 ; 0 0 4 ).

**Trabocchetto d'esame.** L'errore più comune è dimenticare la metà: per q = x_{1}^{2} + 4x_{1}x_{2} + 3x_{2}^{2} la matrice è ( 1 2 ; 2 3 ), **non** ( 1 4 ; 4 3 ) (che darebbe 8x_{1}x_{2}). Attenzione anche alla parola "simmetrica" nella Prop. 20.4: con matrici qualsiasi l'unicità si perde. Per esempio (aggiunto, controllato) anche la matrice non simmetrica ( 3 4 ; 0 5 ) dà ᵗx ( 3 4 ; 0 5 ) x = 3x_{1}^{2} + 4x_{1}x_{2} + 5x_{2}^{2}, la stessa forma della ( 3 2 ; 2 5 ) vista sopra; la matrice simmetrica invece è una sola.

## Forme quadratiche e prodotti definiti positivi
Ricordando la definizione del cap. 64, g_{S} è definito positivo quando g_{S}(x, x) > 0 per ogni x ≠ 0. Con la forma quadratica questo si scrive in una riga (dispense; alla lavagna compare come «cioè» all'inizio del paragrafo sulle norme):

g_{S} definito positivo  ⟺  q_{S}(x) > 0 per ogni x ≠ 0.

Quindi per decidere se un prodotto scalare è definito positivo basta studiare il segno di un solo polinomio.

**Esempio (aggiunto, controllato).** Per S = ( 3 2 ; 2 5 ) si ha q_{S} = 3x_{1}^{2} + 4x_{1}x_{2} + 5x_{2}^{2}. Completando il quadrato:

q_{S}(x) = 3(x_{1} + ⅔ x_{2})^{2} + (11/3) x_{2}^{2}.

È una somma di due termini ≥ 0; è zero solo se x_{2} = 0 e x_{1} + ⅔ x_{2} = 0, cioè solo per x = 0. Quindi q_{S}(x) > 0 per ogni x ≠ 0 e g_{S} è definito positivo.

**Controesempi (aggiunti, controllati).**
- Per S = ( 1 −3 ; −3 0 ) (Esempio 20.5) si ha q_{S}(1, 1) = 1 − 6 = −5 < 0: g_{S} non è definito positivo.
- Per S = ( 1 2 ; 2 3 ) si ha q_{S} = x_{1}^{2} + 4x_{1}x_{2} + 3x_{2}^{2} e q_{S}(2, −1) = 4 − 8 + 3 = −1 < 0, come già trovato nel cap. 66.

Da qui in poi, come dicono le dispense, si assume sempre che il prodotto scalare sia definito positivo: è l'ipotesi che serve per parlare di lunghezze (cap. 70).
