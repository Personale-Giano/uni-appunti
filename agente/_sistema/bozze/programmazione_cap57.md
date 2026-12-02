# Capitolo 57: La Ricorsione sugli Array: Testa, Coda e Stampa in Due Ordini
## Dalla ricorsione sui numeri alla ricorsione sui dati
Nei capitoli 53-56 la ricorsione è stata applicata a valori numerici (fattoriale, primalità, stampe crescenti e decrescenti), e il parametro n della ricorsione rappresentava la **dimensione** del problema. La seconda parte delle slide estende l'idea ai dati sequenziali, cioè agli array. La ricorsione infatti non si applica solo ai numeri, ma a qualunque struttura che si possa definire in termini di se stessa.

**Definizione.** Si parla di **ricorsione strutturale** quando la ricorsione segue la struttura dei dati: il dato viene definito in termini di se stesso (un array è un elemento seguito da un array più corto) e la funzione ricorsiva lavora seguendo quella definizione.

(In parole povere: invece di far scendere un numero n fino a 0, si fa «accorciare» un array fino a farlo diventare vuoto. Il ruolo di n lo gioca la lunghezza del pezzo di array che resta da trattare.)

## Definizione ricorsiva di array
Un array è una sequenza finita di elementi omogenei, cioè dello stesso tipo. Lo si può vedere come un **elemento di testa** (~head~) seguito da una **coda** (~tail~) con gli elementi rimanenti, che è a sua volta un array. Per esempio l'array 5, 9, −2, 6, 1, 4 è fatto della testa 5 e della coda 9, −2, 6, 1, 4, che a sua volta è fatta della testa 9 e della coda −2, 6, 1, 4, e così via fino alla coda vuota.

Un'operazione su array si può allora descrivere in termini ricorsivi, con gli stessi ingredienti del capitolo 53:

- **caso base**: è la condizione che interrompe la catena delle chiamate, e corrisponde tipicamente all'**array vuoto**; la soluzione semplice è nota subito (la somma di un array vuoto è 0, la stampa di un array vuoto non produce output);
- **fase di riduzione** (su un array non vuoto): l'array viene diviso nella porzione minima, l'elemento di testa, e nel resto del problema, la coda, ottenuta «eliminando» la testa e affidata a una nuova chiamata ricorsiva;
- **fase di combinazione**: ottenuto il risultato sulla coda, la funzione lo combina con l'informazione contenuta nella testa, e l'unione dei due produce la soluzione complessiva.

Le slide danno anche una forma simbolica:

array = [] | [x|xs]

che si legge «un array è vuoto, oppure è un elemento di testa x seguito dalla coda xs». Per esempio [3,7,4] = [3|[7,4]], poi [7,4] = [7|[4]] e [4] = [4|[]]. Si definiscono anche due funzioni **parziali**, cioè non definite sull'array vuoto: head([x|xs]) = x e tail([x|xs]) = xs. Così head([3,7,4]) = 3 e tail([3,7,4]) = [7,4], mentre head([]) non ha senso.

## La somma ricorsiva
Il primo esempio è una funzione `sommaR` che calcola la somma degli elementi di un array di interi. Con la notazione simbolica la definizione è di due righe:

- sommaR([]) = 0 (caso base);
- sommaR([x|xs]) = x + sommaR(xs) (passo induttivo).

Applicata a [3,7,4]:

sommaR([3,7,4]) = 3 + sommaR([7,4]) = 3 + (7 + sommaR([4])) = 3 + (7 + (4 + sommaR([]))) = 3 + (7 + (4 + 0)) = 14.

Per tradurla in C bisogna decidere come rappresentare «la coda». In C non si crea un nuovo array a ogni chiamata: si passa sempre lo stesso array, con la sua lunghezza `aLen` e i dati `a[]`, più un **indice di ricorsione** `i` che dice da dove comincia la parte ancora da trattare. La coda di «l'array da `i` in poi» è «l'array da `i + 1` in poi». Ne segue lo schema delle slide:

