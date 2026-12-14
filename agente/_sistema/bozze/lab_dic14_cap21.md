# Capitolo 21: Laboratorio 10: ricorsione su matrici e ricorsione non lineare

## Ricorsione su matrici

Una matrice è un array bidimensionale: un array di righe, ognuna delle quali è un array (matrici in C: capitolo 21 di Programmazione). Molti problemi su matrici si risolvono in forma ricorsiva con **due funzioni ricorsive annidate**:

- la prima scorre le **righe** r (caso base r == rows);
- per ciascuna riga chiama la seconda, che scorre gli **elementi** della riga (caso base i == aLen).

Se la funzione sulla riga è già scritta per un array qualsiasi, basta passarle `mat[r]`: è la riga r, cioè un array di `cols` interi. È lo stesso schema del sottoinsieme del laboratorio 9 (capitolo 17), con una ricorsione che ne chiama un'altra.

## Es 6: righe con pari e righe nell'intervallo (`matriciR.c`)

Il file dichiara quattro funzioni pubbliche (involucri), due sugli array e due sulle matrici; quelle ricorsive vanno scritte da zero. Le matrici del `main` sono rettangolari: A 3 × 6, B 4 × 7, C 5 × 10.

**esiste_pari** (esistenziale su un array) e **conta_righe_con_pari** (conteggio sulle righe):

```
bool esiste_pariR(const size_t aLen, const int a[], const size_t i) {
    if (i == aLen) {
        return false;                         // nessun pari trovato
    }
    return a[i] % 2 == 0 || esiste_pariR(aLen, a, i + 1);
}

bool esiste_pari(const size_t aLen, const int a[]) {
    return esiste_pariR(aLen, a, 0);
}

size_t conta_righe_con_pariR(const size_t rows, const size_t cols,
                             const int mat[rows][cols], const size_t r) {
    if (r == rows) {
        return 0;                             // righe finite
    }
    return (esiste_pari(cols, mat[r]) ? 1 : 0)       // la riga r conta?
         + conta_righe_con_pariR(rows, cols, mat, r + 1);
}

size_t conta_righe_con_pari(const size_t rows, const size_t cols,
                            const int mat[rows][cols]) {
    return conta_righe_con_pariR(rows, cols, mat, 0);
}
```

Nel prototipo `const int mat[rows][cols]` i parametri `rows` e `cols` devono venire **prima** della matrice, perché ne fissano le dimensioni (VLA come parametro). Matrice A: righe 0 e 1 tutte dispari, riga 2 con 96 → 1. Matrice B: la riga 0 (19, 7, 25, 59, 27, 33, 21) è tutta dispari, le altre tre hanno pari → 3. Matrice C: solo la riga 3 (95, 1, 23, …, 15) è tutta dispari → 4.

**tutti_in_intervallo** (universale su un array) e **somma_lungh_righe_minmax**: la somma delle lunghezze delle righe che stanno tutte in [min, max]; le altre righe non contano.

```
bool tutti_in_intervalloR(const size_t aLen, const int a[],
                          const int min, const int max, const size_t i) {
    if (i == aLen) {
        return true;                          // vacuamente vero
    }
    return (a[i] >= min && a[i] <= max)
        && tutti_in_intervalloR(aLen, a, min, max, i + 1);
}

bool tutti_in_intervallo(const size_t aLen, const int a[],
                         const int min, const int max) {
    return tutti_in_intervalloR(aLen, a, min, max, 0);
}

size_t somma_lungh_righe_minmaxR(const size_t rows, const size_t cols,
                                 const int mat[rows][cols],
                                 const int min, const int max, const size_t r) {
    if (r == rows) {
        return 0;
    }
    const size_t lungh = tutti_in_intervallo(cols, mat[r], min, max) ? cols : 0;
    return lungh + somma_lungh_righe_minmaxR(rows, cols, mat, min, max, r + 1);
}

size_t somma_lungh_righe_minmax(const size_t rows, const size_t cols,
                                const int mat[rows][cols],
                                const int min, const int max) {
    return somma_lungh_righe_minmaxR(rows, cols, mat, min, max, 0);
}
```

In una matrice rettangolare ogni riga ha lunghezza `cols`, quindi la somma è `cols` × (numero di righe buone). Esiti:

- A con [5, 75]: la riga 0 ha 91, la 1 ha 83, la 2 ha 1 → 0;
- B con [5, 95]: righe 0 e 3 tutte dentro, la 1 ha 2, la 2 ha 1 e gli zeri → 7 + 7 = 14;
- C con [1, 75]: righe 0 e 1 dentro, la 2 ha 94, la 3 ha 95, la 4 ha 92 → 10 + 10 = 20.

Output atteso, uguale agli attesi del `main`:

```
Righe con elementi pari
Matrice A:  1  [atteso: 1]
Matrice B:  3  [atteso: 3]
Matrice C:  4  [atteso: 4]

Somma lunghezze righe minmax
Matrice A:  0  [atteso:  0]
Matrice B: 14  [atteso: 14]
Matrice C: 20  [atteso: 20]
```

