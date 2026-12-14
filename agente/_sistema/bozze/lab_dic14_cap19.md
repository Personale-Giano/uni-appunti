# Capitolo 19: Laboratorio 10: ricorsione su intervalli e su coppie di array

## Cosa c'è nel laboratorio

Il laboratorio 10 continua il 9 (capitoli 16-18) e mette in pratica i capitoli 29-33 di Programmazione. Gli otto esercizi sono in tre gruppi: ricorsione su array con intervalli [left, right) e su coppie di array (esercizi 1-2, questo capitolo); ricerca dicotomica e radice quadrata (esercizi 3-5, capitolo 20); ricorsione su matrici e ricorsione non lineare (esercizi 6-8, capitolo 21). Il codice iniziale dà per ogni esercizio i prototipi, la specifica e un `main` di collaudo; gli esercizi 3 e 4 stanno su Moodle. Le soluzioni sono dedotte dalle specifiche e verificate sui test del codice iniziale.

Tre modi di fare ricorsione su un array:

- **indice su intervallo fisso** (laboratorio 9, capitolo 17): l'intervallo [0, len) non cambia, l'indice i lo percorre;
- **intervallo [left, right) variabile**: la ricorsione lo restringe da sinistra (left + 1) o da destra (right − 1), come nel capitolo 31 di Programmazione;
- **ricerca dicotomica**: l'intervallo [left, right) a ogni passo si **dimezza** (capitolo 20).

## Es 1: ricorsione su intervalli (`ricorsioni.c`)

Le funzioni pubbliche (involucri) hanno la forma `fn(aLen, a, ...)`; quelle ricorsive, dichiarate dopo il `main`, lavorano su [left, right). Lo schema è sempre lo stesso:

- caso base: left ≥ right, intervallo vuoto, valore base;
- passo: si usa `a[left]` e si ricorre su [left + 1, right) (oppure `a[right-1]` e [left, right − 1));
- involucro: chiama la funzione ricorsiva con left = 0 e right = aLen.

Il `main` prova ogni funzione sulle 8 righe di una matrice irregolare (lunghezze 3, 15, 5, 8, 0, 8, 15, 9: la riga 4 è vuota) e stampa `[ok]` o `[NO]`.

**ricerca_minimo.** Il minimo dell'array, `INT_MAX` se l'array è vuoto. `INT_MAX` (in `limits.h`) è l'**elemento neutro** del minimo: min(x, INT_MAX) = x per ogni `int` x, come 0 per la somma (capitolo 30 di Programmazione).

```
int ricerca_minimoR(const int a[],
                    const size_t left, const size_t right) {
    if (left >= right) {
        return INT_MAX;                    // intervallo vuoto: elemento neutro
    }
    return min(a[left], ricerca_minimoR(a, left + 1, right));
}

int ricerca_minimo(const size_t aLen, const int a[]) {
    return ricerca_minimoR(a, 0, aLen);
}
```

La funzione `min` è già nel file. Sulla riga 0 (16, 20, 30): min(16, min(20, min(30, INT_MAX))) = 16. I valori attesi 16, 3, 12, 15, `INT_MAX`, 14, 9, 10 sono tutti rispettati.

**raddoppia_dispari.** Sostituisce in-place ogni dispari con il suo doppio. Per variare, qui l'intervallo si restringe **da destra**: si tratta `a[right-1]` e si ricorre su [left, right − 1).

```
void raddoppia_dispariR(int a[],
                        const size_t left, const size_t right) {
    if (left >= right) {
        return;                            // niente da modificare
    }
    if (a[right - 1] % 2 != 0) {           // dispari (anche se negativo)
        a[right - 1] *= 2;
    }
    raddoppia_dispariR(a, left, right - 1);
}

void raddoppia_dispari(const size_t aLen, int a[]) {
    raddoppia_dispariR(a, 0, aLen);
}
```

`right - 1` si calcola solo dopo il caso base, quando left < right e quindi right ≥ 1: con `size_t` e right = 0 darebbe un numero enorme. Sulla riga 2 (79, 41, 99, 12, 66) si ottiene 158, 82, 198, 12, 66; tutte le righe coincidono con `mat_doppi`.

