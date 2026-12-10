<!-- fonte: 12A_correttezza.pdf -->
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
Correttezza
Il programma come traduzione di un 
ragionamento, il ruolo delle asserzioni

=== PAGINA 2 ===
Correttezza
Un programma può funzionare in apparenza, ma essere sbagliato
• Stampa risultati plausibili ma errati
• Passa i test, ma fallisce in un caso limite
• Si comporta “quasi” come previsto: ma “quasi” non basta
L’obiettivo della programmazione è tradurre un ragionamento in 
forma eseguibile, non è scrivere codice e passare qualche test
“Program testing can be used to show the presence of bugs, 
but never to show their absence”
-Dijkstra (1970), Notes On Structured Programming (EWD249)
2

=== PAGINA 3 ===
Correttezza
La correttezza è ciò che collega il livello del codice (operativo) con il 
livello del pensiero algoritmico (intenzionale):
• Il codice dice come qualcosa avviene
• Le condizioni, invarianti e speciﬁche dicono perché è corretto
La correttezza risponde a queste domande: esplicitare il 
ragionamento e le sue assunzioni, che non sono presenti nel codice 
operativo.
correttezza = speciﬁca rispettata
Un programma è corretto se rispetta le speciﬁche per tutti gli input 
ammissibili: quando le condizioni iniziali sono valide, il risultato 
ﬁnale è quello previsto
3

=== PAGINA 4 ===
Dalla teoria degli invarianti al codice in C
• Seguiamo la teoria degli invarianti, che consiste nel 
descrivere formalmente ciò che deve restare vero durante 
l’esecuzione di un algoritmo
• La teoria degli invarianti è il ponte tra il ragionamento logico 
e il comportamento operativo del programma
Iniziamo con una metodologia per il linguaggio C e con degli 
esempi puntuali, per poi derivare una forma generale per i 
programmi.
4

=== PAGINA 5 ===
Dalla teoria degli invarianti al codice in C
“How can one check a large routine in the sense of making sure that it’s 
right? In order that the man who checks may not have too difﬁcult a task, the 
programmer should make a number of deﬁnite assertions which can be 
checked individually, and from which the correctness of the whole program 
easily follows."
- Alan Turing, "Checking a Large Routine", Cambridge, 1950
In C non abbiamo un linguaggio logico formale integrato, ma possiamo 
esprimere e controllare le condizioni con le asserzioni (la funzione assert())
• Le asserzioni sono come trappole logiche: “scattano” quando accade 
qualcosa di inaspettato o contrario alla speciﬁca
• Servono a individuare ipotesi violate o stati impossibili
Questo approccio è noto come assertion-directed programming (Antony 
Hoare, Robert Floyd, Edsger Dijkstra).
5

=== PAGINA 6 ===
Cosa esplicitare con assert() e con gli invarianti
Usiamo quindi le assert per descrivere condizioni vere. Distinguiamo:
• Le condizioni iniziali (precondizioni). Prima di iniziare, veriﬁcare che 
gli argomenti e i dati siano coerenti con le ipotesi dell’algoritmo
• Il comportamento intermedio. Durante l’esecuzione, controllare che 
le relazioni tra variabili e gli stati intermedi restino coerenti
• Il risultato ﬁnale (postcondizione). Dopo il ciclo o la funzione, 
veriﬁcare che l’obiettivo dichiarato sia raggiunto
In C scriviamo:   assert(condizione); 
(deﬁnita in <assert.h>)
In un’esecuzione legittima, tutte le asserzioni devono risultare vere. 
Il loro fallimento indica la violazione di una precondizione, di un invariante 
o di una postcondizione, cioè rivelano un errore logico nel programma.
6

=== PAGINA 7 ===
Notazione logica estesa
• Adottiamo una notazione logica estesa⁕ per esprimere in 
modo chiaro e compatto le condizioni logiche su cui si 
basa la correttezza del programma
• Queste espressioni in notazione logica estesa non sono 
sintassi C ma possono sempre essere tradotte in un 
codice C equivalente (più lungo e meno pratico)
7
⁕ notazione molto simile a quella che avete visto in Fondamenti di informatica

=== PAGINA 8 ===
Notazione logica estesa
8
Simbolo
Nome / uso
Signiﬁcato intuitivo
∀
quantiﬁcatore universale
“per ogni elemento di un insieme”
∃
quantiﬁcatore esistenziale
“esiste almeno un elemento che…”
→
implicazione logica
“se ... allora ...”
↔
bi-implicazione logica
(a → b) ∧ (b → a)
¬ o !
negazione
“non è vero che…”
∧ / ∨
congiunzione / disgiunzione
“e” / “oppure”,  and / or,  && / ||
[a,b)
intervallo semiaperto
include a, esclude b (cioè da a a b-1)
Σ
sommatoria
“somma degli elementi di un insieme”

=== PAGINA 9 ===
Leggere la notazione logica estesa
9
Forma generale delle formule aggregative su sequenze o insiemi
operatore variabile ∈ dominio : espressione
Consideriamo due classi di operatori:
• quantiﬁcatori logici (∀, ∃) per esprimere proprietà booleane
• operatori di riduzione (Σ, Π, max, min) per valori numerici
Esempi:
• ∀ j ∈ [0,aLen) : a[j] ≥ 0
“vero se tutti gli elementi dell’array sono non-negativi”
• ∃ j ∈ [0,n) : a[j] == key
“vero se esiste un elemento = key nell’intervallo”
• Σ j ∈ [0,n) : a[j]
“somma degli elementi di a[] ﬁno ad n (escluso)”

=== PAGINA 10 ===
Leggere la notazione logica estesa
10
Vediamo come leggere ed interpretare espressioni in questa 
notazione logica estesa
• ∀ j ∈ [0,i) : P(j)
– “per ogni indice j nell’intervallo [0,i), la proprietà P(j) è vera”
– es: “tutti gli elementi già visti soddisfano P”
• ∃ j ∈ [0,aLen) : (a[j] == key)
– “esiste almeno un indice j nell’intervallo [0,aLen) tale che a[j] è 
uguale a key”
– es: “c’è almeno un elemento uguale a key in tutto l’array”
• (aLen == 0) → sum == (Σ j ∈ [0,aLen) : a[j]) == 0
– “se l’array è vuoto allora la variabile sum, che rappresenta la 
sommatoria dell’array, assume il valore neutro 0