I parametri si chiamano `min` e `max` come nel prototipo dato: in questo file non ci sono funzioni con quei nomi, quindi non c'è conflitto.

## Ricorsione non lineare

**Definizione.** Una ricorsione è **non lineare** quando nel passo induttivo una chiamata ne genera **più di una**: le chiamate non formano una catena ma un **albero**.

(In parole povere: invece di passare il lavoro a una persona sola, lo divido fra due o più persone, che a loro volta lo dividono.)

Finora le ricorsioni erano lineari (una chiamata per passo; anche la ricerca dicotomica, che sceglie una sola metà). Gli esercizi 7 e 8 sono programmi **già completi**, da provare e capire. La teoria di Fibonacci e dell'albero delle chiamate è nel capitolo 28 di Programmazione.

## Es 7: Fibonacci con le chiamate visibili (`fibonacci_vis.c`)

`fibonacci(n)` è la versione vista a lezione: caso base n ≤ 1 (restituisce n, quindi F(0) = 0 e F(1) = 1), passo F(n) = F(n − 1) + F(n − 2). `fibonacci_vis(n, level)` fa lo stesso calcolo ma stampa ogni chiamata, rientrata di `level` coppie di spazi: `level` è la profondità nell'albero.

```
int fibonacci_vis(int n, size_t level) {
    if (n <= 1) {
        for (size_t i = 0; i < level; i++)
            printf("  ");
        printf("fib(%d): caso base\n", n);
        return n;
    }
    else {
        for (size_t i = 0; i < level; i++)
            printf("  ");
        printf("fib(%d) = fib(%d) + fib(%d)\n", n, n-1, n-2);
        return fibonacci_vis(n-1, level+1) + fibonacci_vis(n-2, level+1);
    }
}
```

Output con n = 6, se il compilatore valuta per primo l'operando sinistro del `+` (il caso usuale). La prima riga viene da `fibonacci(6)`, la versione senza stampe; l'albero esce dalla seconda `printf`:

```
FIBONACCI(6) = 8

fib(6) = fib(5) + fib(4)
  fib(5) = fib(4) + fib(3)
    fib(4) = fib(3) + fib(2)
      fib(3) = fib(2) + fib(1)
        fib(2) = fib(1) + fib(0)
          fib(1): caso base
          fib(0): caso base
        fib(1): caso base
      fib(2) = fib(1) + fib(0)
        fib(1): caso base
        fib(0): caso base
    fib(3) = fib(2) + fib(1)
      fib(2) = fib(1) + fib(0)
        fib(1): caso base
        fib(0): caso base
      fib(1): caso base
  fib(4) = fib(3) + fib(2)
    fib(3) = fib(2) + fib(1)
      fib(2) = fib(1) + fib(0)
        fib(1): caso base
        fib(0): caso base
      fib(1): caso base
    fib(2) = fib(1) + fib(0)
      fib(1): caso base
      fib(0): caso base

FIBONACCI(6) = 8
```

Da notare:

- l'albero viene stampato **prima** della seconda riga `FIBONACCI(6) = 8`: gli argomenti di `printf` si calcolano prima della stampa, e calcolarli vuol dire eseguire `fibonacci_vis(6, 0)`;
- l'albero si legge in **profondità**: `fib(5)` viene esplorato tutto prima di passare a `fib(4)`, il fratello allo stesso rientro;
- `fib(4)` compare 2 volte, `fib(3)` 3 volte, `fib(2)` 5 volte: è il lavoro ripetuto che rende inefficiente questa ricorsione.