**esiste_maggiore** (esistenziale, caso base `false`): vero se c'è un elemento **maggiore o uguale** a `val`.

```
bool esiste_maggioreR(const int a[], const int val,
                      const size_t left, const size_t right) {
    if (left >= right) {
        return false;                      // nessun testimone
    }
    return a[left] >= val || esiste_maggioreR(a, val, left + 1, right);
}

bool esiste_maggiore(const size_t aLen, const int a[], const int val) {
    return esiste_maggioreR(a, val, 0, aLen);
}
```

Con `val` = 80: riga 0 → false (massimo 30), riga 1 → true (82, e il `||` si ferma lì), riga 3 (63, 56, 79, …, 78) → false: 79 è il più grande e non arriva a 80.

**tutti_quadrati_perfetti** (universale, caso base `true`). Serve una funzione di supporto che dica se x è un quadrato perfetto (x = q² con q intero). Si usa `sqrt` di `math.h` (già incluso), si arrotonda all'intero più vicino e si **ricontrolla con gli interi**: così il test non confronta mai dei `double` con `==`. Su Linux, se il linker non trova `sqrt` o `lround`, si compila con `-lm`.

```
bool quadrato_perfetto(const int x) {
    if (x < 0) {
        return false;
    }
    const long q = lround(sqrt(x));        // intero più vicino alla radice
    return q * q == x;                     // controllo esatto sugli interi
}

bool tutti_quadrati_perfettiR(const int a[],
                              const size_t left, const size_t right) {
    if (left >= right) {
        return true;                       // vacuamente vero
    }
    return quadrato_perfetto(a[left])
        && tutti_quadrati_perfettiR(a, left + 1, right);
}

bool tutti_quadrati_perfetti(const size_t aLen, const int a[]) {
    return tutti_quadrati_perfettiR(a, 0, aLen);
}
```

Riga 0 (16, 25, 36) → true; riga 7 (100, 121, 196, 729 = 27²) → true; riga 4, vuota → true per vacuità.

(precisazione: il test usa le lunghezze di `mat` anche per `mat_qp`, che ha righe più corte: la riga 2 di `mat_qp` ha 4 numeri ma viene letta con lunghezza 5, la riga 7 ne ha 4 ma viene letta con lunghezza 9. Le posizioni in più valgono 0, perché la matrice è inizializzata solo in parte. Gli attesi tornano solo se 0 conta come quadrato perfetto, e lo è: 0 = 0². Una funzione che scarta lo 0 sbaglia le righe 2 e 7.)

**conta_multipli.** Quanti elementi sono multipli di `val` (a[i] % val == 0). È un conteggio: caso base 0, passo «1 se a[left] è multiplo, altrimenti 0» più il conteggio sul resto.

```
size_t conta_multipliR(const int a[], const int val,
                       const size_t left, const size_t right) {
    if (left >= right) {
        return 0;
    }
    return (a[left] % val == 0 ? 1 : 0)
         + conta_multipliR(a, val, left + 1, right);
}

size_t conta_multipli(const size_t aLen, const int a[], const int val) {
    assert(val != 0);                      // % 0 è indefinito (serve assert.h)
    return conta_multipliR(a, val, 0, aLen);
}
```

Con `val` = 5: riga 0 (16, 20, 30) → 2; riga 6 → 7 (50, 45, 55, 10, 95, 85, 70). Esiti: 2, 4, 0, 1, 0, 3, 7, 3, come nel `main`. Il file non include `assert.h`: va aggiunto, oppure si toglie l'`assert` (il test usa sempre 5).

## Ricorsione su coppie di array

Siano a[] e b[] due array di lunghezze **indipendenti** aLen e bLen. Molti problemi lavorano sulle **coppie nella stessa posizione** (a[i], b[i]). Due criteri:

- **fino alla lunghezza minima**: si considerano solo gli i < min(aLen, bLen), dove la coppia esiste sempre;
- **fino alla lunghezza massima**: si va fino a max(aLen, bLen); oltre la lunghezza minima uno dei due array è finito e si usa l'elemento rimasto dell'altro.

