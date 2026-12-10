# Capitolo 33: Ricerca binaria in C: codice, tracce, costo e versione ricorsiva

## La funzione iterativa

Il ciclo mantiene l'intervallo [left, right) e l'invariante di separazione del capitolo 32; all'uscita `left` è il punto di discontinuità k e resta la verifica finale. L'interfaccia è quella della ricerca lineare: booleano di ritorno, indice in `*pos`, sentinella `aLen` se la chiave manca.

```
#include <stddef.h>  // size_t
#include <stdbool.h> // bool
#include <assert.h>  // assert

// Cerca la PRIMA occorrenza di key in a[0..aLen).
// Ritorna true se trovata, scrive l'indice in *pos.
// Ritorna false altrimenti, scrive aLen in *pos (sentinella).
// Precondizione: a ordinato in senso non decrescente.
bool binarySearch(const size_t aLen, const int a[],
                  const int key, size_t *pos)
{
    assert(pos != NULL && (aLen == 0 || a != NULL));
    size_t left = 0, right = aLen;  // intervallo [left, right)
    while (left < right) {
        size_t m = left + (right - left) / 2;
        if (a[m] < key) {
            left  = m + 1;  // Caso 1: conserva [m+1, right)
        } else { // a[m] >= key
            right = m;      // Caso 2: conserva [left, m)
        }
    }
    // left == right, quindi l'invariante implica left == k == right
    if (left < aLen && a[left] == key) {
        *pos = left;  // prima occorrenza
    } else {
        *pos = aLen;  // sentinella per "non trovato"
    }
    return (*pos != aLen);
}
```

Punti da capire:

- Anche quando `a[m] == key` il ciclo non esce: la decisione è `right = m`, perché a sinistra di m potrebbero esserci altre occorrenze. Si ottiene così la **prima** occorrenza anche con i duplicati.
- Nella verifica finale `left < aLen` viene prima di `a[left] == key`: `&&` si ferma al primo falso (capitolo 8), quindi con left == aLen non si legge `a[aLen]`, che è fuori dall'array.
- `return (*pos != aLen)` ricava il booleano dalla sentinella: la posizione `aLen` non è mai un indice valido, quindi non si confonde con un risultato vero.
- Con `aLen == 0` il ciclo non parte, `left` vale 0 e non è < `aLen`: `*pos = 0` (cioè `aLen`) e il risultato è `false`.

Trappola d'esame: la precondizione «a ordinato» non si controlla. Su un array non ordinato la funzione termina comunque ma il risultato non ha significato; la responsabilità è di chi chiama.

## Tracce

Array a = 1, 3, 5, 5, 5, 7, 9 (indici da 0 a 6, `aLen` = 7).

**Esempio 1: key = 5 (presente, con duplicati).**

- passo 1: [0, 7), m = 3, a[3] = 5 ≥ 5, `right = 3`, intervallo [0, 3);
- passo 2: [0, 3), m = 1, a[1] = 3 < 5, `left = 2`, intervallo [2, 3);
- passo 3: [2, 3), m = 2, a[2] = 5 ≥ 5, `right = 2`, intervallo [2, 2) vuoto.

Ora left == k == right == 2. Verifica finale: 2 < 7 e a[2] == 5, quindi trovato alla posizione 2, la prima occorrenza (le altre sono in 3 e 4).

**Esempio 2: key = 6 (assente).**

- passo 1: [0, 7), m = 3, a[3] = 5 < 6, `left = 4`, intervallo [4, 7);
- passo 2: [4, 7), m = 5, a[5] = 7 ≥ 6, `right = 5`, intervallo [4, 5);
- passo 3: [4, 5), m = 4, a[4] = 5 < 6, `left = 5`, intervallo [5, 5) vuoto.

Qui k = 5 è la posizione dove 6 andrebbe inserito. Verifica finale: 5 < 7 ma a[5] = 7 ≠ 6, quindi non trovato: `*pos = 7`, risultato `false`.

**Casi limite** (stessa a):

- key = 0, minore del minimo: intervalli [0, 7), [0, 3), [0, 1), [0, 0); k = 0, ma a[0] = 1 ≠ 0, non trovato;
- key = 10, maggiore del massimo: [0, 7), [4, 7), [6, 7), [7, 7); k = 7 = `aLen`, e il controllo `left < aLen` è indispensabile per non leggere `a[7]`;
- key = 1, bordo sinistro: [0, 7), [0, 3), [0, 1), [0, 0); k = 0, trovato in 0;
- key = 9, bordo destro: [0, 7), [4, 7), [6, 7), [6, 6); k = 6, a[6] = 9, trovato in 6.

## Quante iterazioni servono

La lunghezza dell'intervallo parte da `aLen` e a ogni confronto si dimezza (circa): aLen, aLen / 2, aLen / 4, aLen / 8, … Quanti dimezzamenti si possono fare prima di arrivare all'intervallo vuoto? Tanti quanti l'esponente e con 2^{e} ≥ aLen, cioè e ≈ log_{2} aLen (approssimato: sotto si dà il valore preciso).

Più precisamente, per aLen ≥ 1 il ciclo esegue al massimo ⌊log_{2} aLen⌋ + 1 iterazioni (per esempio 1, 2, 2, 3, 4, 4, 5 con aLen = 1, 2, 3, 7, 8, 15, 16); con aLen = 0 nessuna. Il costo è **logaritmico**: raddoppiando gli elementi il numero di passi cresce solo di 1.

