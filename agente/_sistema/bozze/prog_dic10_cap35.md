# Capitolo 35: Invarianti di ciclo e postcondizioni

## Invarianti come proprietà del prefisso

Gli invarianti sono tipicamente legati ai cicli. Descrivono lo stato coerente che un algoritmo iterativo mantiene mentre avanza, e spiegano perché funziona: se a ogni passo la proprietà si preserva, si può dimostrare che al termine il risultato è quello atteso (capitoli 10 e 15).

Molti algoritmi di scansione procedono per indici crescenti. Dopo i iterazioni è stato elaborato il **prefisso** [0, i), cioè gli elementi da 0 a i − 1. L'intervallo è semiaperto, come in C: il ciclo che parte da 0, con condizione `i < aLen` e `i++`, percorre esattamente [0, aLen). Il principio chiave è formulare gli invarianti come **proprietà del prefisso già elaborato**.

**Definizione.** Un **invariante di ciclo** I(i) è una condizione sul prefisso già elaborato (di solito [0, i)) che vale prima di entrare nel ciclo (I(0), prefisso vuoto), a ogni controllo della condizione del ciclo, e all'uscita.

(In parole povere: è una frase sullo stato che posso ripetere a ogni giro senza mentire, e che alla fine, insieme al motivo per cui il ciclo si è fermato, mi dice che il risultato è giusto.)

Il ciclo procede così: I(0) sul prefisso vuoto [0, 0), poi I(i) su [0, i), poi I(i + 1) su [0, i + 1), fino a I(aLen) su [0, aLen), da cui discende la postcondizione.

