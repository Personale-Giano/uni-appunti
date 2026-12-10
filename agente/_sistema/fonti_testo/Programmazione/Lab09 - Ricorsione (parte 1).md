<!-- fonte: Lab09 - Ricorsione (parte 1).pdf -->
=== PAGINA 1 ===
A.A. 2026/27
Programmazione I
Laboratorio
DIPARTIMENTO DI 
INFORMATICA
CORSO DI LAUREA 
TRIENNALE
Ricorsione (parte 1)
Lezione nº 9

=== PAGINA 2 ===
La ricorsione
“Fai il meno possibile e delega il resto, fino a ridurlo all’ovvio”
• Una funzione ricorsiva è una funzione che, per risolvere un 
problema, chiama se stessa (direttamente o indirettamente)
• L’idea è semplice: invece di risolvere subito il problema nella 
sua interezza, lo si riduce a uno più piccolo e simile, fino ad 
arrivare a un caso così semplice da poter essere risolto 
direttamente (caso base)
• Esempio intuitivo: Per calcolare il fattoriale n! di un numero n, 
possiamo scrivere: 
n! = n × (n-1)!  
finché si arriva a 
0! = 1, che è il caso base.
2

=== PAGINA 3 ===
Elementi fondamentali di una funzione ricorsiva
3
1. Caso base (o condizione di arresto).
a. È la condizione che permette di fermare la catena delle 
chiamate
b. Tipicamente immediato da risolvere, la soluzione prodotta è 
detta soluzione semplice (es: somma array vuoto →0, 
fattoriale di 0 →1)

=== PAGINA 4 ===
Elementi fondamentali di una funzione ricorsiva
4
1. Caso base (o condizione di arresto).
a. È la condizione che permette di fermare la catena delle 
chiamate
b. Tipicamente immediato da risolvere, la soluzione prodotta è 
detta soluzione semplice (es: somma array vuoto →0, 
fattoriale di 0 →1)
2. Passo induttivo (o passo ricorsivo). Comprende due fasi:
a. Fase di riduzione: il problema viene diviso in due parti:
i.
una porzione minima che la funzione risolve subito
ii. il resto del problema, che viene affidato a una nuova 
chiamata ricorsiva
b. Fase di combinazione: la funzione unisce la soluzione della 
porzione minima con il risultato del resto del problema
risolto ricorsivamente, costruendo così la soluzione 
complessiva

=== PAGINA 5 ===
Quantificazione universale ricorsiva
Sia Cond un criterio booleano. Diamo una formulazione 
ricorsiva che risponde a questa domanda:
Tutti i numeri/elementi della sequenza 
soddisfano una condizione Cond?
5
Ricorsione crescente: 
Ricorsione decrescente: 
fnR(0) = true
fnR(n) = Cond(n) && fnR(n–1)
n==0
n > 0
fnR(n) =
fnR(nmax) = true
fnR(n) = Cond(n) && fnR(n+1)
n==nmax
n < nmax
fnR(n) =
cortocircuitazione 
degli operatori logici

=== PAGINA 6 ===
Quantificazione esistenziale ricorsiva
Sia Cond un criterio booleano. Diamo una formulazione 
ricorsiva che risponde a questa domanda:
Esiste almeno un numero/elemento della sequenza 
che soddisfa una condizione Cond?
6
Ricorsione crescente: 
Ricorsione decrescente: 
fnR(0) = false
fnR(n) = Cond(n) | | fnR(n–1)
n==0
n > 0
fnR(n) =
fnR(nmax) = false
fnR(n) = Cond(n) | | fnR(n+1)
n==nmax
n < nmax
fnR(n) =
Anche in questo caso sfruttiamo la cortocircuitazione degli operatori logici.

=== PAGINA 7 ===
1. Ricorsione aritmetica
2.Ricorsione su dati: stringhe e array
7

