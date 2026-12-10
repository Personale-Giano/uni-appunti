# Capitolo 32: Ricerca binaria: ordine, intervalli e invariante di separazione

## Dalla ricerca lineare ai dati ordinati

La ricerca lineare (capitolo 15) scandisce l'array dall'inizio alla fine confrontando la chiave `key` con un elemento alla volta, finché trova il valore o finisce gli elementi. Il costo dipende dalla posizione della chiave:

- caso migliore: la chiave è il primo elemento, 1 iterazione;
- caso peggiore: è l'ultimo oppure manca, N iterazioni;
- caso medio: a metà, circa N / 2 iterazioni, sotto l'ipotesi di distribuzione uniforme.

Il costo è quindi proporzionale alla lunghezza: raddoppiando gli elementi, raddoppiano anche i passi. (precisazione: N / 2 vale per una chiave presente; se la chiave manca servono sempre N confronti.)

Questa è la ricerca lineare nella forma che useremo anche per la ricerca binaria: valore booleano di ritorno, indice scritto in `*pos`, sentinella `aLen` se manca:

```
#include <stddef.h>  // size_t
#include <stdbool.h> // bool
#include <assert.h>  // assert

// Cerca la prima occorrenza di key nell'array a di lunghezza aLen.
// Ritorna true se trovato (e scrive l'indice in *pos),
//         false altrimenti (e imposta *pos al valore sentinella aLen).
bool ricercaLineare(const size_t aLen, const int a[],
                    const int key, size_t* pos)
{
    assert(pos != NULL && (aLen == 0 || a != NULL));
    bool trovato = false;  // ipotesi iniziale H0: non trovato
    *pos = aLen;           // valore sentinella per "non trovato"
    for (size_t i = 0; i < aLen && !trovato; i++) {
        if (a[i] == key) {
            *pos = i;
            trovato = true;
        }
    }
    return trovato;
}
```

Senza alcun ordine l'unica strategia è la scansione completa. Se invece l'array è **ordinato**, cioè a[0] ≤ a[1] ≤ … ≤ a[aLen-1] (non decrescente), un solo confronto in una posizione qualunque dà informazioni su un intero lato dell'array.

## Cosa dice un confronto su un array ordinato

**Proposizione.** Sia a ordinato non decrescente, `key` il valore cercato e m un indice qualsiasi.

- Se a[m] < key, allora a[i] < key per ogni i ≤ m: la chiave, se c'è, sta solo a destra di m.
- Se a[m] ≥ key, allora a[i] ≥ key per ogni i ≥ m: la prima occorrenza della chiave, se c'è, è m oppure sta a sinistra di m.

Dimostrazione: per l'ordine, i ≤ m implica a[i] ≤ a[m] < key; e i ≥ m implica a[i] ≥ a[m] ≥ key.