(precisazione: lo standard C non fissa l'ordine di valutazione degli operandi di `+`. Un compilatore che calcolasse prima `fibonacci_vis(n-2, ...)` stamperebbe lo stesso albero con i figli in ordine inverso; il risultato 8 non cambia.)

**Quante chiamate?** Sia C(n) il numero di chiamate per calcolare F(n): C(0) = C(1) = 1 e C(n) = 1 + C(n − 1) + C(n − 2). Si verifica per induzione che C(n) = 2 · F(n + 1) − 1: con n = 6, F(7) = 13 e C(6) = 25 (le 25 righe dell'albero, di cui 13 casi base). Per n = 10 sono 177. Le chiamate crescono come F(n), cioè in modo esponenziale.

**Come si scrive senza ricorsione?** Per Fibonacci è facile: basta ricordare gli ultimi due termini, con n − 1 somme e nessuna chiamata ripetuta.

```
int fibonacci_it(int n) {
    if (n == 0) {
        return 0;
    }
    int prec = 0, corr = 1;            // F(0) e F(1)
    for (int k = 2; k <= n; k++) {
        const int succ = prec + corr;  // F(k) = F(k-1) + F(k-2)
        prec = corr;
        corr = succ;
    }
    return corr;                       // F(n)
}
```

Con n = 6: corr vale 1, 2, 3, 5, 8 per k = 2, …, 6, quindi 8. Vale per n ≥ 0 (con n negativo restituirebbe 1).

## Es 8: le permutazioni (`permutazioni.c`)

Le **permutazioni** di una sequenza sono tutti i modi di riordinarla: con L elementi distinti sono L! = L · (L − 1) · … · 1. Il programma stampa le 24 permutazioni di `ABCD`.

```
void permutazioniR(char a[], const size_t left, const size_t right)
{
    // caso base: non ci sono piu' caratteri da scambiare
    if (left == right) {
        for (size_t i=0; i<right; i++)
            printf("%c", a[i]);
        puts("");
        return;
    }
    for (size_t i=left; i<right; i++) {
        swap_char(&a[i], &a[left]);          // a[i] va in posizione left
        permutazioniR(a, left+1, right);     // permuta il resto [left+1, right)
        swap_char(&a[i], &a[left]);          // rimette a posto
    }
}
```

`swap_char` scambia due caratteri passati per puntatore (capitolo 14 di Programmazione); l'involucro `permutazioni(aLen, a)` chiama `permutazioniR(a, 0, aLen)`.

**Perché funziona.** L'idea è: «una permutazione di [left, right) = un carattere scelto per la posizione left, seguito da una permutazione dei restanti».

- Il `for` sceglie a turno **ogni** carattere di [left, right) per la posizione left, portandolo lì con uno scambio.
- La chiamata ricorsiva permuta in tutti i modi la parte che resta, [left + 1, right); quando l'intervallo è vuoto (left == right) tutte le posizioni sono fissate e si stampa.
- Il secondo scambio **annulla** il primo. Così vale una proprietà chiave: ogni chiamata restituisce l'array **com'era** quando l'ha ricevuto. Per questo, al giro successivo del `for`, l'array è di nuovo quello di partenza e lo scambio porta in left un carattere non ancora provato.

È un esempio di **backtracking**: si fa una scelta, si esplora tutto ciò che ne segue, si disfa la scelta e si prova la successiva. Ogni chiamata ne genera right − left: la ricorsione è non lineare.

Output (24 righe; qui affiancate):

```
ABCD ABDC ACBD ACDB ADCB ADBC
BACD BADC BCAD BCDA BDCA BDAC
CBAD CBDA CABD CADB CDAB CDBA
DBCA DBAC DCBA DCAB DACB DABC
```

Le prime sei iniziano con A, poi sei con B, e così via. Trappola d'esame: l'ordine **non** è alfabetico (ADCB viene prima di ADBC, CBAD prima di CABD), perché gli scambi spostano anche gli altri caratteri. Alla fine `str` torna `ABCD`.

**Quante chiamate?** Con una stringa di lunghezza L la chiamata con l'intervallo [left, right) ne fa right − left. Contando per livelli (left = 0, 1, …, L):

- livello 0: 1 chiamata (la prima, fatta dall'involucro);
- livello 1: L chiamate; livello 2: L · (L − 1); …; livello L: L! chiamate, i casi base, uno per permutazione stampata.

In tutto Σ_{k=0}^{L} L! / (L − k)! chiamate a `permutazioniR`. Con L = 4: 1 + 4 + 12 + 24 + 24 = 65, cioè 64 chiamate ricorsive più la prima. Per L = 3 sono 16, per L = 5 sono 326. Il totale vale ⌊e · L!⌋ per L ≥ 1 (verificato fino a L = 7), quindi cresce come L!; le sole chiamate ricorsive sono ⌊e · L!⌋ − 1.

**Come si scrive senza ricorsione?** È difficile, come dice la slide. Due strade:

- simulare a mano lo stack delle chiamate: un array che per ogni livello ricorda il valore corrente di `i` del `for`, con avanzamenti e ritorni gestiti in un ciclo;
- generare le permutazioni in ordine alfabetico (diverso da quello di questo programma), calcolando ogni volta la «successiva» della permutazione corrente con un ciclo, senza ricorsione.

(precisazione: nel file il commento del secondo `swap_char` dice «in posizione 0», ma lo scambio è con la posizione left. Inoltre `char str[4] = "ABCD";` non lascia posto per il `'\0'`: in C è permesso e qui non crea problemi, perché la stampa usa la lunghezza e non il terminatore; `#define N 4` non è usato.)

Con caratteri ripetuti l'algoritmo stampa doppioni: `AAB` dà AAB, ABA, AAB, ABA, BAA, BAA (6 righe, ma solo 3 permutazioni diverse).

## Riepilogo

- Matrici: una ricorsione sulle righe (caso base r == rows) che per ogni riga chiama una ricorsione sugli elementi, passando `mat[r]` e `cols`; nel prototipo `rows` e `cols` vengono prima di `mat[rows][cols]`.
- Conteggio delle righe: (condizione sulla riga ? 1 : 0) + resto; somma delle lunghezze: (condizione ? cols : 0) + resto.
- Ricorsione non lineare: più chiamate per passo, albero di chiamate esplorato in profondità.
- Fibonacci: 2 · F(n + 1) − 1 chiamate; la versione iterativa ricorda solo gli ultimi due termini.
- Permutazioni: scelgo il carattere in left con uno scambio, permuto il resto, disfo lo scambio (backtracking); L! righe e Σ_{k=0}^{L} L! / (L − k)! chiamate (65 per L = 4).
