# Capitolo 39: Esercizi svolti: preparazione all'esame, array nello heap

Sono i 7 esercizi «Preparazione Esame - Esercizi Heap» del corso su Moodle: una funzione `e3` che costruisce un array nello heap, lo ritorna e ne scrive la lunghezza in `*out_len`. Testi riformulati; soluzioni nostre, compilate e provate. Teoria: capitoli 18-20.

## Lo schema, sempre uguale
1. Si preparano i valori del caso vuoto: `r = NULL` e `*out_len = 0`.
2. **Conta** gli elementi da tenere.
3. Solo se sono più di 0, **alloca** con `malloc(n * sizeof(tipo))`.
4. Solo se `malloc` è riuscita, **copia** con un secondo indice `j` e scrive `*out_len = n`.
5. Un solo `return r;` alla fine, che va bene in tutti i casi. La `free` spetta al chiamante.

All'esame la funzione iterativa deve avere un unico punto di uscita: per questo i casi particolari si trattano annidando gli `if`, non con dei `return NULL` in mezzo.

Trappola d'esame: `malloc(0)` può dare un puntatore diverso da `NULL`. Se il testo vuole `NULL` per il risultato vuoto, il caso `n == 0` va trattato prima di allocare. Serve `<stdlib.h>`, che nel codice di partenza dell'esercizio 1 manca.

## Esercizio 1: elementi in un intervallo
Testo. Tenere gli elementi `x` con `minVal <= x <= maxVal`.

```
int* e3(size_t aLen, const int a[aLen],
        int minVal, int maxVal, size_t* out_len) {
    int* r = NULL;
    size_t n = 0;
    *out_len = 0;
    for (size_t i = 0; i < aLen; i++)              // conta
        if (minVal <= a[i] && a[i] <= maxVal)
            n++;
    if (n > 0) {
        r = malloc(n * sizeof(int));                  // alloca
        if (r != NULL) {
            size_t j = 0;
            for (size_t i = 0; i < aLen; i++)      // copia
                if (minVal <= a[i] && a[i] <= maxVal)
                    r[j++] = a[i];
            *out_len = n;
        }
    }
    return r;                                        // unico punto di uscita
}
```

In C `minVal <= x <= maxVal` compila ma è sbagliato: confronta 0 o 1 con `maxVal`. Servono due confronti uniti da `&&`.

Gli esercizi 2-5 e 7 seguono lo stesso schema: cambiano la condizione, ciò che si copia e, nel 3, il tipo dell'array.

## Esercizio 2: elementi di a presenti in b
Testo. Tenere gli elementi di `a` che compaiono in `b`, con le ripetizioni di `a`.

```
bool contiene(size_t bLen, const int b[], int x) {
    bool trovato = false;
    for (size_t i = 0; i < bLen && !trovato; i++)
        trovato = (b[i] == x);
    return trovato;
}

int* e3(size_t aLen, const int a[aLen],
        size_t bLen, const int b[bLen], size_t* out_len) {
    int* r = NULL;
    size_t n = 0;
    *out_len = 0;
    for (size_t i = 0; i < aLen; i++)              // conta
        if (contiene(bLen, b, a[i]))
            n++;
    if (n > 0) {
        r = malloc(n * sizeof(int));                  // alloca
        if (r != NULL) {
            size_t j = 0;
            for (size_t i = 0; i < aLen; i++)      // copia
                if (contiene(bLen, b, a[i]))
                    r[j++] = a[i];
            *out_len = n;
        }
    }
    return r;                                        // unico punto di uscita
}
```

## Esercizio 3: indici degli elementi divisibili
Testo. Ritornare gli **indici** degli elementi divisibili per `div`.

```
size_t* e3(size_t aLen, const int a[aLen],
           int div, size_t* out_len) {
    size_t* r = NULL;
    size_t n = 0;
    *out_len = 0;
    for (size_t i = 0; i < aLen; i++)              // conta
        if (a[i] % div == 0)
            n++;
    if (n > 0) {
        r = malloc(n * sizeof(size_t));           // alloca
        if (r != NULL) {
            size_t j = 0;
            for (size_t i = 0; i < aLen; i++)      // copia
                if (a[i] % div == 0)
                    r[j++] = i;
            *out_len = n;
        }
    }
    return r;                                        // unico punto di uscita
}
```

