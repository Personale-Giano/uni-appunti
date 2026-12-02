# Capitolo 53: La Ricorsione: Caso Base, Passo Induttivo e Ricorsione Lineare
## L'idea: fare il meno possibile e delegare il resto
Le slide aprono il nuovo argomento con un motto: «fai il meno possibile e delega il resto, fino a ridurlo all'ovvio». Finora un problema su n elementi è stato risolto con un ciclo, che li tratta uno dopo l'altro dentro un'unica esecuzione della funzione. La ricorsione propone un modo diverso di ragionare: invece di affrontare il problema tutto intero, se ne risolve un pezzetto e il resto, che è lo stesso problema ma più piccolo, viene affidato a un'altra chiamata della stessa funzione.

**Definizione.** Una **funzione ricorsiva** è una funzione che, per risolvere un problema, chiama se stessa, direttamente o indirettamente. Il problema viene ridotto a uno più piccolo e simile, fino ad arrivare a un caso così semplice da poter essere risolto direttamente, il **caso base**.

(In parole povere: è come una fila di persone che si passano un compito. Ognuno fa una piccola parte e passa il resto al vicino, finché il resto diventa così piccolo che l'ultimo lo risolve al volo senza chiedere aiuto a nessuno.)

L'esempio intuitivo delle slide è il fattoriale. Per calcolare n! si può scrivere n! = n × (n − 1)!: il problema «calcolare n!» si riduce al problema «calcolare (n − 1)!», che è dello stesso tipo ma più piccolo. Si continua così finché si arriva a 0! = 1, che si conosce senza fare calcoli: è il caso base. Le slide sottolineano che la ricorsione è un'idea astratta, fondata sul **principio di induzione**: la stessa struttura «caso base più passo che riduce» delle dimostrazioni per induzione.

## Ricorsione lineare
Una funzione ricorsiva non può chiamare se stessa all'infinito: deve sempre esistere un **caso di arresto**, altrimenti la definizione diventerebbe infinita e la funzione non terminerebbe mai.

**Definizione.** La ricorsione si dice **lineare** (o **naturale**) quando da ogni invocazione deriva al massimo una sola nuova chiamata ricorsiva. Il flusso delle chiamate allora non si ramifica, ma forma una **catena lineare**, in cui ogni passo dipende dal precedente fino al raggiungimento del caso base.

(In parole povere: ogni chiamata ne fa partire al massimo un'altra, quindi le chiamate stanno in fila indiana, una dietro l'altra, come gli anelli di una catena. Il caso in cui una chiamata ne fa partire due o più è la ricorsione non lineare del capitolo 56.)

Il fattoriale è ricorsivo lineare: per calcolare 5! serve una sola chiamata su 4!, che ne richiede una sola su 3!, e così via fino a 0!.

## La scatola di biscotti: iterativo contro ricorsivo
Per capire la logica della **riduzione** e della **combinazione** le slide descrivono lo stesso compito, mangiare una scatola di biscotti, in due modi. In forma iterativa si parte dalla scatola piena e, finché non è vuota, si preleva un biscotto e lo si mangia; quando la scatola è vuota si restituisce la soddisfazione complessiva:

```c
int mangiaIterativo(int numBiscotti) {
    int soddisfazione = 0;
    while (numBiscotti > 0) {
        soddisfazione += mangia(numBiscotti);
        numBiscotti--;
    }
    return soddisfazione;
}
```

Qui tutto il lavoro avviene in un'unica attivazione della funzione: parte dall'input, elabora gli elementi uno dopo l'altro nel ciclo, costruisce il risultato e lo restituisce. La funzione `mangia` non è definita nelle slide: rappresenta l'azione di mangiare un biscotto e restituisce un voto di soddisfazione.

In forma ricorsiva il ragionamento cambia. Arriva una scatola, intera o già aperta, e si guarda se contiene ancora biscotti:

- **sì** (passo di induzione): si prende un biscotto e lo si separa dal resto (**riduzione**), lo si mangia (la porzione minima del compito), si promette a se stessi di finire il resto della scatola «a breve» (la chiamata ricorsiva) e infine si riflette sul biscotto appena mangiato per formulare il responso finale (**combinazione**);
- **no** (caso base): «missione compiuta, scatola finita».

```c
int mangiaRicorsivo(int numBiscotti) {
    if (numBiscotti == 0) {
        // Caso base: nessun biscotto rimasto
        return 0; // Valore di base per il caso "vuoto"
    }
    else {
        // Passo induttivo
        // Riduzione: separo un biscotto dal resto
        int biscotto = numBiscotti;
        mangia(biscotto); // Mangio subito quel biscotto
        // Ricorsione: finisco i biscotti rimanenti
        int soddisfazione = mangiaRicorsivo(numBiscotti - 1);
        // Combinazione: combino il risultato per un elemento con il resto
        return soddisfazione + 1;
    }
}
```

La funzione ricorsiva non fa mai tutto il lavoro da sola: scompone il problema in un'**unità funzionale minima** (un biscotto), riduce il resto e lo delega a una nuova chiamata; il risultato complessivo nasce dalla combinazione delle soluzioni prodotte da ciascuna chiamata della catena. Con 3 biscotti, `mangiaRicorsivo(3)` mangia un biscotto e chiama `mangiaRicorsivo(2)`, che ne mangia un altro e chiama `mangiaRicorsivo(1)`, che chiama `mangiaRicorsivo(0)`: questa restituisce 0, e risalendo si ottiene 0 + 1 = 1, poi 2, poi 3.

Una nota sul codice delle slide (precisazione aggiunta): le due versioni non calcolano esattamente la stessa cosa. La versione iterativa somma i valori restituiti da `mangia`, quella ricorsiva ignora il valore di `mangia(biscotto)` e aggiunge sempre 1, quindi conta i biscotti. Coincidono solo se `mangia` restituisce sempre 1. Per renderle equivalenti la combinazione dovrebbe essere `return mangia(numBiscotti) + mangiaRicorsivo(numBiscotti - 1);`. L'esempio serve comunque a mostrare la forma del ragionamento, non il calcolo.

## Gli elementi fondamentali
Ogni funzione ricorsiva ha due ingredienti.

**Definizione.** Il **caso base** (o **condizione d'arresto**) è la condizione che ferma la catena delle chiamate; è tipicamente immediato da risolvere e la soluzione che produce si chiama **soluzione semplice** (per esempio: la somma di un array vuoto è 0, il fattoriale di 0 è 1). Il **passo induttivo** (o **passo ricorsivo**) comprende due fasi:

- **fase di riduzione**: il problema viene diviso in una porzione minima, che la funzione risolve subito, e nel resto del problema, che viene affidato a una nuova chiamata ricorsiva;
- **fase di combinazione**: la funzione unisce la soluzione della porzione minima con il risultato del resto, risolto ricorsivamente, costruendo la soluzione complessiva.

(In parole povere: il caso base è «quando so già la risposta senza pensarci»; il passo induttivo è «faccio un pezzetto, chiedo il resto a un'altra copia di me, e poi metto insieme le due cose».)

## La struttura tipica
Le slide riassumono la ricorsione lineare in uno schema che si ritroverà in quasi tutti gli esempi:

```c
<tipo_ritorno> funzione(<lista_parametri>) {
    if (condizione_caso_base) {
        return soluzione_base;
    }
    else {
        // passo ricorsivo: riduzione + combinazione
        return combina(parte_minima,
                       funzione(sottoproblema));
    }
}
```

Le parole tra parentesi angolari e i nomi come `combina` sono segnaposto, non C vero: vanno sostituiti caso per caso. L'`if` distingue il caso base dal passo ricorsivo; nel passo ricorsivo la chiamata `funzione(sottoproblema)` risolve il resto e `combina` unisce il suo risultato con la parte minima.

## Un esempio classico: il fattoriale
Il fattoriale di un numero naturale n si indica con n! e si definisce così:

- n! = 1 se n = 0;
- n! = n × (n − 1)! se n > 0.

Applicando la definizione: 0! = 1, 1! = 1 × 0! = 1, 2! = 2 × 1! = 2, 3! = 3 × 2! = 6, 4! = 4 × 3! = 24, 5! = 5 × 4! = 120. Srotolando i passaggi si ritrova la forma nota, per esempio 5! = 5 × 4 × 3 × 2 × 1 = 120.

La definizione è ricorsiva perché per calcolare n! fa riferimento allo stesso concetto di fattoriale applicato a un numero più piccolo, (n − 1)!, e il processo continua finché si raggiunge il valore n = 0, per cui il risultato è immediato. La funzione si definisce in termini di se stessa, ma su un argomento ridotto: è esattamente il principio della ricorsione. Le slide fanno corrispondere ogni ingrediente a un pezzo del fattoriale:

- **parametro**: n indica quanto è «grande» il problema, cioè quante moltiplicazioni bisogna fare;
- **caso base**: se n = 0 il fattoriale vale 1;
- **soluzione semplice**: 1, il valore di 0!;
- **fase di riduzione**: da n si passa a n − 1;
- **fase di combinazione**: il risultato locale (n) si unisce a quello ricorsivo, n × (n − 1)!.

La traduzione in C segue la definizione parola per parola:

```c
#include <stdio.h>

// Funzione ricorsiva per il fattoriale
int fattoriale(int n) {
    if (n == 0) {
        // --- Caso base ---
        // 0! = 1, la discesa ricorsiva si interrompe
        return 1;   // Soluzione semplice
    }
    else {
        // --- Passo induttivo ---
        // Fase di riduzione: il problema n! viene ridotto a (n-1)!
        //                    La porzione minima è il prodotto per n
        // Fase di combinazione: il risultato finale è n * (n-1)!
        return n * fattoriale(n - 1);
    }
}

int main(void) {
    int n = 5;
    printf("Il fattoriale di %d è %d\n", n, fattoriale(n));
}
```

Il programma stampa `Il fattoriale di 5 è 120`. Nel commento del caso base la slide scrive «n!=1», che in C si leggerebbe come «n diverso da 1»: qui è riportato come 0! = 1 (precisazione aggiunta).

Due limiti di questa funzione, che le slide non discutono (precisazione aggiunta). Il primo: con un `int` da 4 byte il risultato è corretto solo fino a 12! = 479 001 600, perché 13! = 6 227 020 800 supera il massimo 2^{31} − 1 = 2 147 483 647, e l'overflow di un intero con segno è un comportamento indefinito. Il secondo: con n negativo la riduzione n − 1 allontana dal caso base invece di avvicinarsi, il caso base non arriva mai e la catena di chiamate cresce finché lo stack si esaurisce (lo **stack overflow** del capitolo 54). Il fattoriale è definito solo per i naturali, e la funzione lo presuppone.

## Riepilogo
- Una funzione ricorsiva chiama se stessa su un problema più piccolo dello stesso tipo, fino a un caso base risolto direttamente.
- Deve sempre esistere un caso di arresto, e ogni riduzione deve avvicinarsi a esso.
- Ricorsione lineare: ogni chiamata genera al massimo una nuova chiamata, e le chiamate formano una catena.
- Passo induttivo = riduzione (porzione minima + resto delegato) e combinazione (porzione minima unita al risultato del resto).
- Il fattoriale, n! = n × (n − 1)! con 0! = 1, si traduce in C riga per riga.

Il capitolo 54 mostra che cosa succede nello stack quando una funzione chiama se stessa.