```
i:     0  1  2  3  4  5  6  7  8  9
a[]:   x  x  x  x  x  x  x  x  x  x    aLen = 10
b[]:   x  x  x  x  x  x  x             bLen = 7
       |-coppie complete-|  solo a[i]
       |--- lunghezza massima ----|
```

**Definizione.** Nella **ricorsione fino alla lunghezza minima** l'involucro calcola minLen = min(aLen, bLen) e la ricorsione usa una sola lunghezza: caso base i ≥ minLen, passo E(a[i], b[i], fnR(i + 1)).

(In parole povere: si cammina sui due array insieme e ci si ferma appena il più corto finisce.)

```
retType fnR(const size_t minLen,
            const int a[], const int b[], const size_t i) {
    if (i >= minLen)
        return valbase;                          // caso base
    else
        return E(a[i], b[i], fnR(minLen, a, b, i+1));
}

retType fn(const size_t aLen, const int a[],      // involucro
           const size_t bLen, const int b[]) {
    size_t minLen = aLen < bLen ? aLen : bLen;
    return fnR(minLen, a, b, 0);
}
```

**Definizione.** Nella **ricorsione fino alla lunghezza massima** la funzione ricorsiva riceve entrambe le lunghezze e distingue quattro casi: entrambi finiti (caso base, i ≥ aLen e i ≥ bLen); finito solo b (si usa a[i]); finito solo a (si usa b[i]); coppia completa (si usano a[i] e b[i]).

