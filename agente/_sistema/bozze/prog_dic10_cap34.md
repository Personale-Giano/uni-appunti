# Capitolo 34: Correttezza, asserzioni e notazione logica estesa

## Che cos'è la correttezza

Un programma può funzionare in apparenza ed essere sbagliato: stampa risultati plausibili ma errati, passa i test e fallisce in un caso limite, si comporta «quasi» come previsto (e «quasi» non basta). Il collaudo dà una garanzia limitata: come diceva Dijkstra, i test possono mostrare la presenza di errori, mai la loro assenza. L'obiettivo della programmazione è tradurre un ragionamento in forma eseguibile, non scrivere codice e superare qualche test.

La correttezza collega due livelli: il codice dice ~come~ qualcosa avviene (livello operativo), mentre condizioni, invarianti e specifiche dicono ~perché~ è giusto (livello del pensiero algoritmico). Sono le ipotesi e il ragionamento che nel codice non compaiono.

**Definizione.** Un programma (o una funzione) è **corretto** se rispetta la sua **specifica** per tutti gli input ammissibili: quando le condizioni iniziali sono valide, il risultato finale è quello previsto.

(In parole povere: «corretto» non significa «ha funzionato sui miei esempi», ma «fa ciò che la specifica promette, qualunque input valido gli si dia».)

## Le asserzioni

In C non c'è un linguaggio logico formale integrato, ma le condizioni si possono esprimere e controllare con le **asserzioni**: la macro `assert(condizione);` di `<assert.h>` (capitolo 14). Sono trappole logiche che scattano quando accade qualcosa di inaspettato, contrario alla specifica: servono a individuare ipotesi violate e stati impossibili. Questo stile è noto come ~assertion-directed programming~ (Hoare, Floyd, Dijkstra).

Con le asserzioni si descrivono tre categorie di condizioni vere:

**Definizione.** Una **precondizione** è una condizione che vale prima dell'esecuzione: garantisce che argomenti e stato iniziale siano coerenti con le ipotesi dell'algoritmo. Un **invariante** è una condizione che vale durante l'esecuzione, a ogni iterazione di un ciclo: mantiene coerente il ragionamento nel tempo. Una **postcondizione** è una condizione che vale dopo il ciclo o la funzione: descrive il risultato atteso se tutto è andato come previsto.

