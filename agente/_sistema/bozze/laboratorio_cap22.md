# Capitolo 22: Laboratorio 8: Matrici Rettangolari, Sintassi e Array delle Righe
## La matrice rettangolare
Il laboratorio 8, «Matrici», mette in pratica i capitoli 46-49 della teoria: dichiarazione delle matrici, passaggio alle funzioni, scansione con due cicli annidati, verifica di proprietà. Le prime slide ripassano le regole di base, poi seguono sei esercizi: due su file del codice iniziale (`rettangolari.c` e `iris.c`) e quattro sulla pagina Moodle.

**Definizione.** Una **matrice rettangolare** è una struttura dati **bidimensionale** in cui tutte le righe hanno la stessa lunghezza, cioè lo stesso numero di elementi, e tutte le colonne hanno lo stesso numero di righe.

(In parole povere: è una tabella senza buchi e senza sporgenze. Ogni riga ha lo stesso numero di caselle, quindi la forma complessiva è un rettangolo.)

La dimensione di una matrice si scrive `ROWS × COLS`, prima il numero di righe e poi quello di colonne. Gli indici, come per gli array, partono da 0 e l'estremo destro è escluso:

- indici di riga: i ∈ [0, ROWS);
- indici di colonna: j ∈ [0, COLS).

Nell'esempio delle slide la matrice ha 4 righe e 5 colonne:

```
     j=0  j=1  j=2  j=3  j=4
i=0    2   -1   -3   -3    3
i=1    4    3    2    2    0
i=2   -2    7    2    2   12
i=3    6    8   -4   -4    1
```

La figura delle slide disegna anche una colonna 5 e una riga 4, tutte marcate «NON VALIDO»: sono le posizioni subito fuori dagli intervalli [0, 4) e [0, 5). L'elemento `mat[4][0]` o `mat[0][5]` non appartiene alla matrice, e il C, come per gli array, non controlla gli indici: leggerlo è comportamento indefinito (capitolo 25 della teoria). In particolare `mat[0][5]`, per la disposizione per righe del capitolo 46 della teoria, finirebbe sul primo elemento della riga 1: un errore che non si vede subito (precisazione aggiunta).

## Due modi di dichiararla
Le slide mettono a confronto due sintassi, a seconda di quando è nota la dimensione.

**Dimensione nota in fase di compilazione** (in inglese ~compile-time~). Le dimensioni sono costanti, di solito definite con `#define`:

```c
#define ROWS  4
#define COLS  5

int mat[ROWS][COLS];

// Prototipo
void fn(int m[ROWS][COLS]);
// Chiamata
fn(mat);
```

**Dimensione nota in fase di esecuzione** (in inglese ~runtime~, possibile dal C99). Le dimensioni sono variabili e la matrice è un VLA a due dimensioni:

```c
size_t rows = 4, cols = 5;
int mat[rows][cols];

// Prototipo
void fn(const size_t rows, const size_t cols,
        int m[rows][cols]);
// Chiamata
fn(rows, cols, mat);
```

Nel secondo caso le dimensioni vanno passate alla funzione come parametri, e devono comparire nell'elenco **prima** della matrice, perché il tipo `int m[rows][cols]` le usa (capitolo 47 della teoria). Nel primo caso invece non servono: `ROWS` e `COLS` sono costanti visibili in tutto il file.

In entrambi i casi la chiamata passa solo il nome `mat`, senza parentesi quadre: come per gli array, la funzione riceve l'indirizzo della matrice e lavora sull'originale, quindi può modificarla. Per le funzioni che leggono soltanto si aggiunge `const` al parametro, come nel codice iniziale del capitolo 23 di questo laboratorio.

(In parole povere: con `#define` la misura della tabella è scritta nel programma una volta per tutte; con il VLA la misura si decide mentre il programma gira, e allora bisogna dirla esplicitamente a ogni funzione che usa la tabella.)

## L'array delle righe
Data una matrice `mat` e un indice di riga `i`, l'espressione `mat[i]` è **l'array della riga** `i`: un normale array di `COLS` elementi, che si può passare a qualunque funzione sugli array. Con la dimensione fissa:

```c
#define ROWS  4
#define COLS  5

void fn_su_array(int a[COLS]);  // assumendo aLen == COLS
// sintassi equivalente:
void fn_su_array(int a[]);      // assumendo aLen == COLS

int mat[ROWS][COLS];
fn_su_array(mat[i]);            // i ∈ [0, ROWS)
```

Le due forme del prototipo sono equivalenti perché, in un parametro array, la dimensione tra le parentesi viene ignorata dal compilatore: `int a[COLS]` serve solo a documentare che la funzione si aspetta `COLS` elementi. Con la dimensione variabile la lunghezza della riga va passata esplicitamente, come per qualunque array:

```c
void fn_su_array(const size_t aLen, int a[]);

size_t rows = 4, cols = 5;
int mat[rows][cols];
fn_su_array(cols, mat[i]);      // i ∈ [0, rows)
```

Nella chiamata la lunghezza passata è `cols`, perché ogni riga ha `cols` elementi. Sull'esempio della slide, `mat[2]` è l'array −2, 7, 2, 2, 12. È lo stesso meccanismo usato nelle soluzioni del docente del capitolo 52 della teoria, dove una funzione su un array viene applicata a ogni riga: il problema sulla matrice diventa un ciclo sulle righe più un problema su un array.

(In parole povere: una matrice è una pila di array messi uno sotto l'altro. Con `mat[i]` se ne sfila uno, e lo si tratta come se fosse sempre stato un array da solo.)

Le colonne invece non hanno un'espressione equivalente: gli elementi di una colonna non sono contigui in memoria, perché tra due di essi c'è il resto della riga. Per lavorare su una colonna `j` serve un ciclo sulle righe che legge `mat[i][j]` (precisazione aggiunta, conseguenza della disposizione per righe del capitolo 46 della teoria).

## Riepilogo
- Matrice rettangolare: tutte le righe con lo stesso numero di elementi. Indici di riga in [0, ROWS), di colonna in [0, COLS); fuori da questi intervalli l'accesso non è valido e il C non lo segnala.
- Dimensione nota in compilazione: `int mat[ROWS][COLS];` e parametro `int m[ROWS][COLS]`. Dimensione nota in esecuzione (C99): `int mat[rows][cols];` e parametri `rows`, `cols` prima di `int m[rows][cols]`.
- `mat[i]` è l'array della riga `i`, lungo `COLS` (o `cols`), e si passa alle funzioni sugli array; per una colonna serve invece un ciclo sulle righe.

Il capitolo 23 applica queste regole al primo esercizio, il file `rettangolari.c`.
