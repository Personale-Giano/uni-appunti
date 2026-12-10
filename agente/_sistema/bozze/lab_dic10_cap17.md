# Capitolo 17: Laboratorio 9: ricorsione su array e sottoinsiemi

## Il modello di ricorsione crescente su array

**Definizione.** La **ricorsione crescente su array** usa un indice i che percorre l'intervallo semiaperto [0, len) (capitoli 29 e 30 di Programmazione).

(In parole povere: a ogni chiamata tratto l'elemento a[i] e lascio il resto della sequenza, da i + 1 in poi, alla chiamata successiva.)

Gli ingredienti:

- caso base: i ≥ len (in pratica i == len), valore base o risultato sull'array vuoto;
- passo induttivo: si usa a[i] e si ricorre su i + 1: fnR(i) = E(a[i], fnR(i + 1));
- involucro: si parte con i == 0.

In C il modello è questo, con `retType`, `valbase` ed `E` come segnaposto:

```
retType fnR(const size_t aLen, const int a[], const size_t i) {
    if (i == aLen)
        return valbase;                    // caso base
    else
        return E(a[i], fnR(aLen, a, i+1)); // passo induttivo
}

retType fn(const size_t aLen, const int a[]) { // involucro
    return fnR(aLen, a, 0);
}
```

Gli esercizi 5 e 6 seguono questo schema con un unico indice `i`; in alcune funzioni servono due indici o una variante con intervallo [left, right).

## Es 5: stampa, confronto, multipli (`base_arrayR.c`)

Il file fornisce l'involucro di `stampa_array`, già scritto; vanno completate le funzioni `R` e gli altri involucri. Il `main` prova le funzioni su una matrice irregolare: quattro righe di lunghezze 5, 3, 0 e 4 (`rags`), con la riga vuota come caso limite.

**stampa_arrayR.** Stampa gli elementi su una riga, con ritorno a capo finale. Si stampa a[i] e si ricorre; il caso base chiude la riga.

```
void stampa_arrayR(const size_t aLen, const int a[], const size_t i) {
    if (i == aLen) {
        puts("");                   // caso base: ritorno a capo finale
        return;
    }
    printf("%d ", a[i]);            // prologo: stampa e poi scendi
    stampa_arrayR(aLen, a, i + 1);
}
```

Sulla riga 0 (22, 19, 6, 85, 20) stampa `22 19 6 85 20` seguito da uno spazio e va a capo; sulla riga vuota stampa solo il ritorno a capo.

**stampa_rev_arrayR.** Ordine rovesciato: la stampa passa dal prologo all'epilogo, cioè si scende fino alla fine e si stampa risalendo. Il ritorno a capo non può stare nel caso base (verrebbe stampato **prima** di tutti gli elementi): lo si mette nell'involucro, dopo la chiamata.

```
void stampa_rev_arrayR(const size_t aLen, const int a[], const size_t i) {
    if (i == aLen) {
        return;                     // caso base: niente da stampare
    }
    stampa_rev_arrayR(aLen, a, i + 1);   // prima scendi...
    printf("%d ", a[i]);                 // ...epilogo: stampa risalendo
}

void stampa_rev_array(const size_t aLen, const int a[]) {
    stampa_rev_arrayR(aLen, a, 0);
    puts("");                       // il ritorno a capo, una sola volta
}
```

Sulla riga 0 stampa `20 85 6 19 22` (anche qui uno spazio dopo ogni numero). Trappola d'esame: la riga vuota stampa solo il `puts`, come richiede la specifica.

**array_ugualiR.** Vero se i due array hanno la stessa lunghezza e gli stessi elementi. Come per le stringhe, il caso base è «entrambi finiti» e va distinto dal caso in cui ne finisce solo uno, senza leggere mai oltre un array.

```
bool array_ugualiR(const size_t aLen, const int a[],
                   const size_t bLen, const int b[], const size_t i) {
    if (i == aLen && i == bLen) {
        return true;                // finiti insieme: uguali
    }
    if (i == aLen || i == bLen) {
        return false;               // uno è finito prima: lunghezze diverse
    }
    return a[i] == b[i] && array_ugualiR(aLen, a, bLen, b, i + 1);
}

bool array_uguali(const size_t aLen, const int a[],
                  const size_t bLen, const int b[]) {
    return array_ugualiR(aLen, a, bLen, b, 0);
}
```

`&&` cortocircuita: al primo elemento diverso non si scende più. Collaudo: `mat[0]` contro se stessa → true; contro la riga 1 (22, 19, 6, più corta) → false; contro la riga vuota → false (`i == bLen` già a i = 0, prima di leggere `b[0]`); contro la riga 3 → false (22 ≠ 63).

**esiste_multiploR.** Vero se esiste in a un multiplo di `val`, cioè un elemento a[i] con a[i] % val == 0: esistenziale, caso base false.

```
bool esiste_multiploR(const size_t aLen, const int a[],
                      const int val, const size_t i) {
    if (i == aLen) {
        return false;               // nessun testimone
    }
    return a[i] % val == 0 || esiste_multiploR(aLen, a, val, i + 1);
}

bool esiste_multiplo(const size_t aLen, const int a[], const int val) {
    assert(val != 0);               // % 0 è indefinito
    return esiste_multiploR(aLen, a, val, 0);
}
```

Con `val` = 5: riga 0 (22, 19, 6, 85, 20) → true (85 e 20); riga 1 → false; riga vuota → false; riga 3 (63, 83, 50, 71) → true (50). I risultati coincidono con quelli del `main`.

## Es 6: sette funzioni in `arrayR.c`

Si implementano sette funzioni, qui con la funzione ricorsiva di supporto (`static`, definita prima di quella pubblica, che fa da involucro). Le funzioni pubbliche sono dichiarate in alto nel file; l'ordine delle definizioni sotto «COMPLETARE» conta.

**capovolgi_array.** Capovolge in-place. Qui l'indice crescente non basta: serve un intervallo [left, right) che si restringe da entrambi i lati (capitolo 31 di Programmazione): si scambiano a[left] e a[right − 1] e si ricorre su [left + 1, right − 1).

```
static void capovolgi_arrayR(int a[], size_t left, size_t right) {
    if (left + 1 >= right) {
        return;                         // 0 o 1 elementi: niente da scambiare
    }
    const int tmp = a[left];            // scambio con il terzo bicchiere
    a[left] = a[right - 1];
    a[right - 1] = tmp;
    capovolgi_arrayR(a, left + 1, right - 1);
}

void capovolgi_array(const size_t aLen, int a[]) {
    capovolgi_arrayR(a, 0, aLen);
}
```

Con 0, 1, …, 8 gli intervalli sono [0, 9), [1, 8), [2, 7), [3, 6), [4, 5): l'ultimo ha un solo elemento (il 4 resta al centro) e si ferma. Il caso base si scrive `left + 1 >= right` e non `right - left < 2` perché con `size_t` la sottrazione, se fosse left > right, darebbe un numero enorme (e con aLen = 0, `right - 1` sarebbe un underflow: qui non viene mai calcolato). Risultato: 8 7 6 5 4 3 2 1 0.

**tutti_pari** (universale, caso base true) e **somma_elem_dispari**:

```
static bool tutti_pariR(const size_t aLen, const int a[], const size_t i) {
    if (i == aLen) {
        return true;                       // vacuamente vero
    }
    return a[i] % 2 == 0 && tutti_pariR(aLen, a, i + 1);
}
bool tutti_pari(const size_t aLen, const int a[]) {
    return tutti_pariR(aLen, a, 0);
}

static int somma_elem_dispariR(const size_t aLen, const int a[], const size_t i) {
    if (i == aLen) {
        return 0;
    }
    return (a[i] % 2 != 0 ? a[i] : 0) + somma_elem_dispariR(aLen, a, i + 1);
}
int somma_elem_dispari(const size_t aLen, const int a[]) {
    return somma_elem_dispariR(aLen, a, 0);
}
```

Trappola d'esame: per i dispari si scrive `% 2 != 0`, non `% 2 == 1`: in C −3 % 2 vale −1, quindi con `== 1` i dispari negativi sfuggirebbero. Esiti del collaudo: `tutti_pari` sull'array capovolto 8, 7, …, 0 → 0 (ci sono dispari), su 16, 8, 24, 22, 6 → 1; `somma_elem_dispari` → 16 (1 + 3 + 5 + 7), 0 e 420 sui tre array.

**indice_elem_massimo.** Ritorna l'indice del massimo (−1 se l'array è vuoto; il tipo è `size_t`, quindi si ritorna `(size_t)-1`, che il `main` stampa come −1 con `(int)i_max`). Si ricorre sulla coda e si confronta a[i] con l'indice del massimo della coda; il caso base è l'ultimo elemento (array di un solo elemento), che richiede aLen ≥ 1: l'array vuoto si gestisce nell'involucro.

