# Capitolo 20: Laboratorio 10: ricerca dicotomica e radice quadrata

## La ricerca dicotomica

**Definizione.** La **ricerca dicotomica** (o binaria) procede per **dimezzamenti** dell'intervallo di indici [left, right): a ogni passo guarda l'elemento di mezzo e, in base a un criterio, tiene **una sola** delle due metà. Funziona solo se la sequenza è **ordinata**.

(In parole povere: come cercare una parola nel dizionario. Apro a metà, vedo se la parola viene prima o dopo, e butto via la metà sbagliata.)

Nella forma delle slide il caso base è «abbiamo raggiunto il valore cercato (se esiste)». In una funzione ricorsiva questo dà **due** casi base: elemento di mezzo uguale alla chiave (trovato) oppure intervallo vuoto (non c'è). Teoria, invariante e costo sono nei capitoli 32 e 33 di Programmazione: con aLen elementi si esaminano al più ⌊log_{2} aLen⌋ + 1 elementi di mezzo.

## Es 3: ricerca binaria (Moodle: Lab10-Es1)

Il testo dell'esercizio è solo su Moodle (quiz «Lab10-Es1 Ricerca binaria») e non è stato letto: le slide dicono soltanto di completare il programma e che l'array letto in input non viene stampato, perché può essere molto grande. La funzione qui sotto è quindi un'**ipotesi**: nome, parametri e formato di input e output vanno adattati al codice di Moodle.

```
// Ritorna true se key è in a[left, right), e scrive l'indice in *pPos.
// Precondizione: a ordinato in senso non decrescente.
bool ricerca_binariaR(const int a[], const int key,
                      const size_t left, const size_t right,
                      size_t* pPos) {
    if (left >= right) {
        return false;                       // intervallo vuoto: non c'è
    }
    const size_t mid = left + (right - left) / 2;
    if (a[mid] == key) {
        *pPos = mid;                        // caso base: trovato
        return true;
    }
    if (a[mid] < key) {                     // key, se c'è, sta a destra
        return ricerca_binariaR(a, key, mid + 1, right, pPos);
    }
    return ricerca_binariaR(a, key, left, mid, pPos);   // sta a sinistra
}

bool ricerca_binaria(const size_t aLen, const int a[],
                     const int key, size_t* pPos) {   // involucro
    return ricerca_binariaR(a, key, 0, aLen, pPos);
}
```

Cose da notare:

- `mid = left + (right - left) / 2` e non `(left + right) / 2`: la somma può andare in overflow, la differenza no (capitolo 32 di Programmazione);
- finché left < right vale left ≤ mid < right: `a[mid]` è sempre un elemento valido;
- le due metà [mid + 1, right) e [left, mid) **escludono** `mid`, già controllato: l'intervallo si accorcia sempre e la ricorsione termina;
- è una ricorsione di coda: il risultato risale invariato, senza epilogo.

Traccia con a = 4, 8, 15, 16, 23, 42 (indici 0-5):

- key = 23: [0, 6), mid = 3, a[3] = 16 < 23 → [4, 6), mid = 5, a[5] = 42 > 23 → [4, 5), mid = 4, a[4] = 23: trovato in 4;
- key = 5: [0, 6), mid = 3, 16 > 5 → [0, 3), mid = 1, 8 > 5 → [0, 1), mid = 0, 4 < 5 → [1, 1) vuoto: non trovato;
- key = 50 (oltre il massimo): [0, 6) → [4, 6) → [6, 6): non trovato, e `a[6]` non viene mai letto.

Trappola d'esame: con i **duplicati** questa versione trova **un** indice della chiave, non per forza il primo. Con a = 1, 3, 5, 5, 5, 7, 9 e key = 5 il primo `mid` è 3 e la funzione si ferma lì, anche se la prima occorrenza è in 2. Per la prima occorrenza serve la versione del capitolo 33 di Programmazione, che con a[mid] == key non si ferma ma prosegue a sinistra (`lowerBoundR`). Se il testo di Moodle chiede la prima occorrenza, si usa quella.

## Es 4: somma di due (Moodle: Lab10-Es2)

Anche questo testo è solo su Moodle (quiz «Lab10-Es2 Somma di due»). Dalle slide: dato un array **ordinato** e un valore, la funzione `trova_coppia` dice se esiste una coppia di elementi che somma al valore e, se sì, ne scrive gli indici in `*pIndex1` e `*pIndex2`. Esempio delle slide, con a = 4, 8, 15, 16, 23, 42:

- 31 = 8 + 23: `trova_coppia` ritorna true con `*pIndex1` = 1 e `*pIndex2` = 4;
- nessuna coppia somma a 40: ritorna false.

L'ordine dei parametri è un'ipotesi, come l'idea che i due elementi debbano stare in posizioni diverse. La soluzione proposta lavora su [left, right) e lo **restringe dai due lati**: la coppia candidata è sempre (a[left], a[right − 1]), il più piccolo e il più grande rimasti.

- Caso base: meno di due elementi (right − left < 2), nessuna coppia: false.
- Se a[left] + a[right − 1] == somma: trovata.
- Se la somma è **troppo piccola**: a[left] non può far coppia con nessuno, perché il suo compagno più grande, a[right − 1], non basta. Si scarta a[left]: [left + 1, right).
- Se è **troppo grande**: a[right − 1] non può far coppia con nessuno, perché anche con il più piccolo, a[left], si supera. Si scarta a[right − 1]: [left, right − 1).

```
bool trova_coppiaR(const int a[], const int somma,
                   const size_t left, const size_t right,
                   size_t* pIndex1, size_t* pIndex2) {
    if (left + 1 >= right) {
        return false;                        // 0 o 1 elementi: nessuna coppia
    }
    const int s = a[left] + a[right - 1];
    if (s == somma) {
        *pIndex1 = left;                     // trovata
        *pIndex2 = right - 1;
        return true;
    }
    if (s < somma) {                         // troppo piccola: scarto a[left]
        return trova_coppiaR(a, somma, left + 1, right, pIndex1, pIndex2);
    }
    return trova_coppiaR(a, somma, left, right - 1, pIndex1, pIndex2);
}

bool trova_coppia(const size_t aLen, const int a[], const int somma,
                  size_t* pIndex1, size_t* pIndex2) {
    return trova_coppiaR(a, somma, 0, aLen, pIndex1, pIndex2);
}
```

Il caso base si scrive `left + 1 >= right` e non `right - left < 2`, come per `capovolgi_array` (capitolo 17): con `size_t` è la forma che non dà sorprese.

Traccia con somma = 31: [0, 6): 4 + 42 = 46 > 31 → [0, 5): 4 + 23 = 27 < 31 → [1, 5): 8 + 23 = 31, trovata con indici 1 e 4, come nelle slide. Con somma = 40: 46 > 40 → [0, 5): 27 → [1, 5): 31 → [2, 5): 38 → [3, 5): 16 + 23 = 39 < 40 → [4, 5), un solo elemento: false. Ogni passo scarta un elemento, quindi le chiamate sono circa aLen: costo lineare. La soluzione è stata confrontata con la ricerca di tutte le coppie su 3000 array ordinati casuali (anche con negativi e duplicati): gli esiti coincidono.

Un'alternativa, più vicina al titolo «ricerca dicotomica»: per ogni i si cerca somma − a[i] con la ricerca binaria in [i + 1, aLen). Sull'esempio dà la stessa coppia (1, 4), ma costa circa aLen · log_{2} aLen confronti; e se le coppie valide sono più di una, le due versioni possono trovarne due diverse. Il test di Moodle potrebbe richiederne una precisa: va controllato sul testo.

## Ricorsione aritmetica dicotomica: la radice quadrata

La stessa idea vale sui **numeri reali**: invece di un intervallo di indici si dimezza un intervallo [left, right) di ℝ che contiene la soluzione.

Sia n ≥ 0 e [left, right) un intervallo che contiene √n. Sia mid = (left + right) / 2 il punto medio, preso come approssimazione di √n:

- se mid² > n, allora √n ∈ [left, mid);
- se mid² ≤ n, allora √n ∈ [mid, right).

Si dimezza finché l'ampiezza right − left non diventa minore di un ε piccolo, e si restituisce l'ultimo mid. L'errore è al più metà dell'ampiezza finale, quindi minore di ε.

## Es 5: radice quadrata (`sqrtR.c`)

L'involucro `radice_quadrata` è già scritto: controlla n ≥ 0 con `assert` e sceglie l'intervallo iniziale. Va completata la funzione ricorsiva.

```
double radice_quadrata_dicR(const double n, const double epsilon,
                            const double left, const double right)
{
    const double mid = (left + right) / 2;
    if (right - left < epsilon) {
        return mid;                          // caso base: intervallo abbastanza stretto
    }
    if (mid * mid > n) {
        return radice_quadrata_dicR(n, epsilon, left, mid);   // sqrt(n) a sinistra
    }
    return radice_quadrata_dicR(n, epsilon, mid, right);      // sqrt(n) a destra
}
```

La riduzione non toglie un elemento ma **dimezza** l'ampiezza: partendo da n = 125 con ε = 0,00001 servono 25 chiamate (125 / 2^{24} ≈ 0,0000075 < ε). Il caso base non è «trovato esattamente»: con i `double` non si confronta mai `mid * mid == n`, ci si ferma quando l'approssimazione è abbastanza buona.

L'intervallo iniziale dell'involucro:

- n ≥ 1: [0, n), perché 1 ≤ √n ≤ n;
- n < 1: [n, 1), perché per 0 ≤ n < 1 vale n ≤ √n < 1 (per esempio √0,25 = 0,5 > 0,25).

(precisazione: il disegno delle slide parte sempre da [0, n), che va bene solo per n ≥ 1; con n < 1 la radice è maggiore di n e starebbe fuori. L'involucro del codice iniziale tratta già i due casi. Con n = 1 la radice coincide con l'estremo escluso right = 1; il risultato resta entro ε.)

Output del `main`, con ε = 0,00001 (ricavato simulando il programma): tutte le 14 righe sono `[ok]`. Alcune:

```
Radice quadrata dicotomica
[ok]  n=  0.00 sqrt= 0.0000  radice_quadrata= 0.0000
[ok]  n=  0.32 sqrt= 0.5657  radice_quadrata= 0.5657
[ok]  n=  2.00 sqrt= 1.4142  radice_quadrata= 1.4142
[ok]  n=  3.00 sqrt= 1.7321  radice_quadrata= 1.7320
[ok]  n=125.00 sqrt=11.1803  radice_quadrata=11.1803
```

Per n = 3 le due colonne differiscono nella quarta cifra (1.7321 contro 1.7320), ma è `[ok]`: la stampa arrotonda a 4 decimali e la vera differenza è sotto 0,00001. Su Linux si compila con `gcc -Wall sqrtR.c -o sqrtR -lm`: `-lm` collega le funzioni di `math.h`.

## Riepilogo

- Ricerca dicotomica: array ordinato, `mid = left + (right - left) / 2`, due casi base (trovato, intervallo vuoto), ricorsione su [mid + 1, right) o [left, mid); con duplicati trova un indice qualsiasi della chiave.
- Somma di due (ipotesi): coppia (a[left], a[right − 1]); somma piccola → left + 1, grande → right − 1; caso base `left + 1 >= right`.
- Radice quadrata: intervallo reale che contiene √n, mid² > n → [left, mid), altrimenti [mid, right); stop quando right − left < ε; intervallo iniziale [0, n) se n ≥ 1, [n, 1) se n < 1.
- Gli esercizi 3 e 4 hanno il testo solo su Moodle: le funzioni qui sono ipotesi da adattare.