=== PAGINA 8 ===
Funzioni matematiche ricorsive sui naturali
• Parliamo di ricorsione aritmetica quando ci riferiamo a 
funzioni matematiche ricorsive.
• Una funzione matematica è detta ricorsiva quando la 
sua definizione è espressa in termini di se stessa.
8
• La ricorsione aritmetica è tipicamente decrescente:
–
si parte da un valore iniziale n == nmax
–
ogni passo della ricorsione decrementa n
–
il caso base è (in genere) lo 0.

=== PAGINA 9 ===
Ricorsione (decrescente) aritmetica
Sia nmax ∈ℕun numero naturale.
Ricorsione decrescente: indice n decrescente
•
Caso base: n == 0
⇒valore base
•
Passo induttivo: n > 0
⇒Ricorsione con n – 1
•
Involucro: iniziamo con n == nmax
9
fnR(n) =
L’operazione E combina il valore calcolato al passo n con il risultato 
della ricorsione per n–1.
fnR(0) = valbase
fnR(n) = E(n, fnR(n–1))
n==0
n > 0
fnR(nmax)
involucro
fnR(0)
caso base
fnR(n) = E(n, fnR(n–1))
passo induttivo
0
1
2
3
4
5
6
7
8
9
nma
x
Numeri:
∈ℕo ℤ
catena lineare delle 
chiamate ricorsive

=== PAGINA 10 ===
Passo induttivo della ricorsione decrescente 
aritmetica
10
n
fnR(n, arginv)
n–1
n+1
Prologo su n
Epilogo su n
fnR(n–1, arginv)
chiamata ricorsiva
restituisce risultato a
fnR(n+1, arginv)
L’epilogo dispone del valore ritornato da fnR(n–1, arginv).
Quando l’epilogo esegue, la ricorsione è già arrivata fino al caso 
base, e sta “tornando indietro”.
arginv = parametri invarianti
ottieni risultato da
fnR(n–1, arginv)
0
⋯
⋯
ninit

=== PAGINA 11 ===
Es1: Ricorsione aritmetica
Aprire il file aritmeticaR.c fornito nel codice iniziale, leggere 
il contenuto ed infine implementare le funzioni ricorsive 
dichiarate, seguendo la specifica.
SUGGERIMENTO: identificate prima il caso base e il passo 
induttivo. Per la prima funzione (mcd_euclideR) le formule 
per il caso base ed il passo induttivo sono già fornite come 
esempio.
11

=== PAGINA 12 ===
1. Ricorsione aritmetica
2.Ricorsione su dati: stringhe e array
12

=== PAGINA 13 ===
Ricorsione su stringhe
13

=== PAGINA 14 ===
Ricorsione (crescente) su stringhe
Le funzioni che adoperano l’aritmetica dei puntatori su stringhe 
si prestano in modo naturale ad essere trattate con la 
ricorsione crescente.
14
Consideriamo una funzione ricorsiva con argomento:
fnR(const char* pStr)
Abbiamo i seguenti casi:
• Caso base: 
– *pStr==‘\0’
(raggiunto il terminatore)
• Passo induttivo:  
–
leggiamo il valore:  *pStr
(dereferenziamento)
–
ricorsione su:  pStr+1
(avanzamento puntatore)
• Inizio: pStr punta al primo carattere della stringa.

=== PAGINA 15 ===
15
‘B’
‘e’
‘n’
‘v’
‘e’
‘n’
‘u’
‘t’
‘o’
‘\0’
pStrinit
Caratteri:
fnR(pStrinit)
involucro
fnR(pStr)
*pStr==‘\0’
caso base
fnR(pStr) = E(*pStr, fnR(pStr+1))
*pStr != ‘\0’
passo induttivo
Ricorsione (crescente) su stringhe
Sia pStrinit un puntatore ad una stringa.
Ricorsione crescente: puntatore pStr crescente
• Caso base: *pStr == ‘\0’
⇒valore base
• Passo induttivo: *pStr != ‘\0’
⇒Ricorsione con pStr + 1
• Involucro: non serve (iniziamo direttamente con pStrinit)

