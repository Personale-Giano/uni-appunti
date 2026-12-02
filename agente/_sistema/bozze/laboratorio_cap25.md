# Capitolo 25: Laboratorio 8: gli Esercizi su Moodle (Sudoku, Righe Pari, Sottomatrici, Treni)
## Cosa c'è nelle slide
Quattro esercizi del laboratorio 8 stanno sulla pagina Moodle, con la specifica completa e il codice da completare: nelle slide c'è solo il nome dell'esercizio e, per alcuni, una frase o una figura. Nella numerazione delle slide sono gli esercizi 2, 3, 5 e 6 (l'1 e il 4 sono nei capitoli 23 e 24 di questo laboratorio); su Moodle si chiamano Lab08-Es1 … Lab08-Es4.

Per ognuno questo capitolo riporta quello che dicono le slide e una funzione possibile per l'idea centrale (non nelle slide, controllata a mano e con una simulazione in Python). Le firme richieste su Moodle possono essere diverse, e i dettagli, come il formato dell'input e dell'output, li dà solo la specifica: dove qui si fa un'ipotesi, è segnalata.

## Es 2: Sudoku
Sulla pagina Moodle c'è l'esercizio **Lab08-Es1 Sudoku**; la slide dice solo di leggere la specifica e implementare il programma. Le regole del gioco non sono nelle slide; sono quelle note a tutti.

**Definizione.** Una griglia di **Sudoku** è una matrice 9 × 9 di cifre da 1 a 9, divisa in nove **riquadri** 3 × 3. Una griglia completa è valida se ogni riga, ogni colonna e ogni riquadro contiene tutte le cifre da 1 a 9, ciascuna una sola volta.

(In parole povere: in nessuna riga, colonna o quadratino 3 × 3 si può ripetere un numero; siccome le caselle sono nove e i numeri nove, ognuno ci deve stare esattamente una volta.)

Un esercizio tipico su questa definizione, ed è un'ipotesi su cosa chieda Moodle, è verificare che una griglia completa sia valida. Righe, colonne e riquadri sono tutti «gruppi» di nove caselle, e si possono controllare con un'unica funzione, che riceve il rettangolo da esaminare: riga di partenza `r0`, colonna di partenza `c0`, altezza `h` e larghezza `w`. Un array di booleani `visto[]` ricorda quali cifre sono già comparse:

```c
#define N 9

// true se il rettangolo [r0, r0+h) × [c0, c0+w) contiene cifre
// da 1 a N senza ripetizioni
bool gruppo_valido(const int s[N][N], size_t r0, size_t c0,
                   size_t h, size_t w)
{
    bool visto[N + 1] = { false };   // visto[v]: la cifra v è già comparsa
    bool ok = true;
    for (size_t i = r0; i < r0 + h && ok; i++) {
        for (size_t j = c0; j < c0 + w && ok; j++) {
            const int v = s[i][j];
            if (v < 1 || v > N || visto[v]) {
                ok = false;              // cifra non valida o ripetuta
            } else {
                visto[v] = true;
            }
        }
    }
    return ok;
}

bool sudoku_valido(const int s[N][N])
{
    bool ok = true;
    for (size_t k = 0; k < N && ok; k++) {
        ok = gruppo_valido(s, k, 0, 1, N)                       // riga k
          && gruppo_valido(s, 0, k, N, 1)                       // colonna k
          && gruppo_valido(s, (k / 3) * 3, (k % 3) * 3, 3, 3);  // riquadro k
    }
    return ok;
}
```

La riga `k` è il rettangolo alto 1 e largo 9 che parte da (k, 0); la colonna `k` è quello alto 9 e largo 1 che parte da (0, k). I nove riquadri si numerano da 0 a 8 per righe, e il riquadro `k` parte dalla riga `(k / 3) * 3` e dalla colonna `(k % 3) * 3`: per esempio il riquadro 5 parte da (3, 6), quello centrale (k = 4) da (3, 3). L'array `visto` ha `N + 1` elementi perché si usano gli indici da 1 a 9, e il controllo `v < 1 || v > N` viene prima di `visto[v]`, così la cortocircuitazione evita di leggere fuori dall'array con una cifra non valida. Dato che i valori sono nove e le caselle nove, «nessuna ripetizione» basta già a dire «tutte le cifre presenti».

Nella simulazione è valida la griglia in cui ogni riga contiene le cifre in ordine ciclico, cominciando nell'ordine da 1, 4, 7, 2, 5, 8, 3, 6, 9 (la riga 0 è `1 2 3 4 5 6 7 8 9`, la riga 1 è `4 5 6 7 8 9 1 2 3`, la riga 3 è `2 3 4 5 6 7 8 9 1`). Scambiando i primi due numeri della riga 0 la riga resta valida ma le colonne 0 e 1 no. Una griglia con le righe spostate sempre di una posizione (`1 2 … 9`, `2 3 … 9 1`, …) ha righe e colonne valide ma non i riquadri: il primo contiene 1, 2, 3, 2, 3, 4, 3, 4, 5. Per questo servono tutti e tre i controlli.

## Es 3: Righe e colonne pari e non negative
Sulla pagina Moodle c'è l'esercizio **Lab08-Es2 Righe e colonne pari e nonnegative**: bisogna implementare il programma che determina se ci sono delle righe o colonne i cui elementi sono **tutti pari e non negativi** (≥ 0). La figura della slide mostra una griglia di 4 righe e 6 colonne con evidenziate la riga 2 e le colonne 0 e 2; negli incroci della riga con le colonne sono scritte le etichette r_{1}, c_{1} e r_{2}, c_{2}. Questo fa pensare che il programma debba produrre delle coppie (riga, colonna) di righe e colonne con la proprietà, ma il formato vero lo dice la specifica (da verificare su Moodle).

La proprietà di una riga è una verifica universale su un array, quindi si scrive una funzione sugli array e le si passa `mat[i]`, come nel capitolo 22 di questo laboratorio. Per le colonne serve invece una funzione che fissa `j` e scorre le righe:

```c
// true se x è pari e non negativo
bool pari_nonneg(const int x)
{
    return x >= 0 && x % 2 == 0;
}

// true se tutti gli elementi di a[] sono pari e non negativi
bool array_pari_nonneg(const size_t aLen, const int a[])
{
    bool tutti = true;
    for (size_t i = 0; i < aLen && tutti; i++) {
        if (!pari_nonneg(a[i])) {
            tutti = false;
        }
    }
    return tutti;
}

// true se tutti gli elementi della colonna j sono pari e non negativi
bool colonna_pari_nonneg(const size_t rows, const size_t cols,
                         const int m[rows][cols], const size_t j)
{
    bool tutti = true;
    for (size_t i = 0; i < rows && tutti; i++) {
        if (!pari_nonneg(m[i][j])) {
            tutti = false;
        }
    }
    return tutti;
}
```

Per la riga `i` si chiama `array_pari_nonneg(cols, m[i])`. Il controllo `x >= 0` è necessario perché in C anche i negativi pari danno resto 0: −2 % 2 vale 0, quindi `x % 2 == 0` da solo accetterebbe −2. Per esempio, nella matrice

```
  2  1  4  3  4  7
  0  9  6  1 -2  5
  4  2  8  6  0  2
  6 -1  2  5  8  3
```

l'unica riga con la proprietà è la 2 e le colonne sono la 0 e la 2, come nella figura della slide; la colonna 4 (4, −2, 0, 8) è tutta di numeri pari, ma contiene −2 e quindi non va bene.

## Es 5: Ricerca di sottomatrice
Sulla pagina Moodle c'è l'esercizio **Lab08-Es3 Ricerca di sottomatrice**: bisogna determinare se la seconda matrice è una **sottomatrice** della prima. La slide lo intitola «Prefissi di righe», un titolo diverso da quello di Moodle che però suggerisce il metodo.

**Definizione.** Una matrice B di dimensione br × bc è una **sottomatrice** di una matrice A di dimensione ar × ac se esiste una posizione (r0, c0) tale che B[i][j] = A[r0 + i][c0 + j] per ogni i ∈ [0, br) e j ∈ [0, bc), cioè se B compare dentro A come blocco di righe e colonne consecutive.

(In parole povere: si ritaglia da A un rettangolo con le forbici, senza saltare righe o colonne; se il ritaglio è identico a B, B è una sottomatrice di A.)

In algebra lineare «sottomatrice» si usa spesso in senso più largo, scegliendo righe e colonne qualsiasi, anche non vicine; la definizione con il blocco consecutivo è quella più probabile per l'esercizio, ma va confermata sulla specifica (da verificare). Il titolo della slide suggerisce questo metodo: fissata la partenza (r0, c0), la riga i di B deve essere un **prefisso** della parte di riga di A che comincia in colonna c0, come `startswith` del capitolo 21 di questo laboratorio, ma su array di interi:

```c
// true se i primi len elementi di a[] e di b[] coincidono
bool prefisso(const size_t len, const int a[], const int b[])
{
    bool uguali = true;
    for (size_t j = 0; j < len && uguali; j++) {
        if (a[j] != b[j]) {
            uguali = false;
        }
    }
    return uguali;
}

// true se B compare in A come blocco di righe e colonne consecutive
bool e_sottomatrice(const size_t ar, const size_t ac, const int A[ar][ac],
                    const size_t br, const size_t bc, const int B[br][bc])
{
    bool trovata = false;
    for (size_t r0 = 0; r0 + br <= ar && !trovata; r0++) {
        for (size_t c0 = 0; c0 + bc <= ac && !trovata; c0++) {
            bool ok = true;      // ipotesi: B compare a partire da (r0, c0)
            for (size_t i = 0; i < br && ok; i++) {
                ok = prefisso(bc, A[r0 + i] + c0, B[i]);
            }
            trovata = ok;
        }
    }
    return trovata;
}
```

L'espressione `A[r0 + i] + c0` è il puntatore all'elemento di colonna `c0` della riga `r0 + i`: `A[r0 + i]` è l'array della riga, e sommando `c0` si salta l'inizio, con l'aritmetica dei puntatori del capitolo 19 di questo laboratorio. Le condizioni `r0 + br <= ar` e `c0 + bc <= ac` escludono le partenze da cui B uscirebbe da A; sono scritte con la somma, come in `contains` del capitolo 21 di questo laboratorio, perché con i `size_t` la sottrazione `ar - br` darebbe un numero enorme se B fosse più grande di A. La struttura è «esiste una partenza tale che per ogni riga…»: ricerca lineare fuori, verifica universale dentro.

Prendendo come A la matrice 4 × 5 del capitolo 22 di questo laboratorio (righe 2, −1, −3, −3, 3 / 4, 3, 2, 2, 0 / −2, 7, 2, 2, 12 / 6, 8, −4, −4, 1):

- B con righe 2, 2 / 2, 2 è una sottomatrice, a partire da (1, 2);
- B con righe −3, 3 / 2, 0 lo è, a partire da (0, 3);
- B con righe 3, 2 / 8, −4 non lo è: i suoi numeri stanno nelle righe 1 e 3 di A, colonne 1 e 2, ma le righe 1 e 3 non sono consecutive. Con la definizione larga dell'algebra lineare lo sarebbe.

## Es 6: Cambio treni
Sulla pagina Moodle c'è l'esercizio **Lab08-Es4 Cambio treni**. La slide dà l'impostazione: una **matrice quadrata** rappresenta le connessioni ferroviarie tra un insieme di città, e la città `i` è connessa con la città `j` se `mat[i][j] == 1`. Bisogna determinare se coppie di città hanno una connessione **diretta** oppure **con un cambio**.

(In parole povere: la matrice è un orario dei treni ridotto all'osso; nella casella (i, j) c'è 1 se esiste un treno da i a j senza fermate intermedie in cui cambiare.)

La figura della slide disegna cinque città, numerate da 0 a 4, con binari tra 0 e 1, 0 e 2, 1 e 2, 1 e 4, 3 e 4. Se i binari si percorrono nei due sensi (la slide non lo dice, ma il disegno lo fa pensare), la matrice è simmetrica:

```
     0  1  2  3  4
0    0  1  1  0  0
1    1  0  1  0  1
2    1  1  0  0  0
3    0  0  0  0  1
4    0  1  0  1  0
```

Una connessione diretta da `a` a `b` è semplicemente `mat[a][b] == 1`. Una connessione con un cambio esiste se c'è una città intermedia `k` collegata direttamente sia ad `a` sia a `b`: è una ricerca lineare sulle città.

```c
bool diretta(const size_t n, const int mat[n][n],
             const size_t a, const size_t b)
{
    return mat[a][b] == 1;
}

bool con_un_cambio(const size_t n, const int mat[n][n],
                   const size_t a, const size_t b)
{
    bool trovata = false;
    for (size_t k = 0; k < n && !trovata; k++) {
        if (mat[a][k] == 1 && mat[k][b] == 1) {
            trovata = true;    // si cambia treno nella città k
        }
    }
    return trovata;
}
```

Gli esempi della slide tornano: da 0 a 1 c'è una connessione diretta; da 2 a 4 non c'è un binario diretto, ma c'è un cambio nella città 1 (2 → 1 → 4); da 0 a 3 non c'è né l'una né l'altra, perché le città vicine a 0 sono 1 e 2, e nessuna delle due è collegata a 3. Le due condizioni non si escludono: da 0 a 1 c'è anche un percorso con un cambio, 0 → 2 → 1. Come vadano combinate nella risposta (per esempio se la connessione diretta abbia la precedenza) lo dice la specifica su Moodle.

Un collegamento con la teoria (considerazione aggiunta): la condizione «esiste k con mat[a][k] = 1 e mat[k][b] = 1» è la stessa che compare nel prodotto di matrici del capitolo 48 della teoria. L'elemento (a, b) del prodotto della matrice per sé stessa, Σ_{k} mat[a][k] · mat[k][b], conta proprio le città in cui si può cambiare per andare da a a b. Nell'esempio l'elemento (2, 4) vale 1 (solo la città 1), l'elemento (0, 3) vale 0.

## Riepilogo
- Sudoku: righe, colonne e riquadri sono rettangoli di nove caselle; una funzione con `visto[]` controlla che non ci siano ripetizioni, e la griglia è valida se tutti e 27 i gruppi lo sono.
- Righe e colonne pari e non negative: per le righe si passa `mat[i]` a una funzione sugli array, per le colonne si fissa `j`; serve `x >= 0` oltre a `x % 2 == 0`.
- Sottomatrice: si cerca una partenza (r0, c0) in cui ogni riga di B è un prefisso della riga di A che parte da c0; i limiti si scrivono con la somma.
- Cambio treni: diretta se `mat[a][b] == 1`, con un cambio se esiste `k` con `mat[a][k]` e `mat[k][b]` uguali a 1.
- Le specifiche complete, con firme e formato di input e output, sono solo su Moodle.