- caso base: `i == aLen`, la coda è vuota e si restituisce 0;
- passo induttivo: si somma `a[i]` (la testa) al risultato ricorsivo con `i + 1`;
- invariante: `i ∈ [0, aLen)` nel passo induttivo, mentre `i == aLen` distingue il caso base (quindi in ogni chiamata 0 ≤ `i` ≤ `aLen`);
- involucro (capitolo 55): una funzione che inizializza `i` a 0.

```c
#include <stddef.h>

int sommaR(const size_t aLen, const int a[], size_t i) {
    // Caso base: coda array vuota
    if (i == aLen) {
        return 0;
    }
    // Passo ricorsivo: testa + sommaR(coda)
    return a[i] + sommaR(aLen, a, i + 1);
}

int somma(const size_t aLen, const int a[]) {
    return sommaR(aLen, a, 0);
}
```

Con `int v[] = {3, 7, 4};` la chiamata `somma(3, v)` diventa `sommaR(3, v, 0)`, cioè 3 + `sommaR(3, v, 1)` = 3 + (7 + `sommaR(3, v, 2)`) = 3 + (7 + (4 + `sommaR(3, v, 3)`)) = 3 + (7 + (4 + 0)) = 14: la stessa catena della definizione simbolica, con l'indice al posto delle code. Il `const` su `a` dice che la funzione non modifica l'array (capitolo 33); il `const` su `aLen` che la lunghezza non viene modificata dentro la funzione (è comunque una copia locale).

## La struttura tipica sugli array
Le slide generalizzano la somma in uno schema, con indice `i` crescente che parte da 0 e arriva ad `aLen`:

```c
tipo_ritorno funcR_inc(const size_t aLen, const int a[], size_t i) {
    if (i == aLen) {
        return valore_base;
    }

    // PROLOGO: opera seguendo la catena delle chiamate in espansione
    // ... usa a[i] ...

    // Riduzione e combinazione
    tipo_ritorno retVal = combina(a[i], funcR_inc(aLen, a, i + 1));

    // EPILOGO: opera seguendo la catena dei ritorni in contrazione
    // ... usa a[i] ...

    return retVal;
}

// Involucro
tipo_ritorno func_inc(const size_t aLen, const int a[]) {
    return funcR_inc(aLen, a, 0);
}
```

Come nello schema del capitolo 53, `tipo_ritorno`, `valore_base` e `combina` sono segnaposto. Lo schema riunisce tutto quello che si è visto: caso base, prologo ed epilogo (capitolo 55), riduzione e combinazione, involucro.

**Definizione.** Nella **ricorsione crescente** su array la chiamata con indice `i` lavora sull'intervallo semiaperto [i, aLen), con `aLen` fisso: il caso base è `i == aLen` (intervallo vuoto) e il passo induttivo usa la porzione minima `a[i]` e ricorre sul sottointervallo [i + 1, aLen).