=== PAGINA 11 ===
Notazione logica estesa e C
• La notazione logica estesa è il linguaggio naturale per 
esprimere proprietà sugli array, gli invarianti di ciclo e le 
postcondizioni.
• Questa notazione permette di scrivere in una sola riga ciò che 
in C richiederebbe un ciclo. 
Vediamo un esempio.
• Formula logica (livello di speciﬁca):
∀ j ∈ [0, aLen) : a[j]≥0
“Tutti gli elementi dell’array a devono essere non negativi.”
11

=== PAGINA 12 ===
Notazione logica estesa e C
Scriviamo in pseudo-C esteso:
1.
void funzioneSuArrayNonNegativo(size_t aLen, const int a[]) {
2.
    assert(∀ j∈[0,aLen) : a[j] >= 0);
3.
    // ... resto dell’algoritmo ...
4.
}
che equivale in C standard a questo codice:
1.
// Funzione di supporto che realizza  ∀ j∈[0,aLen) : a[j] >= 0
2.
bool allNonNegative(size_t aLen, const int a[]) {
3.
    bool allNonNeg = true; // H0: assumo inizialmente che siano tutti >= 0
4.
    for (size_t j = 0; j < aLen && allNonNeg; j++) {
5.
        if (a[j] < 0)
6.
            allNonNeg = false; // controesempio trovato
7.
    }
8.
    return allNonNeg;
9.
}
10.
void funzioneSuArrayNonNegativo(size_t aLen, const int a[]) {
11.
    assert(allNonNegative(aLen, a));  // ∀ j∈[0,aLen) : a[j] >= 0
12.
    // ... resto dell’algoritmo ...
13.
}
12
Assert estesa
(pseudo-C)
Assert regolare
(C standard)

=== PAGINA 13 ===
Elementi di correttezza 
con le asserzioni
Esprimere precondizioni, invarianti e 
postcondizioni usando la notazione 
logica estesa
13

=== PAGINA 14 ===
Categorie di condizioni logiche
Abbiamo precedentemente introdotto tre categorie fondamentali di 
condizioni che servono a descrivere il comportamento corretto di un 
programma
• Precondizione: vale prima dell’esecuzione:
– garantisce che gli argomenti e lo stato iniziale siano validi
• Invariante: vale durante l’esecuzione, a ogni iterazione:
– mantiene la coerenza logica del ragionamento nel tempo
• Postcondizione: vale dopo l’esecuzione:
– descrive il risultato atteso se tutto è andato come previsto
Analizziamo ciascuna categoria, per vedere a cosa serve, come si 
scrive e quali forme tipiche assume negli algoritmi reali
14

=== PAGINA 15 ===
Precondizioni
Le precondizioni descrivono ciò che deve essere vero all’inizio di 
funzione afﬁnché il suo comportamento sia ben deﬁnito e corretto.
• Sono l’equivalente di un contratto: la funzione è scritta 
assumendo che le precondizioni siano rispettate.
• Se una precondizione è violata, il programma non ha senso 
logico: non esiste alcuna garanzia sul risultato.
15
Esempio: puntatore valido
1.
void stampaArray(size_t aLen, const int a[]) {
2.
    assert(aLen == 0 || a != NULL);
3.
    ...
4.
}
• Signiﬁcato: “L’array è valido, cioè é accessibile nell’intervallo [0, aLen). 
In altre parole, la funzione accetta un array con 0 elementi, ma se la 
lunghezza è > 0, il puntatore a[] deve essere non nullo”

=== PAGINA 16 ===
Precondizioni per stampaArray
Analisi delle precondizioni di stampaArray:
16
1.
void stampaArray(size_t aLen, const int a[]) {
2.
    assert(...);
3.
    // stampa gli elementi dell'array a[] sulla stesa riga
4.
    for (size_t i = 0; i < aLen; i++) {
5.
        printf("%d ", a[i]);
6.
    }
7.
    // concludi stampando un ritorno a capo
8.
    printf("\n");
9.
}
• La funzione stampaArray esegue una scansione lineare di a, accedendo agli 
elementi nell’intervallo [0, aLen)
• Nel caso limite aLen==0 (stampa dell’array vuoto), la funzione non accede 
mai ad alcun elemento di a, quindi a potrebbe anche essere NULL
• Riassumendo: se aLen>0 allora a deve essere != NULL ed accessibile; se 
invece aLen==0 allora a può anche essere NULL
• Precondizione su a/aLen è quindi:      assert(aLen == 0 || a != NULL);

=== PAGINA 17 ===
Precondizioni
17
Esempio: intervallo indici coerente.
Speciﬁca: la funzione processaIntervallo prende in input un array a di 
lunghezza aLen, ed un intervallo [left, right) di indici dell’array validi
1.
void processaIntervallo(size_t aLen, const int a[],
2.
                        size_t left, size_t right) {
3.
    assert(left <= right && right <= aLen);
4.
    ...
5.
}
• Signiﬁcato: “L’intervallo [left, right) è valido: è ordinato (left ≤ right) e non 
esce dai limiti dell’array (right ≤ aLen)”

=== PAGINA 18 ===
Precondizioni
18
Esempio: divisione con denominatore non nullo
Speciﬁca: la funzione dividi può essere chiamata solo se il 
denominatore è diverso da zero
1.
int dividi(int num, int den) {
2.
    assert(den != 0);
3.
    return num / den;
4.
}
• Signiﬁcato: “l’esecuzione è indeﬁnita se la speciﬁca ‘denominatore è 
diverso da zero’ è violata”.

=== PAGINA 19 ===
Precondizioni
19
Esempio: intervallo di selezione valido
Speciﬁca: la funzione selezionaInRange esegue un ﬁltro/selezione di tutti i 
valori nell’intervallo [minVal, maxVal] in un array. 
1.
bool selezionaInRange(size_t bLen, const int b[],
2.
                      size_t aCap, size_t *p_aLen, int a[],
3.
                      int minVal, int maxVal)
