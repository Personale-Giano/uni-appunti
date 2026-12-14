<!-- fonte: Lab10 - Ricorsione (parte 2).pdf -->
=== PAGINA 1 ===
A.A. 2026/27
Programmazione I
Laboratorio
DIPARTIMENTO DI 
INFORMATICA
 
CORSO DI LAUREA 
TRIENNALE
Ricorsione (parte 2)
Lezione nº 10
=== PAGINA 2 ===
Ricorsione su array
Consideriamo questi approcci:
1. Ricorsione con indici su intervalli semiaperti [Lab09]:
a. Intervallo [0, len) fisso
b. Cambia l’indice della ricorsione: i ∈ [0, len)
2. Ricorsione con intervalli semiaperti generali:
a. Intervallo [left, right) variabile
b. La ricorsione restringe l’intervallo (da sinistra o da destra)
3. Ricerca dicotomica:
a. Intervallo [left, right) variabile
b. La ricorsione dimezza l’intervallo.
2
=== PAGINA 3 ===
3
Ricorsione su array
=== PAGINA 4 ===
Es1: ricorsione su array
Aprire il file ricorsioni.c fornito nel codice iniziale, leggere il 
contenuto ed infine implementare le funzioni ricorsive 
dichiarate, seguendo la specifica.
4
=== PAGINA 5 ===
Ricorsione su coppie di array
Siano a[] e b[] due array di lunghezza indipendente.
Diamo una formulazione ricorsiva per risolvere un problema 
che opera sulle coppie di elementi di a[] e b[] nelle medesime 
posizioni, con due criteri:
• fino alla lunghezza minima (tutte le coppie sono definite)
• fino alla lunghezza massima (le coppie sono definite sino 
a min(aLen, bLen), dopodichè si usano gli elementi singoli 
rimasti.  
5
a[]:
NON VALIDO
aLen
NON VALIDO
bLen
b[]:
i
=== PAGINA 6 ===
Modelli di ricorsione su coppie di array di 
lunghezza indipendente
Ricorsione fino alla lunghezza minima.
•
Tutte le coppie (a[i], b[i]) sono definite
6
retType fnR(const size_t minLen, 
const int a[], const int b[], 
const size_t i) 
{ 
 
if (i >= minLen)
 
  return valbase; // caso base
 
else
 
  return E(a[i], b[i], fnR(minLen, a, b, i+1));
}
// involucro
retType fn(const size_t aLen, const int a[],
           const size_t bLen, const int b[]) 
{
 
size_t minLen = aLen<bLen ? aLen : bLen;
 
return fnR(minLen, a, b, 0)
}
=== PAGINA 7 ===
Modelli di ricorsione su coppie di array di 
lunghezza indipendente
Ricorsione fino alla lunghezza massima.
•
Le coppie (a[i], b[i]) sono definite solo fino alla lunghezza minima dei due 
array a[] e b[]
•
Oltrepassata la lunghezza minima, solo uno dei due array è definito.
7
retType fnR(const size_t aLen, const int a[], 
            const size_t bLen, const int b[], const size_t i) { 
 
if (i >= aLen && i >= bLen)
 
 
return valbase; // caso base
 
else { 
if (i >= bLen) 
 
// a[i] esistente, b[] terminato
 
      return E(a[i], fnR(aLen, a, bLen, b, i+1));
 
   else if (i >= aLen) // b[i] esistente, a[] terminato
 
      return E(b[i], fnR(aLen, a, bLen, b, i+1));
 
   else 
 
// coppia a[i] e b[i] esistente
 
      return E(a[i], b[i], fnR(aLen, a, bLen, b, i+1));
}
}
retType fn(const size_t aLen, const int a[],
           const size_t bLen, const int b[]) { // involucro
 
return fnR(aLen, a, bLen, b, 0)
}
=== PAGINA 8 ===
Es2: ricorsione con coppie di array
Aprire il file coppieR.c fornito nel codice iniziale, leggere il 
contenuto ed infine implementare le funzioni ricorsive 
dichiarate, seguendo la specifica.
8
=== PAGINA 9 ===
9
Ricorsione e ricerca dicotomiche
=== PAGINA 10 ===
Ricerca dicotomica
10
Ricerca dicotomica:
Procede per dimezzamenti dell’intervallo degli indici. Ad 
ogni dimezzamento, si considera solo uno dei due intervalli 
in funzione di un criterio. Assume che la sequenza sia 
ordinata.
Caso base: abbiamo raggiunto il valore cercato (se esiste)
=== PAGINA 11 ===
Es3: Ricerca binaria
11
Sulla pagina Moodle trovate un esercizio con nome
Completate il programma.
NOTA: l’input (l’array a[]) non viene visualizzato perché può 
essere molto grande…
Lab10-Es1 Ricerca binaria
=== PAGINA 12 ===
Es4: Somma di due
12
Sulla pagina Moodle trovate un esercizio con nome
Completate il programma.
Esempio. Dato l’array ordinato:
a[] = {4, 8, 15, 16, 23, 42}
●esiste una coppia di elementi che somma a 31 = 8+23  
(trova_coppia ritorna true, assegnando *pIndex1=1 e *pIndex2=4)
●non esiste una coppia di elementi che somma a 40
(trova_coppia ritorna false)
Lab10-Es2 Somma di due
=== PAGINA 13 ===
Ricorsione aritmetica dicotomica:
approssimazione della radice quadrata
Si consideri un numero reale non negativo n, ed un intervallo 
semiaperto [left, right) con valore iniziale sufficientemente ampio. 
Sia mid il punto medio dell’intervallo. Trattiamo mid come una 
approssimazione di sqrt(n). Si consideri la seguente strategia:
•
se mid2 > n 
 
allora sqrt(n) ∈ [left, mid)
•
se mid2 ≤ n 
 
allora sqrt(n) ∈ [mid, right)
13
Procedere per dimezzamenti successivi dell’intervallo, finchè la 
dimensione dell’intervallo non è minore di un valore ε piccolo. Usare 
quindi il valore mid finale come approssimazione di sqrt(n).
sqrt(n)
n
0
=== PAGINA 14 ===
Es5: Radice quadrata
14
Implementare la ricerca della radice di n per dimezzamenti
dicotomici partendo dal file sqrtR.c fornito nel codice
iniziale.
=== PAGINA 15 ===
15
Ricorsione su matrici
=== PAGINA 16 ===
Es6: Esercizi di ricorsione su matrici
Una matrice é un array bidimensionale. 
Molti problemi su matrici si possono agevolmente risolvere 
in forma ricorsiva seguendo questo approccio:
• una prima funzione ricorsiva opera sulle righe i;
• una seconda funzione ricorsiva viene chiamata per 
ciascuna riga i, e opera su tutti gli elementi di tale riga.
Aprire il file matriciR.c fornito nel codice iniziale, leggere il 
contenuto ed infine implementare le funzioni ricorsive 
dichiarate, seguendo la specifica.
16
=== PAGINA 17 ===
17
Ricorsione non lineare
=== PAGINA 18 ===
Es7 e 8: Ricorsione non lineare
La maggior parte dei casi di ricorsione che abbiamo visto 
formano catene lineari, ma ci sono casi interessanti che non 
sono di questa classe.
• Aprire il file fibonacci_vis.c fornito nel codice iniziale, 
leggere il contenuto e provarlo (il programma è già 
completo).
• Aprire il file permutazioni.c fornito nel codice iniziale, 
leggere il contenuto e provarlo (il programma è già 
completo).
DOMANDE: 
–
perché funziona? → capire il principio.
–
come si può riscrivere in forma non ricorsiva?
(nota: è molto difficile)
–
data una stringa di lunghezza L, quante chiamate ricorsive 
vengono effettuate?
18
