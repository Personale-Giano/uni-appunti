# Capitolo 59: Ricorsione su Stringhe e Intervalli Semiaperti: strlen e Palindromi
## La lunghezza di una stringa, ricorsivamente
Una stringa C è un array di caratteri terminato dal valore sentinella `'\0'` (capitolo 26). Questo permette una ricorsione strutturale senza lunghezza e senza indice: la stringa stessa dice dove finisce. Il problema delle slide: data una stringa `const char* s`, restituire la sua lunghezza, cioè il numero di caratteri prima del terminatore.

- **caso base**: se `*s == '\0'` si è alla fine della stringa, e la lunghezza è 0;
- **passo induttivo**: la lunghezza è 1 più la lunghezza di `s + 1`;
- **riduzione**: si passa il puntatore al carattere successivo.

La testa, head(s), è il primo carattere `*s`; la coda, tail(s), è `s + 1`, cioè la stessa stringa vista a partire dal secondo carattere (l'aritmetica dei puntatori del capitolo 25).

```c
#include <stddef.h>

size_t strlenR(const char* s) {
    // Caso base: terminatore NUL, quindi lunghezza 0
    if (*s == '\0')
        return 0;

    // Passo induttivo: 1 (carattere corrente) + lunghezza del suffisso
    return 1 + strlenR(s + 1);
}
```

Per esempio, sulla stringa `"Ciao"` (che in memoria è `C`, `i`, `a`, `o`, `'\0'`):

strlenR("Ciao") = 1 + strlenR("iao") = 1 + (1 + strlenR("ao")) = 1 + (1 + (1 + strlenR("o"))) = 1 + (1 + (1 + (1 + strlenR("")))) = 1 + 1 + 1 + 1 + 0 = 4.

Ogni chiamata riceve un puntatore che sta un carattere più avanti, e l'ultima riceve un puntatore proprio al `'\0'`: la stringa vuota. La funzione fa lo stesso lavoro di `strlen` di `string.h` (capitolo 33).

## Dall'indice all'intervallo
Negli algoritmi del capitolo 58 la ricorsione usa un intervallo semiaperto in modo particolare: l'intervallo [0, len) non cambia (è l'intero spazio degli indici dell'array), e cambia solo l'indice della ricorsione i ∈ [0, len), che nella riduzione cresce di 1. Le slide definiscono un approccio più generale, in cui è l'intervallo stesso a cambiare.

**Definizione.** Nella **ricorsione su intervalli semiaperti generali** ogni chiamata lavora sull'intervallo [left, right), con 0 ≤ left e right ≤ len (finché l'intervallo non è vuoto vale left < right; la ricorsione mista può terminare con left = right + 1, come [9, 8) nella traccia più avanti: precisazione aggiunta), e la ricorsione lo **restringe** da sinistra o da destra:

- lunghezza dell'intervallo: right − left;
- caso base: left ≥ right, intervallo vuoto, che dà il valore base;
- passo induttivo: si usa `a[left]` e si ricorre su [left + 1, right), oppure si usa `a[right-1]` e si ricorre su [left, right − 1);
- involucro: inizializza left = 0 e right = len.

(In parole povere: invece di un solo segnalibro che avanza, ci sono due segnalibri, uno all'inizio e uno alla fine del pezzo ancora da leggere. A ogni passo se ne sposta uno, o tutti e due, verso l'interno, finché non si incontrano.)

Si ricordi che `right` è il primo indice **escluso**: l'ultimo elemento dell'intervallo è `a[right-1]`. Per esempio, con len = 6 e intervallo [2, 5), gli elementi sono `a[2]`, `a[3]`, `a[4]`, la lunghezza è 5 − 2 = 3; usando `a[4]` = `a[right-1]` si passa a [2, 4).

Le slide distinguono tre modi di restringere:

- **ricorsione crescente**: left crescente, right fisso; si usa `a[left]` e si ricorre su [left + 1, right) (è quella del capitolo 58, con left al posto di i);
- **ricorsione decrescente**: left fisso, right decrescente; si usa `a[right-1]` e si ricorre su [left, right − 1);
- **ricorsione mista**: left crescente e right decrescente; a ogni passo si può ricorrere su [left + 1, right), su [left, right − 1) oppure, spostando entrambi gli estremi, su [left + 1, right − 1).

In tutti e tre i casi la lunghezza right − left diminuisce a ogni passo (di 1 o di 2), quindi il caso base viene raggiunto.

## La palindroma con salti
L'esempio che sfrutta la ricorsione mista è un controllo di palindromia. Il problema: data una stringa `s`, stabilire se la sequenza dei soli caratteri **alfanumerici** è palindroma, cioè uguale letta da sinistra a destra e da destra a sinistra. Il confronto ignora tutti i caratteri non alfanumerici (spazi, punteggiatura, simboli) e la differenza fra maiuscole e minuscole. Detto con gli intervalli: partendo da [0, strlen(s)), saltando i non alfanumerici alle estremità, i caratteri «validi» devono essere uguali a coppie procedendo con le mosse indipendenti left + 1 e right − 1, fino all'intervallo vuoto (left ≥ right).

Oltre al **caso base**, l'intervallo vuoto (left ≥ right), che restituisce `true`, le slide distinguono tre casi. Nel **caso 1** `s[left]` non è alfanumerico, e si salta a left + 1; nel **caso 2** è `s[right-1]` a non essere alfanumerico, e si salta a right − 1; nel **caso 3** `s[left]` e `s[right-1]` sono entrambi alfanumerici e si confrontano senza distinguere maiuscole e minuscole: se sono diversi la stringa non è palindroma, se sono uguali si ricorre su [left + 1, right − 1). In forma di definizione, la funzione palSkipR(s, left, right) vale:

- true, se left ≥ right;
- palSkipR(s, left + 1, right), se left < right e `s[left]` non è alfanumerico;
- palSkipR(s, left, right − 1), se left < right e `s[right-1]` non è alfanumerico;
- tolower(s[left]) == tolower(s[right − 1]) ⋀ palSkipR(s, left + 1, right − 1), altrimenti.

Qui `isalnum` dice se un carattere è alfanumerico (lettera o cifra) e `tolower` converte una lettera maiuscola nella minuscola corrispondente, lasciando invariati gli altri caratteri; sono entrambe in `ctype.h`.

```c
#include <stddef.h>   // size_t
#include <stdbool.h>  // bool
#include <string.h>   // strlen
#include <ctype.h>    // isalnum, tolower

// Ricorsione su intervallo semiaperto [left, right)
bool palSkipR(const char s[], size_t left, size_t right) {
    if (left >= right)
        return true; // Caso base: intervallo vuoto
    // Se carattere a sinistra non è alfanumerico, salta e ricorri
    if (!isalnum(s[left]))
        return palSkipR(s, left + 1, right);
    // Se carattere a destra non è alfanumerico, salta e ricorri
    if (!isalnum(s[right - 1]))
        return palSkipR(s, left, right - 1);
    // Entrambi alfanumerici: confronta (case-insensitive)
    if (tolower(s[left]) != tolower(s[right - 1]))
        return false; // short circuit se troviamo coppia diversa
    // Riduci entrambi i lati e continua ricorsione
    return palSkipR(s, left + 1, right - 1);
}

bool is_palindrome_skip_nonalnum(const char s[]) { // Involucro
    return palSkipR(s, 0, strlen(s));
}
```

L'ordine dei controlli conta: il caso base viene prima di tutto, così `s[left]` e `s[right - 1]` si leggono solo quando l'intervallo non è vuoto. Questo protegge anche dal caso right = 0: con `size_t`, `right - 1` darebbe un numero enorme invece di −1, ma con right = 0 la condizione left ≥ right è già vera e si esce prima (precisazione aggiunta). L'involucro calcola la lunghezza con `strlen` e parte dall'intervallo che copre l'intera stringa.