(precisazione: le slide dicono che l'invariante vale «prima, durante e dopo ogni iterazione». Vale a ogni controllo della condizione del ciclo, cioè all'inizio del corpo e all'uscita; nel mezzo del corpo può essere temporaneamente falso, per esempio dopo `s += a[i]` e prima di `i++`. Per questo l'`assert` dell'invariante va a inizio corpo; INV2 si può controllare anche subito dopo aver impostato la sentinella, perché lì `i` non cambia e il ciclo sta per uscire.)

## Primo esempio: la somma di un array

```
int sommaArray(size_t aLen, const int a[]) {
    size_t i = 0; // indice della scansione lineare
    int s = 0;    // valore iniziale della sommatoria
    while (i < aLen) {
        assert(s == Σ j∈[0,i) : a[j]);  // invariante di ciclo
        s += a[i];  // estende la somma includendo a[i]
        i++;
    }
    assert(s == Σ j∈[0,aLen) : a[j]);  // postcondizione finale
    return s;
}
```

(Le `assert` con Σ sono nella notazione logica estesa del capitolo 34: non sono C compilabile.)

L'invariante s == Σ j ∈ [0, i) : a[j] è la **somma parziale** sul prefisso:

- all'inizio i = 0, il prefisso [0, 0) è vuoto e s == 0, la somma vuota;
- a ogni passo il prefisso cresce di un elemento e la somma viene estesa con a[i];
- alla fine [0, i) == [0, aLen): il prefisso è l'intero array, quindi s è la somma di tutti gli elementi.

Questo prova che il ciclo realizza la sua specifica. Con l'array a = 3, 7, 4 i valori all'inizio di ogni giro sono (i, s) = (0, 0), (1, 3), (2, 10), e all'uscita (3, 14).

## Ricerca con sentinella e cortocircuito: esisteInArray

La funzione `esisteInArray` ritorna `true` se in `a` c'è un elemento uguale a `key`. La variabile **sentinella** `found` distingue due stati: finché `found == false` è stato escluso il prefisso [0, i); quando `found == true`, l'elemento corrente a[i] è la prima occorrenza (il ~testimone~ della quantificazione esistenziale).

```
bool esisteInArray(size_t aLen, const int a[], int key) {
    assert(aLen == 0 || a != NULL);   // Precondizione: array valido
    bool found = false; // variabile sentinella
    size_t i = 0;       // indice di scansione
    while (i < aLen && !found) {
        assert(!found → ∀ j∈[0,i) : a[j] != key);   // INV1
        if (a[i] == key) {
            found = true;
            assert(found → i < aLen && a[i] == key && ∀ j∈[0,i) : a[j] != key);  // INV2
        } else {
            i++; // estendo il prefisso a [0, i+1)
        }
    }
    // Post-condizione: key trovato e i è la prima occorrenza da sinistra,
    //                  oppure key non trovato e scansione completa (i == aLen)
    assert( ( found && i < aLen  && a[i] == key && ∀ j∈[0,i) : a[j] != key) ||
            (!found && i == aLen && ∀ j∈[0,aLen) : a[j] != key) );
    return found;
}
```

I due invarianti sono implicazioni rispetto a `found`:

- **INV1** (non trovato): !found → ∀ j ∈ [0, i) : a[j] != key. Se non ho ancora trovato `key`, nessun elemento del prefisso già esaminato è uguale a `key`.
- **INV2** (trovato): found → i < aLen && a[i] == key && ∀ j ∈ [0, i) : a[j] != key. Se ho trovato `key`, l'elemento corrente è uguale a `key` e tutti i precedenti sono diversi, quindi `i` è la prima occorrenza.

Ricordare: in un'implicazione a → b, se la premessa a è falsa l'intera implicazione è vera, qualunque sia b.

Il ruolo di `found`: quando a[i] == key si imposta `found = true` e **non si incrementa** `i`, così `i` resta la posizione dell'elemento trovato; al controllo successivo `!found` è falso e il ciclo termina per cortocircuito. Se invece a[i] != key si incrementa `i`. In questo modo `found` serve a fermare la scansione mantenendo in `i` la prima occorrenza.

Il ragionamento si fa in tre momenti.

- **Inizio.** i = 0 e found = false: il prefisso [0, 0) è vuoto, INV1 è vacuamente vero («nessun elemento del prefisso è uguale a key») e INV2 è vero perché la premessa `found` è falsa.
- **Passo.** Due casi. Se a[i] != key, si può includere a[i] tra gli elementi esclusi: incrementando i, INV1 vale di nuovo su [0, i). Se a[i] == key, si imposta found = true senza muovere i; INV1 diventa vero perché la premessa !found è falsa, e INV2 esprime la condizione significativa sullo stato (a[i] == key e prima nessuno era uguale).
- **Fine.** Si esce per due motivi. Se `found == true`: da INV2 i < aLen, a[i] == key e ∀ j ∈ [0, i) : a[j] != key, quindi i è la prima occorrenza. Se i == aLen: la scansione è completa senza far scattare la sentinella, quindi !found e per INV1 nessun elemento è uguale a `key`.

La condizione di uscita è i == aLen ∨ found. Combinata con gli invarianti dà esattamente due stati possibili, in OR, che formano la **postcondizione**: o ho trovato `key` a una posizione valida ed è la prima occorrenza, oppure ho esaurito l'array senza trovarla. È l'ultimo `assert` del codice.

Esempio con a = 4, 2, 7 e key = 7: i = 0, a[0] ≠ 7, i = 1; a[1] ≠ 7, i = 2; a[2] == 7, found = true, il ciclo termina con i = 2 < 3. Con key = 5: i arriva a 3 == aLen con found = false e nessun elemento uguale a 5. Con aLen = 0 il ciclo non parte: found = false, i = 0 == aLen, e il ∀ su [0, 0) è vacuamente vero.

Lo schema «sentinella + invarianti a implicazione» vale anche per i test di esistenza e universale del capitolo 15 (esercizi 3 e 6 del capitolo 36).

## Lo stesso schema per un test di ordinamento

`ordinatoNonDecr` ritorna `true` se l'array è ordinato in modo non decrescente (capitolo 17). Si assume aLen ≥ 2: con aLen minore di 2 non esistono coppie da confrontare e l'array è già ordinato per vacuità, e lo si gestisce a parte.

```
bool ordinatoNonDecr(size_t aLen, const int a[]) {
    assert(aLen == 0 || a != NULL);   // Precondizione: array valido
    if (aLen < 2)
        return true; // vuoto o singolo: già ordinato per vacuità
    size_t i = 1;
    bool ordinato = true;
    while (i < aLen && ordinato) {
        // INV1: se finora "ordinato" è vero, tutte le coppie in [1,i) rispettano ≤
        assert(ordinato → ∀ j∈[1,i) : a[j-1] ≤ a[j]);
        if (a[i-1] > a[i]) {
            ordinato = false;
            // INV2: la prima violazione è esattamente la coppia (i-1,i),
            //       e prima era tutto in ordine
            assert(!ordinato → (i < aLen) && (a[i-1] > a[i]) &&
                               (∀ j∈[1,i) : a[j-1] ≤ a[j]));
        } else {
            i++; // estendo il prefisso esaminato
        }
    }
    // Stato di uscita: (ordinato && i == aLen) || (!ordinato && i < aLen)
    assert( (ordinato && i == aLen) || (!ordinato && i < aLen) );
    assert(( ordinato && ∀ j∈[1,aLen) : a[j-1] ≤ a[j]) ||
           (!ordinato && (i < aLen) && (a[i-1] > a[i]) && (∀ j∈[1,i) : a[j-1] ≤ a[j])));
    return ordinato;
}
```

Si parte da i = 1 e il prefisso esaminato è [1, i): le coppie adiacenti (j − 1, j) fino a i − 1. La sentinella distingue due stati incompatibili:

- **INV1**, `ordinato` vero: finora nessuna coppia invertita, ordinato → ∀ j ∈ [1, i) : a[j-1] ≤ a[j];
- **INV2**, `ordinato` falso: la prima violazione è esattamente la coppia (i − 1, i), !ordinato → i < aLen ∧ a[i-1] > a[i] ∧ ∀ j ∈ [1, i) : a[j-1] ≤ a[j].

Verifica.

- **Inizio.** i = 1 e ordinato = true: [1, 1) è vuoto, INV1 vacuamente vero, INV2 vero perché la premessa !ordinato è falsa.
- **Passo.** Se a[i-1] ≤ a[i], si incrementa i: le coppie già verificate restano corrette e la nuova coppia (i − 1, i) è corretta per il test appena fatto, quindi INV1 vale con il nuovo i, e INV2 resta vero (premessa ancora falsa). Se a[i-1] > a[i], si imposta ordinato = false senza incrementare i: INV2 vale perché siamo in i < aLen (condizione del while), a[i-1] > a[i], e prima di i le coppie erano in ordine per INV1. Non incrementando i, `i` indica la prima violazione.
- **Fine.** Uscita per completamento (i == aLen e ordinato == true): INV1 con i == aLen dà ∀ j ∈ [1, aLen) : a[j-1] ≤ a[j], cioè l'array è non decrescente. Uscita per violazione (!ordinato, quindi i < aLen): INV2 dice che (i − 1, i) è la prima coppia fuori ordine e che prima era tutto in ordine.

Trappola d'esame: nella formula dell'ordinamento il prefisso parte da 1, non da 0. Scrivere ∀ j ∈ [0, aLen) : a[j-1] ≤ a[j] leggerebbe a[−1] per j = 0, fuori dall'array.

## Le postcondizioni

Le **postcondizioni** descrivono ciò che deve essere vero alla fine se le precondizioni erano valide. Si ottengono combinando l'invariante, che continua a valere all'uscita, con la condizione di terminazione:

```
INVARIANTE            s == Σ j∈[0,i) : a[j]
CONDIZIONE DI USCITA  i == aLen
POSTCONDIZIONE        s == Σ j∈[0,aLen) : a[j]
```

cioè (invariante ∧ condizione di uscita) ⇒ postcondizione. In `sommaArray`: alla fine, con i == aLen, l'accumulatore `s` è la somma di tutti gli elementi.

Le postcondizioni tipiche descrivono anche i **casi vacui e limite**. Per la somma si aggiunge `assert((aLen == 0) → (s == 0));`: se l'array non ha elementi la somma deve risultare zero. Per `esisteInArray` la postcondizione è la disgiunzione già vista: o trovato a una posizione valida, o array esaurito senza trovare `key`.

## Riepilogo

- Invariante di ciclo = proprietà del prefisso [0, i) già elaborato: vera prima del ciclo (prefisso vuoto), a ogni controllo della condizione e all'uscita.
- Somma: s == Σ j∈[0,i) : a[j]; con i == aLen si ottiene la somma di tutto l'array.
- Ricerca con sentinella: INV1 (!found → nessun elemento del prefisso è key) e INV2 (found → a[i] == key e nessuno prima); non si incrementa `i` quando si trova, così `i` è la prima occorrenza.
- Test di ordinamento: prefisso [1, i) delle coppie adiacenti; INV1 se ordinato, INV2 se non ordinato con la prima violazione in (i − 1, i).
- Postcondizione = invariante ∧ condizione di uscita; si scrivono anche i casi vacui (array vuoto).