4.
{
5.
    assert(bLen == 0 || b != NULL);  // array b valido
6.
    assert(aCap == 0 || a != NULL);  // array a valido
7.
    assert(p_aLen != NULL);     // lunghezza non può essere NULL
8.
    assert(minVal <= maxVal);   // intervallo valori coerente
9.
   ...
10.
}
• Signiﬁcato: “gli array in input sono validi”
• “il puntatore alla lunghezza in uscita deve essere valido, altrimenti non si può 
comunicare al chiamante il numero di elementi selezionati”
• “intervallo di valori selezionati deve essere coerente”

=== PAGINA 20 ===
Invarianti
Gli invarianti sono condizioni logiche che si devono 
preservare vere, e sono tipicamente legate ai cicli
• Le condizioni invarianti devono restare sempre vere, 
prima, durante e dopo ogni iterazione di un ciclo
• Descrivono lo stato coerente che un algoritmo iterativo  
mantiene mentre avanza, iterazione dopo iterazione
Spiegano perchè un algoritmo iterativo funziona: se ad ogni 
passo la proprietà invariante si preserva, allora si può 
dimostrare che al termine il risultato è quello atteso
20

=== PAGINA 21 ===
Invarianti di ciclo
Molti algoritmi iterativi di scansione procedono considerando 
progressivamente indici crescenti dell’array:
• Dopo i iterazioni abbiamo elaborato il sottoinsieme degli 
indici [0, i), cioè tutti gli elementi da 0 ﬁno a i-1
– Chiamiamo preﬁsso questo intervallo [0, i)
• L’intervallo è semiaperto: include l’inizio, esclude la ﬁne
– È naturale in C, perché il ciclo che parte da 0, con condizione
i < aLen e incrementi i++ percorre esattamente [0, aLen)
• Principio chiave: formuliamo gli invarianti come proprietà del 
preﬁsso già elaborato dalla scansione lineare
21

=== PAGINA 22 ===
Ciclo
Invarianti come proprietà di prefisso
22
Precondizione P
Invariante I(0) su preﬁsso [0, 0)
[0, 0)
[0, i)
i
NON 
VALIDO
NON 
VALIDO
[0, i+1)
i
NON 
VALIDO
i+1
[0, aLen)
NON 
VALIDO
aLen
Elemento già osservato
Elemento corrente
Elemento non ancora osservato
Invariante I(i) su preﬁsso [0, i)
Invariante I(i+1) su preﬁsso [0, i+1)
Invariante I(aLen) su preﬁsso [0, aLen)
Postcondizione Q
… 
… 

=== PAGINA 23 ===
Invarianti
Consideriamo una funzione sommaArray
1.
int sommaArray(size_t aLen, const int a[]) {
2.
    size_t i = 0; // indice della scansione lineare
3.
    int s = 0;    // valore iniziale della sommatoria
4.
    while (i < aLen) {
5.
        assert(s == Σ j∈[0,i) : a[j]);  // invariante di ciclo
6.
        s += a[i];  // estende la somma includendo a[i]
7.
        i++;
8.
    }
9.
    assert(s == Σ j∈[0,aLen) : a[j]);  // postcondizione finale
10.
    return s;
11.
}
• Signiﬁcato: ad ogni iterazione s è la somma del preﬁsso [0, i)
– all’inizio i=0, quindi [0,i) è vuoto → s == 0
– ad ogni passo il preﬁsso cresce e la somma include a[i]
– alla ﬁne vale [0,i) == [0,aLen), quindi il preﬁsso è l’array completo, ed s è 
quindi la sommatoria dei valori di tutto l’array
23

=== PAGINA 24 ===
Invarianti
L’invariante sul preﬁsso [0, i) nella notazione logica estesa:
s == Σ j∈[0,i) : a[j]
corrisponde alla nozione di somma parziale sul preﬁsso:
L’invariante descrive il progresso controllato dell’algoritmo iterativo:
• a ogni passo il preﬁsso cresce di un’unità, e la somma parziale viene 
estesa con il valore dell’array corrispondente
• questa logica mantiene sempre vera la nozione di somma parziale sul 
preﬁsso [0, i), dall’inizio ﬁno alla ﬁne, passo dopo passo
• questo prova che il ciclo realizza la sua speciﬁca, ed è quindi corretto
24

=== PAGINA 25 ===
Invarianti con sentinella e corto-circuito
Consideriamo una funzione di ricerca esisteInArray che ritorna true se viene 
trovato un elemento uguale a key nell’array a
La variabile sentinella found distingue due stati: ﬁnché found==false abbiamo 
escluso il preﬁsso [0, i); quando found==true, l’elemento corrente a[i] è la prima 
occorrenza trovata (il testimone nella quantiﬁcazione esistenziale).
1.
bool esisteInArray(size_t aLen, const int a[], int key) {
2.
    bool found = false; // variabile sentinella
3.
    size_t i = 0;       // indice di scansione
4.
    while (i < aLen && !found) {
5.
        assert(!found → ∀ j∈[0,i) : a[j] != key); // INV1
6.
        if (a[i] == key) { 
7.
            found = true;
8.
            assert(found → i < aLen && a[i] == key && ∀ j∈[0,i) : a[j] != key); // INV2
9.
        }
10.
        else
11.
            i++;
12.
    }
13.
    ...
14.
}
25

=== PAGINA 26 ===
Invarianti con sentinella e corto-circuito
L’algoritmo iterativo di ricerca procede da sinistra verso destra 
mantenendo il preﬁsso esaminato [0, i). Analizziamo i due invarianti, 
che scriviamo come implicazioni* rispetto a found:
• Invariante INV1: non trovato. Se non abbiamo ancora trovato key, 
nessun elemento del preﬁsso già esaminato [0, i) è uguale a key.
!found → ∀ j∈[0,i) : a[j] != key
• Invariante INV2: trovato. Se abbiamo trovato key, l’elemento 
corrente a[i] è uguale a key, mentre tutti gli elementi precedenti nel 
preﬁsso esaminato sono diversi: i è quindi la prima occorrenza.
found → i < aLen && a[i] == key && ∀ j∈[0,i) : a[j] != key
26
* in un’implicazione a→b se la premessa a diventa falsa allora l’intera implicazione è vera, 
indipendentemente da b.

