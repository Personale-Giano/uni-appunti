@@ dopo cap3.9
## Lab03-Es1: scelte su interi

**Testo.** Letti due interi n e m, stampare: `C1` se n è pari e maggiore di m; `C2` se n è pari e minore o uguale a m; con n dispari, `C3` se anche m è dispari, `C4` se m è pari ed è più del doppio di n, `ALTRO` in ogni altro caso.

La specifica è già un albero: prima si decide se n è pari, poi dentro ogni ramo si guarda m.

```
#include <stdio.h>

int main(void) {
    int n, m;
    scanf("%d%d", &n, &m);

    if (n % 2 == 0) {
        if (n > m)
            printf("C1\n");
        else
            printf("C2\n");
    }
    else {                       // n dispari
        if (m % 2 != 0)
            printf("C3\n");
        else if (m > 2 * n)      // qui m è pari
            printf("C4\n");
        else
            printf("ALTRO\n");
    }
}
```

Prove: `8 3` dà `C1`, `4 4` dà `C2`, `3 5` dà `C3`, `3 8` dà `C4`, `3 6` dà `ALTRO` (6 è il doppio di 3, non più del doppio).

**Trappola d'esame:** per i dispari si scrive `m % 2 != 0`, non `m % 2 == 1`: in C −3 % 2 vale −1.

@@ dopo cap3.18
**Testo completo (Lab03-Es2).** Letti quattro interi x1, x2, x3, x4, bisogna riordinarli con degli scambi e stamparli su una riga dal più piccolo al più grande.

Si sistema una variabile alla volta: x1 si confronta con tutte le successive e scambia ogni volta che ne trova una più piccola, così alla fine contiene il minimo; poi si fa lo stesso con x2 e con x3.

```
#include <stdio.h>

int main(void) {
    int x1, x2, x3, x4, tmp;
    scanf("%d%d%d%d", &x1, &x2, &x3, &x4);

    // x1 <= x2, x3, x4
    if (x1 > x2) { tmp = x1; x1 = x2; x2 = tmp; }
    if (x1 > x3) { tmp = x1; x1 = x3; x3 = tmp; }
    if (x1 > x4) { tmp = x1; x1 = x4; x4 = tmp; }
    // x2 <= x3, x4
    if (x2 > x3) { tmp = x2; x2 = x3; x3 = tmp; }
    if (x2 > x4) { tmp = x2; x2 = x4; x4 = tmp; }
    // x3 <= x4
    if (x3 > x4) { tmp = x3; x3 = x4; x4 = tmp; }

    printf("%d %d %d %d\n", x1, x2, x3, x4);
}
```

Con `4 3 2 1`: dopo il primo gruppo 1 4 3 2, dopo il secondo 1 2 4 3, alla fine 1 2 3 4. Sei confronti bastano per qualunque ordine di partenza.

@@ dopo cap4.8
**Testo completo (Lab03-Es3).** Le scelte sono numerate da 1 a 5: 1 = forbici, 2 = carta, 3 = sasso, 4 = lucertola, 5 = Spock. Il primo numero è la scelta di Sheldon, il secondo quella di Leonard. Si stampa `Non valido` (input non letti, non interi o fuori da 1-5), `Pareggio`, `Sheldon` o `Leonard`.

L'ordine è lo stesso dello schema, solo spostato di 1: la differenza g2 − g1 non cambia, quindi la regola «1 oppure 3» resta uguale. Cambiano l'intervallo valido e i messaggi:

```
#include <stdio.h>

int main(void) {
    int g1, g2;
    const int letti = scanf("%d %d", &g1, &g2);

    if (letti != 2 || g1 < 1 || g1 > 5 || g2 < 1 || g2 > 5) {
        printf("Non valido\n");
    }
    else if (g1 == g2) {
        printf("Pareggio\n");
    }
    else {
        const int diff = (g2 - g1 + 5) % 5;
        if (diff == 1 || diff == 3)
            printf("Sheldon\n");
        else
            printf("Leonard\n");
    }
}
```

Il messaggio di errore è uno solo, quindi i controlli stanno in un'unica condizione. Un input come `2.5 1` è respinto, mentre `1 2.5` passa perché `scanf` legge 1 e 2 (precisazione). `letti != 2` va per primo: per il cortocircuito, se la lettura è fallita g1 e g2 non vengono usate.

@@ dopo cap5.2
**Testo (Lab04-Es1).** Letto un intero n, stampare su una riga, separati da spazi, tutti i suoi divisori in ordine crescente. Con `12` l'output è `1 2 3 4 6 12`.

```
#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);

    for (int d = 1; d <= n; d++) {
        if (n % d == 0)
            printf("%d ", d);
    }
    printf("\n");
}
```

**Trappola d'esame:** si parte da 1, perché `n % 0` è un'operazione indefinita, e si arriva a n incluso, perché n divide se stesso.