Una precisazione aggiunta sull'uso di `ctype.h`: `isalnum` e `tolower` accettano un valore rappresentabile come `unsigned char` (oppure `EOF`). Se `char` ha segno, un carattere non ASCII, come una lettera accentata in alcune codifiche, ha valore negativo, e passarlo direttamente è un comportamento indefinito. La forma sicura converte prima: `isalnum((unsigned char)s[left])`, `tolower((unsigned char)s[left])`. Con stringhe di soli caratteri ASCII, come nell'esempio, il problema non si presenta.

## Un esempio: «Ai lati d'Italia»
Le slide seguono `is_palindrome_skip_nonalnum("Ai lati d'Italia")`. La stringa ha 16 caratteri, con questi indici:

```
indice:    0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
carattere: A  i     l  a  t  i     d  '  I  t  a  l  i  a
```

(agli indici 2 e 7 ci sono due spazi, all'indice 9 l'apostrofo). La traccia delle chiamate:

- [0, 16): `A` contro `a`, uguali senza distinguere le maiuscole, si passa a [1, 15);
- [1, 15): `i` contro `i`, uguali, si passa a [2, 14);
- [2, 14): `s[2]` è uno spazio, si salta a sinistra, [3, 14);
- [3, 14): `l` contro `l`, si passa a [4, 13);
- [4, 13): `a` contro `a`, si passa a [5, 12);
- [5, 12): `t` contro `t`, si passa a [6, 11);
- [6, 11): `i` contro `I`, uguali senza distinguere le maiuscole, si passa a [7, 10);
- [7, 10): `s[7]` è uno spazio, si salta a sinistra, [8, 10);
- [8, 10): `s[8]` = `d` è alfanumerico, ma `s[9]` è l'apostrofo, si salta a destra, [8, 9);
- [8, 9): `d` contro `d` (lo stesso carattere), si passa a [9, 8);
- [9, 8): left ≥ right, caso base, `true`.

Il risultato `true` risale la catena invariato: la frase, ignorando spazi, apostrofo e maiuscole, è palindroma («ailatiditalia»). Si vede bene la ricorsione mista: alcuni passi spostano solo left, uno solo right, la maggior parte entrambi.

## Perché ragionare per intervalli
Le slide chiudono con il vantaggio dello schema: ragionare su intervalli (~range~) [left, right) rende **omogenei** gli algoritmi ricorsivi su array. C'è un **caso base unico**, l'intervallo vuoto left ≥ right, che dà il valore base; i **passi induttivi** sono controllati, perché restringono l'intervallo da sinistra (left + 1) o da destra (right − 1); vale l'**invariante strutturale** 0 ≤ left e right ≤ len (le slide scrivono 0 ≤ left ≤ right ≤ len, ma nella ricorsione mista si può arrivare a left = right + 1, che è comunque il caso base left ≥ right: precisazione aggiunta); e la **riduzione** è misurata dalla lunghezza right − left, che decresce a ogni passo.

Lo schema consente anche operazioni più avanzate, come **tagliare a metà** l'intervallo invece di toglierne un elemento alla volta. È quello che servirà per la ricerca binaria (o dicotomica), annunciata come prossimo argomento.

## Riepilogo
- `strlenR`: caso base `*s == '\0'`, passo 1 + strlenR(s + 1); la coda di una stringa è `s + 1`.
- Ricorsione su intervalli generali: [left, right) con 0 ≤ left e right ≤ len, caso base left ≥ right (anche left = right + 1), restringimento da sinistra, da destra o da entrambi i lati (crescente, decrescente, mista).
- `palSkipR` salta i caratteri non alfanumerici alle due estremità e confronta le coppie con `tolower`; si ferma con `false` alla prima coppia diversa.
- Con `isalnum` e `tolower` conviene convertire il carattere in `unsigned char`.
- Gli intervalli semiaperti danno a tutti gli algoritmi ricorsivi su array la stessa forma, e prepareranno la ricerca binaria.