```
static size_t indice_elem_massimoR(const size_t aLen, const int a[], const size_t i) {
    if (i == aLen - 1) {
        return i;                            // un solo elemento: è il massimo
    }
    const size_t k = indice_elem_massimoR(aLen, a, i + 1);  // massimo della coda
    return (a[i] >= a[k]) ? i : k;           // combinazione
}

size_t indice_elem_massimo(const size_t aLen, const int a[]) {
    if (aLen == 0) {
        return (size_t)-1;                   // array vuoto
    }
    return indice_elem_massimoR(aLen, a, 0);
}
```

`aLen - 1` con `aLen == 0` darebbe un valore enorme: per questo il controllo sta nell'involucro. Con `>=` a parità vince l'indice più piccolo (la prima occorrenza del massimo); la specifica non dice quale; con `>` si otterrebbe l'ultima. Nel collaudo, il massimo delle profondità medie dei mari è 4028 all'indice 8, «Oceano Pacifico».

**raddoppia_elem** (in-place): a[i] viene raddoppiato e si procede.

```
static void raddoppia_elemR(const size_t aLen, int a[], const size_t i) {
    if (i == aLen) {
        return;
    }
    a[i] *= 2;
    raddoppia_elemR(aLen, a, i + 1);
}
void raddoppia_elem(const size_t aLen, int a[]) {
    raddoppia_elemR(aLen, a, 0);
}
```