(In parole povere: la precondizione è «cosa mi devi dare», l'invariante è «cosa resta vero a ogni giro», la postcondizione è «cosa ti garantisco alla fine».)

In un'esecuzione legittima tutte le asserzioni sono vere. Se una scatta, indica la violazione di una precondizione, di un invariante o di una postcondizione, cioè un errore logico nel programma. Il percorso è sempre lo stesso: precondizioni, invarianti durante, postcondizioni.

## La notazione logica estesa

Per scrivere le condizioni in modo chiaro e compatto si usa una **notazione logica estesa**, simile a quella di Fondamenti di informatica. Non è sintassi C, ma si può sempre tradurre in C equivalente (più lungo e meno pratico).

Simboli:

- ∀: quantificatore universale, «per ogni elemento di un insieme»;
- ∃: quantificatore esistenziale, «esiste almeno un elemento che…»;
- →: implicazione, «se … allora …»; ↔: bi-implicazione, (a → b) ∧ (b → a);
- ¬ oppure !: negazione; ∧ e ∨: congiunzione e disgiunzione («e», «oppure»; in C `&&` e `||`);
- [a, b): intervallo semiaperto, include a ed esclude b (da a a b − 1);
- Σ: sommatoria, «somma degli elementi di un insieme».

Forma generale delle formule aggregative su sequenze o insiemi:

```
operatore variabile ∈ dominio : espressione
```

Gli operatori sono di due classi: i **quantificatori logici** (∀, ∃), che esprimono proprietà booleane, e gli **operatori di riduzione** (Σ, Π, max, min), che producono valori numerici. Esempi:

- ∀ j ∈ [0, aLen) : a[j] ≥ 0: vero se tutti gli elementi dell'array sono non negativi;
- ∃ j ∈ [0, n) : a[j] == key: vero se nell'intervallo c'è un elemento uguale a `key`;
- Σ j ∈ [0, n) : a[j]: somma degli elementi di a fino a n (escluso);
- (aLen == 0) → (Σ j ∈ [0, aLen) : a[j]) == 0: se l'array è vuoto la somma vale il valore neutro 0;
- ∀ j ∈ [0, i) : P(j): «tutti gli elementi già visti soddisfano P».

Questa notazione è il linguaggio naturale per esprimere proprietà sugli array, invarianti di ciclo e postcondizioni: scrive in una riga ciò che in C richiederebbe un ciclo.

### Dalla formula al C

La formula ∀ j ∈ [0, aLen) : a[j] ≥ 0 si può scrivere in pseudo-C esteso come `assert(∀ j∈[0,aLen) : a[j] >= 0);`, che non compila. L'equivalente in C standard usa una funzione di supporto con un ciclo e un'ipotesi iniziale H0 («sono tutti non negativi») che si smentisce al primo controesempio:

```
// Funzione di supporto che realizza  ∀ j∈[0,aLen) : a[j] >= 0
bool allNonNegative(size_t aLen, const int a[]) {
    bool allNonNeg = true; // H0: assumo inizialmente che siano tutti >= 0
    for (size_t j = 0; j < aLen && allNonNeg; j++) {
        if (a[j] < 0)
            allNonNeg = false; // controesempio trovato
    }
    return allNonNeg;
}

void funzioneSuArrayNonNegativo(size_t aLen, const int a[]) {
    assert(allNonNegative(aLen, a));  // ∀ j∈[0,aLen) : a[j] >= 0
    // ... resto dell'algoritmo ...
}
```

È il test universale del capitolo 15. Con aLen = 0 il ciclo non parte e il risultato è `true`: il ∀ su un dominio vuoto è vero per vacuità (capitolo 16).

## Precondizioni: il contratto della funzione

Le precondizioni descrivono ciò che deve essere vero all'inizio di una funzione perché il suo comportamento sia ben definito. Sono l'equivalente di un **contratto**: la funzione è scritta assumendo che siano rispettate. Se una precondizione è violata, il programma non ha senso logico e non c'è alcuna garanzia sul risultato.

**Puntatore valido.** Per `stampaArray(size_t aLen, const int a[])` la scansione accede solo a a[0], …, a[aLen-1]. Con aLen == 0 la funzione non legge nessun elemento, quindi `a` può anche essere `NULL`; con aLen > 0 il puntatore deve essere non nullo e accessibile. Si scrive:

```
void stampaArray(size_t aLen, const int a[]) {
    assert(aLen == 0 || a != NULL);
    // stampa gli elementi dell'array a[] sulla stessa riga
    for (size_t i = 0; i < aLen; i++) {
        printf("%d ", a[i]);
    }
    // concludi stampando un ritorno a capo
    printf("\n");
}
```

Trappola d'esame: la condizione è `aLen == 0 || a != NULL`, con `||`. Con `&&` (`aLen == 0 && a != NULL`) si pretenderebbe un array vuoto e non nullo; `aLen > 0 && a == NULL` esprime proprio il caso illegale; `a == NULL || aLen == 0` approva ogni puntatore nullo, anche con aLen > 0 (il caso da escludere), e rifiuta ogni array non vuoto valido.

**Intervallo di indici coerente.** Una funzione `processaIntervallo(size_t aLen, const int a[], size_t left, size_t right)` lavora su un intervallo [left, right) di indici validi:

```
assert(left <= right && right <= aLen);
```

L'intervallo è ordinato (left ≤ right) e non esce dai limiti dell'array (right ≤ aLen).

**Denominatore non nullo.**

```
int dividi(int num, int den) {
    assert(den != 0);
    return num / den;
}
```

Se la specifica «il denominatore è diverso da zero» è violata, l'esecuzione è indefinita.

**Più argomenti coerenti.** La funzione `selezionaInRange` filtra i valori di un array `b` nell'intervallo [minVal, maxVal] e li scrive in `a` (capacità `aCap`), comunicando la lunghezza risultante tramite `p_aLen`:

```
bool selezionaInRange(size_t bLen, const int b[],
                      size_t aCap, size_t *p_aLen, int a[],
                      int minVal, int maxVal)
{
    assert(bLen == 0 || b != NULL);  // array b valido
    assert(aCap == 0 || a != NULL);  // array a valido
    assert(p_aLen != NULL);          // lunghezza non può essere NULL
    assert(minVal <= maxVal);        // intervallo valori coerente
    ...
}
```

Gli array in ingresso sono validi; il puntatore alla lunghezza in uscita dev'essere valido, altrimenti non si può comunicare al chiamante quanti elementi sono stati selezionati; l'intervallo di valori dev'essere coerente (capitolo 16).

## Riepilogo

- Correttezza = specifica rispettata per tutti gli input ammissibili; i test non bastano a provarla.
- Tre categorie di condizioni: precondizioni (prima), invarianti (durante, a ogni iterazione), postcondizioni (dopo); in C si scrivono con `assert`.
- Notazione logica estesa: `operatore variabile ∈ dominio : espressione`, con quantificatori (∀, ∃) e riduzioni (Σ, Π, max, min); si traduce in C con un ciclo.
- Precondizioni tipiche: `aLen == 0 || a != NULL`, `left <= right && right <= aLen`, `den != 0`, `minVal <= maxVal`.