@@ dopo cap5.19
**Testo (Lab04-Es2).** Letta una sequenza di interi terminata dallo 0, stampare su una sola riga i messaggi veri: `TUTTI_DISPARI`, `TUTTI_MULTIPLI_3`, `ESISTE_R7` (almeno un numero dà resto 7 se diviso per 10), `ESISTE_100` (c'è il numero 100). Con `3 7 11 17 21 0` l'output è `TUTTI_DISPARI ESISTE_R7`.

Servono quattro variabili booleane, aggiornate nello stesso ciclo: i numeri si leggono una volta sola.

```
#include <stdio.h>
#include <stdbool.h>

int main(void) {
    bool tuttiDispari = true, tuttiMultipli3 = true;
    bool esisteR7 = false, esiste100 = false;
    int n;

    while (1 == scanf("%d", &n) && n != 0) {
        if (n % 2 == 0)
            tuttiDispari = false;
        if (n % 3 != 0)
            tuttiMultipli3 = false;
        if (n % 10 == 7)
            esisteR7 = true;
        if (n == 100)
            esiste100 = true;
    }

    if (tuttiDispari)
        printf("TUTTI_DISPARI ");
    if (tuttiMultipli3)
        printf("TUTTI_MULTIPLI_3 ");
    if (esisteR7)
        printf("ESISTE_R7 ");
    if (esiste100)
        printf("ESISTE_100 ");
    printf("\n");
}
```

**Trappola d'esame:** gli `if` sono indipendenti, niente `else if`: lo stesso numero può cambiare più variabili. Con la sequenza vuota (solo `0`) i due «tutti» restano veri, come per ogni quantificazione universale su un dominio vuoto (capitolo 16 di Programmazione).

@@ dopo cap5.35
**Testo (Lab04-Es3).** È già data la funzione `tentativo(t)`, che ritorna +1 se t è maggiore del numero da indovinare, −1 se è minore, 1000 se è quello giusto, 0 se i tentativi sono finiti. Il `main` deve indovinare in al massimo **7 tentativi** e terminare quando riceve 1000 oppure 0.

L'intervallo del numero non è scritto nel testo: si usa [0, 100), quello delle slide. Se fosse da 1 a 100 basterebbe `right = 101`, che copre entrambi i casi sempre con 7 tentativi.

```
#include <stdbool.h>

int main(void) {
    int left = 0, right = 100;          // candidati rimasti: [left, right)
    bool continua = true;

    while (continua && left < right) {
        const int t = left + (right - left) / 2;
        const int esito = tentativo(t);
        if (esito == +1)
            right = t;                  // t troppo grande: si tiene [left, t)
        else if (esito == -1)
            left = t + 1;               // t troppo piccolo: si tiene [t+1, right)
        else
            continua = false;           // 1000: indovinato; 0: tentativi finiti
    }
    return 0;
}
```

Perché 7 bastano: i candidati rimasti sono al massimo 100, 50, 25, 12, 6, 3, 1, quindi al settimo tentativo ne resta uno solo.

**Trappola d'esame:** +1 vuol dire che è **t** a essere troppo grande, non il numero da indovinare: si abbassa `right`. Scambiando i due casi si butta via la metà giusta.

@@ dopo cap5.60
**Testo (Lab05-Es1).** Si legge N, poi N interi da memorizzare in un array, con al massimo MAX_N = 20 elementi. Se N è 0 si stampa `Vuoto.`; se N non è valido, `Errore: numero di elementi non valido.`; altrimenti la somma degli elementi maggiori o uguali al quadrato del minimo della sequenza. Con `4` e `2 3 4 6` il minimo è 2, il suo quadrato 4, la somma 4 + 6 = 10.

Qui l'array serve davvero: il minimo si conosce solo dopo aver letto tutto, e poi gli elementi vanno riguardati uno per uno.

```
#include <stdio.h>

#define MAX_N 20

int main(void) {
    int n;
    if (scanf("%d", &n) != 1 || n < 0 || n > MAX_N) {
        printf("Errore: numero di elementi non valido.\n");
    }
    else if (n == 0) {
        printf("Vuoto.\n");
    }
    else {
        int a[MAX_N];
        const size_t aLen = n;
        for (size_t i = 0; i < aLen; i++) {
            scanf("%d", &a[i]);
        }
        int min = a[0];                      // prima scansione: il minimo
        for (size_t i = 1; i < aLen; i++) {
            if (a[i] < min)
                min = a[i];
        }
        int somma = 0;                       // seconda scansione: la somma
        for (size_t i = 0; i < aLen; i++) {
            if (a[i] >= min * min)
                somma += a[i];
        }
        printf("%d\n", somma);
    }
}
```

**Trappola d'esame:** N si legge in un `int`, così un valore negativo si riconosce e si scarta. Il quadrato è quello di un minimo che può essere negativo: con `-2 3 5` la soglia è 4 e la somma è 5.

@@ dopo cap5.82
**Testo (Lab05-Es2).** Si leggono coppie `<nome_montagna> <altezza>` (nome di al massimo 50 caratteri, altezza intera maggiore di 0) finché ce ne sono; alla fine si stampa il nome della montagna più alta.

Ogni coppia si legge con una sola `scanf`, che deve restituire 2. È la ricerca del massimo, ma oltre all'altezza va conservato il nome in un secondo array, perché la lettura successiva sovrascrive il primo.

```
#include <stdio.h>

#define MAX_NOME 50

int main(void) {
    char nome[MAX_NOME + 1];
    char cima[MAX_NOME + 1] = "";        // nome della più alta finora
    int altezza, max = 0;                // le altezze sono > 0

    while (scanf("%50s %d", nome, &altezza) == 2) {
        if (altezza > max) {
            max = altezza;
            size_t i = 0;                // copia nome in cima
            while (nome[i] != '\0') {
                cima[i] = nome[i];
                i++;
            }
            cima[i] = '\0';
        }
    }
    printf("%s\n", cima);
}
```

**Trappola d'esame:** gli array non si assegnano: `cima = nome;` non compila. Si copia un carattere alla volta, terminatore compreso. Per provarlo da tastiera la fine dell'input si dà con Ctrl+D (Unix) o Ctrl+Z e Invio (Windows).

@@ dopo cap5.103
**Testo (Lab05-Es3 Passwords).** Letta una stringa di al massimo 20 caratteri, stampare la stringa seguita da cinque valori 1 o 0: P1 c'è almeno una cifra; P2 tutti i caratteri sono lettere; P3 ci sono almeno due maiuscole; P4 ci sono almeno due cifre consecutive; P5 gli ultimi due caratteri sono di punteggiatura. Con `pippo12345!` l'output è `pippo12345! 1 0 0 1 0`.

P1 e P3 sono conteggi, P2 è un «per ogni», P4 è un «esiste» su coppie di caratteri vicini, P5 guarda solo la fine.

```
#include <stdio.h>
#include <ctype.h>
#include <stdbool.h>

#define MAX_CH 20

int main(void) {
    char s[MAX_CH + 1];
    scanf("%20s", s);

    size_t len = 0, cifre = 0, maiuscole = 0;
    bool tutteLettere = true, cifreVicine = false;
    for (size_t i = 0; s[i] != '\0'; i++) {
        if (isdigit(s[i])) {
            cifre++;
            if (i > 0 && isdigit(s[i - 1]))
                cifreVicine = true;
        }
        if (isupper(s[i]))
            maiuscole++;
        if (!isalpha(s[i]))
            tutteLettere = false;
        len++;
    }
    const bool finePunt = len >= 2 && ispunct(s[len - 1])
                                   && ispunct(s[len - 2]);

    printf("%s %d %d %d %d %d\n", s, cifre >= 1, tutteLettere,
           maiuscole >= 2, cifreVicine, finePunt);
}
```

**Trappola d'esame:** `i > 0` e `len >= 2` vanno prima dell'accesso, altrimenti con la prima cifra o con una password di un carattere si legge fuori dall'array. Non si stampa direttamente `isdigit(...)`: per «vero» può dare un numero diverso da 1, mentre un `bool` o un confronto valgono sempre 0 o 1.

**Testo (Lab05-Es4 Indovina chi?).** Sono dati due array paralleli di 24 stringhe: `nomi[p]` e `attributi[p]`, dove ogni lettera è una caratteristica (`c` = cappello, `f` = baffi, …). Si legge la stringa `indizi` (al massimo 15 caratteri): una minuscola è un attributo che il sospetto deve avere, una maiuscola uno che non deve avere. Si stampano i nomi dei sospetti, uno per riga, e alla fine quanti sono. Con `StzC` l'output è `Robert` e poi `1`.

Per ogni persona: «per ogni indizio, l'indizio è rispettato»; e per sapere se un attributo è presente: «esiste una lettera uguale». Sono tre cicli annidati, i due interni con sentinella. Il codice va dopo gli `#include` e gli array già dati.

```
int main(void) {
    char indizi[16];                         // 15 caratteri + terminatore
    scanf("%15s", indizi);

    size_t numSospetti = 0;
    for (size_t p = 0; p < NUM_PERS; p++) {
        bool sospetto = true;
        for (size_t i = 0; indizi[i] != '\0' && sospetto; i++) {
            const char cercato = tolower(indizi[i]);
            bool presente = false;
            for (size_t k = 0; attributi[p][k] != '\0' && !presente; k++) {
                if (attributi[p][k] == cercato)
                    presente = true;
            }
            if (islower(indizi[i]))
                sospetto = presente;         // deve averlo
            else
                sospetto = !presente;        // non deve averlo
        }
        if (sospetto) {
            printf("%s\n", nomi[p]);
            numSospetti++;
        }
    }
    printf("%zu\n", numSospetti);
}
```

`attributi[p]` è una stringa, quindi `attributi[p][k]` è il suo carattere in posizione k. Il numero finale si stampa sempre, anche quando è 0.

@@ dopo cap6.53
**Testo completo (Lab06-Es1).** Si legge una successione di sequenze di interi positivi, ciascuna terminata da 0. Per ogni sequenza si stampano su una riga somma, somma dei quadrati e massimo; alla prima sequenza vuota (uno 0 subito) il programma termina. Con `1 0`, `1 2 0`, `0` si ottengono le righe `1 1 1` e `3 5 2`.

La funzione `leggi_sequenza` legge **una** sequenza: i tre risultati escono dai puntatori e il `return` dice se la sequenza non era vuota. Il numero di elementi e la varianza non sono richiesti.

```
#include <stdio.h>
#include <stdbool.h>

bool leggi_sequenza(int* pSomma, int* pQuadrati, int* pMax);

int main(void) {
    int somma, quadrati, max;
    while (leggi_sequenza(&somma, &quadrati, &max)) {
        printf("%d %d %d\n", somma, quadrati, max);
    }
}

// legge una sequenza terminata da 0; ritorna true se non è vuota
bool leggi_sequenza(int* pSomma, int* pQuadrati, int* pMax) {
    bool nonVuota = false;
    int n;
    *pSomma = *pQuadrati = *pMax = 0;     // numeri positivi: max parte da 0
    while (1 == scanf("%d", &n) && n != 0) {
        nonVuota = true;
        *pSomma += n;
        *pQuadrati += n * n;
        if (n > *pMax)
            *pMax = n;
    }
    return nonVuota;
}
```

**Trappola d'esame:** gli accumulatori si azzerano a ogni chiamata, dentro la funzione; altrimenti la seconda sequenza si somma alla prima.

@@ dopo cap7.10
**Testo (Lab06-Es2).** Tre funzioni: `leggi_array` legge N (da 0 a 20) e poi N interi, scrivendoli in un array ricevuto; `conta_univoci` ritorna quanti elementi compaiono una volta sola; `stampa_elementi_ripetuti` stampa su una riga gli elementi del primo array che appaiono anche nel secondo, ripetizioni comprese. Il programma legge due array, stampa sulla stessa riga i due conteggi degli univoci, poi gli elementi ripetuti. Con `3  1 1 3` e `4  1 3 4 -4` l'output è `1 4` e poi `1 1 3`.

Tutte e due le domande si riducono a `conta_occorrenze` qui sopra: un elemento è univoco se compare 1 volta nel suo array, è ripetuto se compare almeno 1 volta nell'altro.

```
#include <stdio.h>

#define NMAX 20

// legge N e poi N interi in a[]; scrive la lunghezza in *p_aLen
void leggi_array(size_t* p_aLen, int a[]) {
    scanf("%zu", p_aLen);                // è già un puntatore: niente &
    for (size_t i = 0; i < *p_aLen; i++) {
        scanf("%d", &a[i]);
    }
}

size_t conta_occorrenze(size_t len, const int a[], int n) {
    size_t conta = 0;
    for (size_t i = 0; i < len; i++) {
        if (a[i] == n)
            conta++;
    }
    return conta;
}

size_t conta_univoci(size_t aLen, const int a[]) {
    size_t univoci = 0;
    for (size_t i = 0; i < aLen; i++) {
        if (conta_occorrenze(aLen, a, a[i]) == 1)
            univoci++;
    }
    return univoci;
}

void stampa_elementi_ripetuti(size_t aLen, const int a[],
                              size_t bLen, const int b[]) {
    for (size_t i = 0; i < aLen; i++) {
        if (conta_occorrenze(bLen, b, a[i]) > 0)
            printf("%d ", a[i]);
    }
    printf("\n");
}

int main(void) {
    int a[NMAX], b[NMAX];
    size_t aLen = 0, bLen = 0;
    leggi_array(&aLen, a);
    leggi_array(&bLen, b);
    printf("%zu %zu\n", conta_univoci(aLen, a), conta_univoci(bLen, b));
    stampa_elementi_ripetuti(aLen, a, bLen, b);
}
```

**Trappola d'esame:** «univoci» non vuol dire «valori distinti»: in 1 1 3 i valori distinti sono due, ma compare una volta sola soltanto il 3.

@@ dopo cap7.43
**Testo (Lab06-Es3 Palindroma).** Si legge una parola di al massimo 50 caratteri. Se è palindroma si stampa `PALINDROMA`; altrimenti si stampano la parola e la parola capovolta, costruita da una funzione `rovescia` che copia `src` in `dst` in senso inverso. Con `ommettemmo` l'output è `PALINDROMA`, con `enoteca` è `enoteca acetone`.

```
#include <stdio.h>
#include <string.h>
#include <stdbool.h>

#define WORD_MAX 50

// true se s è uguale letta nei due versi
bool palindroma(const char* s) {
    const size_t len = strlen(s);
    bool uguali = true;
    for (size_t i = 0; i < len / 2 && uguali; i++) {
        if (s[i] != s[len - 1 - i])
            uguali = false;
    }
    return uguali;
}

// copia src in dst con i caratteri in ordine inverso
void rovescia(const char* src, char* dst) {
    const size_t len = strlen(src);
    for (size_t i = 0; i < len; i++) {
        dst[i] = src[len - 1 - i];
    }
    dst[len] = '\0';
}

int main(void) {
    char parola[WORD_MAX + 1], capovolta[WORD_MAX + 1];
    scanf("%50s", parola);
    if (palindroma(parola)) {
        printf("PALINDROMA\n");
    }
    else {
        rovescia(parola, capovolta);
        printf("%s %s\n", parola, capovolta);
    }
}
```

Bastano len / 2 confronti: con lunghezza dispari il carattere centrale si confronterebbe con se stesso. **Trappola d'esame:** il simmetrico di i è `len - 1 - i`; con `len - i` si parte dal terminatore e `dst` risulta la stringa vuota.

**Testo (Lab06-Es4 Scale e serpi).** Si completa `bool muovi_giocatore(int dado, int* pos)`: il giocatore avanza di `dado` caselle; se arriva alla base di una scala sale alla cima, se arriva alla testa di una serpe scende alla coda. La funzione ritorna true se il giocatore gioca ancora, cioè se ha fatto 6.

Scale e serpi sono la stessa cosa, un salto da una casella a un'altra: due array paralleli contengono tutte le partenze e tutti gli arrivi.

```
#define NUM_SALTI 15

bool muovi_giocatore(int dado, int* pos) {
    // prima riga: le 8 scale; seconda riga: le 7 serpi
    const int partenza[NUM_SALTI] = {  1,  4,  8, 21, 28, 50, 71, 80,
                                      32, 36, 48, 62, 88, 95, 97 };
    const int arrivo[NUM_SALTI]   = { 38, 14, 30, 42, 76, 67, 92, 99,
                                      10,  6, 26, 18, 24, 56, 78 };
    *pos += dado;
    bool saltato = false;
    for (size_t i = 0; i < NUM_SALTI && !saltato; i++) {
        if (*pos == partenza[i]) {
            *pos = arrivo[i];
            saltato = true;              // un solo salto per turno
        }
    }
    return dado == 6;
}
```

Esempi: dalla casella 0 con 4 si va alla 4 e si sale alla 14 (ritorna false); dalla 30 con 6 si va alla 36 e si scende alla 6 (ritorna true). **Trappola d'esame:** si modifica `*pos`, il valore puntato; `pos += dado` sposterebbe il puntatore e il giocatore resterebbe fermo.

@@ dopo cap9.18
**Testo completo (Lab07-Es1).** `trasforma_array` copia gli elementi di a[] in b[] (capacità bCap) con queste regole: i minori di 10 si scartano; i multipli di 4 si copiano 4 volte; i pari non multipli di 4 si copiano 2 volte; i dispari multipli di 3 si scartano; tutti gli altri si copiano una volta. Alla fine `*p_bLen` contiene il numero di elementi scritti.

Conviene separare le due domande: prima si decide **quante copie** fare, poi un unico ciclo le scrive controllando la capacità.

```
void trasforma_array(const size_t aLen, const int a[],
                     size_t *p_bLen, const size_t bCap, int b[])
{
    size_t bLen = 0;
    for (size_t i = 0; i < aLen; i++) {
        size_t copie = 1;                        // caso «altrimenti»
        if (a[i] < 10)
            copie = 0;
        else if (a[i] % 4 == 0)
            copie = 4;
        else if (a[i] % 2 == 0)
            copie = 2;
        else if (a[i] % 3 == 0)                  // qui a[i] è dispari
            copie = 0;

        for (size_t r = 0; r < copie && bLen < bCap; r++) {
            b[bLen] = a[i];
            bLen++;
        }
    }
    *p_bLen = bLen;
}
```

Con a = 12, 8, 14, 15, 11 e capacità 10 si ottiene 12 12 12 12 14 14 11: l'8 è scartato perché minore di 10, anche se è multiplo di 4. **Trappola d'esame:** l'ordine degli `else if` conta (prima «minore di 10», poi «multiplo di 4», poi «pari»), e la capacità va controllata a ogni copia, perché b[] può riempirsi a metà delle quattro.

@@ dopo cap9.46
**Testo (Lab07-Es2).** Tre funzioni che allocano nello heap e restituiscono il puntatore al nuovo array, con la lunghezza scritta in un parametro puntatore: `leggi_array` legge N ≥ 0 e poi N interi; `unisci` crea un array con gli elementi di a[] seguiti da quelli di b[]; `seleziona_in` crea un array con gli elementi di a[] che compaiono anche in b[], ripetizioni comprese. Il programma legge due array e stampa i risultati di `unisci` e `seleziona_in`.

Per `leggi_array` e `unisci` la dimensione è nota subito; solo `seleziona_in` ha bisogno delle tre fasi conta, alloca, copia.

```
#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

void stampa_array(const size_t aLen, const int a[]) {   // già data
    for (size_t i = 0; i < aLen; i++)
        printf("%d ", a[i]);
    printf("\n");
}

int* leggi_array(size_t* p_aLen) {
    *p_aLen = 0;
    int* a = NULL;
    size_t n = 0;
    scanf("%zu", &n);
    if (n > 0) {
        a = malloc(n * sizeof(int));
        if (a != NULL) {
            for (size_t i = 0; i < n; i++) {
                scanf("%d", &a[i]);
            }
            *p_aLen = n;
        }
    }
    return a;
}

int* unisci(const size_t aLen, const int a[],
            const size_t bLen, const int b[], size_t* p_cLen)
{
    *p_cLen = 0;
    int* c = NULL;
    if (aLen + bLen > 0) {
        c = malloc((aLen + bLen) * sizeof(int));
        if (c != NULL) {
            for (size_t i = 0; i < aLen; i++) {
                c[i] = a[i];
            }
            for (size_t i = 0; i < bLen; i++) {
                c[aLen + i] = b[i];          // b comincia dopo gli aLen di a
            }
            *p_cLen = aLen + bLen;
        }
    }
    return c;
}

// true se x compare in a[]
bool contiene(const size_t aLen, const int a[], const int x) {
    bool trovato = false;
    for (size_t i = 0; i < aLen && !trovato; i++) {
        if (a[i] == x)
            trovato = true;
    }
    return trovato;
}

int* seleziona_in(const size_t aLen, const int a[],
                  const size_t bLen, const int b[], size_t* p_cLen)
{
    *p_cLen = 0;
    int* c = NULL;
    size_t count = 0;                        // 1) dimensione
    for (size_t i = 0; i < aLen; i++) {
        if (contiene(bLen, b, a[i]))
            count++;
    }
    if (count > 0) {
        c = malloc(count * sizeof(int));     // 2) allocazione
        if (c != NULL) {
            size_t j = 0;                    // 3) selezione e copia
            for (size_t i = 0; i < aLen; i++) {
                if (contiene(bLen, b, a[i])) {
                    c[j] = a[i];
                    j++;
                }
            }
            *p_cLen = count;
        }
    }
    return c;
}

int main(void) {
    size_t aLen, bLen, cLen;
    int* a = leggi_array(&aLen);
    int* b = leggi_array(&bLen);

    printf("Test unisci array:\n");
    int* c = unisci(aLen, a, bLen, b, &cLen);
    stampa_array(cLen, c);
    free(c);

    printf("Test seleziona in:\n");
    c = seleziona_in(aLen, a, bLen, b, &cLen);
    stampa_array(cLen, c);
    free(c);

    free(a);
    free(b);
}
```

Con 1 1 3 e 1 3 4 −4: `unisci` dà 1 1 3 1 3 4 −4, `seleziona_in` dà 1 1 3. **Trappola d'esame:** quattro `malloc`, quattro `free`. La `free(c)` va fatta **prima** di riusare c per il secondo risultato, altrimenti si perde l'indirizzo del primo risultato (memory leak). Con due array vuoti c è NULL e `free(NULL)` non fa niente.

@@ dopo cap10.34
**Testo completo (Lab07-Es3).** Si legge una parola di al massimo 50 caratteri, si chiama `elimina_vocali` e si stampa il risultato. `is_vowel` è già data e considera vocali anche le maiuscole (AEIOUaeiou), quindi la soluzione qui sopra va bene così. Nel file vanno copiati `elimina_vocali` e poi il `main`:

```
int main(void) {
    char parola[50 + 1];
    scanf("%50s", parola);
    elimina_vocali(parola);
    printf("%s\n", parola);
}
```

@@ dopo cap12.33
**Testo completo (Lab07-Es4).** Si leggono una sequenza `subseq` e un numero `max_err`, poi altre sequenze fino a una di lunghezza zero. Per ognuna si cerca se `subseq` compare, in una posizione qualsiasi, con al massimo `max_err` errori: se sì si stampano il **primo** intervallo semiaperto del match e il numero di errori, altrimenti `NO`. Ogni sequenza è scritta come lunghezza seguita dagli elementi (al massimo 50). Con `3  1 4 6`, `1`, `3  8 4 6`, `5  2 2 2 2 2`, `0` l'output è `[0, 3) errori=1` e poi `NO`.

Si prova ogni sotto-intervallo di seq lungo quanto subseq. Poiché va stampato anche il numero di errori, la funzione restituisce il conteggio invece di un `bool`:

```
#include <stdio.h>
#include <stdbool.h>

#define NMAX 50

// legge lunghezza ed elementi in a[]; ritorna la lunghezza
size_t leggi_sequenza(int a[]) {
    size_t len = 0;
    scanf("%zu", &len);
    for (size_t i = 0; i < len; i++) {
        scanf("%d", &a[i]);
    }
    return len;
}

// conta le posizioni diverse; si ferma appena supera max_err
size_t conta_errori(const size_t len, const int a[], const int b[],
                    const size_t max_err) {
    size_t errori = 0;
    for (size_t i = 0; i < len && errori <= max_err; i++) {
        if (a[i] != b[i])
            errori++;
    }
    return errori;
}

int main(void) {
    int subseq[NMAX], seq[NMAX];
    size_t max_err = 0;
    const size_t subLen = leggi_sequenza(subseq);
    scanf("%zu", &max_err);

    size_t seqLen = leggi_sequenza(seq);
    while (seqLen > 0) {
        bool trovata = false;
        for (size_t left = 0; left + subLen <= seqLen && !trovata; left++) {
            const size_t errori =
                conta_errori(subLen, subseq, seq + left, max_err);
            if (errori <= max_err) {
                trovata = true;
                printf("[%zu, %zu) errori=%zu\n",
                       left, left + subLen, errori);
            }
        }
        if (!trovata)
            printf("NO\n");
        seqLen = leggi_sequenza(seq);
    }
}
```

`seq + left` è il puntatore al pezzo di seq che comincia in left, come `str + i` in `contains`. **Trappola d'esame:** si stampa il primo match, non il migliore: con subseq 1 4 6, max_err 1 e seq 1 4 5 1 4 6 la risposta è `[0, 3) errori=1`, anche se in [3, 6) gli errori sono 0. Una seq più corta di subseq dà `NO`, perché il ciclo non parte.

@@ dopo cap15.15
**Testo completo (Lab08-Es1).** Letta una griglia 9 × 9 di numeri da 1 a 9, si stampa una riga `Rx` per ogni riga x con ripetizioni, `Cx` per ogni colonna, `Bx` per ogni riquadro (indici da 0; riquadri numerati nell'ordine di lettura, come sopra). Se non ce ne sono si stampa `CORRETTO`.

Non basta quindi un sì o no: si riusa `gruppo_valido` (da copiare nella risposta), ma senza fermarsi al primo errore. Il `main`, dopo la lettura già data:

```
int main(void) {
    int grid[N][N];
    leggi_sudoku(grid);

    bool corretto = true;
    for (size_t k = 0; k < N; k++) {
        if (!gruppo_valido(grid, k, 0, 1, N)) {
            printf("R%zu\n", k);
            corretto = false;
        }
    }
    for (size_t k = 0; k < N; k++) {
        if (!gruppo_valido(grid, 0, k, N, 1)) {
            printf("C%zu\n", k);
            corretto = false;
        }
    }
    for (size_t k = 0; k < N; k++) {
        if (!gruppo_valido(grid, (k / 3) * 3, (k % 3) * 3, 3, 3)) {
            printf("B%zu\n", k);
            corretto = false;
        }
    }
    if (corretto)
        printf("CORRETTO\n");
}
```

Con le righe spostate di una posizione alla volta (1 2 … 9, 2 3 … 1, …) l'output è `B0`, `B1`, …, `B8`, uno per riga. Tre cicli separati stampano prima tutte le R, poi le C, poi le B, nell'ordine del testo; un ciclo solo le mescolerebbe.

@@ dopo cap15.24
**Testo completo (Lab08-Es2).** Si leggono `rows`, `cols` e la matrice, e si stampano, una per riga, tutte le coppie `r c` tali che gli elementi della riga r **e** quelli della colonna c siano tutti pari e non negativi. Con le funzioni qui sopra, dopo la lettura già data nel `main`:

```
for (size_t r = 0; r < rows; r++) {
    if (array_pari_nonneg(cols, mat[r])) {
        for (size_t c = 0; c < cols; c++) {
            if (colonna_pari_nonneg(rows, cols, mat, c))
                printf("%zu %zu\n", r, c);
        }
    }
}
```

Le colonne si controllano solo per le righe buone. Sulla matrice dell'esempio qui sopra si stampano `2 0` e `2 2`; se manca una riga buona o una colonna buona non si stampa niente.

@@ dopo cap15.37
**Testo completo (Lab08-Es3).** Si leggono le matrici A e B (dimensioni, poi elementi) e si stampano **tutte** le coppie di indici `r c` da cui B compare in A, una per riga. Con A = 1 2 3 / 4 5 6 / 7 8 9 e B = 1 2 / 4 5 l'output è `0 0`.

Rispetto a `e_sottomatrice` sparisce la sentinella esterna: non ci si ferma alla prima occorrenza. Dopo la lettura già data nel `main`:

```
for (size_t r = 0; r + rowsB <= rowsA; r++) {
    for (size_t c = 0; c + colsB <= colsA; c++) {
        bool ok = true;          // ipotesi: B compare a partire da (r, c)
        for (size_t i = 0; i < rowsB && ok; i++) {
            ok = prefisso(colsB, matA[r + i] + c, matB[i]);
        }
        if (ok)
            printf("%zu %zu\n", r, c);
    }
}
```

Le occorrenze possono sovrapporsi: in una A 3 × 3 di soli 1, la B 2 × 2 di soli 1 compare in `0 0`, `0 1`, `1 0`, `1 1`.

@@ dopo cap15.50
**Testo completo (Lab08-Es4).** Si leggono N, la matrice (simmetrica, quindi i binari valgono nei due sensi), il numero q di richieste e q coppie `from to`. Per ognuna si stampa `DIRETTO` se c'è la connessione diretta, `UN CAMBIO` se non c'è la diretta ma esiste una città intermedia, `NO` altrimenti. La diretta ha quindi la precedenza. Dopo la lettura di `mat` e `q` già data nel `main`:

```
for (size_t i = 0; i < q; i++) {
    scanf("%zu %zu", &from, &to);
    if (diretta(n, mat, from, to))
        printf("DIRETTO\n");
    else if (con_un_cambio(n, mat, from, to))
        printf("UN CAMBIO\n");
    else
        printf("NO\n");
}
```

Con la matrice della figura e le richieste 0 1, 2 4, 0 3 si ottiene `DIRETTO`, `UN CAMBIO`, `NO`.

@@ dopo cap20.17
**Testo completo (Lab10-Es1).** Si scrive solo la funzione, senza `main`: l'intervallo [left, right) è già tra i parametri, quindi non serve l'involucro. L'indice va scritto in `*pIndice`; se val non c'è si ritorna false. La logica è quella qui sopra, cambiano nomi e ordine dei parametri:

```
bool
ricerca_binaria(const int a[], const int val, size_t *pIndice,
                const size_t left, const size_t right)
{
    if (left >= right) {
        return false;                    // intervallo vuoto: non c'è
    }
    const size_t mid = left + (right - left) / 2;
    if (a[mid] == val) {
        *pIndice = mid;                  // trovato
        return true;
    }
    if (a[mid] < val) {
        return ricerca_binaria(a, val, pIndice, mid + 1, right);
    }
    return ricerca_binaria(a, val, pIndice, left, mid);
}
```

Con i duplicati va bene un indice qualsiasi: il testo chiede solo `a[*pIndice] == val`. **Trappola d'esame:** nelle chiamate ricorsive si passa `pIndice`, non `&pIndice` né `*pIndice`: è già l'indirizzo in cui scrivere.

@@ dopo cap20.30
**Testo completo (Lab10-Es2).** Anche qui si scrive solo la funzione, con [left, right) tra i parametri. Va bene una coppia qualsiasi che dia la somma. Il suggerimento è l'alternativa appena descritta: si suppone che il primo termine sia a[left], si cerca `somma_target - a[left]` nel resto con `ricerca_binaria` (quella dell'esercizio precedente) e, se non c'è, si ricorre senza a[left]. Nella risposta va copiata anche `ricerca_binaria`.

```
bool
trova_coppia(const int a[], const int somma_target,
             const size_t left, const size_t right,
             size_t *pIndice1, size_t *pIndice2)
{
    if (left >= right) {
        return false;                    // nessun elemento: nessuna coppia
    }
    if (ricerca_binaria(a, somma_target - a[left], pIndice2,
                        left + 1, right)) {
        *pIndice1 = left;                // a[left] fa parte della coppia
        return true;
    }
    return trova_coppia(a, somma_target, left + 1, right,
                        pIndice1, pIndice2);
}
```

Anche `trova_coppiaR` è una soluzione valida: ha già i parametri nell'ordine del testo, basta rinominarla `trova_coppia` (anche nelle chiamate ricorsive), ed è più veloce (costo lineare). **Trappola d'esame:** il secondo termine si cerca da `left + 1`, non da `left`: altrimenti con a = 4, 8 e somma 8 l'elemento 4 farebbe coppia con se stesso.
