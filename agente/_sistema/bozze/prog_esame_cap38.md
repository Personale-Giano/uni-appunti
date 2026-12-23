# Capitolo 38: Esercizi svolti: preparazione all'esame, funzioni ricorsive

Sono i 7 esercizi «Preparazione Esame - Esercizi Ricorsivi» del corso su Moodle. Si scrive sempre una funzione involucro `e2`, con la firma data, e una funzione ricorsiva `e2R` di cui si sceglie la firma. Testi riformulati; soluzioni nostre, compilate e provate con l'esempio del testo e con i casi limite. Teoria: capitoli 27-31.

## Come si affrontano
1. **Firma di `e2R`**: i parametri di `e2` più l'indice `i` (e altri indici se servono).
2. **Caso base**: `i == aLen`, con il valore giusto per l'array vuoto.
3. **Passo**: si tratta `a[i]` e si richiama su `i + 1`.
4. **Involucro**: chiama `e2R` con l'indice iniziale e ne ritorna il risultato.

Trappola d'esame: il lavoro fatto **prima** della chiamata (prologo) procede da sinistra a destra, quello fatto **dopo** (epilogo) da destra a sinistra. Se serve sapere come va a finire il resto dell'array, il lavoro va nell'epilogo.

## Esercizio 1: pari in posto pari, dispari in posto dispari
Testo. Contare gli elementi pari in posizione pari più quelli dispari in posizione dispari.

```
int e2R(size_t aLen, const int a[], size_t i) {
    if (i == aLen)
        return 0;
    // pari in posizione pari, oppure dispari in posizione dispari
    bool conta = (a[i] % 2 == 0) == (i % 2 == 0);
    return (conta ? 1 : 0) + e2R(aLen, a, i + 1);
}

int e2(size_t aLen, const int a[aLen]) {
    return e2R(aLen, a, 0);
}
```

I due casi si riassumono in «elemento e indice hanno la stessa parità». `a[i] % 2 == 0` funziona anche con i negativi.

## Esercizio 2: prodotti e quadrati
Testo. Dati due array, sommare `a[i] * b[i]` dove esistono entrambi e i quadrati degli elementi rimasti dell'array più lungo.

```
int e2R(size_t aLen, const int a[], size_t bLen, const int b[], size_t i) {
    if (i >= aLen && i >= bLen)              // finiti entrambi
        return 0;
    int val;
    if (i < aLen && i < bLen)
        val = a[i] * b[i];
    else if (i < aLen)
        val = a[i] * a[i];
    else
        val = b[i] * b[i];
    return val + e2R(aLen, a, bLen, b, i + 1);
}

int e2(const size_t aLen, const int a[], const size_t bLen, const int b[]) {
    return e2R(aLen, a, bLen, b, 0);
}
```

Trappola d'esame: il caso base è quando sono finiti **entrambi**. Con `||` al posto di `&&` si perderebbe la coda del più lungo.

## Esercizio 3: somma degli elementi prima di key
Testo. Ritornare `true` se `key` è nell'array, e in `*pSumPred` la somma degli elementi prima della sua prima occorrenza; altrimenti `false` e 0.

```
bool e2R(size_t aLen, const int a[], int key, int* pSumPred, size_t i) {
    if (i == aLen) {                         // key non c'è
        *pSumPred = 0;
        return false;
    }
    if (a[i] == key) {                       // prima occorrenza
        *pSumPred = 0;
        return true;
    }
    bool trovato = e2R(aLen, a, key, pSumPred, i + 1);
    if (trovato)
        *pSumPred += a[i];                   // epilogo: a[i] viene prima di key
    return trovato;
}

bool e2(size_t aLen, const int a[aLen], int key, int* pSumPred) {
    return e2R(aLen, a, key, pSumPred, 0);
}
```

- In discesa non si sa ancora se `key` c'è: per questo si somma nell'epilogo, e solo se `trovato` è vero.
- Su `{5, -2, 10, 3, 10, 1}` con `key` 10: a `i = 2` si scrive 0, poi risalendo si aggiungono −2 e 5. Risultato 3.

## Esercizio 4: togliere i caratteri ripetuti
Testo. Modificare la stringa sul posto eliminando le ripetizioni. Con `"amaca"` il risultato atteso è `mca`.