(In parole povere: si cammina finché almeno uno dei due array ha ancora elementi; quando uno finisce, si prosegue con l'altro da solo.)

```
retType fnR(const size_t aLen, const int a[],
            const size_t bLen, const int b[], const size_t i) {
    if (i >= aLen && i >= bLen)
        return valbase;                              // caso base
    else {
        if (i >= bLen)          // a[i] esiste, b[] terminato
            return E(a[i], fnR(aLen, a, bLen, b, i+1));
        else if (i >= aLen)     // b[i] esiste, a[] terminato
            return E(b[i], fnR(aLen, a, bLen, b, i+1));
        else                    // coppia a[i], b[i] esistente
            return E(a[i], b[i], fnR(aLen, a, bLen, b, i+1));
    }
}
```

L'involucro chiama `fnR(aLen, a, bLen, b, 0)`. Trappola d'esame: il caso base è con `&&` (finiti **entrambi**); con `||` ci si fermerebbe alla lunghezza minima. E i controlli `i >= bLen` e `i >= aLen` vanno fatti **prima** di leggere `b[i]` o `a[i]`.

(precisazione: nelle slide i due involucri non hanno il `;` dopo il `return`.)

## Es 2: coppie di array (`coppieR.c`)

Il `main` usa due matrici irregolari di 8 righe e prova le funzioni sulla riga r di `mat1` contro la riga r di `mat2`. Le lunghezze sono indipendenti: per esempio la riga 4 di `mat1` è vuota e quella di `mat2` ha 15 elementi.

**somma_diff** (fino alla lunghezza minima): somma delle differenze a[i] − b[i]. Il prototipo dato usa un intervallo [left, right) invece dell'indice con minLen: right è la lunghezza minima.

```
int somma_diffR(const int a[], const int b[],
                const size_t left, const size_t right) {
    if (left >= right) {
        return 0;                           // nessuna coppia
    }
    return (a[left] - b[left]) + somma_diffR(a, b, left + 1, right);
}

int somma_diff(const size_t aLen, const int a[],
               const size_t bLen, const int b[]) {
    const size_t minLen = aLen < bLen ? aLen : bLen;
    return somma_diffR(a, b, 0, minLen);
}
```

Per minLen non si usa la `min` del file: lavora su `int`, e con `size_t` si avrebbero conversioni implicite. Riga 0: a = 16, 20, 30 (3 elementi), b = 95, 45, 99, 92 (4): (16 − 95) + (20 − 45) + (30 − 99) = −79 − 25 − 69 = −173, e il 92 non conta. Riga 4: a vuoto, quindi 0. Tutti gli 8 valori attesi (−173, 97, 9, 87, 0, −112, 150, 51) tornano.

**max_sum** (fino alla lunghezza massima): per ogni i, il massimo della coppia se esistono entrambi, altrimenti l'elemento rimasto; si sommano.

```
int max_sumR(const size_t aLen, const int a[],
             const size_t bLen, const int b[], const size_t i) {
    if (i >= aLen && i >= bLen) {
        return 0;                                   // finiti entrambi
    }
    if (i >= bLen) {                                // solo a[i]
        return a[i] + max_sumR(aLen, a, bLen, b, i + 1);
    }
    if (i >= aLen) {                                // solo b[i]
        return b[i] + max_sumR(aLen, a, bLen, b, i + 1);
    }
    return max(a[i], b[i]) + max_sumR(aLen, a, bLen, b, i + 1);
}

int max_sum(const size_t aLen, const int a[],
            const size_t bLen, const int b[]) {
    return max_sumR(aLen, a, bLen, b, 0);
}
```

Gli `if` senza `else` funzionano perché ogni ramo termina con `return`. Riga 0: max(16, 95) + max(20, 45) + max(30, 99) + 92 = 95 + 45 + 99 + 92 = 331. Riga 4: a vuoto, quindi la somma di tutta la riga di `mat2`, 726. Esiti: 331, 742, 369, 643, 726, 891, 919, 803, come nel `main`.

**almeno_uno_pari** (fino alla lunghezza massima, universale): vero se **ogni** posizione soddisfa la condizione. La condizione è «almeno uno dei due è pari» se la coppia esiste, «l'elemento rimasto è pari» se un array è finito.

```
bool almeno_uno_pariR(const size_t aLen, const int a[],
                      const size_t bLen, const int b[], const size_t i) {
    if (i >= aLen && i >= bLen) {
        return true;                                // vacuamente vero
    }
    bool cond;
    if (i >= bLen) {
        cond = (a[i] % 2 == 0);                     // solo a[i]
    } else if (i >= aLen) {
        cond = (b[i] % 2 == 0);                     // solo b[i]
    } else {
        cond = (a[i] % 2 == 0 || b[i] % 2 == 0);    // coppia
    }
    return cond && almeno_uno_pariR(aLen, a, bLen, b, i + 1);
}

bool almeno_uno_pari(const size_t aLen, const int a[],
                     const size_t bLen, const int b[]) {
    return almeno_uno_pariR(aLen, a, bLen, b, 0);
}
```

Il nome inganna: «almeno uno» riguarda la singola coppia, ma il risultato chiede che lo sia **ogni** coppia, quindi è `&&` con caso base `true`. Riga 0: (16, 95), (20, 45), (30, 99) hanno un pari, poi 92 da solo è pari → true. Riga 4: a vuoto, b = 52, 33, …: 33 da solo è dispari → false, e il `&&` non va oltre. Esiti: true, false, true, false, false, true, false, true, come nel `main`.

(precisazione: nel `main` la riga del test di `somma_diff` stampa l'etichetta «minimo», copiata dall'esercizio 1; il valore stampato è la somma delle differenze. Nella specifica, «medemisa» sta per «medesima».)

## Riepilogo

- Intervalli [left, right): caso base left ≥ right, passo su `a[left]` e [left + 1, right) o su `a[right-1]` e [left, right − 1); `right - 1` solo dopo il caso base.
- Valori base: `INT_MAX` per il minimo, 0 per somme e conteggi, `true` per l'universale (`&&`), `false` per l'esistenziale (`||`).
- Quadrato perfetto: `lround(sqrt(x))` e controllo q · q == x sugli interi; 0 è un quadrato perfetto.
- Coppie fino alla lunghezza minima: l'involucro calcola minLen e la ricorsione ne usa una sola.
- Coppie fino alla lunghezza massima: caso base `i >= aLen && i >= bLen`, poi tre casi (solo a, solo b, coppia), sempre controllando l'indice prima di leggere.
