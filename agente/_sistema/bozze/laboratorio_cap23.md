# Capitolo 23: Laboratorio 8: Esercizi su Matrici Rettangolari
## Es 1: il file rettangolari.c
Il primo esercizio chiede di aprire `rettangolari.c` del codice iniziale, leggerne il contenuto e implementare le funzioni dichiarate, seguendo la specifica scritta nei commenti. Il file lavora con dimensioni fisse, `#define ROWS 5` e `#define COLS 8`, quindi le funzioni non ricevono le dimensioni come parametri (capitolo 22 di questo laboratorio). La funzione `stampa_matrice` è già scritta: due cicli annidati, righe fuori e colonne dentro, con `printf("%3d", mat[r][c])` per ogni elemento e `puts("")` a fine riga, così ogni numero occupa tre caratteri e le colonne restano allineate.

Il `main` costruisce alcune matrici, chiama le funzioni e stampa `Ok.` quando il risultato coincide con quello atteso, `NO.` altrimenti. Seguono soluzioni possibili (non nelle slide), controllate a mano e con una simulazione in Python su tutti i casi del `main`.

**matrici_uguali.** Restituisce `true` se le due matrici hanno gli stessi elementi nelle stesse posizioni. È una verifica universale (capitolo 36 della teoria) su tutte le coppie di indici, con la guardia in tutti e due i cicli come nel capitolo 49 della teoria:

```c
bool matrici_uguali(const int matA[ROWS][COLS],
                    const int matB[ROWS][COLS])
{
    bool uguali = true;
    for (size_t r = 0; r < ROWS && uguali; r++) {
        for (size_t c = 0; c < COLS && uguali; c++) {
            if (matA[r][c] != matB[r][c]) {
                uguali = false;
            }
        }
    }
    return uguali;
}
```

A differenza di `array_equal` del capitolo 18 di questo laboratorio, qui non serve confrontare le dimensioni: entrambe le matrici sono `ROWS × COLS` per costruzione. Le matrici non si possono confrontare con `matA == matB`, che confronterebbe gli indirizzi e non il contenuto.

**init_alternate.** Riempie la matrice copiando l'array `pari[]` nelle righe di indice pari e l'array `dispari[]` nelle righe di indice dispari:

```c
void init_alternate(int mat[ROWS][COLS],
                    const int pari[COLS],
                    const int dispari[COLS])
{
    for (size_t r = 0; r < ROWS; r++) {
        for (size_t c = 0; c < COLS; c++) {
            if (r % 2 == 0) {
                mat[r][c] = pari[c];
            } else {
                mat[r][c] = dispari[c];
            }
        }
    }
}
```

La parità che conta è quella dell'indice di riga `r`, non dei valori. Con `rPari = {0, 5, 0, 5, 0, 5, 0, 5}` e `rDispari = {8, 0, 8, 0, 8, 0, 8, 0}` le righe 0, 2 e 4 diventano `0 5 0 5 0 5 0 5` e le righe 1 e 3 `8 0 8 0 8 0 8 0`: è proprio `risB`, e il `main` stampa `Ok.`.

**imposta_riga.** Scrive `val` in tutta la riga `r`; se `r` non è un indice di riga valido non fa nulla:

```c
void imposta_riga(int mat[ROWS][COLS], const size_t r, const int val)
{
    if (r < ROWS) {
        for (size_t c = 0; c < COLS; c++) {
            mat[r][c] = val;
        }
    }
}
```

Basta il controllo `r < ROWS`: `r` è un `size_t`, senza segno, quindi non può essere negativo e l'altro estremo dell'intervallo [0, ROWS) è garantito.

**imposta_colonna.** È la stessa cosa sulla colonna `c`, con il ciclo che scorre le righe:

```c
void imposta_colonna(int mat[ROWS][COLS], const size_t c, const int val)
{
    if (c < COLS) {
        for (size_t r = 0; r < ROWS; r++) {
            mat[r][c] = val;
        }
    }
}
```

Le due funzioni mostrano bene l'asimmetria del capitolo 22 di questo laboratorio: una riga è un array a sé, una colonna no, e per percorrerla si fissa `c` e si fa variare l'indice di riga.

