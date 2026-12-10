# Capitolo 36: Triple di Hoare, correttezza dei cicli ed esercizi

## La catena della correttezza

Ogni programma, e ogni ciclo, si descrive come una catena logica di condizioni che legano ciò che è vero prima, durante e dopo l'esecuzione: le **precondizioni** assicurano un punto di partenza valido, gli **invarianti** garantiscono che ogni passo resti coerente, le **postcondizioni** certificano che l'obiettivo è raggiunto. Un programma corretto è una catena in cui ogni istruzione mantiene valide le condizioni (pre, invarianti, post) e il ragionamento che le lega (capitoli 34 e 35).

## La tripla di Hoare

**Definizione.** Una **tripla di Hoare** è {P} C {Q}, dove {P} è la precondizione (ipotesi iniziale), C è il programma o ciclo (il corpo eseguibile) e {Q} è la postcondizione (risultato atteso). Significa: se P è vera prima dell'esecuzione di C, e C termina, allora Q è vera dopo l'esecuzione. (Hoare, 1969.)

(In parole povere: «se parto da una situazione che soddisfa P e il programma finisce, allora arrivo a una situazione che soddisfa Q»; è un contratto, non un'esecuzione.)

La tripla garantisce la correttezza **parziale**: se C non termina non dice nulla. La **terminazione** si dimostra a parte, di solito mostrando che una quantità intera non negativa diminuisce strettamente a ogni iterazione (aLen − i in una scansione, right − left nella ricerca binaria del capitolo 32); insieme alla correttezza parziale dà la correttezza totale (capitolo 15).

Per un ciclo `while`, la correttezza si costruisce mostrando che un invariante I(i), parametrico sull'indice, resta vero all'interno del ciclo:

```
{P} init; I(0); while (condizione) { I(i); corpo; I(i+1) }; I(i_{finale}); {Q}
```

**Proposizione.** (Regola dell'invariante di ciclo.) Se valgono queste tre condizioni, il ciclo è parzialmente corretto rispetto a {P} … {Q}:

- **base**: I(0) vale prima di entrare nel ciclo, cioè l'inizializzazione è coerente con il prefisso vuoto (P ∧ init ⇒ I(0));
- **passo**: I(i) ∧ condizione ⇒ I(i + 1), cioè ogni iterazione preserva l'invariante (precisazione: tra le due formule c'è l'esecuzione del corpo, quindi è una tripla {I(i) ∧ condizione} corpo {I(i + 1)}, non un'implicazione logica);
- **fine**: I(i_{finale}) ∧ ¬condizione ⇒ Q, cioè quando il ciclo termina l'invariante, insieme alla condizione di uscita, implica la postcondizione.

(In parole povere: è un'induzione sulle iterazioni: la base è il giro zero, il passo è «se vale all'inizio di un giro vale anche all'inizio del successivo», e alla fine la proprietà basta a concludere.)

Esempio già visto con la ricerca binaria (capitolo 32): P è «a ordinato», l'invariante è la coppia di separazione (a[i] < key per i < left, a[i] ≥ key per i ≥ right), l'uscita è left == right, e la postcondizione è left == k.

## La tripla tradotta in C

Le condizioni diventano `assert` nelle tre fasi dell'algoritmo:

- **inizio**: `assert(P);` dati e argomenti validi, invarianti sul prefisso vuoto;
- **passo**: `assert(I(i));` l'invariante è vero a ogni controllo, prima e dopo ogni iterazione;
- **fine**: `assert(Q);` il risultato rispetta la specifica; Q è implicata logicamente da I(i_{finale}) all'uscita.

Esempio completo per `sommaArray` (notazione logica estesa del capitolo 34):

```
// { P } Precondizione
assert(aLen == 0 || a != NULL);    // L'array è valido
int s = 0;
size_t i = 0;
// { I(i) } Invariante, a ogni controllo del ciclo
while (i < aLen) {
    assert(s == Σ j∈[0,i) : a[j]); // s è la somma del prefisso [0,i)
    s += a[i];
    i++;
}
// { Q } Postcondizione
assert(s == Σ j∈[0,aLen) : a[j]);  // Alla fine s è la somma di tutto l'array
return s;
```

La correttezza non è una proprietà automatica del codice: è il risultato di un ragionamento coerente che collega precondizioni, invarianti e postcondizioni al codice. Le asserzioni rendono visibile il ragionamento, chiariscono le ipotesi, eliminano ambiguità e documentano le proprietà richieste. Non servono solo a dimostrare la correttezza: permettono anche il **rilevamento precoce** di violazioni delle assunzioni, trasformando errori nascosti in condizioni chiaramente individuabili.

Trappola d'esame: le espressioni dentro `assert` non devono avere effetti collaterali (capitolo 14): compilando con `-DNDEBUG` le asserzioni spariscono, e con esse l'effetto.

## Esercizi svolti

Per ogni scansione si sceglie la formula giusta per l'invariante (INV), la precondizione o la postcondizione. Le risposte sono quelle del docente; accanto a ciascuna, perché le altre non vanno (molte opzioni sbagliate sono vere solo per vacuità, perché dentro il ciclo la sentinella ha un valore fisso).

**1. Somma parziale.** `s += a[i]; i++` dentro `while (i < aLen)`, con s somma del prefisso già elaborato. Risposta: **s == Σ j∈[0,i) : a[j]**.

- s == Σ j∈[0,aLen) : a[j]: è la postcondizione, non vale a metà ciclo (a i = 0 è s == 0, mentre la somma dell'intero array in generale no);
- Σ j∈[1,i): salta a[0];
- Σ j∈[0,i]: include a[i], che non è ancora stato sommato.

**2. Ricerca di un elemento.** `while (i < aLen && !found)`, con «finché found è falso, nessuno degli elementi esaminati è uguale a key». Risposta: **!found → ∀ j∈[0,i) : a[j] != key**.

- `found → ∀ …` ha la premessa invertita: dentro il ciclo found è sempre falso, quindi sarebbe vera per vacuità e non direbbe nulla di ciò che la specifica chiede;
- `!found → ∃ j∈[0,i) : a[j] == key` è falsa già a i = 0, dove il prefisso è vuoto;
- `!found && a[i] == key` non è un invariante: a[i] non è ancora stato guardato.

**3. Tutti positivi.** `if (a[i] <= 0) allPos = false; else i++;`. Risposta: **allPos → ∀ j∈[0,i) : a[j] > 0**.

- `!allPos → …` ha la premessa invertita;
- `allPos → ∃ …` è falsa a i = 0 (nessun elemento nel prefisso vuoto);
- `∀ j∈[0,aLen) : a[j] >= 0` parla di tutto l'array (non ancora visto) e usa ≥ invece di >.

**4. Array non decrescente.** Prefisso [1, i) delle coppie. Risposta: **ordinato → ∀ j∈[1,i) : a[j-1] ≤ a[j]**.

- `ordinato → ∃ …` è falsa a i = 1;
- `!ordinato → ∀ … a[j-1] > a[j]` non esprime la specifica: dentro il ciclo `ordinato` è sempre vero (premessa falsa, vera per vacuità), e dopo la violazione sarebbe falsa appena il prefisso contiene una coppia in ordine (i ≥ 2), perché le coppie prima della violazione sono in ordine, non invertite;
- l'ultima parte da j = 0 (legge a[−1]) e riguarda tutto l'array.

**5. Array valido.** Risposta: **aLen == 0 || a != NULL**.

- `a == NULL || aLen == 0` accetta ogni puntatore nullo, anche con aLen > 0, e rifiuta ogni array non vuoto valido;
- `aLen > 0 && a == NULL` è proprio il caso illegale;
- `aLen == 0 && a != NULL` rifiuta ogni array non vuoto.

**6. Esiste un elemento nullo.** Risposta: **!existsZero → ∀ j∈[0,i) : a[j] != 0**.

- `existsZero → ∃ j∈[0,i) …` dentro il ciclo ha la premessa sempre falsa e, quando existsZero diventa vero, lo zero è in a[i], fuori da [0, i);
- `!existsZero → ∃ … a[j] != 0` è falsa a i = 0;
- `existsZero && a[i] == 0` è falsa all'inizio del corpo (existsZero è falso).

**7. Massimo.** Risposta: **∀ j∈[0,i) : a[j] ≤ maxVal**.

- `∃ j∈[0,i) : a[j] ≤ maxVal` è falsa a i = 0 (prefisso vuoto) ed è comunque troppo debole (non dice che maxVal è maggiore di tutti);
- `∀ j∈[0,aLen) : a[j] ≤ maxVal` vale solo a fine ciclo;
- `maxVal == a[i]` è falsa in generale.

**8. Conteggio dei pari.** Risposta: **count == |{ j∈[0,i) : a[j] % 2 == 0 }|** (`|…|` è la cardinalità).

- l'intervallo [0, i] include a[i], non ancora contato (a i = 0 conterebbe già a[0]);
- `count == Σ j∈[0,i) : a[j]` somma i valori invece di contare;
- `∀ j∈[0,i) : a[j] % 2 == 0` dice che tutti sono pari.

**9. Somma completa, postcondizione (con `for`).** Risposta: **(i == aLen) && (s == Σ j∈[0,aLen) : a[j])**.

- `Σ j∈[0,i) : a[i]` ha a[i] al posto di a[j] e a[aLen] sarebbe fuori dall'array;
- `(i == aLen) → s == a[aLen-1]` dice che la somma è l'ultimo elemento;
- l'ultima salta a[0] e afferma i < aLen, falso all'uscita del `for`.

**10. Fine della ricerca.** Risposta: **(found && i < aLen && a[i] == key) || (!found && i == aLen)**.

- la prima formula è sempre falsa all'uscita: il primo disgiunto afferma found && a[i] != key (contraddittorio), il secondo !found && i < aLen && a[i] == key è impossibile perché senza `found` si esce solo con i == aLen;
- `found → i == aLen` è falsa quando si trova (i < aLen);
- `(i == 0) → !found` è falsa se a[0] == key.

**11. Tutti negativi.** Risposta: **tuttiNeg ↔ ∀ j∈[0,aLen) : a[j] < 0**.

- `tuttiNeg → ∃ …` è falsa con l'array vuoto (tuttiNeg vale `true`, l'∃ è falso);
- `tuttiNeg → ∀ … a[j] <= 0` è vera ma troppo debole: dà un solo verso dell'↔ e con ≤ non distingue i negativi dagli zeri, quindi non dice quando tuttiNeg deve essere falso;
- l'ultima confronta gli elementi con aLen, senza senso.

Serve l'↔: l'implicazione sola direbbe che tuttiNeg vero implica negativi, ma non che tuttiNeg falso implica un controesempio.

**12. Minimo.** `minVal` parte da `INT_MAX`. Risposta: **(aLen > 0 → (∀ j∈[0,aLen) : a[j] ≥ minVal) ∧ (∃ j∈[0,aLen) : a[j] == minVal)) ∧ (aLen == 0 → minVal == INT_MAX)**.

- minVal è minore o uguale a tutti, e coincide con uno di loro (come nella postcondizione «forte» del capitolo 14);
- l'array vuoto lascia la sentinella `INT_MAX`;
- l'opzione 2 afferma minVal != INT_MAX con array vuoto, contro la specifica, e usa a[i] fuori dall'array; l'opzione 3, `minVal == a[aLen-1]`, confonde il minimo con l'ultimo elemento; l'opzione 4 usa `>` stretto (il minimo stesso non sarebbe maggiore di minVal) e minVal != INT_MAX, falso con array vuoto o con elementi uguali a INT_MAX.

Nota (precisazione): `INT_MAX` e `INT_MIN` stanno in `<limits.h>`.

## Riepilogo

- {P} C {Q}: se P è vera prima e C termina, Q è vera dopo (correttezza parziale; la terminazione si dimostra a parte).
- Regola per i cicli: base I(0), passo I(i) ∧ condizione ⇒ I(i + 1), fine I(i_{finale}) ∧ ¬condizione ⇒ Q.
- In C: `assert(P)` all'inizio, `assert(I(i))` a ogni controllo del ciclo, `assert(Q)` alla fine; niente effetti collaterali nelle `assert`.
- Per riconoscere un invariante: vale a i = 0 sul prefisso vuoto (attenzione agli ∃), non guarda a[i] non ancora esaminato, parla del prefisso [0, i) e non dell'array intero.
