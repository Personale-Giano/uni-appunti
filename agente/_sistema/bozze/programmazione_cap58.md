# Capitolo 58: Algoritmi Ricorsivi su Array: Conteggio, Minimo e Massimo, Quantificazioni e Ricerca
## Lo stesso schema, problemi diversi
Il capitolo 57 ha fissato la struttura della ricorsione crescente su array: un indice `i` che parte da 0, il caso base `i == aLen`, la porzione minima `a[i]`, la ricorsione su `i + 1` e un involucro che inizializza l'indice. Le slide la applicano ora agli algoritmi fondamentali già visti con i cicli nei capitoli 24 e 35-37: il conteggio, il minimo e il massimo, il test universale, il test esistenziale e la ricerca del primo elemento che soddisfa una condizione. In ogni caso cambiano solo tre cose: il valore del caso base, il lavoro sulla porzione minima e il modo di combinare.

## Il conteggio condizionato
Il problema: dato un array `a` di lunghezza `aLen`, contare quanti elementi soddisfano una condizione booleana `Cond()`. Poiché si conta, la funzione restituisce un conteggio, e il tipo di ritorno è `size_t`. Il caso base è `i == aLen`: non ci sono più elementi, quindi si restituisce 0. Sulla porzione minima si verifica `Cond(a[i])` e si decide se aggiungere 1; la combinazione somma questo contributo al risultato della chiamata ricorsiva sulla coda.

L'esempio delle slide conta gli elementi non negativi, cioè con Cond(x) = x ≥ 0. In forma simbolica:

- countNonNegR([]) = 0 (caso base);
- countNonNegR([x|xs]) = 1 + countNonNegR(xs) se Cond(x) è vera;
- countNonNegR([x|xs]) = countNonNegR(xs) se Cond(x) è falsa.

Il test e la somma si fanno nell'epilogo, come parte della combinazione:

```c
#include <stddef.h>
#include <stdbool.h>
#include <stdio.h>

size_t countNonNegR(const size_t aLen, const int a[], size_t i) {
    if (i == aLen)
        return 0;  // caso base: sequenza finita
    return (a[i] >= 0 ? 1 : 0) + countNonNegR(aLen, a, i + 1);
}

// involucro: inizializza ricorsione con i=0
size_t countNonNeg(const size_t aLen, const int a[]) {
    return countNonNegR(aLen, a, 0);
}
```

L'operatore ternario (capitolo 18) trasforma il test in un 1 o in uno 0. Con a = [3, −1, 5] la discesa arriva fino a `i = 3`, caso base, che restituisce 0. In risalita: con `i = 2` vale Cond(5), quindi si restituisce 1 + 0 = 1; con `i = 1` Cond(−1) è falsa, si restituisce 0 + 1 = 1; con `i = 0` vale Cond(3), si restituisce 1 + 1 = 2. Somma totale: 0 + 1 + 0 + 1 = 2.

## Minimo e massimo
Per trovare il minimo (o il massimo) di un array con la struttura crescente servono:

- **caso base**: con `i == aLen` si restituisce l'**elemento neutro** dell'operazione: per il minimo il valore massimo del dominio (`INT_MAX` per gli interi, `+INFINITY` per i reali), per il massimo il valore minimo (`INT_MIN` per gli interi, `-INFINITY` per i reali);
- **riduzione**: sottoproblema sulla coda `a[i+1..]`;
- **combinazione**: il minimo (o il massimo) tra `a[i]` e il risultato sulla coda.

**Definizione.** L'**elemento neutro** di un'operazione è il valore che, combinato con qualunque x, restituisce x stesso: per il minimo è il più grande valore possibile, perché min(x, `INT_MAX`) = x per ogni `int` x; per il massimo è il più piccolo, perché max(x, `INT_MIN`) = x.