=== PAGINA 27 ===
Ruolo della variabile sentinella
La variabile sentinella found distingue i due possibili stati della scansione.
Finché found == false:
• i indica il prossimo elemento da esaminare
• il preﬁsso esaminato [0, i) è già stato escluso
• se anche a[i] != key, incrementiamo i e continuiamo la scansione
Quando a[i] == key:
• impostiamo found = true e non incrementiamo i
• i rimane la posizione dell’elemento trovato
• il termine !found della condizione del ciclo diventa falso e il ciclo 
termina
found serve a terminare la scansione mantenendo in i la posizione della 
prima occorrenza trovata.
27

=== PAGINA 28 ===
Invarianti con sentinella e corto-circuito
Ripetiamo il ragionamento all’inizio, ad ogni iterazione e alla ﬁne
1.
bool esisteInArray(size_t aLen, const int a[], int key) {
2.
    bool found = false; // variabile sentinella
3.
    size_t i = 0;       // indice di scansione
4.
    assert(!found → ∀ j∈[0,i) : a[j] != key); // INV1
5.
    assert(found → i < aLen && a[i] == key && ∀ j∈[0,i) : a[j] != key); // INV2
6.
    while (i < aLen && !found) {
7.
        assert(!found → ∀ j∈[0,i) : a[j] != key); // INV1
8.
        if (a[i] == key) {
9.
            found = true;
10.
            assert(found → i < aLen && a[i] == key && ∀ j∈[0,i) : a[j] != key); // INV2
11.
        } else {
12.
            i++;  // estendo il prefisso a [0, i+1)
13.
        }
14.
    }
15.
    // Stato all'uscita: INV1 e INV2 restano validi
16.
    assert(!found → ∀ j∈[0,i) : a[j] != key); // INV1
17.
    assert(found → i < aLen && a[i] == key && ∀ j∈[0,i) : a[j] != key); // INV2
18.
    return found;
19.
}
28
All’inizio trivialmente veri: 
found=false, i=0
Passo dopo passo, la variabile 
sentinella controlla la veridicità
Alla terminazione distinguiamo due casi:
●
se i == aLen, la scansione è completa;
●
se found == true, il ciclo termina 
anticipatamente e INV2 identiﬁca a[i] 
come prima occorrenza di key.

=== PAGINA 29 ===
Invarianti con sentinella e corto-circuito
Vediamo cosa vale e quando.
All’inizio:
• i == 0, found == false
• Il preﬁsso già esaminato è vuoto: [0, 0)
• L’invariante INV1 è vacuamente vero: “nessun elemento del 
preﬁsso è uguale a key”
• L’invariante INV2 (found → …) è trivialmente vero perchè la 
premessa found è falsa.
29

=== PAGINA 30 ===
Invarianti con sentinella e corto-circuito
Ad ogni passo iterativo: distinguiamo due casi
1. Caso a[i] != key
– Poiché a[i] != key, possiamo includere anche l’elemento corrente tra 
quelli esclusi. Incrementiamo i: con il nuovo valore di i, INV1 vale 
nuovamente su [0, i).
2. Caso a[i] == key
– Imposto found = true (sentinella)
– Non incremento i: così i rimane l’indice della prima occorrenza 
(l’invariante garantisce che prima nessun elemento del preﬁsso fosse 
uguale a key)
– INV1 diventa trivialmente vero, mentre INV2 esprime la condizione 
signiﬁcativa sullo stato
– Al prossimo controllo, !found è false: la condizione del ciclo 
cortocircuita e il ciclo termina
30

=== PAGINA 31 ===
Invarianti con sentinella e corto-circuito
Alla ﬁne: distinguiamo due esiti della terminazione del ciclo
1. Esco perché found == true
– Ho i < aLen e a[i] == key
– Dall’invariante INV2 segue anche che
∀ j∈[0,i) : a[j] != key       → i è la prima occorrenza
2. Esco perché i == aLen
– Ho esaminato tutto l’array senza far scattare la sentinella
– Quindi !found e, per l’invariante INV1, nessun elemento è key
31

=== PAGINA 32 ===
Dagli invarianti alla postcondizione
All’uscita dal ciclo, combiniamo gli invarianti con la condizione di 
terminazione:
i == aLen ∨ found
Otteniamo due soli stati possibili che insieme formano la postcondizione:
assert(!found → ∀ j∈[0,i) : a[j] != key); // INV1
assert(found → i < aLen && a[i] == key && ∀ j∈[0,i) : a[j] != key); // INV2
e li formuliamo in OR:
assert( ( found && i < aLen  && a[i] == key && ∀ j∈[0,i) : a[j] != key) ||
        (!found && i == aLen && ∀ j∈[0,aLen) : a[j] != key) );
che leggiamo come:
se trovato allora i è l’indice, a[i] è l’elemento, e i è la prima occorrenza. Se 
invece non è stato trovato, allora abbiamo scansionato tutto l’array 
(i==aLen) e sono tutti diversi.
32

=== PAGINA 33 ===
Invarianti con sentinella e corto-circuito
Completiamo il codice inserendo gli invarianti durante la scansione e la 
postcondizione derivata all’uscita.
1.
bool esisteInArray(size_t aLen, const int a[], int key) {
2.
    assert(aLen == 0 || a != NULL);   // Precondizione: array valido
3.
    bool found = false; // variabile sentinella
4.
    size_t i = 0;       // indice di scansione
5.
    while (i < aLen && !found) {
6.
        assert(!found → ∀ j∈[0,i) : a[j] != key);
7.
        if (a[i] == key) {
8.
            found = true;
9.
            assert(found → i < aLen && a[i] == key && ∀ j∈[0,i) : a[j] != key);
10.
        } else {
11.
            i++; // estendo il prefisso a [0, i+1)
12.
        }
13.
    }
14.
    // Post-condizione:  key è stato trovato ed i é la prima occorrenza da sinistra,
15.
    //            oppure key non trovato e scansione completa (i==aLen)
16.
    assert( ( found && i < aLen  && a[i] == key && ∀ j∈[0,i) : a[j] != key) ||
17.
            (!found && i == aLen && ∀ j∈[0,aLen) : a[j] != key) );
18.
    return found;
19.
}
33