(In parole povere: se l'elemento che guardo è troppo piccolo, lo sono anche tutti quelli prima; se non è troppo piccolo, non lo è nessuno di quelli dopo.)

Esempio con a = 1, 3, 5, 5, 5, 7, 9 (indici da 0 a 6) e key = 5:

- m = 1: a[1] = 3 < 5, quindi sono troppo piccoli gli elementi con indici 0 e 1, e il 5 va cercato a destra;
- m = 4: a[4] = 5 ≥ 5, quindi tutti gli elementi da 4 in poi sono ≥ 5, e la prima occorrenza non può stare dopo l'indice 4.

Qualunque sia m, il confronto permette di scartare una parte dell'intervallo, a sinistra o a destra. Ripetendo il ragionamento l'intervallo si restringe fino a una singola posizione di frontiera, che dice se la chiave è presente.

## Il problema e il punto di discontinuità

Obiettivo: trovare, se esiste, l'indice della **prima occorrenza** di `key` in a.

- Input: a ordinato non decrescente di lunghezza `aLen`, e il valore `key`.
- Output: l'esito booleano (trovato o no) e l'indice `foundPos`. Se trovato è il minimo i con a[i] == key; se non trovato vale `aLen` (sentinella).

Per darne una definizione matematica si introduce un predicato sugli indici.

**Definizione.** Il **predicato d'ordine** è Q(i) ≡ (key ≤ a[i]), per i ∈ [0, aLen). Il **punto di discontinuità** è k = min{ i ∈ [0, aLen) : Q(i) = 1 }, cioè il più piccolo indice con key ≤ a[k]. Se nessun a[i] è ≥ key, per convenzione k = aLen.

(In parole povere: scrivo 0 sotto gli elementi minori di key e 1 sotto gli altri; poiché l'array è ordinato la riga è 0 0 0 … 0 1 1 1 … 1, e k è il punto dove passa da 0 a 1.)

Q è monotona: dato che a è non decrescente, Q passa da 0 a 1 al più una volta. Con a = 1, 3, 5, 5, 5, 7, 9 e key = 5 la riga è 0 0 1 1 1 1 1, e k = 2. Con key = 6 è 0 0 0 0 0 1 1, e k = 5 (il 7); con key = 10 è tutta 0, e k = aLen = 7.

**Proposizione.** Il punto k risolve il problema:

- se k < aLen e a[k] == key, allora k è l'indice della prima occorrenza di `key`;
- se k == aLen oppure a[k] > key, allora `key` non è presente.

Dimostrazione: per ogni i < k vale a[i] < key, quindi nessuna occorrenza sta prima di k. Se a[k] == key è la prima. Se a[k] > key, tutti gli elementi successivi sono ≥ a[k] > key, quindi la chiave non c'è. Se k == aLen tutti gli elementi sono < key.

(In parole povere: guardo il punto dove la riga di 0 e 1 cambia; se lì c'è proprio `key`, è la prima copia; se lì c'è un valore più grande, o siamo oltre la fine, `key` non c'è.)

Inoltre k è la **posizione di inserimento** che mantiene l'ordine: è dove si dovrebbe inserire `key` perché l'array resti ordinato.

L'obiettivo algoritmico diventa quindi trovare k, poi fare un'ultima verifica su a[k].

## Intervallo di ricerca e invariante di separazione

**Definizione.** L'**intervallo di ricerca** è [left, right), con 0 ≤ left ≤ right ≤ aLen, inizialmente [0, aLen). Rappresenta gli elementi ancora da esaminare. L'**invariante di separazione** è la coppia di proprietà:

1. ∀ i < left : a[i] < key (quindi Q(i) = 0);
2. ∀ i ≥ right : a[i] ≥ key (quindi Q(i) = 1).

(In parole povere: a sinistra di left ho già visto solo elementi troppo piccoli, da right in poi solo elementi abbastanza grandi; la zona incerta è quella in mezzo, e il punto di passaggio sta là dentro.)

All'inizio, con [0, aLen), le proprietà 1 e 2 sono vere per vacuità: non ci sono indici i < 0 né i ≥ aLen. Dalle proprietà 1 e 2 segue che il punto di discontinuità è sempre compreso tra gli estremi: left ≤ k ≤ right. Attenzione: [left, right) contiene gli **elementi** ancora da guardare, mentre k è una **posizione**, e può coincidere con `right` (quando tutto l'intervallo è troppo piccolo).

Quando l'intervallo diventa vuoto, left == right, e allora left == k == right: il punto di discontinuità è determinato. A quel punto la verifica finale è:

- se k < aLen e a[k] == key, k è la prima occorrenza;
- altrimenti (a[k] ≠ key, oppure k == aLen) la chiave non c'è.

## Il dimezzamento e le due decisioni

A ogni passo si sceglie il **punto di mezzo** dell'intervallo:

```
m = left + (right - left) / 2;
```

Si potrebbe scrivere anche `(left + right) / 2`, ma la forma `left + (right - left) / 2` non causa overflow intero quando `left` e `right` sono molto grandi (la somma left + right può superare il massimo rappresentabile, la differenza no). Finché left < right vale left ≤ m < right, quindi `a[m]` è un elemento valido dell'intervallo.

Sulla base di a[m] si decide, preservando l'invariante.

**Caso 1: a[m] < key.** Decisione: `left = m + 1`, nuovo intervallo [m + 1, right). Motivo: per l'ordine ogni i ≤ m ha a[i] ≤ a[m] < key, quindi k sta strettamente a destra di m. L'invariante 1 è preservato (ora gli elementi < key arrivano fino a m), il 2 non cambia.

**Caso 2: a[m] ≥ key.** Decisione: `right = m`, nuovo intervallo [left, m). Motivo: ogni i ≥ m ha a[i] ≥ a[m] ≥ key, quindi k ≤ m. L'invariante 2 è preservato, l'1 non cambia. L'indice m non fa più parte dell'intervallo degli elementi da esaminare, ma resta una possibile posizione di k, perché ora right == m.

In entrambi i casi l'invariante resta vero e l'intervallo si riduce, quindi il ciclo termina: la lunghezza right − left, se positiva, diventa right − m − 1 oppure m − left, entrambe strettamente minori perché left ≤ m < right.

Trappola d'esame: le due decisioni non si possono cambiare a piacere. Con `right = m − 1` l'intervallo [left, m − 1) scarterebbe sia m − 1 sia m, e m nel caso a[m] ≥ key può essere proprio la prima occorrenza (con `size_t` e m = 0 ci sarebbe anche un underflow). Con `left = m` (al posto di m + 1) l'intervallo potrebbe non ridursi mai: con right − left = 1 vale m = left e il ciclo si ripete identico all'infinito.

## Riepilogo

- Su un array ordinato, a[m] < key scarta tutto il lato sinistro fino a m; a[m] ≥ key scarta tutto il lato destro dopo m.
- Si cerca il punto di discontinuità k = min{ i : key ≤ a[i] }, con k = aLen se non esiste; la chiave c'è se e solo se k < aLen e a[k] == key.
- Invariante di separazione: a[i] < key per i < left, a[i] ≥ key per i ≥ right, da cui left ≤ k ≤ right; a intervallo vuoto, left == k == right.
- Punto di mezzo `left + (right - left) / 2`; decisioni `left = m + 1` e `right = m`.
