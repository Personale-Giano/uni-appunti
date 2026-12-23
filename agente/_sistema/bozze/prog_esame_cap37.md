# Capitolo 37: Esercizi svolti: preparazione all'esame, funzioni iterative su matrici

Sono i 7 esercizi «Preparazione Esame - Esercizi Iterativi» del corso su Moodle, il tipo di domanda in cui si scrive una funzione `e1`. I testi sono riformulati; le soluzioni sono nostre, compilate e provate con l'esempio del testo e con i casi limite. Teoria: capitoli 21-23 (matrici), 15-16 (test esistenziali e universali), 20 (copia nello heap).

## Com'è fatto l'esame
Lo ha spiegato il docente a lezione il 15 dicembre 2026. Si fa al computer in laboratorio, su Moodle con Coderunner, in 2 ore e 15 minuti. Gli esercizi sono cinque, uno per tipo, simili a quelli dei capitoli 37-40:
1. una funzione **iterativa** su array o matrice;
2. una funzione **ricorsiva** con involucro;
3. una funzione che alloca nello **heap**;
4. domande sul **modello della memoria** (si danno i fogli per disegnare lo stack);
5. scelta degli **invarianti** da menu.

Regole per il codice:
- **se non compila vale 0**: non viene nemmeno corretto; si può compilare quante volte si vuole;
- nelle funzioni **iterative** c'è un **unico punto di uscita**: un solo `return`, e per uscire prima da un ciclo si usa una variabile sentinella;
- nelle funzioni **ricorsive** i `return` possono essere più di uno, uno per caso;
- `break` e `switch` non si possono usare;
- se è chiesta una funzione ricorsiva e la si scrive iterativa, vale 0;
- il prototipo dato non si cambia;
- passare i test non basta: i docenti leggono e correggono tutto a mano.

## Come si affrontano
- **«Esiste una riga tale che…»**: sentinella esterna che parte da `false`, si ferma alla prima riga buona.
- **«Tutte le righe…»**: sentinella che parte da `true`, si ferma alla prima riga che non va. Con `rows == 0` è vera per vacuità, a meno che il testo dica altro.
- **Proprietà della riga**: una variabile per la riga (`trovato`, `valida`, `somma`) dichiarata **dentro** il ciclo sulle righe, così riparte da capo a ogni riga.
- **Parametro di uscita**: va scritto in tutti i casi, anche quando la funzione ritorna `false`.

Trappola d'esame: se il testo chiede di modificare tutte le righe, il ciclo esterno non si ferma alla prima che fallisce. Ci si può fermare solo se il resto non serve né al risultato né alle modifiche.

## Esercizio 1: somma dei primi multipli di 7
Testo. Se ogni riga contiene almeno un multiplo di 7, ritornare la somma del primo multiplo di 7 di ciascuna riga; altrimenti 0.

```
int e1(size_t rows, size_t cols, const int mat[rows][cols]) {
    int somma = 0;
    bool tutte = true;                       // finora ogni riga ha un multiplo di 7
    for (size_t r = 0; r < rows && tutte; r++) {
        bool trovato = false;
        for (size_t c = 0; c < cols && !trovato; c++) {
            if (mat[r][c] % 7 == 0) {
                trovato = true;
                somma += mat[r][c];          // solo la prima occorrenza
            }
        }
        tutte = trovato;
    }
    return tutte ? somma : 0;
}
```

- Con `cols == 0` e `rows > 0` il ciclo interno non parte, `trovato` resta `false` e il risultato è 0. Con `rows == 0` si ritorna `somma`, che è 0.
- 0 e i negativi come −7 sono multipli di 7: in C `-7 % 7` vale 0.

## Esercizio 2: righe con somma multipla di k
Testo. Ritornare `true` se c'è almeno una riga e tutte le righe hanno somma multipla di `k`; in quel caso `*pMaxSum` è la somma massima. Altrimenti `false` e `*pMaxSum = INT_MIN`.

```
bool e1(const size_t rows, const size_t cols,
        const int mat[rows][cols], const int k, int *pMaxSum) {
    int max = INT_MIN;
    bool ok = rows > 0;
    for (size_t r = 0; r < rows && ok; r++) {
        int somma = 0;
        for (size_t c = 0; c < cols; c++)
            somma += mat[r][c];
        if (somma % k != 0)
            ok = false;
        else if (somma > max)
            max = somma;
    }
    *pMaxSum = ok ? max : INT_MIN;
    return ok;
}
```

Trappola d'esame: «almeno una riga» esclude il caso vacuo, quindi `ok` parte da `rows > 0` e non da `true`. Il massimo parte da `INT_MIN` e non da 0, perché le somme possono essere tutte negative.

## Esercizio 3: prima riga pari e ordinata
Testo. Cercare la prima riga con tutti gli elementi pari e in ordine non decrescente. Se c'è, `true` e la somma della riga in `*pVal`; altrimenti `false` e 0.

```
bool e1(size_t rows, size_t cols,
        const int mat[rows][cols], int* pVal) {
    bool trovata = false;
    *pVal = 0;
    for (size_t r = 0; r < rows && !trovata; r++) {
        bool valida = true;
        int somma = 0;
        for (size_t c = 0; c < cols && valida; c++) {
            if (mat[r][c] % 2 != 0 || (c > 0 && mat[r][c-1] > mat[r][c]))
                valida = false;
            else
                somma += mat[r][c];
        }
        if (valida) {
            trovata = true;
            *pVal = somma;
        }
    }
    return trovata;
}
```

- `c > 0 &&` va prima del confronto: per il cortocircuito `mat[r][-1]` non viene mai letto.
- Per i dispari si scrive `% 2 != 0` e non `% 2 == 1`, che con i negativi è falso (`-3 % 2` vale −1).