Trappola d'esame: l'array contiene indici, quindi è di `size_t` e l'allocazione usa `sizeof(size_t)`. Con `sizeof(int)` lo spazio sarebbe la metà (sui sistemi a 64 bit) e si scriverebbe fuori dal blocco.

## Esercizio 4: dispari raddoppiati
Testo. Tenere gli elementi dispari, moltiplicati per 2.

```
int* e3(size_t aLen, const int a[aLen], size_t* out_len) {
    int* r = NULL;
    size_t n = 0;
    *out_len = 0;
    for (size_t i = 0; i < aLen; i++)              // conta
        if (a[i] % 2 != 0)                           // != 0: vale anche per i negativi
            n++;
    if (n > 0) {
        r = malloc(n * sizeof(int));                  // alloca
        if (r != NULL) {
            size_t j = 0;
            for (size_t i = 0; i < aLen; i++)      // copia
                if (a[i] % 2 != 0)
                    r[j++] = 2 * a[i];
            *out_len = n;
        }
    }
    return r;                                        // unico punto di uscita
}
```

## Esercizio 5: via i duplicati adiacenti
Testo. Tenere `a[i]` se `i == 0` oppure `a[i] != a[i-1]`.

```
int* e3(size_t aLen, const int a[aLen], size_t* out_len) {
    int* r = NULL;
    size_t n = 0;
    *out_len = 0;
    for (size_t i = 0; i < aLen; i++)              // conta
        if (i == 0 || a[i] != a[i-1])                // il cortocircuito protegge a[-1]
            n++;
    if (n > 0) {
        r = malloc(n * sizeof(int));                  // alloca
        if (r != NULL) {
            size_t j = 0;
            for (size_t i = 0; i < aLen; i++)      // copia
                if (i == 0 || a[i] != a[i-1])
                    r[j++] = a[i];
            *out_len = n;
        }
    }
    return r;                                        // unico punto di uscita
}
```

Con `{1, 2, 2, 6, 7, 7, 7}` si ottiene `{1, 2, 6, 7}`. Si toglie solo ciò che è uguale al **vicino**: `{1, 2, 1}` resta com'è.

## Esercizio 6: concatenare due array
Testo. Prima tutti gli elementi di `a`, poi tutti quelli di `b`.

```
int* e3(size_t aLen, const int a[aLen],
        size_t bLen, const int b[bLen], size_t* out_len) {
    int* r = NULL;
    const size_t n = aLen + bLen;
    *out_len = 0;
    if (n > 0) {
        r = malloc(n * sizeof(int));
        if (r != NULL) {
            for (size_t i = 0; i < aLen; i++)
                r[i] = a[i];
            for (size_t i = 0; i < bLen; i++)
                r[aLen + i] = b[i];
            *out_len = n;
        }
    }
    return r;
}
```

Qui non c'è da contare: la lunghezza si conosce già. Il secondo ciclo scrive in `r[aLen + i]`.

## Esercizio 7: valori presi da un array di indici
Testo. Per ogni `idx[i]` valido, cioè minore di `bLen`, copiare `b[idx[i]]`; ignorare gli altri.

```
int* e3(size_t idxLen, const size_t idx[idxLen],
        size_t bLen, const int b[bLen], size_t* out_len) {
    int* r = NULL;
    size_t n = 0;
    *out_len = 0;
    for (size_t i = 0; i < idxLen; i++)              // conta
        if (idx[i] < bLen)                           // size_t: 0 <= idx[i] è sempre vero
            n++;
    if (n > 0) {
        r = malloc(n * sizeof(int));                  // alloca
        if (r != NULL) {
            size_t j = 0;
            for (size_t i = 0; i < idxLen; i++)      // copia
                if (idx[i] < bLen)
                    r[j++] = b[idx[i]];
            *out_len = n;
        }
    }
    return r;                                        // unico punto di uscita
}
```

La condizione `0 <= idx[i]` è superflua perché `size_t` non è mai negativo. Con `bLen == 0` nessun indice è valido: `n` resta 0 e si ritorna `NULL`.
