<!-- fonte: 11A_ricerca_binaria.pdf -->
=== PAGINA 1 ===
Programmazione I
Teoria
Elvio Amparore
A.A. 2026/27
Canale B
DIPARTIMENTO DI 
INFORMATICA
 
CORSO DI LAUREA 
TRIENNALE
Ricerca binaria
Algoritmi su sequenze ordinate, 
proprietà degli intervalli, ricerca 
dicotomica iterativa e ricorsiva.

=== PAGINA 2 ===
Ricerca lineare
Quando abbiamo introdotto gli array, abbiamo visto che il modo 
più immediato per cercare un elemento consiste nello scandire 
la sequenza dall’inizio alla ﬁne, confrontando uno a uno i valori 
memorizzati.
Questo metodo prende il nome di ricerca lineare (linear search)
• Ad ogni passo l’algoritmo confronta la chiave cercata (key) 
con un elemento dell’array, procedendo in ordine crescente di 
indice, ﬁnché:
– trova il valore desiderato, oppure
– termina avendo esaminato tutti gli elementi senza successo
2

=== PAGINA 3 ===
Ricerca lineare
1.
#include <stddef.h>  // size_t
2.
#include <stdbool.h> // bool
3.
#include <assert.h>  // assert
4.
// ricercaLineare
5.
//  Cerca la prima occorrenza di key nell'array a di lunghezza aLen.
6.
//  Ritorna true se trovato (e scrive l'indice in *pos),
7.
//          false altrimenti (e imposta *pos al valore sentinella aLen).
8.
bool ricercaLineare(const size_t aLen, const int a[],
9.
                    const int key, size_t* pos)
10.
{
11.
    assert(pos != NULL && (aLen == 0 || a != NULL));
12.
    bool trovato = false; // ipotesi iniziale H0: non trovato
13.
    *pos = aLen;          // valore sentinella per “non trovato” 
14.
    for (size_t i = 0; i < aLen && !trovato; i++) {
15.
        if (a[i] == key) {
16.
            *pos = i;
17.
            trovato = true;
18.
        }
19.
    }
20.
    return trovato;
21.
}
3

=== PAGINA 4 ===
Ricerca lineare e efficienza
Ma quante iterazioni servono? Il numero di confronti dipende dalla 
posizione della chiave all’interno dell’array
4
Situazione
Descrizione
Nº iterazioni
Caso 
migliore
Il valore cercato è il primo elemento
1
Caso 
peggiore
Il valore cercato è l’ultimo elemento o non è presente
N
Caso 
medio
Il valore cercato si trova “in media” a metà dell’array 
(ipotesi di distribuzione uniforme)
N / 2
La ricerca lineare ha quindi costo proporzionale alla lunghezza 
dell’array. Ogni volta che raddoppiamo il numero di elementi, 
raddoppia anche il numero di passi medi.

=== PAGINA 5 ===
Ricerca su dati ordinati
Finora abbiamo considerato la ricerca in array generici, dove gli 
elementi possono trovarsi in qualunque ordine
• Senza un ordine, l’unica strategia possibile è la scansione 
completa
• Ma se l’array è ordinato, possiamo sfruttare proprietà più potenti
In un array ordinato in senso non decrescente:
a[0] ≤ a[1] ≤ a[2] ≤ … ≤ a[aLen-1]
vale sempre che:
• Se un elemento a[m] è minore della chiave cercata key, allora 
anche tutti gli elementi a sinistra di m sono minori di key
• Allo stesso modo, se a[m] è maggiore o uguale a key, anche tutti 
gli elementi a destra di m sono maggiori o uguali a key
5

=== PAGINA 6 ===
Ricerca su dati ordinati
Consideriamo l’array:
6
Usiamo un valore presente in a come chiave:  key=5
Prendiamo degli indici m e vediamo cosa possiamo dire sui dati ordinati
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)

=== PAGINA 7 ===
Ricerca su dati ordinati
Consideriamo l’array:
7
Usiamo un valore presente in a come chiave:  key=5
• m = 1 → a[1] = 3, cioè a[m] < key.
Tutti gli elementi in [0, m] sono troppo piccoli, key non si trova lì
m
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)

=== PAGINA 8 ===
Ricerca su dati ordinati
Consideriamo l’array:
8
Usiamo un valore presente in a come chiave:  key=5
• m = 4 → a[4] = 5, cioè a[m] ≥ key
Tutti gli elementi in [m+1, aLen) sono uguali o maggiori di key: quindi 
la prima occorrenza di key, se esiste, non può trovarsi dopo m.
m
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)