Il `main` le prova anche con indici non validi: `imposta_riga(matB, 5, 100)` e `imposta_riga(matB, 500, 200)`, `imposta_colonna(matB, 8, 100)` e `imposta_colonna(matB, 25, 100)`. I casi 5 e 8 sono i più insidiosi, perché sono esattamente `ROWS` e `COLS`, il primo indice fuori dall'intervallo: con un controllo sbagliato come `r <= ROWS` la funzione scriverebbe fuori dalla matrice. Le chiamate valide mettono a 4 la riga 0, a 2 la riga 3, a −1 la colonna 2 e a 5 la colonna 7. Le colonne vengono impostate dopo le righe, quindi negli incroci vince la colonna: la riga 0 diventa `4 4 -1 4 4 4 4 5`. La matrice finale è

```
  4  4 -1  4  4  4  4  5
  8  0 -1  0  8  0  8  5
  0  5 -1  5  0  5  0  5
  2  2 -1  2  2  2  2  5
  0  5 -1  5  0  5  0  5
```

che coincide con `risB2`: il `main` stampa `Ok.`.

## Elementi divisivi
Le ultime due funzioni lavorano con una definizione nuova, data nei commenti del file.

**Definizione.** Una riga ha un **elemento divisivo** in posizione j se tutti gli elementi della riga sono divisibili per l'elemento in posizione j. Una matrice è **divisiva** se tutte le sue righe hanno almeno una posizione divisiva.

(In parole povere: un elemento è divisivo se è un divisore comune di tutta la sua riga, sé stesso compreso. La matrice è divisiva se ogni riga ha almeno un divisore comune scelto tra i suoi stessi numeri.)

Per esempio, la riga `4 8 12 16 20 24 28 32` ha un elemento divisivo in posizione 0, perché tutti i numeri sono multipli di 4; la riga `3 5 7 11 13 17 19 23` non ne ha nessuno, perché sono numeri primi distinti e nessuno divide gli altri.

**elem_div_riga.** È una verifica universale sugli elementi della riga, rispetto al divisore `pRiga[j]`:

```c
bool elem_div_riga(const int pRiga[COLS], const size_t j)
{
    const int d = pRiga[j];
    bool divisivo = true;
    for (size_t c = 0; c < COLS && divisivo; c++) {
        if (d == 0) {
            divisivo = (pRiga[c] == 0);   // solo 0 è multiplo di 0
        } else if (pRiga[c] % d != 0) {
            divisivo = false;
        }
    }
    return divisivo;
}
```

Il test di divisibilità è `pRiga[c] % d == 0`, che funziona anche con i negativi: in C il resto ha il segno del dividendo, ma vale 0 esattamente quando la divisione è esatta (per esempio −6 % 3 e 6 % −3 valgono entrambi 0). Il caso `d == 0` va trattato a parte, perché `x % 0` è comportamento indefinito e il programma può terminare con un errore. La specifica non lo considera; la scelta fatta qui segue la matematica, dove l'unico multiplo di 0 è 0 stesso, quindi uno 0 è divisivo solo in una riga tutta di zeri (precisazione aggiunta). La funzione riceve una sola riga, `pRiga[COLS]`, e presuppone `j < COLS`: è il chiamante a garantirlo.

Nel codice iniziale il prototipo chiama il secondo parametro `c`, mentre la definizione lo chiama `j`. Non è un errore: nei prototipi i nomi dei parametri servono solo come documentazione, e il compilatore guarda soltanto i tipi.

**elem_div_mat.** «Tutte le righe hanno almeno una posizione divisiva» è una formula ∀ r ∃ j, come quella del capitolo 52 della teoria: verifica universale sulle righe, ricerca lineare dentro ogni riga. La ricerca dentro la riga la fa già `elem_div_riga`, a cui si passa l'array della riga `mat[r]`:

```c
bool elem_div_mat(const int mat[ROWS][COLS])
{
    bool tutte = true;                       // ipotesi: ogni riga ha un elemento divisivo
    for (size_t r = 0; r < ROWS && tutte; r++) {
        bool trovato = false;                // ipotesi: la riga r non ne ha
        for (size_t j = 0; j < COLS && !trovato; j++) {
            if (elem_div_riga(mat[r], j)) {
                trovato = true;
            }
        }
        if (!trovato) {
            tutte = false;
        }
    }
    return tutte;
}
```