```
bool esiste_carattere(const char* s, char ch) {
    if (*s == '\0')
        return false;
    return *s == ch || esiste_carattere(s + 1, ch);
}

// i: posizione di lettura, w: prossima posizione libera (w <= i)
void e2R(char* s, size_t i, size_t w) {
    if (s[i] == '\0') {
        s[w] = '\0';                         // chiude la stringa accorciata
        return;
    }
    if (!esiste_carattere(s + i + 1, s[i]))  // non compare più avanti: si tiene
        s[w++] = s[i];
    e2R(s, i + 1, w);
}

void e2(char* pStr) {
    if (pStr != NULL)
        e2R(pStr, 0, 0);
}
```

- `i` legge e `w` scrive. Poiché `w <= i`, la parte da `i + 1` in poi è ancora quella originale quando la si esamina.
- Di ogni carattere resta l'ultima copia: di `amaca` si tengono `m`, `c` e l'ultima `a`.

Attenzione: il testo su Moodle dice di tenere «solo i caratteri che compaiono una sola volta», che su `amaca` darebbe `mc`. L'esempio ufficiale però dà `mca`, e la soluzione segue l'esempio. Quando testo ed esempio non coincidono, all'esame conviene chiedere al docente.

## Esercizio 5: togliere i duplicati degli elementi di b
Testo. Togliere da `a`, sul posto, le occorrenze successive alla prima di ogni elemento che compare anche in `b`; aggiornare la lunghezza e ritornarla.

```
bool esiste_elemento(size_t bLen, const int b[], int val, size_t i) {
    if (i == bLen)
        return false;
    return b[i] == val || esiste_elemento(bLen, b, val, i + 1);
}

// toglie da a[i..aLen) tutti i val; w: posizione di scrittura; ritorna la nuova lunghezza
size_t rimuovi_elementiR(size_t aLen, int a[], int val, size_t i, size_t w) {
    if (i == aLen)
        return w;
    if (a[i] != val)
        a[w++] = a[i];
    return rimuovi_elementiR(aLen, a, val, i + 1, w);
}

size_t e2R(size_t aLen, int a[], size_t bLen, const int b[], size_t i) {
    if (i == aLen)
        return aLen;
    if (esiste_elemento(bLen, b, a[i], 0))   // a[i] resta, le copie dopo no
        aLen = rimuovi_elementiR(aLen, a, a[i], i + 1, i + 1);
    return e2R(aLen, a, bLen, b, i + 1);
}

int e2(size_t* p_aLen, int a[], const size_t bLen, const int b[]) {
    *p_aLen = e2R(*p_aLen, a, bLen, b, 0);
    return (int) *p_aLen;
}
```

- Tre ricorsioni semplici, una per compito, sono più facili da scrivere giuste di una sola complicata.
- `aLen` si aggiorna prima della chiamata successiva, perché l'array si è accorciato.
- La lunghezza arriva per puntatore (`p_aLen`): va letta con `*p_aLen` e riscritta alla fine.

## Esercizio 6: tutti diversi da val
Testo. Ritornare `true` se nessun elemento è uguale a `val`, con `*pIndex = aLen`; altrimenti `false` e in `*pIndex` l'indice della prima occorrenza.

```
bool e2R(size_t aLen, const int a[], int val, size_t* pIndex, size_t i) {
    if (i == aLen || a[i] == val) {
        *pIndex = i;                         // aLen oppure la prima occorrenza
        return i == aLen;
    }
    return e2R(aLen, a, val, pIndex, i + 1);
}

bool e2(size_t aLen, const int a[aLen], int val, size_t* pIndex) {
    return e2R(aLen, a, val, pIndex, 0);
}
```

I due casi base si uniscono: in entrambi il valore da scrivere è `i`. Il controllo `i == aLen` sta per primo, così `a[aLen]` non viene letto.

## Esercizio 7: array non decrescente
Testo. Ritornare `true` se `a[i-1] <= a[i]` per ogni `i` in [1, aLen).

```
bool e2R(size_t aLen, const int a[], size_t i) {
    if (i >= aLen)                           // >= perché con aLen == 0 si parte da i = 1
        return true;
    return a[i-1] <= a[i] && e2R(aLen, a, i + 1);
}

bool e2(size_t aLen, const int a[aLen]) {
    return e2R(aLen, a, 1);
}
```

Trappola d'esame: l'involucro parte da `i = 1`, quindi con `aLen == 0` il caso base `i == aLen` non scatterebbe mai e si leggerebbe fuori dall'array. Serve `i >= aLen`.