=== PAGINA 9 ===
Decisione su intervalli
Possiamo quindi dire che, per qualsiasi indice m:
• se a[m] < key 
⇒ allora tutti i valori con indice ≤ m sono < key 
⇒ la chiave, se esiste, è solo a destra di m
• se a[m] ≥ key 
⇒ allora tutti i valori con indice > m sono ≥ key 
⇒ la prima occorrenza chiave, se esiste, è m oppure a sinistra di m
Possiamo quindi ragionare su intervalli di indici, ed ogni scelta ci permette di 
tagliare una parte dell’intervallo
• Indipendentemente da come scegliamo m, la proprietà d’ordine consente 
sempre di escludere un intervallo (a sinistra o a destra), o di concludere
• Riducendo progressivamente l’intervallo arriviamo a una singola posizione di 
frontiera, che permetterà di decidere se key è presente.
9

=== PAGINA 10 ===
Ricerca binaria
Deﬁniamo l'algoritmo per la ricerca binaria (o dicotomica).
Obiettivo: Trovare, se esiste, l’indice della prima occorrenza di 
key in a. In caso di assenza, segnalare “non trovato”.
• Input: 
– array a ordinato non-decrescente, di lunghezza aLen
– valore key cercato in a
• Output:
– esito booleano della ricerca (trovato/non trovato)
– indice foundPos
• se trovato: foundPos è l’indice minimo i tale che a[i] == key
• se non trovato: foundPos==aLen   (valore sentinella)
10

=== PAGINA 11 ===
Definizione canonica
Diamo una deﬁnizione matematica del problema. 
Deﬁniamo un predicato d’ordine:   Q(i) ≡ (key ≤ a[i])
Monotonicità di Q: dato che a è non-decrescente, 
a[0] ≤ a[1] ≤ a[2] ≤ … ≤ a[aLen-1]
allora anche Q è non-decrescente, e passa da 0 ad 1 al più una volta. 
Chiamiamo k questo unico punto di discontinuità. Se k esiste, allora k è il 
più piccolo indice per cui vale key ≤ a[k].
11
a[0]
0
a[1]
1
a[2]
2
a[k-1]
k-1
a[k]
k
a[k+1]
k+1
a[aLen-1]
aLen-1
a =
(valori)
(indici)
⋯
⋯
Q(i) =
0
0
0
0
1
1
1
⋯
⋯
(predicato)
(key > a[i])
(key ≤ a[i])
punto di 
discontinuità k

=== PAGINA 12 ===
Definizione canonica
Punto di discontinuità k: se esiste, é un indice k ∈ [0, aLen) tale che:
k = min{i∈[0, aLen) | Q(i)=1} = min{i∈[0, aLen) | key≤a[i] }
Se k non esiste (cioè nessun a[i] è ≥ key), per convenzione assumiamo k = 
aLen (valore sentinella)
12
a[0]
0
a[1]
1
a[2]
2
a[k-1]
k-1
a[k]
k
a[k+1]
k+1
a[aLen-1]
aLen-1
a =
(valori)
(indici)
⋯
⋯
Q(i) =
0
0
0
0
1
1
1
⋯
⋯
(predicato)
(key > a[i])
(key ≤ a[i])
punto di 
discontinuità k

=== PAGINA 13 ===
Definizione canonica
Obiettivo algoritmico: trovare il punto di discontinuità k.
• Se k<aLen e a[k]=key ⇒ k è l’indice della prima occorrenza di key.
• Se k=aLen oppure a[k]>key ⇒ key non è presente.
(k rappresenta la posizione d’inserimento che mantiene l’ordine)
13
a[0]
0
a[1]
1
a[2]
2
a[k-1]
k-1
a[k]
k
a[k+1]
k+1
a[aLen-1]
aLen-1
a =
(valori)
(indici)
⋯
⋯
Q(i) =
0
0
0
0
1
1
1
⋯
⋯
(predicato)
(key > a[i])
(key ≤ a[i])
punto di 
discontinuità k

