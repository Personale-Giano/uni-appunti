# Capitolo 16: Laboratorio 9: ricorsione aritmetica e su stringhe

## Cosa c'è nel laboratorio

Il laboratorio 9 mette in pratica i capitoli 27-31 di Programmazione: caso base, passo induttivo, prologo ed epilogo, funzione involucro, ricorsione su array e su stringhe. La teoria di base è breve e gli esercizi sono otto. Con i file del codice iniziale (`aritmeticaR.c`, `base_stringheR.c`, `stringheR.c`, `base_arrayR.c`, `arrayR.c`) gli esercizi sono scritti come funzioni da completare, con prototipi, specifica e un `main` di collaudo; tre esercizi stanno su Moodle.

In questo capitolo ci sono la teoria di base e gli esercizi 1-4 (aritmetica e stringhe); gli esercizi su array sono nel capitolo 17, lo slalom e l'algoritmo di Euclide esteso nel capitolo 18. Le soluzioni sono dedotte dalle specifiche e verificate sui test del codice iniziale.

## Gli elementi di una funzione ricorsiva

Il motto: «fai il meno possibile e delega il resto, fino a ridurlo all'ovvio». **Definizione.** Una **funzione ricorsiva** risolve un problema chiamando se stessa (direttamente o indirettamente) su un problema più piccolo e simile, fino a un **caso base**, così semplice da risolvere subito.

(In parole povere: faccio la parte facile e passo il resto a una copia di me stesso, che a sua volta fa lo stesso, finché il resto è così piccolo da essere ovvio.)

Per esempio n! = n × (n − 1)!, finché si arriva a 0! = 1. Gli elementi fondamentali (capitolo 27 di Programmazione):

- **caso base** (condizione di arresto): ferma la catena delle chiamate ed è immediato da risolvere, con una **soluzione semplice** (somma di un array vuoto → 0, fattoriale di 0 → 1);
- **passo induttivo** (passo ricorsivo), in due fasi: la **riduzione**, che separa una porzione minima che la funzione risolve subito dal resto del problema, affidato a una nuova chiamata; la **combinazione**, che unisce la soluzione della porzione minima con il risultato ricorsivo sul resto.

### Quantificazione universale ed esistenziale ricorsive

Sia Cond un criterio booleano. «Tutti gli elementi di una sequenza soddisfano Cond?» (ricorsione decrescente su n; la forma crescente è analoga con n + 1 e caso base n == nmax):

- fnR(0) = true (caso base);
- fnR(n) = Cond(n) && fnR(n − 1), per n > 0.

«Esiste almeno un elemento che soddisfa Cond?»:

- fnR(0) = false (caso base);
- fnR(n) = Cond(n) || fnR(n − 1), per n > 0.

In entrambe si sfrutta la **cortocircuitazione** degli operatori logici: appena `Cond(n)` rende noto l'esito (falso per `&&`, vero per `||`) la chiamata ricorsiva non viene eseguita. Sono gli schemi `allR` e `anyR` del capitolo 30 di Programmazione.

### Ricorsione aritmetica

**Definizione.** La **ricorsione aritmetica** è la ricorsione delle funzioni matematiche definite in termini di se stesse sui naturali.

(In parole povere: la definizione di f(n) usa f(n − 1), come per il fattoriale, e il codice la ricalca.)

È tipicamente **decrescente**: si parte da n = nmax, a ogni passo si decrementa n e il caso base è (in genere) 0.

- caso base: n == 0 ⇒ valore base valbase;
- passo induttivo: n > 0 ⇒ fnR(n) = E(n, fnR(n − 1)), dove l'operazione E combina il valore calcolato al passo n con il risultato della ricorsione su n − 1;
- involucro: si inizia con n == nmax.

La funzione può avere anche **parametri invarianti** (per esempio `k`) che passano invariati da una chiamata all'altra. Nel passo induttivo c'è un prologo su n (prima della chiamata) e un epilogo (dopo): l'epilogo dispone del valore ritornato da fnR(n − 1), ed esegue quando la ricorsione è già arrivata al caso base e «sta tornando indietro» (capitolo 28 di Programmazione).

## Es 1: ricorsione aritmetica (`aritmeticaR.c`)

Le quattro funzioni da implementare, con il `main` di collaudo già nel file. Per la prima le formule di caso base e passo sono date come esempio.

**mcd_euclideR.** MCD(a, 0) = a; MCD(a, b) = MCD(b, a mod b). La riduzione diminuisce la grandezza della coppia fino al caso base.