Esempio con aLen = 1.000.000:

- ricerca lineare: in media 500.000 passi (1.000.000 se la chiave manca);
- ricerca binaria: circa 20 passi.

(precisazione: la slide chiama «caso medio» il log_{2} aLen, ma il ciclo fa quel numero di iterazioni, a meno di uno, in qualunque caso, anche se la chiave manca.)

## La versione ricorsiva

La ricerca binaria si scrive bene anche in modo ricorsivo, con la ricorsione su intervalli semiaperti del capitolo 31:

- caso base: l'intervallo [left, right) è vuoto (left == right). L'invariante garantisce left ≤ k ≤ right, quindi left == k == right: abbiamo il punto di discontinuità;
- passo induttivo: si calcola `m = left + (right - left) / 2`; se a[m] < key si ricorre su [m + 1, right), altrimenti su [left, m).

```
#include <stdio.h>
#include <stddef.h>   // size_t
#include <stdbool.h>  // bool
#include <assert.h>   // assert

// lowerBoundR ritorna il punto di discontinuità k,
//   cioè l'indice minimo k con a[k] >= key;
//   se tutti < key, ritorna aLen.
//   Precondizione: a è ordinato non decrescente.
size_t lowerBoundR(const int a[], const size_t left, const size_t right, const int key) {
    if (left == right) {
        return left; // caso base: intervallo vuoto [left, left)
    }
    size_t m = left + (right - left) / 2;
    if (a[m] < key) {
        return lowerBoundR(a, m + 1, right, key); // Caso 1: conserva [m+1, right)
    } else { // a[m] >= key
        return lowerBoundR(a, left, m, key);      // Caso 2: conserva [left, m)
    }
}

// binarySearch (involucro): alternativa alla versione iterativa
//  Se trovato: *pos = indice della PRIMA occorrenza, ritorna true.
//  Altrimenti: *pos = aLen (sentinella), ritorna false.
bool binarySearch(const size_t aLen, const int a[], int key, size_t* pos) {
    assert(pos != NULL && (aLen == 0 || a != NULL));
    size_t k = lowerBoundR(a, 0, aLen, key); // ricerca su [0, aLen)
    if (k < aLen && a[k] == key) {
        *pos = k;      // prima occorrenza
    }
    else {
        *pos = aLen;   // sentinella per "non trovato"
    }
    return (*pos != aLen);
}
```

La funzione ricorsiva restituisce direttamente k (il «lower bound»: il primo indice con a[k] ≥ key); la verifica finale sta nell'involucro. Non c'è epilogo (capitolo 28): il risultato della chiamata più profonda risale invariato fino alla prima. Le due versioni fanno gli stessi passi e le stesse tracce.

## Test

Una funzione di test (serve `<stdio.h>` per `printf`; vale per entrambe le versioni di `binarySearch`) confronta il risultato con quello atteso e stampa `OK` o `FAIL`:

```
void testBinarySearch(const size_t aLen, const int a[],
                     int key, bool expectedFound, size_t expectedPos)
{
    size_t pos;
    bool found = binarySearch(aLen, a, key, &pos);
    // verifica del risultato
    printf("TEST %s: key=%2d, found=%d (atteso %d), pos=%2zu (atteso %2zu)\n",
           (found == expectedFound && pos == expectedPos) ? "OK" : "FAIL",
           key, found, expectedFound, pos, expectedPos);
}

int main(void) {
    #define LEN  7
    int a[LEN] = {1, 3, 5, 5, 5, 7, 9};
    printf("Ricerca binaria\n");
    // presenza (prima occorrenza)
    testBinarySearch(LEN, a, 1,  true, 0);   // bordo sinistro
    testBinarySearch(LEN, a, 5,  true, 2);   // duplicati: prima occorrenza di 5
    testBinarySearch(LEN, a, 7,  true, 5);   // valore singolo interno
    testBinarySearch(LEN, a, 9,  true, 6);   // bordo destro
    // assenza (sentinella)
    testBinarySearch(LEN, a, 6,  false, LEN);  // tra 5 e 7
    testBinarySearch(LEN, a, 0,  false, LEN);  // minore del minimo
    testBinarySearch(LEN, a, 10, false, LEN);  // maggiore del massimo
    testBinarySearch(LEN, a, 4,  false, LEN);  // tra 3 e 5
}
```

I casi scelti coprono i bordi, i duplicati e le tre posizioni di assenza (in mezzo, prima del minimo, dopo il massimo). Le otto righe stampate sono tutte `TEST OK`: per esempio `TEST OK: key= 5, found=1 (atteso 1), pos= 2 (atteso  2)`.

## Riepilogo

- `binarySearch` iterativa: `while (left < right)`, `m = left + (right - left) / 2`, `left = m + 1` se a[m] < key, altrimenti `right = m`; poi verifica finale `left < aLen && a[left] == key`.
- Prima occorrenza anche con duplicati, perché con a[m] == key si va comunque a sinistra (`right = m`).
- Costo logaritmico: al massimo ⌊log_{2} aLen⌋ + 1 iterazioni (aLen ≥ 1) (circa 20 per un milione di elementi).
- La versione ricorsiva `lowerBoundR` ha caso base left == right e restituisce il punto di discontinuità; l'involucro fa la verifica finale e imposta la sentinella.
- Precondizione: array ordinato non decrescente.