=== PAGINA 14 ===
Intervallo di ricerca
Deﬁniamo un intervallo di ricerca
[left, right)
con 0 ≤ left ≤ right ≤ aLen
inizialmente pari a [0, aLen).
Con k = min{ i | key≤a[i] } il punto di discontinuità, oppure k==aLen 
se tutti gli elementi sono minori di key, deﬁniamo la proprietà 
invariante di separazione che manteniamo durante tutta la ricerca:
left ≤ k ≤ right
cioè il punto di discontinuità rimane sempre compreso fra i due 
estremi dell’intervallo di ricerca.
• [left, right) rappresenta gli elementi ancora da esaminare;
• k è invece una posizione e può coincidere anche con right.
14

=== PAGINA 15 ===
Strategia di ricerca
Deﬁniamo quindi una strategia di ricerca: ridurre l’intervallo di 
ricerca preservando la proprietà invariante di separazione. 
Partendo da [left, right) = [0, aLen), riduciamo progressivamente 
l'intervallo, preservando:
left ≤ k ≤ right
continuiamo ﬁnché
left == right
a quel punto left == k == right: abbiamo determinato il punto di 
discontinuità.
15

=== PAGINA 16 ===
Completamento della ricerca
Quando abbiamo raggiunto left == k == right, abbiamo 
determinato il punto di discontinuità.
Possiamo procedere con una veriﬁca ﬁnale:
• se k < aLen possiamo veriﬁcare il valore di a[k]
– se a[k] == key allora a[k] è la prima occorrenza di key.
– Altrimenti key non è presente.
• se invece k == aLen, allora key non é presente.
16

=== PAGINA 17 ===
Invariante di ricerca su intervallo
Invariante di separazione: manteniamo due proprietà:
1. ∀ i < left: a[i] < key
quindi: a[i] < key ⇒ Q(i) = 0
2. ∀ i ≥ right: a[i] ≥ key
quindi: a[i] ≥ key ⇒ Q(i) = 1
Quindi 
1. tutti gli indici precedenti left sono sicuramente prima della frontiera
2. tutti gli indici da right in poi sono sicuramente alla frontiera o dopo 
di essa.
Da (1.) e (2.) segue che il punto di discontinuità k soddisfa sempre
left ≤ k ≤ right
Quando l’intervallo diventa vuoto (left == right) abbiamo 
necessariamente left==k==right.
17

=== PAGINA 18 ===
Ad ogni passo scegliamo il punto di mezzo dell’intervallo, 
possiamo procedere per dimezzamenti. 
Il punto di mezzo è determinato come:
che traduciamo* in linguaggio C come:
m = left + (right - left) / 2;
e sulla base di a[m] possiamo prendere delle decisioni, 
assicurandoci che preservino la validità della proprietà 
invariante di separazione.
Strategia di dimezzamento
18
* Ovviamente si può tradurre anche come: m = (left + right) / 2;  ma la formulazione 
suggerita non causa overﬂow intero se left e right sono molto grandi.

=== PAGINA 19 ===
Strategia di decisione dicotomica
Invarianti su [left, right):
1.∀ i < left: a[i] < key
2.∀ i ≥ right: a[i] ≥ key
Caso 1: a[m] < key → scarta metà a sinistra
• Decisione: left = m + 1
→ nuovo intervallo: [m + 1, right)
• Motivo: Se a[m] < key, allora tutti gli indici i ≤ m hanno a[i] ≤ a[m] 
< key (per l’ordine non decrescente). Quindi il punto di 
discontinuità k deve trovarsi strettamente a destra di m
• Invariante 1. preservato, invariante 2. non cambia
19

=== PAGINA 20 ===
Strategia di decisione dicotomica
Invarianti su [left, right):
1.∀ i < left: a[i] < key
2.∀ i ≥ right: a[i] ≥ key
Caso 2: a[m] ≥ key → scarta metà a destra
• Decisione: right = m
→ nuovo intervallo: [left, m)
• Motivo: Se a[m] ≥ key, allora tutti gli indici i ≥ m soddisfano a[i] ≥ 
a[m] ≥ key (per l’ordine non decrescente). 
Ne segue che k ≤ m e quindi right=m.
L'indice m non appartiene al nuovo intervallo di elementi [left,m), 
ma rimane una possibile posizione del punto di discontinuità, 
perché ora right==m.
• Invariante 1. non cambia, invariante 2. preservato
20

=== PAGINA 21 ===
Strategia di decisione dicotomica
21
intervallo: left ≤ k ≤ right
Caso 1: a[m] < key
left = m + 1
intervallo: m + 1 ≤ k ≤ right
Caso 2: a[m] ≥ key
right = m
intervallo: left ≤ k ≤ m
k = left = right
m = left + (right - left) / 2
intervallo ridotto, invariante left ≤ k ≤ right preservato.
se left < right
SI: ripeti
NO: termina