(In parole povere: è il valore che «non dà fastidio». Come lo 0 nella somma o l'1 nel prodotto, per il minimo si parte da un numero così grande che qualunque elemento vero lo batte.)

In forma simbolica: minArrayR([]) = `INT_MAX` e minArrayR([x|xs]) = min(x, minArrayR(xs)); maxArrayR([]) = `INT_MIN` e maxArrayR([x|xs]) = max(x, maxArrayR(xs)).

```c
#include <stddef.h>   // size_t
#include <limits.h>   // INT_MAX / INT_MIN

int minArrayR(size_t aLen, const int a[], size_t i) {
    if (i == aLen)
        return INT_MAX; // elemento neutro minimo
    int tailMin = minArrayR(aLen, a, i + 1);  // riduzione
    return (a[i] < tailMin) ? a[i] : tailMin; // combinazione
}

// involucro: inizializza ricorsione con i=0
int minArray(size_t aLen, const int a[]) {
    return minArrayR(aLen, a, 0);
}
```

La funzione per il massimo è identica con `INT_MIN` al posto di `INT_MAX`, `>` al posto di `<` e i nomi `maxArrayR`, `tailMax`, `maxArray`. Per esempio, con a = [4, −2, 7] la chiamata con `i = 3` restituisce `INT_MAX`; poi min(7, `INT_MAX`) = 7, min(−2, 7) = −2, min(4, −2) = −2. Le costanti `INT_MAX` e `INT_MIN` sono in `limits.h`; `INFINITY`, per i reali, è definita in `math.h` (precisazione aggiunta).

Una conseguenza da tenere presente (precisazione aggiunta): su un array vuoto `minArray` restituisce `INT_MAX` e `maxArray` restituisce `INT_MIN`, valori che non sono elementi dell'array. È lo stesso problema del massimo su un array vuoto visto con i cicli: chi chiama deve controllare che `aLen > 0`, oppure sapere che quel risultato significa «nessun elemento».

## Il test universale
Il problema: determinare se **tutti** gli elementi di `a` soddisfano `Cond()`, cioè

ALL(a) = ∀i ∈ [0, aLen) : Cond(a[i]).

Lo si interpreta come un test d'ipotesi sull'array, esattamente come nel capitolo 36:

- **ipotesi iniziale** (nulla) H₀: la proprietà vale per tutti, ∀i ∈ [0, aLen) : Cond(a[i]);
- **ipotesi di ricerca** (alternativa) H₁: esiste almeno un **controesempio**, ∃i ∈ [0, aLen) : ¬Cond(a[i]), e quindi la proprietà non vale per tutti.

La strategia: se si trova un controesempio si rifiuta H₀ e si accetta H₁, con uscita immediata a `false`; se la ricorsione termina senza violazioni si accetta H₀ e l'esito è `true`. Il caso base è il dominio vuoto, su cui una proprietà universale è **vera per vacuità** (capitolo 37): se si parte subito dal caso base, cioè da un array vuoto, il risultato è `true`. In forma simbolica:

- allR([]) = true (caso base: H₀);
- allR([x|xs]) = Cond(x) ⋀ allR(xs) (passo induttivo).

Il passo induttivo traduce la frase «vale per tutti se vale per la testa e vale per la coda». Le slide danno due versioni. La prima rende esplicito il controesempio:

```c
#include <stddef.h>
#include <stdbool.h>

bool allR(size_t aLen, const int a[], size_t i) {
    // Caso base: nessuna evidenza contro H0 → true
    if (i == aLen)
        return true;

    // Porzione minima: se trovo controesempio, rifiuto H0
    if (!Cond(a[i]))
        return false;

    // Altrimenti continuo la ricerca di controesempi a H0
    return allR(aLen, a, i + 1);
}

// involucro
bool all(size_t aLen, const int a[]) {
    return allR(aLen, a, 0);
}
```

La seconda scrive il passo induttivo direttamente come AND cortocircuitato:

```c
bool allR(size_t aLen, const int a[], size_t i) {
    // Caso base: nessuna evidenza contro H0 → true
    if (i == aLen)
        return true;

    // Passo induttivo con cortocircuitazione:
    // Cond deve valere per l'elemento corrente
    // e ricorsivamente per tutta la coda
    return Cond(a[i]) && allR(aLen, a, i + 1);
}
```

Le due versioni sono equivalenti: se `Cond(a[i])` è falsa, `&&` non valuta la chiamata ricorsiva (capitolo 18) e la funzione restituisce `false` senza scendere oltre, proprio come il `return false;` della prima. In tutte le funzioni di questo capitolo `Cond` è un segnaposto: per compilare serve una funzione dichiarata prima, per esempio `bool Cond(int x) { return x >= 0; }` (precisazione aggiunta).

Due esempi delle slide, con Cond(x) = x ≥ 0. Con a = [3, 0, 5]: per `i = 0`, 1, 2 la condizione è vera (3, 0 e 5 sono non negativi) e si scende; con `i = 3` il caso base restituisce `true`, che risale invariato tre volte. Con a = [3, −1, 5]: per `i = 0` Cond(3) è vera e si scende; per `i = 1` Cond(−1) è falsa e si restituisce subito `false` (cortocircuitazione), senza mai guardare il 5.

## Il test esistenziale
Il problema simmetrico: determinare se **esiste** almeno un elemento che soddisfa `Cond()`,

ANY(a) = ∃i ∈ [0, aLen) : Cond(a[i]).

Come test d'ipotesi (capitolo 35):

- **ipotesi iniziale** (nulla) H₀: nessun elemento soddisfa la proprietà, ¬∃i ∈ [0, aLen) : Cond(a[i]);
- **ipotesi di ricerca** (alternativa) H₁: esiste almeno un elemento, un **testimone**, che soddisfa Cond, ∃i ∈ [0, aLen) : Cond(a[i]).

Se si trova un testimone si rifiuta H₀ e si accetta H₁, con uscita immediata a `true`; se la ricorsione termina senza trovarne si accetta H₀ e l'esito è `false`. Sul dominio vuoto una proprietà esistenziale è falsa, per assenza di testimoni, quindi il caso base restituisce `false`. In forma simbolica:

- anyR([]) = false (caso base: H₀);
- anyR([x|xs]) = Cond(x) ⋁ anyR(xs) (passo induttivo).

«Esiste un esempio» è vero se vale per la testa **o** vale per la coda. Anche qui due versioni:

```c
#include <stddef.h>
#include <stdbool.h>

bool anyR(size_t aLen, const int a[], size_t i) {
    // Caso base: nessun testimone contro H0 → false
    if (i == aLen)
        return false;

    // Porzione minima: se trovo testimone, rifiuto H0
    if (Cond(a[i]))
        return true;

    // Altrimenti continuo la ricerca di testimoni a H0 sulla coda
    return anyR(aLen, a, i + 1);
}

// involucro
bool any(size_t aLen, const int a[]) {
    return anyR(aLen, a, 0);
}
```

e, con l'OR cortocircuitato,

```c
bool anyR(size_t aLen, const int a[], size_t i) {
    // Caso base: nessun testimone contro H0 → false
    if (i == aLen)
        return false;

    // Passo induttivo con cortocircuitazione:
    // Cond deve valere per l'elemento corrente
    // oppure ricorsivamente per almeno un elemento della coda
    return Cond(a[i]) || anyR(aLen, a, i + 1);
}
```

Gli esempi delle slide cercano un elemento pari, con Cond(x) = x % 2 == 0. Con a = [3, 5, 8, 7]: 3 e 5 sono dispari e si scende; con `i = 2` Cond(8) è vera e si restituisce `true` (cortocircuitazione: il 7 non viene esaminato), poi il valore risale due volte. Con a = [3, 5, 7]: nessun elemento è pari, si arriva al caso base `i = 3`, che restituisce `false`, e il valore risale tre volte.

Le due funzioni sono speculari, come le loro versioni con i cicli: `allR` parte dal sospetto «tutti sì» e cerca un controesempio, `anyR` parte da «nessuno» e cerca un testimone; cambiano il valore del caso base (`true`/`false`), il connettivo (`&&`/`||`) e il valore dell'uscita anticipata.

## La ricerca dell'indice
L'ultimo problema chiede **dove** si trova il primo elemento che soddisfa `Cond()`: restituire il suo indice o, se non esiste, il **valore sentinella** `aLen`. In formule:

findFirst(a) = min{ i ∈ [0, aLen) | Cond(a[i]) }, con la convenzione min ∅ = aLen.

Il risultato k = findFirst(a) si interpreta così:

- caso «trovato»: k ∈ [0, aLen), Cond(a[k]) è vera e per ogni i ∈ [0, k) Cond(a[i]) è falsa (nessun elemento precedente la soddisfa);
- caso «non trovato»: k = aLen e per ogni i ∈ [0, aLen) Cond(a[i]) è falsa.

```c
#include <stddef.h>
#include <stdbool.h>

size_t findFirstR(size_t aLen, const int a[], size_t i) {
    if (i == aLen)
        return aLen; // base: ritorna valore sentinella
    if (Cond(a[i]))
        return i; // short-circuit: trovato!
    else
        return findFirstR(aLen, a, i + 1);
}

// involucro
size_t findFirst(size_t aLen, const int a[]) {
    return findFirstR(aLen, a, 0);
}
```

È la stessa struttura di `anyR`, ma invece di `true` restituisce l'indice in cui si è fermata, e invece di `false` il valore `aLen`, che non è un indice valido. Con Cond(x) = x % 2 == 0 e a = [3, 5, 8, 7]: per `i = 0` e `i = 1` la condizione è falsa e si scende; per `i = 2` Cond(8) è vera e si restituisce 2, che risale invariato. Risultato: 2 è l'indice del primo elemento pari. Con a = [3, 5, 7] si arriva al caso base `i = 3` e si restituisce `aLen` = 3: nessun elemento pari. Le tracce delle slide scrivono le chiamate come `findFirstR(aLen, a, i, Cond)`, con un quarto argomento che la funzione non ha: è solo un modo per ricordare la condizione usata (precisazione aggiunta).

## Riepilogo
- Conteggio: caso base 0, combinazione «1 se Cond(a[i]) più il conteggio della coda»; tipo di ritorno `size_t`.
- Minimo e massimo: il caso base restituisce l'elemento neutro (`INT_MAX` per il minimo, `INT_MIN` per il massimo); su un array vuoto il risultato non è un elemento.
- Test universale: allR([]) = true per vacuità, allR([x|xs]) = Cond(x) ⋀ allR(xs), in C con `&&` che si ferma al primo controesempio.
- Test esistenziale: anyR([]) = false, anyR([x|xs]) = Cond(x) ⋁ anyR(xs), in C con `||` che si ferma al primo testimone.
- Ricerca dell'indice: restituisce il primo `i` con Cond(a[i]) vera, oppure la sentinella `aLen`.

Il capitolo 59 applica la ricorsione alle stringhe e generalizza l'indice a un intervallo [left, right) che si può restringere da entrambi i lati.