I due test d'ipotesi sono annidati come in `existsRowAllZeros` del capitolo 49 della teoria, ma con i quantificatori invertiti: fuori un «per ogni» con sentinella `true`, dentro un «esiste» con sentinella `false`. La chiamata `elem_div_riga(mat[r], j)` è l'uso dell'array delle righe visto nel capitolo 22 di questo laboratorio.

(In parole povere: per ogni riga si provano uno alla volta i suoi elementi come candidati divisori; appena uno funziona si passa alla riga dopo, e se in una riga nessuno funziona la risposta è «no».)

I tre test del `main`:

- `init_alternate(matC, rD0, rD1)`: le righe pari sono i numeri primi `3 5 7 11 13 17 19 23`, senza elementi divisivi, quindi la matrice non è divisiva. Il `main` si aspetta `false` (stampa `Ok.` se `!elem_div_mat(matC)`);
- `init_alternate(matC, rD0, rD0)`: tutte le righe sono di primi, la matrice non è divisiva: `Ok.`;
- `init_alternate(matC, rD1, rD1)`: tutte le righe sono `4 8 12 … 32`, e il 4 in posizione 0 è divisivo in ognuna: la matrice è divisiva, `Ok.`.

Basta una sola riga senza elementi divisivi perché la matrice non sia divisiva: nel primo test le righe 1 e 3 hanno il 4, ma le righe 0, 2 e 4 fanno fallire la verifica, e il ciclo esterno si ferma già alla riga 0.

## L'output completo
Con le funzioni sopra, il programma stampa la matrice A (che il `main` usa solo per provare la stampa), la matrice B prima e dopo le modifiche e cinque `Ok.`:

```
Matrice A:
  4 -2 -6 -1  8  5  5  2
  8  9 -7 -1 -6  4 -4  6
 -4  8 -1 -4 -4  3 -8  0
  9  0  8 -7  4  1  0  6
  3  8  2 -4  9  4 -4 -3

Matrice B:
  0  5  0  5  0  5  0  5
  8  0  8  0  8  0  8  0
  0  5  0  5  0  5  0  5
  8  0  8  0  8  0  8  0
  0  5  0  5  0  5  0  5
Ok.

Matrice B modificata:
  4  4 -1  4  4  4  4  5
  8  0 -1  0  8  0  8  5
  0  5 -1  5  0  5  0  5
  2  2 -1  2  2  2  2  5
  0  5 -1  5  0  5  0  5
Ok.

Test matrici divisive:
Ok.
Ok.
Ok.
```

Una nota sui `const` (considerazione aggiunta): `stampa_matrice` e `matrici_uguali` ricevono `const int mat[ROWS][COLS]`, ma il `main` passa anche `matB`, che non è `const`. Per gli array semplici la conversione da `int*` a `const int*` è sempre ammessa; per le matrici, cioè per i puntatori a righe, prima del C23 lo standard la considera a rigore incompatibile. GCC la accetta e la segnala solo con l'opzione `-Wpedantic`, quindi con GCC e le opzioni del corso (`-Wall -Werror`) il file compila (Clang invece la segnala di default).

## Riepilogo
- Con le dimensioni fisse le funzioni ricevono solo la matrice; la scansione è sempre righe fuori e colonne dentro.
- Confrontare due matrici è una verifica universale con la guardia in entrambi i cicli; `matA == matB` confronterebbe gli indirizzi.
- Per controllare un indice `size_t` basta `r < ROWS`; i test con `r == ROWS` scoprono i controlli sbagliati come `r <= ROWS`.
- Una riga si percorre con l'indice di colonna, una colonna fissando `c` e facendo variare la riga.
- «Matrice divisiva» è ∀ righe ∃ posizione: si passa `mat[r]` a una funzione sulla riga. Il divisore 0 va escluso dal calcolo con `%`.

Il capitolo 24 passa al secondo file del codice iniziale, `iris.c`, con una matrice le cui righe hanno lunghezze diverse.