=== PAGINA 22 ===
22
1.
// Cerca la PRIMA occorrenza di key in a[0..aLen).
2.
// Ritorna true se trovata, scrive l'indice in *pos.
3.
// Ritorna false altrimenti, scrive aLen in *pos (sentinella).
4.
bool binarySearch(const size_t aLen, const int a[],
5.
                  const int key, size_t *pos)
6.
{
7.
    assert(pos != NULL && (aLen == 0 || a != NULL));
8.
    size_t left = 0, right = aLen;  // intervallo [left, right)
9.
    while (left < right) {
10.
        size_t m = left + (right - left) / 2;
11.
        if (a[m] < key) {
12.
            left  = m + 1;  // Caso (1.) conserva [m+1, right)
13.
        } else { // a[m] >= key
14.
            right = m;      // Caso (2.) conserva [left, m)
15.
        }
16.
    }
17.
    // left == right, quindi l’invariante implica left==k==right
18.
    if (left < aLen && a[left] == key) {
19.
        *pos = left;  // prima occorrenza
20.
    } else {
21.
        *pos = aLen;  // sentinella per "non trovato"
22.
    }
23.
    return (*pos != aLen);
24.
}

=== PAGINA 23 ===
Esempio 1: ricerca elemento esistente
Esempio: trovare la prima occorrenza di key=5 in a:
23
Passo
[left, right)
m = left + 
(right-left)/2
a[m]
Decisione
Nuovo 
intervallo
1
[0, 7)
3
5
a[m] ≥ key → right = m
[0, 3)
left
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
NON 
VALIDO
7
right
m

=== PAGINA 24 ===
Esempio 1: ricerca elemento esistente
Esempio: trovare la prima occorrenza di key=5 in a:
24
Passo
[left, right)
m = left + 
(right-left)/2
a[m]
Decisione
Nuovo 
intervallo
1
[0, 7)
3
5
a[m] ≥ key → right = m
[0, 3)
2
[0, 3)
1
3
a[m] < key → left = m+1
[2, 3)
left
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
NON 
VALIDO
7
right
m

=== PAGINA 25 ===
Esempio 1: ricerca elemento esistente
Esempio: trovare la prima occorrenza di key=5 in a:
25
Passo
[left, right)
m = left + 
(right-left)/2
a[m]
Decisione
Nuovo 
intervallo
1
[0, 7)
3
5
a[m] ≥ key → right = m
[0, 3)
3
[2, 3)
2
5
a[m] ≥ key → right = m
[2, 2) vuoto
2
[0, 3)
1
3
a[m] < key → left = m+1
[2, 3)
left
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
NON 
VALIDO
7
right
m

=== PAGINA 26 ===
Esempio 1: ricerca elemento esistente
Esempio: trovare la prima occorrenza di key=5 in a:
26
Passo
[left, right)
m = left + 
(right-left)/2
a[m]
Decisione
Nuovo 
intervallo
1
[0, 7)
3
5
a[m] ≥ key → right = m
[0, 3)
Veriﬁca ﬁnale: left < aLen e a[left] == 5  ⇒  trovato alla posizione 2
3
[2, 3)
2
5
a[m] ≥ key → right = m
[2, 2) vuoto
2
[0, 3)
1
3
a[m] < key → left = m+1
[2, 3)
left==k==right
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
NON 
VALIDO
7
punto di discontinuità k

=== PAGINA 27 ===
Esempio 2: ricerca elemento assente
Esempio: trovare la prima occorrenza di key=6 in a:
27
left
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
NON 
VALIDO
7
right
m
Passo
[left, right)
m = left + 
(right-left)/2
a[m]
Decisione
Nuovo 
intervallo
1
[0, 7)
3
5
a[m] < key → left = m+1
[4, 7)

=== PAGINA 28 ===
Esempio 2: ricerca elemento assente
Esempio: trovare la prima occorrenza di key=6 in a:
28
left
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
NON 
VALIDO
7
right
m
Passo
[left, right)
m = left + 
(right-left)/2
a[m]
Decisione
Nuovo 
intervallo
1
[0, 7)
3
5
a[m] < key → left = m+1
[4, 7)
2
[4, 7)
5
7
a[m] ≥ key → right = m
[4, 5)