```
int mcd_euclideR(int a, int b) {
    // caso base: MCD(a, 0) = a
    if (b == 0) {
        return a;
    }
    // passo induttivo: MCD(a, b) = MCD(b, a mod b)
    return mcd_euclideR(b, a % b);
}
```

Con a = 2172 e b = 3288: (2172, 3288) → (3288, 2172) → (2172, 1116) → (1116, 1056) → (1056, 60) → (60, 36) → (36, 24) → (24, 12) → (12, 0): MCD 12. Si noti che con a < b la prima chiamata scambia semplicemente i due numeri. È una ricorsione di coda: il risultato risale invariato, senza epilogo.

**somma_dispariR.** Somma di tutti gli interi dispari tra 0 ed n (incluso). Riduzione: si esamina n e si ricorre su n − 1. Caso base n == 0: nessun dispari, somma 0. Passo: se n è dispari si somma n al risultato su n − 1, altrimenti lo si lascia com'è.

```
int somma_dispariR(int n) {
    if (n <= 0) {
        return 0;                          // caso base: nessun dispari
    }
    if (n % 2 == 1) {
        return n + somma_dispariR(n - 1);  // n dispari: lo sommo
    }
    return somma_dispariR(n - 1);          // n pari: niente da sommare
}
```

Il test del file: somma_dispari(4) = 1 + 3 = 4, somma_dispari(5) = 9, somma_dispari(7) = 16, somma_dispari(15) = 64, somma_dispari(3288) = 2702736 (è 1644², la somma dei primi 1644 dispari). Ipotesi: la specifica vale per n ≥ 0; `n <= 0` al posto di `n == 0` evita la ricorsione infinita con un n negativo.

**prodotto_multipli_in_intervalloR.** Prodotto dei multipli di k partendo da n e scendendo fino a n_min (incluso); 1 se non ce ne sono. Il caso base è l'intervallo vuoto (n < n_min) e vale 1, l'**elemento neutro** del prodotto (capitolo 30 di Programmazione).

```
int prodotto_multipli_in_intervalloR(int n_min, int n, int k) {
    if (n < n_min) {
        return 1;                    // intervallo vuoto: elemento neutro
    }
    if (n % k == 0) {                // n è multiplo di k
        return n * prodotto_multipli_in_intervalloR(n_min, n - 1, k);
    }
    return prodotto_multipli_in_intervalloR(n_min, n - 1, k);
}
```

`n_min` e `k` sono parametri invarianti; l'unica variabile è `n`. Con n_min = 7, n = 31, k = 10 i multipli sono 30, 20, 10, prodotto 6000. Con n_min = 8, n = 7, k = 4 l'intervallo è già vuoto: 1. Con n_min = 12, n = 15, k = 1: 15 × 14 × 13 × 12 = 32760.

Trappole: si assume k ≠ 0 (altrimenti `n % 0` è indefinito); 0 è multiplo di ogni k, quindi se l'intervallo contiene 0 il prodotto è 0; e per intervalli grandi il prodotto può andare in overflow su `int`.

**esiste_divisore_in_intervalloR.** True se tra n_min ed n (estremi inclusi) c'è un divisore di k. È una quantificazione esistenziale: caso base false (intervallo vuoto), passo `Cond(n) || ricorsione su n − 1`, con Cond(n) = «n divide k».

```
bool esiste_divisore_in_intervalloR(int n_min, int n, int k) {
    if (n < n_min) {
        return false;                // intervallo vuoto: nessun testimone
    }
    // n divide k (0 non divide nulla); il || ferma la ricerca al primo
    return (n != 0 && k % n == 0)
        || esiste_divisore_in_intervalloR(n_min, n - 1, k);
}
```

La guardia `n != 0 &&` evita `k % 0`, che è indefinito, se l'intervallo contiene 0. Con n_min = 7, n = 31, k = 25: 31, 30, …, 26 non dividono 25, 25 sì: true, e il `||` non scende oltre. Con n_min = 12, n = 15, k = 9: i divisori di 9 sono 1, 3, 9, nessuno in [12, 15]: false.

Tutti i 24 valori di collaudo del file (6 per funzione) risultano `Ok`.

## Ricorsione su stringhe

**Definizione.** La **ricorsione crescente su stringhe** scandisce la stringa avanzando il puntatore (`pStr + 1`) fino al terminatore `'\0'`.