(In parole povere: ogni chiamata ha davanti a sé «gli elementi da `i` alla fine». Ne prende il primo, e alla chiamata successiva lascia tutti gli altri. A ogni passo l'intervallo perde un elemento a sinistra, finché non resta vuoto.)

Per esempio, con `aLen = 4` le chiamate lavorano su [0, 4), [1, 4), [2, 4), [3, 4) e infine su [4, 4), che è vuoto: caso base. La lunghezza dell'intervallo, `aLen - i`, scende di 1 a ogni passo e garantisce che il caso base venga raggiunto.

## Stampa crescente e decrescente
Il problema: dato un array `a` di lunghezza `aLen`, stamparne gli elementi in ordine crescente di indice, da sinistra a destra (`a[0]`, `a[1]`, …, `a[aLen-1]`), oppure decrescente, da destra a sinistra (`a[aLen-1]`, …, `a[1]`, `a[0]`). Si usano di nuovo prologo ed epilogo, ma con un rovesciamento rispetto ai numeri del capitolo 55:

- un'istruzione nel **prologo** segue la catena di chiamate in espansione, e l'ordine segue quello **crescente** dell'array, `a[0]`, `a[1]`, …, `a[aLen-1]`;
- un'istruzione nell'**epilogo** segue la catena di ritorni in contrazione, e l'ordine è quello **decrescente**, `a[aLen-1]`, …, `a[1]`, `a[0]`.

Il motivo del rovesciamento: nel capitolo 55 il parametro n **scendeva** a ogni chiamata, quindi la discesa visitava gli argomenti in ordine decrescente; qui l'indice `i` **sale** a ogni chiamata, quindi la discesa visita gli elementi da sinistra a destra. La regola che vale sempre è: il prologo segue l'ordine delle chiamate, l'epilogo l'ordine inverso.

Con la notazione simbolica le due funzioni sono:

- stampaArrayC([]) = nulla; stampaArrayC([x|xs]) = print(x); stampaArrayC(xs);
- stampaArrayD([]) = nulla; stampaArrayD([x|xs]) = stampaArrayD(xs); print(x).

Cambia solo l'ordine fra la stampa della testa e la chiamata sulla coda.

## Stampa crescente: printf nel prologo
Si stampa `a[i]` e poi si procede in ricorsione su `i + 1`. Il caso base `i == aLen` non stampa nulla; la riduzione è `i → i + 1`.

```c
#include <stddef.h>
#include <stdio.h>

void stampaArrayC_rec(const size_t aLen, const int a[], size_t i) {
    if (i == aLen)
        return; // base
    // PROLOGO: stampa a[i]
    printf("%d ", a[i]);
    stampaArrayC_rec(aLen, a, i + 1); // riduzione
}

// involucro (wrapper)
void stampaArrayC(const size_t aLen, const int a[]) {
    stampaArrayC_rec(aLen, a, 0);
}
```

Sull'array [3, 7, 4]: con `i = 0` stampa 3 e chiama con `i = 1`; con `i = 1` stampa 7 e chiama con `i = 2`; con `i = 2` stampa 4 e chiama con `i = 3`; con `i = 3` è il caso base e ritorna. Uscita: `3 7 4`.

## Stampa decrescente: printf nell'epilogo
Prima si procede in ricorsione su `i + 1`, e al ritorno si stampa `a[i]`. Caso base e riduzione restano invariati.

```c
#include <stddef.h>
#include <stdio.h>

void stampaArrayD_rec(const size_t aLen, const int a[], size_t i) {
    if (i == aLen)
        return; // base
    stampaArrayD_rec(aLen, a, i + 1); // riduzione
    // EPILOGO: stampa a[i]
    printf("%d ", a[i]);
}

// involucro (wrapper)
void stampaArrayD(const size_t aLen, const int a[]) {
    stampaArrayD_rec(aLen, a, 0);
}
```

Sullo stesso array [3, 7, 4] la discesa chiama con `i = 1`, `i = 2`, `i = 3` senza stampare; con `i = 3` è il caso base. Nella risalita la chiamata con `i = 2` stampa 4, quella con `i = 1` stampa 7, quella con `i = 0` stampa 3. Uscita: `4 7 3`. Nelle slide la spiegazione di questa funzione comincia con «Stampa crescente» e il codice ha il titolo «Stampa array crescente»: si tratta della stampa **decrescente** (precisazione aggiunta).

Si noti che la stampa decrescente ricorsiva non ha bisogno di un indice che scende: l'indice sale come sempre, e l'ordine inverso lo produce la risalita della catena dei ritorni.

## Riepilogo
- Ricorsione strutturale: un array è vuoto oppure è una testa seguita da una coda, array = [] | [x|xs].
- Caso base: array vuoto; riduzione: testa + coda; combinazione: risultato sulla coda unito alla testa.
- In C la coda si rappresenta con un indice `i`: la chiamata lavora su [i, aLen), il caso base è `i == aLen`, la ricorsione va su `i + 1`, e un involucro parte da `i = 0`.
- Con l'indice crescente il prologo visita l'array da sinistra a destra, l'epilogo da destra a sinistra: `stampaArrayC` stampa nel prologo, `stampaArrayD` nell'epilogo.

Il capitolo 58 usa la stessa struttura per contare, trovare minimo e massimo, verificare quantificazioni e cercare un indice.