=== PAGINA 34 ===
Invarianti con sentinella e corto-circuito
Consideriamo ordinatoNonDecr: ritorna true se l’array è ordinato non decrescente. 
1.
bool ordinatoNonDecr(size_t aLen, const int a[]) {
2.
   assert(aLen == 0 || a != NULL); 
3.
   if (aLen < 2) 
4.
       return true; // vuoto o singolo: già ordinato per vacuità
5.
   size_t i = 1;
6.
   bool ordinato = true;
7.
   while (i < aLen && ordinato) {
8.
       // INV1: se fin qui ordinato==true, allora tutte le coppie [1,i) rispettano ≤
9.
       assert(ordinato → (∀ j∈[1,i) : a[j-1] ≤ a[j]));
10.
       if (a[i-1] > a[i]) {
11.
           ordinato = false;
12.
           // INV2: al momento della scoperta, la prima violazione è esattamente 
13.
           //       a (i-1,i), e prima era tutto in ordine
14.
           assert(!ordinato → i < aLen && a[i-1] > a[i] && 
15.
                               (∀ j∈[1,i) : a[j-1] ≤ a[j]));
16.
       } else {
17.
           i++; // estendo il prefisso esaminato
18.
       }
19.
   }
20.
   ...
21.
   return ordinato;
22.
}
34

=== PAGINA 35 ===
Invarianti con sentinella e corto-circuito
• Assumiamo aLen ≥ 2. Se aLen è minore, è già trivialmente ordinato 
e lo gestiamo a parte.
• Scansioniamo l’array partendo da i=1, mantenendo come preﬁsso 
esaminato l’intervallo semiaperto [1, i) (coppie adiacenti ﬁno a i-1)
• La variabile sentinella distingue due stati mutualmente esclusivi:
– (INV1) ordinato = true: ﬁnora nessuna coppia inversa nel preﬁsso 
esaminato. In formula
ordinato → (∀ j∈[1,i) : a[j-1] ≤ a[j])
– (INV2) ordinato = false: abbiamo trovato la prima violazione 
esattamente alla coppia (i-1, i). In formula
!ordinato → i < aLen && a[i-1] > a[i] && (∀ j∈[1,i) : a[j-1] ≤ a[j])
35

=== PAGINA 36 ===
Invarianti con sentinella e corto-circuito
Esaminiamo la veridicità degli invarianti.
All’inizio (base)
• i = 1, ordinato = true
• INV1: il dominio [1, i) è [1,1), vuoto, quindi la proprietà universale è 
vacuamente vera
• INV2: antecedente !ordinato è falso, quindi l’implicazione è vera.
36

=== PAGINA 37 ===
Invarianti con sentinella e corto-circuito
Durante (passo)
• Se a[i-1] ≤ a[i]:
– Incremento i
– Le coppie già veriﬁcate ([1, i)) restano corrette e la nuova coppia (i-1, i) 
è corretta per ipotesi locale
– INV1 è preservato con il nuovo i
– INV2 resta vero perché l’antecedente !ordinato è ancora falso
• Se a[i-1] > a[i]:
– Imposto ordinato = false
– INV2 vale: 
❖siamo ancora in i < aLen (condizione del while)
❖a[i-1] > a[i] 
❖prima di i tutte le coppie erano in ordine (da INV1 appena veriﬁcato)
– Dato che i non viene incrementato, indica la prima violazione
37

=== PAGINA 38 ===
Invarianti con sentinella e corto-circuito
Alla ﬁne (uscita)
• Uscita per completamento (i == aLen e ordinato == true):
– INV1 con i==aLen implica ∀ j∈[1,aLen) : a[j-1] ≤ a[j], cioè array 
non decrescente
• Uscita per violazione (!ordinato, quindi i < aLen):
– INV2 dice che (i-1,i) è la prima coppia non in ordine, e che prima 
tutto era in ordine
Possiamo quindi completare il codice e scrivere tutti gli invarianti
38