(In parole povere: a ogni chiamata guardo il primo carattere della stringa che mi è stata data e passo alla chiamata successiva la stringa «senza la testa».)

Le funzioni che usano l'aritmetica dei puntatori sulle stringhe sono naturalmente di questo tipo. Con una funzione `fnR(const char* pStr)`:

- caso base: `*pStr == '\0'`, raggiunto il terminatore, valore base;
- passo induttivo: si legge `*pStr` (dereferenziamento) e si ricorre su `pStr + 1` (avanzamento del puntatore): fnR(pStr) = E(*pStr, fnR(pStr + 1));
- inizio: `pStr` punta al primo carattere; non serve l'involucro, si parte direttamente con il puntatore iniziale.

(La coda di una stringa è `s + 1`: capitolo 31 di Programmazione.)

## Es 2: stampa e confronto (`base_stringheR.c`)

Tre funzioni; il commento del file vieta `<strings.h>` (probabilmente intende `<string.h>`). Per la stampa, ragionare sull'ordine fra stampa e chiamata ricorsiva: **prima** la stampa e poi la chiamata (prologo) dà l'ordine normale; **prima** la chiamata e poi la stampa (epilogo) dà quello rovesciato.

```
void stampa_strR(const char* pStr) {
    if (*pStr == '\0') {
        return;                  // caso base: stringa finita
    }
    putchar(*pStr);              // prologo: stampa e poi scendi
    stampa_strR(pStr + 1);
}

void stampa_rev_strR(const char* pStr) {
    if (*pStr == '\0') {
        return;
    }
    stampa_rev_strR(pStr + 1);   // scendi fino in fondo...
    putchar(*pStr);              // epilogo: ...e stampa risalendo
}
```

Con `"ciao"`: `stampa_rev_strR` scende fino al terminatore e poi risalendo stampa `o`, `a`, `i`, `c`: l'output è `oaic`. Con la stringa `"Bora Bora"` il `main` stampa `Bora Bora | aroB aroB`. `putchar` è in `stdio.h`, già incluso.

Per il confronto la domanda è: qual è il caso base? Si confrontano le due stringhe un carattere alla volta. Tre situazioni sul carattere corrente:

- i due caratteri sono diversi: le stringhe sono diverse (questo include il caso in cui una sia finita e l'altra no, perché `'\0'` è diverso da ogni carattere);
- i due caratteri sono uguali e valgono `'\0'`: sono finite insieme, quindi uguali (caso base);
- i due caratteri sono uguali e non sono `'\0'`: si ricorre sui successivi.

```
bool str_ugualiR(const char* pStrA, const char* pStrB) {
    if (*pStrA != *pStrB) {
        return false;                  // differiscono (o una è più corta)
    }
    if (*pStrA == '\0') {
        return true;                   // entrambe finite insieme
    }
    return str_ugualiR(pStrA + 1, pStrB + 1);
}
```

Collaudo: `("", "Programma")` → 0 (`'\0'` contro `'P'`); `("Banana", "banana")` → 0 (`'B'` ≠ `'b'`); `("ananas", "ananas")` → 1; `("melagrana", "mela")` e `("mela", "melagrana")` → 0 (una delle due arriva a `'\0'` per prima); `("", "")` → 1. Trappola d'esame: nella ricorsione sulle due stringhe, non leggere mai oltre il `'\0'`: il controllo `*pStrA == '\0'` viene prima di avanzare.

## Es 3: ricerca, conteggio, conversione e filtro (`stringheR.c`)

**trova_carattereR** (esistenziale) e **conta_caratteriR**:

```
bool trova_carattereR(const char* pStr, char ch) {
    if (*pStr == '\0') {
        return false;                          // stringa finita: non trovato
    }
    return *pStr == ch || trova_carattereR(pStr + 1, ch);
}

int conta_caratteriR(const char* pStr, char ch) {
    if (*pStr == '\0') {
        return 0;
    }
    return (*pStr == ch ? 1 : 0) + conta_caratteriR(pStr + 1, ch);
}
```

Esempio: `conta_caratteriR("banana", 'a')` = 0 + (1 + (0 + (1 + (0 + (1 + 0))))) = 3. Il collaudo cerca `'n'` e conta le `'a'` su nove stringhe (per esempio `"Buongiorno a tutti!"` contiene 1 `'a'`, `"Programmare richiede pratica."` ne contiene 4, `"XYZ"` 0): tutti i valori attesi sono rispettati.

**tutte_maiuscoleR** (universale): vero se tutti i caratteri sono lettere maiuscole. Il caso base è la stringa vuota, vera per vacuità.

```
bool tutte_maiuscoleR(const char* pStr) {
    if (*pStr == '\0') {
        return true;                           // vacuamente vero
    }
    return isupper((unsigned char)*pStr) && tutte_maiuscoleR(pStr + 1);
}
```

`isupper` è in `ctype.h` (già incluso nel file); il cast a `unsigned char` evita il comportamento indefinito con `char` negativo (capitolo 31 di Programmazione). Per `"123456"` il risultato è false: le cifre non sono maiuscole.

**converti_caratteriR**: modifica la stringa **in-place**: maiuscola → `$`, minuscola → `*`, tutto il resto → `-`.

```
void converti_caratteriR(char* pStr) {
    if (*pStr == '\0') {
        return;
    }
    if (isupper((unsigned char)*pStr)) {
        *pStr = '$';
    } else if (islower((unsigned char)*pStr)) {
        *pStr = '*';
    } else {
        *pStr = '-';
    }
    converti_caratteriR(pStr + 1);
}
```

Da `"UnA COMbinazIONE Di VARI Car@tteri."` si ottiene `"$*$-$$$*****$$$$-$*-$$$$-$**-*****-"`, come richiede il collaudo; gli altri due casi del `main` (`s2`, `s3`) tornano uguali.

**filtra_carattere**: elimina in-place le occorrenze del carattere `ch`. Il suggerimento è usare il wrapper: la ricorsione ha due puntatori, uno di **lettura** (`pSrc`) e uno di **scrittura** (`pDest`). Quando si salta un carattere avanza solo `pSrc`, quando lo si tiene avanzano entrambi.

```
void filtra_carattereR(const char* pSrc, char* pDest, char ch) {
    if (*pSrc == '\0') {
        *pDest = '\0';                         // chiudi la stringa filtrata
        return;
    }
    if (*pSrc == ch) {
        filtra_carattereR(pSrc + 1, pDest, ch);          // salta: dest ferma
    } else {
        *pDest = *pSrc;                                  // tieni: copia
        filtra_carattereR(pSrc + 1, pDest + 1, ch);
    }
}

void filtra_carattere(char* pStr, char ch) {   // wrapper
    filtra_carattereR(pStr, pStr, ch);         // si legge e si scrive nella stessa stringa
}
```

Perché funziona in-place: `pDest` non supera mai `pSrc` (avanza solo quando avanza anche `pSrc`), quindi si scrive in una posizione già letta o in lettura nella chiamata corrente (si legge prima di scrivere). Trappola d'esame: il `'\0'` finale va scritto esplicitamente nel caso base, altrimenti la stringa mantiene il vecchio finale. Nel collaudo, filtrando `'$'` da `"$*$-$$$*****$$$$-$*-$$$$-$**-*****-"` si ottiene `"*-*****-*--**-*****-"`; filtrando `'*'` da `s2` e `s3` convertite si ottengono `"$--$-------"` e `"------$-$--"`.

**ESERCIZIO EXTRA: capovolgi_str.** Capovolge la stringa in-place. Suggerimento nel file: `capovolgi_strR(const char* pStr, char* pStrInizio)` restituisce il puntatore alla posizione dove scrivere il carattere capovolto. Caso base: ritorna `pStrInizio`. Passo: si memorizza `ch = *pStr`, si ricorre su `pStr + 1` ottenendo `pDest`, si scrive `ch` in `*pDest` e si ritorna `pDest + 1`.

```
char* capovolgi_strR(const char* pStr, char* pStrInizio) {
    if (*pStr == '\0') {
        return pStrInizio;                         // base: primo posto in cui scrivere
    }
    char ch = *pStr;                               // memorizzo prima di scendere
    char* pDest = capovolgi_strR(pStr + 1, pStrInizio);
    *pDest = ch;                                   // epilogo: scrivo risalendo
    return pDest + 1;
}

void capovolgi_str(char* pStr) {
    capovolgi_strR(pStr, pStr);
}
```

La domanda nel file, «perché devo memorizzare `ch`?»: perché si legge e si scrive nella stessa stringa. Mentre la ricorsione risale, le scritture partono dall'inizio (la chiamata più profonda scrive il primo posto, quella appena sopra il secondo, e così via) e sovrascrivono caratteri che le chiamate più esterne non hanno ancora usato; se si rileggesse `*pStr` dopo la discesa si troverebbe un carattere già cambiato. Il valore salvato nel record di attivazione di ciascuna chiamata resta intatto. Su `"123 456 789"` si ottiene `"987 654 321"`.

## Es 4: delezione di basi (Moodle: Lab09-Es1)

In genetica una **delezione** è una mutazione: si perdono uno o più nucleotidi (A, T, C, G) di una sequenza di DNA.

Il testo dell'esercizio su Moodle: si leggono due stringhe di al massimo 100 caratteri, `seq` e `del_seq`. Il programma stampa `seq` **togliendo tutte le occorrenze** di `del_seq` e scrivendo al loro posto un trattino `'-'`. Si possono usare solo funzioni ricorsive, **niente `for` né `while`**. Esempio: con `seq = "TACGCACGAT"` e `del_seq = "ACG"` si stampa `T-C-AT` (T, poi ACG → -, poi C, poi ACG → -, poi A e T).

Il suggerimento del testo è di scrivere due funzioni:

- `prefixR`, che dice se una stringa è prefisso di un'altra;
- `stampa_filtro_substrR`, che a ogni passo usa `prefixR` per capire se dal carattere corrente comincia la sottosequenza da togliere.

```
#include <stdio.h>
#include <stdbool.h>

// true se pPre è un prefisso di pStr
bool prefixR(const char* pStr, const char* pPre) {
    if (*pPre == '\0') {
        return true;                 // prefisso finito: tutto coincide
    }
    if (*pStr != *pPre) {
        return false;                // comprende il caso pStr finita
    }
    return prefixR(pStr + 1, pPre + 1);
}

// lunghezza di una stringa, in modo ricorsivo (niente cicli)
size_t lunghezzaR(const char* pStr) {
    if (*pStr == '\0') {
        return 0;
    }
    return 1 + lunghezzaR(pStr + 1);
}

// stampa pSeq mettendo '-' al posto di ogni occorrenza di pDel
void stampa_filtro_substrR(const char* pSeq, const char* pDel, size_t delLen) {
    if (*pSeq == '\0') {
        return;                                  // caso base: sequenza finita
    }
    if (delLen > 0 && prefixR(pSeq, pDel)) {
        printf("-");                             // occorrenza trovata
        stampa_filtro_substrR(pSeq + delLen, pDel, delLen);  // la salto tutta
    } else {
        printf("%c", *pSeq);                     // carattere normale
        stampa_filtro_substrR(pSeq + 1, pDel, delLen);
    }
}

int main(void) {
    char seq[101], del_seq[101];         // 100 caratteri + '\0'
    scanf("%100s", seq);
    scanf("%100s", del_seq);
    stampa_filtro_substrR(seq, del_seq, lunghezzaR(del_seq));
    printf("\n");
}
```

Tre cose da notare:

- dopo un'occorrenza si salta di `delLen` caratteri, non di uno: così `"AAAA"` con `"AA"` dà `--` e non `---`;
- la guardia `delLen > 0` serve perché la stringa vuota è prefisso di tutto: senza guardia la funzione si richiamerebbe sempre sullo stesso puntatore, all'infinito;
- la lunghezza si calcola una volta sola, prima della ricorsione, con una funzione ricorsiva come la `strlenR` del capitolo 31 di Programmazione. `strlen` di `string.h` è una funzione di libreria: il testo chiede «solo funzioni ricorsive», quindi è più prudente non usarla.

Altri casi: `"ACGT"` con `"TTT"` resta `ACGT`; `"ACG"` con `"ACG"` dà `-`.

## Riepilogo

- Aritmetica: caso base n == 0 (o intervallo vuoto n < n_min), passo che combina n con la ricorsione su n − 1; l'elemento neutro del prodotto è 1, della ricerca esistenziale `false`; guardie contro `% 0` e `k ≠ 0`.
- Stringhe: caso base `*pStr == '\0'`, passo su `pStr + 1`; stampa normale = prologo, rovesciata = epilogo; confronto: caratteri diversi → false, entrambi `'\0'` → true.
- In-place: `filtra_carattere` con due puntatori (lettura e scrittura) e `'\0'` finale scritto a mano; `capovolgi_str` memorizza `ch` prima di scendere.
- `isupper`/`islower` in `ctype.h`, con cast a `unsigned char`.
- Delezione di basi: `prefixR` + stampa che, se dal carattere corrente comincia `del_seq`, stampa `-` e salta `delLen` caratteri; guardia `delLen > 0`.