=== PAGINA 29 ===
Esempio 2: ricerca elemento assente
Esempio: trovare la prima occorrenza di key=6 in a:
29
left
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
NON 
VALIDO
7
right
m
Passo
[left, right)
m = left + 
(right-left)/2
a[m]
Decisione
Nuovo 
intervallo
1
[0, 7)
3
5
a[m] < key → left = m+1
[4, 7)
3
[4, 5)
4
5
a[m] < key → left = m+1
[5, 5) vuoto
2
[4, 7)
5
7
a[m] ≥ key → right = m
[4, 5)

=== PAGINA 30 ===
Esempio 2: ricerca elemento assente
Esempio: trovare la prima occorrenza di key=6 in a:
30
Passo
[left, right)
m = left + 
(right-left)/2
a[m]
Decisione
Nuovo 
intervallo
1
[0, 7)
3
5
a[m] < key → left = m+1
[4, 7)
Veriﬁca ﬁnale: left < aLen ma a[left] != 6  ⇒  non trovato.
3
[4, 5)
4
5
a[m] < key → left = m+1
[5, 5) vuoto
2
[4, 7)
5
7
a[m] ≥ key → right = m
[4, 5)
left==k==right
1
0
3
1
5
2
5
3
5
4
7
5
9
6
a =
(valori)
(indici)
NON 
VALIDO
7
punto di discontinuità k

=== PAGINA 31 ===
Ricerca binaria e efficienza
Ma quante iterazioni servono? 
• Iniziamo con l’intervallo [0, aLen) di lunghezza aLen
• Ogni confronto con l’elemento mediano esclude (circa) la metà 
dell’intervallo (dimezzamento)
• Quindi la lunghezza dell’intervallo procede come
aLen,  aLen/2,  aLen/4,  aLen/8, …
Quanti dimezzamenti posso fare?
• Equivale a cercare un valore e tale che 2e ≥ aLen.
• Da cui:    e ≈ log2 aLen
31

=== PAGINA 32 ===
Ricerca binaria e efficienza
Ma quante iterazioni servono? Il numero di confronti dipende dal 
numero di dimezzamenti dell’intervallo
32
Situazione
Descrizione
Nº iterazioni
Caso 
medio
Numero di dimezzamenti dell’intervallo prima di 
raggiungere l’intervallo vuoto.
log2(aLen)
La ricerca binaria ha quindi costo logaritmico rispetto alla 
lunghezza dell’array. Ogni volta che raddoppiamo il numero di 
elementi, il numero di passi medi aumenta solo di 1.
Esempio: aLen = 1˙000˙000
• Ricerca lineare: in media 1˙000˙000/2 = 500˙000 passi
• Ricerca binaria: log2(aLen) ≈ 20 passi

=== PAGINA 33 ===
Ricerca binaria ricorsiva
La ricerca binaria si presta bene alla scrittura ricorsiva
• Caso base: l’intervallo [left, right) è vuoto (left==right).
Poiché l'invariante garantisce left ≤ k ≤ right, segue 
left==k== right: abbiamo determinato il punto di 
discontinuità.
• Passo induttivo: scegliamo il punto medio m:
m = left + (right - left) / 2 
e riduciamo a uno dei due sotto-intervalli:
– se a[m] < key ⇒ ricorri su [m+1, right)
– se a[m] >= key ⇒ ricorri su [left, m)
33

=== PAGINA 34 ===
Ricerca binaria ricorsiva
#include <stdio.h>
#include <stddef.h>   // size_t
#include <stdbool.h>  // bool
#include <assert.h>   // assert
// lowerBoundR ritorna il punto di discontinuità k
//   cioè l'indice minimo k con a[k] >= key;
//   se tutti < key, ritorna aLen.
//   Precondizione: a è ordinato non-decrescente.
size_t lowerBoundR(const int a[], const size_t left, const size_t right, const int key) {
    if (left == right) {
        return left; // caso base: intervallo vuoto [left, left)
    }
    size_t m = left + (right - left) / 2;
    if (a[m] < key) {
        return lowerBoundR(a, m + 1, right, key); // Caso (1.) conserva [m+1, right)
    } else { // a[m] >= key
        return lowerBoundR(a, left, m, key);      // Caso (2.) conserva [left, m)
    }
}
34
Continua

=== PAGINA 35 ===
Ricerca binaria ricorsiva
// binarySearch (involucro)
// esito booleano + sentinella se assente.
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
35
Continua

=== PAGINA 36 ===
Ricerca binaria ricorsiva - Test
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
36