=== PAGINA 16 ===
Es2: Ricorsione su stringhe
Aprire il file base_stringheR.c fornito nel codice iniziale, 
leggere il contenuto ed infine implementare le funzioni 
ricorsive dichiarate, seguendo la specifica.
• Per la stampa delle stringhe (normale/capovolta), 
ragionare sull’ordine delle operazioni di stampa e di 
chiamata ricorsiva.
• Per la funzione di test di uguaglianza, riflettere sui due 
casi:
–
confrontare carattere per carattere delle due stringhe
–
qual è il caso base?
16

=== PAGINA 17 ===
Es3: Ricorsione su stringhe
Aprire il file stringheR.c fornito nel codice iniziale, leggere il 
contenuto ed infine implementare le funzioni ricorsive 
dichiarate, seguendo la specifica.
17

=== PAGINA 18 ===
Es4: Delezione basi
In genetica una delezione di basi è la perdita di una o più 
basi azotate (A,T,C,G) in una sequenza di DNA.
ATTACGGTCATAGGCGATGGAC
ATTACG–AGGCGATGGAC
[delezione di GTCAT]
Sulla pagina Moodle trovate un esercizio con nome
Completate il programma.
18
Lab09-Es1 Delezione basi
NOTA: tutte le funzioni richieste devono essere 
ricorsive. Non potete scrivere cicli for/while.

=== PAGINA 19 ===
Ricorsione su array
19

=== PAGINA 20 ===
Ricorsione (crescente) su array 
Consideriamo un intervallo semiaperto di indici
i ∈[0, len)
Ricorsione crescente: indice i crescente
• Caso base: i ≥ len ⇒valore base o su array vuoto
• Passo induttivo: uso a[ i ]
⇒Ricorsione con i + 1
• Involucro: iniziamo con i == 0
20
a[0]
a[1]
a[2]
0
1
2
a[3]
a[4]
3
4
a[5]
a[6]
5
6
a[7]
a[8]
7
8
a[9]
NON 
VALIDO
9
len
Elementi:
Indici:
fnR(0)
involucro
fnR(len)
caso base
fnR(i) = E(i, fnR(i+1))
passo induttivo

=== PAGINA 21 ===
Modello di ricorsione crescente su array
21
retType fnR(const size_t aLen, const int a[], const size_t i) 
{ 
if (i == aLen)
return valbase; // caso base
else
return E(a[i], fnR(aLen, a, i+1));
}
retType fn(const size_t aLen, const int a[]) { // involucro
return fnR(aLen, a, 0);
} 

=== PAGINA 22 ===
Es5 ed Es6: Ricorsione su array
Aprire il file base_arrayR.c fornito nel codice iniziale, 
leggere il contenuto ed infine implementare le funzioni 
ricorsive dichiarate, seguendo la specifica.
In seguito implementare gli esercizi nel file arrayR.c fornito 
nel codice iniziale.
22

=== PAGINA 23 ===
Es7: Sottoinsiemi di array
Sulla pagina Moodle trovate un esercizio con nome
Completate il programma.
23
Lab09-Es2 Sottoinsieme ricorsivo

=== PAGINA 24 ===
Es8: Slalom sciistico
24
Lab09-Es3 Slalom sciistico
Uno sciatore affronta una discesa di 
lunghezza c. Per ogni unità di c, può 
decidere se scendere a destra (spost-
andosi orizzontalmente di a metri) o a 
sinistra (spostandosi di b metri).
Partendo dalla posizione orizzontale 0, determinare le combinazioni di x
discese a destra ed y a sinistra per raggiungere una posizione finale d
compresa tra d1 e d2, che rappresentano i limiti delle porte del traguardo.
Formulare il problema con l'algoritmo di Euclide esteso per risolvere:
A. a·x + b·y = d
B. x + y = c
C. x ≥ 0,  y ≥ 0,  d ∊[d1, d2)
La [A.] può essere risolta 
riconducendola all’identità di 
Bézout. Usare le slide 
aggiuntive su Euclide esteso.