Da 16, 8, 24, 22, 6 si ottiene 32, 16, 48, 44, 12.

**copia_maggiori_di.** Copia in `b[]` gli elementi di `a[]` che sono ≥ `val`, fino alla capacità `bCap`; alla fine `*p_bLen` è il numero di elementi copiati. Il suggerimento nel file: due indici, `i` che scorre `a` e `j` che avanza solo quando si copia. La funzione di supporto ritorna il valore finale di `j`.

```
static size_t copia_maggiori_diR(const size_t aLen, const int a[], const size_t i,
                                 const size_t bCap, int b[], const size_t j,
                                 const size_t val) {
    if (i == aLen || j == bCap) {
        return j;                            // a finito, oppure b pieno
    }
    if (a[i] >= 0 && (size_t)a[i] >= val) {  // a[i] >= val (val è size_t)
        b[j] = a[i];                         // copio e avanzo j
        return copia_maggiori_diR(aLen, a, i + 1, bCap, b, j + 1, val);
    }
    return copia_maggiori_diR(aLen, a, i + 1, bCap, b, j, val);  // salto a[i]
}

void copia_maggiori_di(const size_t aLen, const int a[],
                       size_t* p_bLen, const size_t bCap, int b[],
                       const size_t val) {
    assert(p_bLen != NULL);
    assert(aLen == 0 || a != NULL);
    assert(bCap == 0 || b != NULL);
    *p_bLen = copia_maggiori_diR(aLen, a, 0, bCap, b, 0, val);
}
```

Trappola: `val` è `size_t`, quindi il confronto `a[i] >= val` convertirebbe `a[i]` in senza segno: un negativo diventa enorme e risulterebbe «maggiore di val». Per questo si controlla prima `a[i] >= 0`. Il valore iniziale di `*p_bLen` è irrilevante: nel `main` la prima chiamata lo passa non inizializzato, quindi la funzione deve **scrivere** `*p_bLen`, non leggerlo.

(precisazione: nel `main` fornito la prima chiamata dichiara l'atteso «32 48», ma con a = 32, 16, 48, 44, 12, val = 20 e capacità 10 gli elementi ≥ 20 sono tre: 32, 48 e 44. La funzione stampa `32 48 44`, che è anche l'atteso della seconda chiamata; «32 48» comparirebbe con capacità 2.)