=== PAGINA 39 ===
Invarianti con sentinella e corto-circuito
1.
bool ordinatoNonDecr(size_t aLen, const int a[]) {
2.
    assert(aLen == 0 || a != NULL);   // Precondizione: array valido
3.
    if (aLen < 2) 
4.
         return true; // vuoto o singolo: già ordinato per vacuità
5.
    size_t i = 1;
6.
    bool ordinato = true;
7.
    while (i < aLen && ordinato) {
8.
        // INV1: se fin qui "ordinato"=vero, allora tutte le coppie [1,i) rispettano ≤
9.
        assert(ordinato → ∀ j∈[1,i) : a[j-1] ≤ a[j]);
10.
        if (a[i-1] > a[i]) {
11.
            ordinato = false;
12.
            // INV2: al momento della scoperta, la prima violazione è esattamente
13.
            //       a (i-1,i), e prima era tutto in ordine
14.
            assert(!ordinato → (i < aLen) && (a[i-1] > a[i]) &&
15.
                                (∀ j∈[1,i) : a[j-1] ≤ a[j]));
16.
        } else {
17.
            i++; // estendo il prefisso esaminato
18.
        }
19.
    }
20.
    // Stato di uscita del while: (ordinato && i==aLen) || (!ordinato && i<aLen)
21.
    assert( (ordinato && i == aLen) || (!ordinato && i < aLen) );
22.
    // se ordinato, l’intero array è non decrescente, altrimenti
23.
    // se non ordinato, i marca la prima violazione
24.
    assert(( ordinato && ∀ j∈[1,aLen) : a[j-1] ≤ a[j]) ||
25.
           (!ordinato && (i < aLen) && (a[i-1] > a[i]) && (∀ j∈[1,i) : a[j-1] ≤ a[j]) );
26.
    return ordinato;
27.
}
39

=== PAGINA 40 ===
Postcondizioni
Le postcondizioni descrivono ciò che deve essere vero alla ﬁne se il 
programma è corretto, e le precondizioni erano valide.
• L’invariante continua a valere anche all’uscita dal ciclo. Combinandolo con la 
condizione di terminazione possiamo derivare la postcondizione.
Esempio da sommaArray:
1.
int sommaArray(size_t aLen, const int a[]) {
2.
    ...
3.
    assert(s == Σ j∈[0,aLen) : a[j]);  // postcondizione finale
4.
    ...
5.
}
• Signiﬁcato: “Alla ﬁne (quando i==aLen) l’accumulatore s è la somma di 
tutti gli elementi dell’array”
40
INVARIANTE
s == Σ j∈[0,i) : a[j]
CONDIZIONE DI USCITA
i == aLen
POSTCONDIZIONE
s == Σ j∈[0,aLen) : a[j]
∧
⇒

=== PAGINA 41 ===
Postcondizioni
Tipiche postcondizioni descrivono i casi vacui e/o i casi limite
Estendiamo sommaArray:
1.
int sommaArray(size_t aLen, const int a[]) {
2.
    ...
3.
    assert(s == Σ j∈[0,aLen) : a[j]);  // postcondizione finale
4.
    assert((aLen == 0) → (s == 0));   // postcondizione per array vuoto
5.
    ...
6.
}
• Signiﬁcato: “Se l’array non ha elementi, la somma deve risultare 
zero.”
41

=== PAGINA 42 ===
Postcondizioni
Esempio da esisteInArray:
1.
bool esisteInArray(size_t aLen, const int a[], int key) {
2.
    ...
3.
    // Post-condizione:  key è stato trovato ed i é la prima occorrenza da sinistra,
4.
    //            oppure key non trovato e scansione completa (i==aLen)
5.
    assert( ( found && i < aLen  && a[i] == key && ∀ j∈[0,i) : a[j] != key) ||
6.
            (!found && i == aLen && ∀ j∈[0,aLen) : a[j] != key) );
7.
    ...
8.
}
• Signiﬁcato: “Alla ﬁne: o ho trovato key a una posizione valida, 
oppure ho esaurito l’array senza trovarla.”
42

=== PAGINA 43 ===
Struttura generale della 
correttezza dei programmi
Triple di Hoare, traduzione nel 
linguaggio C
43

=== PAGINA 44 ===
Il ciclo della correttezza
Abbiamo quindi visto che ogni programma (e ogni ciclo) può essere 
descritto come una catena logica di condizioni che legano ciò che è 
vero prima, durante e dopo l’esecuzione
Precondizioni → Invarianti (durante) → Postcondizioni
Dove:
1. Precondizioni: assicurano un punto di partenza valido
2. Invarianti: garantiscono che ogni passo resti coerente
3. Postcondizioni: certiﬁcano che l’obiettivo è raggiunto
Un programma corretto è una catena in cui ogni istruzione mantiene 
il ragionamento e le condizioni (pre, invarianti, post) valide
44

=== PAGINA 45 ===
La formulazione di Hoare
Questo principio è noto come triple di Hoare e segue la struttura
{P} C {Q}
dove: 
• {P} = precondizione (ipotesi iniziale)
• C = programma o ciclo (corpo eseguibile)
• {Q} = postcondizione (risultato atteso)
“Se la precondizione P è vera prima dell’esecuzione del comando C, e C 
termina, allora la postcondizione Q sarà vera dopo l’esecuzione.” 
- C. A. R. Hoare (1969), “An axiomatic basis for computer programming”
45

=== PAGINA 46 ===
La formulazione di Hoare per i cicli
Data la tripla:   {P} C {Q}  
Se C è un ciclo while, la correttezza si costruisce mostrando che un 
invariante I(i) parametrico sull’indice i rimane vero all’interno: 
{P} init; I(0); while(condizione) {I(i); body; I(i+1)}; I(iﬁnale); {Q}
dove I(i) vale:
• base: I(0) prima di entrare nel ciclo 
(inizializzazione coerente con preﬁsso vuoto)
• passo: I(i) ∧ condizione ⇒ I(i+1) 
(ogni iterazione preserva l’invariante)
• ﬁne: I(iﬁnale) ∧ ¬condizione ⇒ Q 
(quando il ciclo termina, I(iﬁnale) è la premessa di Q)
46

=== PAGINA 47 ===
La formulazione di Hoare in C
Traduciamo quindi in linguaggio C le condizioni e le assunzioni che 
devono essere vere nelle varie fasi di un algoritmo seguendo questa 
struttura:
• inizio:  assert(P);
– P esprime le precondizioni: 
• dati e argomenti validi
• invarianti nel preﬁsso esaminato vuoto
• passo: assert(I(i));
– l’invariante I(i) è vero prima e dopo ogni iterazione 
• ﬁne: assert(Q);
– Q esprime le postcondizioni:
• il risultato rispetta le speciﬁche
• Q è implicato logicamente da I(iﬁnale) quando il ciclo termina
47

=== PAGINA 48 ===
La formulazione di Hoare in C
Vediamo un esempio completo per la funzione sommaArray
1.
// { P } Precondizione
2.
assert(aLen == 0 || a != NULL);    // L'array è valido
3.
int s = 0;
4.
size_t i = 0;
5.
//  Corpo del ciclo  { I(i) } Invariante
6.
while (i < aLen) {
7.
    assert(s == Σ j∈[0,i) : a[j]); // s è la somma del prefisso [0,i)
8.
    s += a[i];
9.
    i++;
10.
}
11.
// { Q } Postcondizione
12.
assert(s == Σ j∈[0,aLen) : a[j]);  // Alla fine s è la somma di tutto l’array
13.
return s;
48

=== PAGINA 49 ===
Correttezza come ragionamento esplicito
• La correttezza non è una proprietà automatica del codice, ma il 
risultato di un ragionamento formale e coerente che collega 
precondizioni, invarianti e postcondizioni assieme al codice
• Le asserzioni rendono visibile questo ragionamento: chiariscono le 
ipotesi, eliminano ambiguità, e documentano le proprietà che il 
programma deve rispettare
• “Assertions can serve as the basis of a formal proof of the correctness 
of a complete program.” - C. A. R. Hoare, “Assertions: A Personal 
Perspective”, 2003
• Le asserzioni non servono solo per dimostrare la correttezza, ma anche 
per rilevare precocemente (early detection) violazioni delle assunzioni, 
trasformando errori nascosti in condizioni chiaramente individuabili
49

=== PAGINA 50 ===
Esercizi
Esercizi su precondizioni, invarianti e 
postcondizioni
50

=== PAGINA 51 ===
Esercizio: somma parziale
Dato il codice
1.
int s = 0;
2.
size_t i = 0;
3.
while (i < aLen) {
4.
    // L’accumulatore s contiene sempre la somma 
5.
    // del prefisso già elaborato dell’array
6.
    assert(INV); // invariante
7.
    s += a[i];
8.
    i++;
9.
}
quale formula logica per INV rappresenta correttamente la speciﬁca?
1. s == Σ j∈[0,aLen) : a[j]
2. s == Σ j∈[0,i) : a[j] 
3. s == Σ j∈[1,i) : a[j]
4. s == Σ j∈[0,i] : a[j]
51

=== PAGINA 52 ===
Esercizio: ricerca di un elemento
1.
bool found = false;
2.
size_t i = 0;
3.
while (i < aLen && !found) {
4.
    // Finché found è falso, nessuno degli elementi 
5.
    // finora esaminati è uguale a key
6.
    assert(INV); // invariante
7.
    if (a[i] == key) { found = true; }
8.
    else { i++; }
9.
}
Quale formula logica per INV rappresenta correttamente la speciﬁca?
1. found → ∀ j∈[0,i) : a[j] != key
2. !found → ∃ j∈[0,i) : a[j] == key
3. !found && a[i] == key
4. !found → ∀ j∈[0,i) : a[j] != key
52

=== PAGINA 53 ===
Esercizio: verifica “tutti positivi” in array
1.
bool allPos = true;
2.
size_t i = 0;
3.
while (i < aLen && allPos) {
4.
    // Finché allPos è vero, tutti gli elementi già esaminati sono positivi.
5.
    assert(INV); // invariante
6.
    if (a[i] <= 0) { allPos = false; }
7.
    else { i++; }
8.
}
Quale formula logica per INV rappresenta correttamente la speciﬁca?
1. !allPos → ∀ j∈[0,i) : a[j] > 0
2. allPos → ∃ j∈[0,i) : a[j] > 0
3. allPos → ∀ j∈[0,i) : a[j] > 0 
4. ∀ j∈[0,aLen) : a[j] >= 0
53

=== PAGINA 54 ===
Esercizio: array non decrescente
1.
bool ordinato = true;
2.
size_t i = 1;
3.
while (i < aLen && ordinato) {
4.
   // Finché ordinato è vero, tutte le coppie di elementi contigue
5.
   // già viste rispettano l’ordine non decrescente.
6.
   assert(INV); // invariante
7.
   if (a[i-1] > a[i]) { ordinato = false; }
8.
   else { i++; }
9.
}
Quale formula logica per INV rappresenta correttamente la speciﬁca?
1. ordinato → ∀ j∈[1,i) : a[j-1] ≤ a[j]
2. ordinato → ∃ j∈[1,i) : a[j-1] ≤ a[j]
3. !ordinato → ∀ j∈[1,i) : a[j-1] > a[j]
4. ∀ j∈[0,aLen) : a[j-1] ≤ a[j]
54

=== PAGINA 55 ===
Esercizio: array valido
1.
void stampaArray(size_t aLen, const int a[]) {
2.
    // La funzione può essere chiamata solo se l’array è valido:
3.
    // il puntatore non è NULL, a meno che la lunghezza sia zero.
4.
    assert(PRECOND); // precondizione
5.
    for (size_t i = 0; i < aLen; i++)
6.
        printf("%d ", a[i]);
7.
}
Quale formula logica per PRECOND rappresenta correttamente la speciﬁca?
1. aLen == 0 || a != NULL
2. a == NULL || aLen == 0
3. aLen > 0 && a == NULL
4. aLen == 0 && a != NULL
55

=== PAGINA 56 ===
Esercizio: esistenza elemento a zero
1.
bool existsZero = false;
2.
size_t i = 0;
3.
while (i < aLen && !existsZero) {
4.
    // Finché existsZero è falso, nessun elemento nel prefisso è uguale a zero
5.
    assert(INV); // invariante
6.
    if (a[i] == 0) { existsZero = true; }
7.
    else { i++; }
8.
}
Quale formula logica per INV rappresenta correttamente la speciﬁca?
1. existsZero → ∃ j∈[0,i) : a[j] == 0
2. !existsZero → ∀ j∈[0,i) : a[j] != 0
3. !existsZero → ∃ j∈[0,i) : a[j] != 0
4. existsZero && a[i] == 0
56

=== PAGINA 57 ===
Esercizio: emersione del massimo
1.
int maxVal = INT_MIN;
2.
size_t i = 0;
3.
while (i < aLen) {
4.
    // maxVal è sempre maggiore o uguale a tutti gli elementi già visitati
5.
    assert(INV); // invariante
6.
    if (a[i] > maxVal) {
7.
        maxVal = a[i];
8.
    }
9.
    i++;
10.
}
Quale formula logica per INV rappresenta correttamente la speciﬁca?
1. ∃ j∈[0,i) : a[j] ≤ maxVal
2. ∀ j∈[0,aLen) : a[j] ≤ maxVal
3. ∀ j∈[0,i) : a[j] ≤ maxVal
4. maxVal == a[i]
57

=== PAGINA 58 ===
Esercizio: conteggio valori pari
1.
size_t count = 0;
2.
size_t i = 0;
3.
while (i < aLen) {
4.
    // count contiene il numero di elementi pari nel prefisso già visitato
5.
    assert(INV); // invariante
6.
    if (a[i] % 2 == 0) { // a[i] è un elemento pari
7.
        count++;
8.
    }
9.
    i++;
10.
}
Quale formula logica per INV rappresenta correttamente la speciﬁca?
1. count == |{ j∈[0,i] : a[j] % 2 == 0 }|
2. count == Σ j∈[0,i) : a[j]
3. ∀ j∈[0,i) : a[j] % 2 == 0
4. count == |{ j∈[0,i) : a[j] % 2 == 0 }|
Nota: Usiamo la notazione |{…}| per indicare la cardinalità dell’insieme, cioè il 
numero di elementi.
58

=== PAGINA 59 ===
Esercizio: somma completa di un array
1.
int sommaArray(size_t aLen, const int a[]) {
2.
    int s = 0; 
3.
    size_t i;
4.
    for (i = 0; i < aLen; i++) {
5.
        s += a[i];
6.
    }
7.
    // Alla fine del ciclo s deve essere uguale 
8.
    // alla somma di tutti gli elementi dell’array
9.
    assert(POSTCOND); // postcondizione
10.
    return s;
11.
}
Quale formula logica per POSTCOND rappresenta correttamente la speciﬁca?
1. (s == Σ j∈[0,i) : a[i])
2. (i == aLen) → s == a[aLen-1]
3. (i == aLen) && (s == Σ j∈[0,aLen) : a[j])
4. (s == Σ j∈[1,aLen) : a[j]) && (i < aLen)
59

=== PAGINA 60 ===
Esercizio: fine ricerca di un elemento
1.
bool esisteInArray(size_t aLen, const int a[], int key) {
2.
    size_t i = 0;
3.
    bool found = false;
4.
    while (i < aLen && !found) {
5.
        if (a[i] == key) { found = true; }
6.
        else { i++; }
7.
    }
8.
    // Alla fine, se found è vero allora a[i] == key e i è valido;
9.
    // se è falso, il ciclo ha visitato tutto l’array senza trovarlo.
10.
    assert(POSTCOND); // postcondizione
11.
    return found;
12.
}
Quale formula logica per POSTCOND rappresenta correttamente la speciﬁca?
1. (found && a[i] != key) || (!found && i < aLen && a[i] == key)
2. (found && i < aLen && a[i] == key) || (!found && i == aLen)
3. (found → i == aLen) || false
4. (i == 0) → !found
60

=== PAGINA 61 ===
Esercizio: tutti negativi in array
1.
bool tuttiNegativi(size_t aLen, const int a[]) {
2.
    bool tuttiNeg = true;
3.
    for (size_t i = 0; i < aLen && tuttiNeg; i++) {
4.
        if (a[i] >= 0) { tuttiNeg = false; }
5.
    }
6.
    // Alla fine tuttiNeg è vero sse tutti gli elementi dell’array sono negativi
7.
    assert(POSTCOND); // postcondizione
8.
    return tuttiNeg;
9.
}
Quale formula logica per POSTCOND rappresenta correttamente la speciﬁca?
1. tuttiNeg → ∃ j∈[0,aLen) : a[j] < 0
2. tuttiNeg → ∀ j∈[0,aLen) : a[j] <= 0
3. tuttiNeg ↔ ∀ j∈[0,aLen) : a[j] < 0
4. !tuttiNeg → ∀ j∈[0,aLen) : a[j] >= aLen
61

=== PAGINA 62 ===
Esercizio: minimo nell’array
1.
int minArray(size_t aLen, const int a[]) {
2.
   int minVal = INT_MAX;
3.
   size_t i;
4.
   for (i = 0; i < aLen; i++) {
5.
       if (a[i] < minVal) { minVal = a[i]; }
6.
   }
7.
   // Alla fine, minVal è il minimo elemento dell’array se aLen > 0;
8.
   // se l’array è vuoto, minVal è il valore sentinella INT_MAX
9.
   assert(POSTCOND); // postcondizione
10.
   return minVal;
11.
}
Quale formula logica per POSTCOND rappresenta correttamente la speciﬁca?
1. (aLen > 0 → (∀ j∈[0,aLen) : a[j] ≥ minVal) ∧ 
 (∃ j∈[0,aLen) : a[j] == minVal)) ∧ (aLen == 0 → minVal == 
INT_MAX)
2. (aLen == 0 → minVal != INT_MAX) ∧ (aLen>0 → minVal == a[i])
3. (minVal == a[aLen-1])
4. (∀ j∈[0,aLen) : a[j] > minVal) ∧ (minVal != INT_MAX)
62

=== PAGINA 63 ===
Soluzioni
1.
Esercizio: somma parziale
✓
2. s == Σ j∈[0,i) : a[j]
2.
Esercizio: ricerca di un elemento
✓
4. !found → ∀ j∈[0,i) : a[j] != key
3.
Esercizio: veriﬁca “tutti positivi” in array
✓
3. allPos → ∀ j∈[0,i) : a[j] > 0
4.
Esercizio: array non decrescente
✓
1. ordinato → ∀ j∈[1,i) : a[j-1] ≤ a[j]
5.
Esercizio: array valido
✓
1. aLen == 0 || a != NULL
6.
Esercizio: esistenza elemento a zero
✓
2. !existsZero → ∀ j∈[0,i) : a[j] != 0
7.
Esercizio: emersione del massimo
✓
3. ∀ j∈[0,i) : a[j] ≤ maxVal
8.
Esercizio: conteggio valori pari
✓
4. count == |{ j∈[0,i) : a[j] % 2 == 0 }|
9.
Esercizio: somma completa di un array
✓
3. (i == aLen) && (s == Σ j∈[0,aLen) : a[j])
10.
Esercizio: ﬁne ricerca di un elemento
✓
2. (found && i < aLen && a[i] == key) || (!found && i == aLen)
11.
Esercizio: tutti negativi in array
✓
3. tuttiNeg ↔ ∀ j∈[0,aLen) : a[j] < 0
12.
Esercizio: minimo nell’array
✓
1. (aLen > 0 → (∀ j∈[0,aLen) : a[j] ≥ minVal) ∧ (∃ j∈[0,aLen) : a[j] == minVal)) ∧ (aLen == 0 → minVal == INT_MAX)
63