## Esercizio 4: prodotto di ogni riga per un array
Testo. Per ogni riga si calcola la somma dei prodotti `mat[r][c] * a[c]`, fino a min(cols, aLen). Se per qualche riga questa somma è positiva e multipla di 5, `true` e in `*pSum` il totale di tutte le somme che lo sono; altrimenti `false` e 0.

```
bool e1(size_t rows, size_t cols,
        const int mat[rows][cols],
        size_t aLen, const int a[aLen], int *pSum) {
    const size_t n = cols < aLen ? cols : aLen;   // min(cols, aLen)
    bool trovata = false;
    int totale = 0;
    for (size_t r = 0; r < rows; r++) {
        int prod = 0;
        for (size_t c = 0; c < n; c++)
            prod += mat[r][c] * a[c];
        if (prod > 0 && prod % 5 == 0) {
            trovata = true;
            totale += prod;
        }
    }
    *pSum = totale;
    return trovata;
}
```

Qui non si esce in anticipo: servono tutte le righe, perché si sommano tutti i prodotti selezionati. Se nessuno è selezionato `totale` è rimasto 0, che è proprio il valore richiesto.

## Esercizio 5: l'ultima colonna come accumulatore
Testo. In ogni riga, per ogni elemento positivo e multiplo di 3 (ultima colonna esclusa) si aggiunge elemento/3 all'ultima colonna. Se questa supera `maxSum`, la si pone uguale a `maxSum` e si passa alla riga dopo. Se parte già oltre `maxSum`, la riga resta com'è. Ritornare `true` se ogni riga ha avuto almeno una somma.

```
bool e1(size_t rows, size_t cols, int mat[rows][cols], int maxSum) {
    bool tutte = true;
    for (size_t r = 0; r < rows; r++) {
        int acc = mat[r][cols-1];
        bool modificata = false;
        bool ferma = acc > maxSum;           // parte già oltre la soglia: non si tocca
        for (size_t c = 0; c + 1 < cols && !ferma; c++) {
            if (mat[r][c] > 0 && mat[r][c] % 3 == 0) {
                acc += mat[r][c] / 3;
                modificata = true;
                if (acc > maxSum) {          // soglia superata: si taglia e si smette
                    acc = maxSum;
                    ferma = true;
                }
            }
        }
        mat[r][cols-1] = acc;
        if (!modificata)
            tutte = false;                   // ma si continua con le altre righe
    }
    return tutte;
}
```

- `c + 1 < cols` evita l'errore di `c < cols - 1`: con `size_t` e `cols == 0` la sottrazione darebbe un numero enorme (il testo garantisce comunque `cols >= 1`).
- La sentinella `ferma` gestisce sia la riga che parte già oltre la soglia sia l'interruzione a metà, senza `break`.
- `tutte` diventa `false` ma il ciclo continua: le righe successive vanno modificate lo stesso.

## Esercizio 6: cambiare segno a ciò che c'è nella riga sopra
Testo. Dalla riga 1 in poi, ogni elemento diverso da 0 che compare anche nella riga precedente (già modificata) viene moltiplicato per −1. Ritornare `true` se c'è stata almeno una modifica.

```
bool e1(size_t rows, size_t cols, int mat[rows][cols]) {
    bool modificata = false;
    for (size_t r = 1; r < rows; r++) {
        for (size_t c = 0; c < cols; c++) {
            bool presente = false;           // mat[r][c] compare nella riga r-1?
            for (size_t j = 0; j < cols && !presente; j++)
                presente = (mat[r-1][j] == mat[r][c]);
            if (presente && mat[r][c] != 0) {
                mat[r][c] = -mat[r][c];
                modificata = true;
            }
        }
    }
    return modificata;
}
```

Si confronta sempre con `mat[r-1]`, che è già definitiva quando si arriva alla riga `r`. Nell'esempio del testo la riga 1 diventa `-1 0 2`, e la riga 2, che era già `-1 0 2` come la nuova riga 1, diventa `1 0 -2`.

## Esercizio 7: elementi che compaiono una sola volta
Testo. Ritornare un array nello heap con gli elementi che compaiono una sola volta in tutta la matrice, in ordine di scansione; la lunghezza va in `*pLen`. Se non ce ne sono, `NULL` e 0.

```
size_t conta(size_t rows, size_t cols, const int mat[rows][cols], int val) {
    size_t n = 0;
    for (size_t r = 0; r < rows; r++)
        for (size_t c = 0; c < cols; c++)
            if (mat[r][c] == val)
                n++;
    return n;
}

int* e1(size_t rows, size_t cols, const int mat[rows][cols], size_t* pLen) {
    int* a = NULL;
    size_t n = 0;
    *pLen = 0;
    for (size_t r = 0; r < rows; r++)
        for (size_t c = 0; c < cols; c++)
            if (conta(rows, cols, mat, mat[r][c]) == 1)
                n++;
    if (n > 0) {
        a = malloc(n * sizeof(int));
        if (a != NULL) {
            size_t j = 0;
            for (size_t r = 0; r < rows; r++)
                for (size_t c = 0; c < cols; c++)
                    if (conta(rows, cols, mat, mat[r][c]) == 1)
                        a[j++] = mat[r][c];
            *pLen = n;
        }
    }
    return a;                                // unico punto di uscita
}
```

È lo schema conta, alloca, copia del capitolo 20, con una funzione ausiliaria che fa da condizione. Serve `<stdlib.h>` per `malloc`, che nel codice di partenza non c'è.

Trappola d'esame: chi confronta ogni elemento con gli altri deve saltare solo la **stessa posizione**, non lo stesso valore. Contare le occorrenze e chiedere che siano 1 evita il problema.