**filtro_intervallo.** Modifica in-place `a[]` tenendo solo gli elementi nell'intervallo chiuso [min, max] e aggiorna `*p_aLen`. Come per `filtra_carattere`: un indice di lettura `i` e uno di scrittura `j ≤ i`.

```
static size_t filtro_intervalloR(const size_t aLen, int a[], const size_t i,
                                 const size_t j, const int min, const int max) {
    if (i == aLen) {
        return j;                            // j è la nuova lunghezza
    }
    if (a[i] >= min && a[i] <= max) {
        a[j] = a[i];                         // tengo: scrivo in j e avanzo
        return filtro_intervalloR(aLen, a, i + 1, j + 1, min, max);
    }
    return filtro_intervalloR(aLen, a, i + 1, j, min, max);   // scarto
}

void filtro_intervallo(size_t* p_aLen, int a[], const int min, const int max) {
    assert(p_aLen != NULL);
    *p_aLen = filtro_intervalloR(*p_aLen, a, 0, 0, min, max);
}
```

Con a3 = 61, 39, 10, 70, 3, 88, 35, 49, 71, 89, 90, 6, 73 e [10, 71]: tengo 61, 39, 10, 70, scarto 3 e 88, tengo 35, 49, 71, scarto 89, 90, 6, 73. Risultato: 61 39 10 70 35 49 71 (7 elementi), come nel `main`. Si può scrivere in `a[j]` perché `j ≤ i`: una posizione già letta.

## Es 7: sottoinsiemi di array (Moodle: Lab09-Es2)

Su Moodle l'esercizio «Sottoinsieme ricorsivo» ha specifica e codice da completare (il titolo è l'unica informazione disponibile oltre al nome). Ipotesi: verificare se tutti gli elementi di un array a compaiono in un array b, cioè a ⊆ b (da verificare sulla specifica, anche per la molteplicità: qui i duplicati contano una volta sola).

È una **quantificazione universale** (∀ x in a) il cui test interno è una **quantificazione esistenziale** (∃ y in b : y == x): due ricorsioni, una dentro l'altra.

```
// vero se x compare in b[j..bLen)
bool contieneR(const size_t bLen, const int b[], const int x, const size_t j) {
    if (j == bLen) {
        return false;
    }
    return b[j] == x || contieneR(bLen, b, x, j + 1);
}

// vero se ogni a[i], con indice da i in poi, compare in b
bool sottoinsiemeR(const size_t aLen, const int a[],
                   const size_t bLen, const int b[], const size_t i) {
    if (i == aLen) {
        return true;                          // vacuamente vero
    }
    return contieneR(bLen, b, a[i], 0) && sottoinsiemeR(aLen, a, bLen, b, i + 1);
}
```

```
bool sottoinsieme(const size_t aLen, const int a[],
                  const size_t bLen, const int b[]) {   // involucro
    return sottoinsiemeR(aLen, a, bLen, b, 0);
}
```

Con a = 2, 4 e b = 1, 2, 3, 4 il risultato è true; con a = 2, 5 è false (il 5 non c'è in b); con a vuoto è true per qualunque b, anche vuoto (l'insieme vuoto è sottoinsieme di tutto); con b vuoto e a non vuoto è false. Con a = 2, 2 e b = 2 è true.

## Riepilogo

- Schema su array: caso base `i == aLen`, passo su `a[i]` e `i + 1`, involucro con `i = 0`.
- Stampa: prologo per l'ordine normale, epilogo per il rovesciato; il ritorno a capo finale nel caso base (normale) o nell'involucro (rovesciato).
- Confronto di array: finiti insieme → true, finito uno solo → false, mai leggere oltre; universale con `&&`, esistenziale con `||`.
- Funzioni in-place con due indici (`i` legge, `j ≤ i` scrive) e il valore finale di `j` come nuova lunghezza; capovolgimento con intervallo [left, right).
- Trappole con `size_t`: `aLen - 1` con aLen == 0, confronti di un `int` con un `size_t`, `% 2 == 1` sui negativi.
- Il sottoinsieme è un universale con un esistenziale dentro (il testo dell'esercizio sta su Moodle).
