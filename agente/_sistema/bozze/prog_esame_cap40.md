# Capitolo 40: Esercizi svolti: preparazione all'esame, modello della memoria e invarianti

Sono i 5 esercizi «Modello Memoria» e i 5 «Invarianti» di preparazione all'esame su Moodle. Nei primi si simula un programma e si risponde sul contenuto dei frame; nei secondi si sceglie l'asserzione giusta da un menu. Le risposte non sono date dal corso: sono nostre, controllate eseguendo i programmi. Teoria: capitoli 13 e 28 (stack), 34-36 (correttezza).

## Modello della memoria: come si procede
- Si disegna un frame per ogni chiamata, con i **suoi** parametri e variabili locali.
- Un array passato a una funzione non viene copiato: tutti i frame puntano all'array del chiamante.
- «Prima della disallocazione del frame con `i == k`» vuol dire: quando quella chiamata ha finito anche l'epilogo.
- Il **punto di rientro** è la riga che ha fatto la chiamata: `(A)` solo per la prima, `(B)` per quelle ricorsive.

Trappola d'esame: con caso base `i == aLen` le chiamate sono aLen + 1, perché conta anche quella che non fa nulla.

## Memoria 1: rovesciare un array
```
void m(int aLen, int a[], int i) {   // dal main: a = {1,2,3}; m(3, a, 0);  (A)
    if (i < aLen) {
        int x = a[i];
        m(aLen, a, i+1);             // (B)
        a[aLen - (i+1)] = x;
    }
}
```
In discesa ogni frame salva la sua `x` (1, 2, 3) e l'array non cambia. In risalita: `i == 2` scrive `a[0] = 3`, `i == 1` scrive `a[1] = 2`, `i == 0` scrive `a[2] = 1`.
- `a[1]` alla fine del main: **2**.
- `a[2]` alla fine del frame con `i == 0`: **1**.
- `a[0]` alla fine del frame con `i == 2`: **3**.
- Frame che hanno già scritto in `a` alla fine di quello con `i == 2`: **1**.

## Memoria 2: incrementare in discesa
```
void m(int lenX, int x[], int i) {   // dal main: x = {1,2}; m(2, x, 0);  (A)
    if (i < lenX) {
        x[i]++;
        m(lenX, x, i+1);             // (B)
    }
}
```
L'incremento è nel prologo, quindi quando si arriva a `i == 2` è già tutto fatto.
- `x[0]` alla fine del frame con `i == 2`: **2**.
- Punto di rientro dopo il frame con `i == 1`: **(B)**.
- Chiamate di `m`: **3** (`i` = 0, 1, 2).
- `x[1]` alla fine del main: **3**.

## Memoria 3: riempire una matrice
```
void m(size_t aLen, int a[], size_t bRows, size_t bCols,
       int b[][bCols], size_t bRags[bRows], int i) {
    if (i < aLen) {                  // dal main: a = {2,1,3}, b 3x3, i = 0  (A)
        bRags[i] = a[i];
        for (int k = 0; k < bRags[i]; k++) {
            if (i % 2 == 0) b[i][k] = a[i] - i;
            else            b[i][k] = a[i] + i;
        }
        m(3, a, bRows, bCols, b, bRags, i+1);   // (B)
    }
}
```
Riga 0: due elementi, 2 − 0 = 2. Riga 1: un elemento, 1 + 1 = 2. Riga 2: tre elementi, 3 − 2 = 1.
- `b[1][0]` alla riga (B) con `i == 2`: **2**.
- `bRags[1]` alla riga (B) con `i == 1`: **1**.
- Altezza massima dello stack: main più i frame con `i` = 0, 1, 2, 3, cioè **5**.
- `bRags[2]` alla riga (B) con `i == 2`: **3**.

Le altre celle di `b` non sono mai state scritte: contengono valori indeterminati.

## Memoria 4: somma con azzeramento
```
int ric(size_t lenA, int a[], int i) {   // dal main: v = {10,5,1}; r = ric(3, v, 0);  // (A)
    if (i < lenA) {
        int n = a[i];
        a[i] = 0;
        return n + ric(lenA, a, i+1);    // (B)
    }
    else return 0;
}
```
- `n` nel frame con `i == 1`: **5**. È una copia locale: azzerare `a[1]` non la cambia.
- Valore restituito con `i == 1`: 5 + 1 = **6**; con `i == 2`: 1 + 0 = **1**.
- `v[2]` dopo la riga (A): **0**. L'intero array è azzerato e `r` vale 16.

## Memoria 5: un ciclo che chiama una funzione
```
void x(int l, size_t aRows, size_t aCols,
       bool a[aRows][aCols], size_t aRags[aRows]) {
    aRags[l-1] = l;                  // dal main, a 2x3: x(j+1, 2, 3, a, aRags) per j = 0, 1
    for (int i = l - 1; i >= 0; i--)
        a[l-1][i] = !(l % 2 == 0);
}
```
Con `l = 1`: `aRags[0] = 1` e `a[0][0] = true`. Con `l = 2`: `aRags[1] = 2` e `a[1][1] = a[1][0] = false`.
- `aRags[1]` alla fine: **2**. Chiamate di `x`: **2**.
- Valori `true`: **1**; valori `false`: **2**. Le altre tre celle di `a` non sono inizializzate e non si contano.

## Invarianti: come si sceglie
1. **Array valido**: sempre `aLen==0 || a!=NULL`. Occhio a `a=NULL`, che è un assegnamento.
2. **Indice dentro il ciclo**: `i < aLen`. `i <= aLen` è vero ma troppo debole: non basta per leggere `a[i]`.
3. **Prefisso già visto**: [0, i), con `i` escluso, perché `a[i]` è ancora da guardare.
4. **∃ su prefisso vuoto è falso**, ∀ è vero: un'opzione come `!found && ∃ …` è falsa già a `i == 0`.
5. Se due opzioni sono entrambe vere, si sceglie la **più precisa**.

## Invarianti 1: esiste un elemento uguale a key
Ciclo `while (i < aLen && !found)`; se `a[i] == key` allora `found = true`, altrimenti `i++`.
- Dentro il ciclo: `!found && ∀ j∈[0, i) : (a[j] != key)`.
- Appena trovato: `found && (i < aLen && a[i] == key)`.
- Dopo il ciclo: `(found && i < aLen && a[i] == key) || (!found && i==aLen)`.
- Se trovato, `i` è la prima occorrenza: `found → ∀ j∈[0, i) : (a[j] != key)`.
- Se non trovato: `!found → i == aLen && ∀ j∈[0,i) : a[j] != key`.
- Array vuoto: `(aLen == 0) → !found`.

## Invarianti 2: tutti diversi da key
È lo stesso ciclo con la sentinella rovesciata: `all_diff` parte da `true`.
- Dentro il ciclo: `all_diff && ∀ j∈[0, i) : (a[j] != key)`.
- Trovato un uguale: `!all_diff && (i < aLen && a[i] == key)`. Anche `a[i] == key && !all_diff` è vera, ma non dice che `i` è valido.
- Dopo il ciclo: `(!all_diff && i < aLen && a[i] == key) || (all_diff && i == aLen)`.
- Se falso: `!all_diff → (i < aLen && a[i] == key && ∀ j∈[0, i) : (a[j] != key))`.
- Se vero: `all_diff → (i == aLen && ∀ j∈[0, aLen) : (a[j] != key))`.
- Array vuoto: `(aLen == 0) → (all_diff && i == aLen)`. Anche `(aLen == 0) → all_diff` è vera, ma dice meno.

## Invarianti 3: somma
- Prima del ciclo: `(i == 0) && (s == Σ j∈[0, i) : a[j])`, cioè la somma vuota, 0.
- All'inizio del corpo e di nuovo dopo `s += a[i]; i++;`: `s == Σ j∈[0, i) : a[j]`. La formula è la stessa, perché l'incremento di `i` la rimette a posto.
- Dopo il ciclo: `(i == aLen) && (s == Σ j∈[0, aLen) : a[j])`.
- Array vuoto: `(aLen == 0) → (s == 0)`.

Trappola d'esame: tra `s += a[i]` e `i++` l'invariante è momentaneamente falso (in quel punto vale con [0, i]). Si controlla solo a inizio e a fine giro.

## Invarianti 4: massimo
`maxVal` parte da `INT_MIN`.
- Dentro il ciclo: `(i>0 && ∀ j∈[0, i) : a[j] ≤ maxVal) || (i==0 && maxVal==INT_MIN)`.
- Appena aggiornato, con lo stesso `i`: `maxVal == a[i] && (∀ j∈[0, i) : a[j] < maxVal)`. Il minore è stretto, perché `a[i]` ha superato il vecchio massimo.
- Dopo `i++`: `∀ j∈[0, i) : a[j] ≤ maxVal`, ora con ≤ perché il prefisso contiene il massimo stesso.
- Dopo il ciclo: `(aLen>0) → ((∀ j∈[0, aLen) : a[j] ≤ maxVal) && (∃ j∈[0, aLen) : a[j] == maxVal))`. Il solo ∀ non basta: lo soddisfa anche un numero più grande di tutti.
- `(aLen>0) → (maxVal != INT_MIN || (∃ j∈[0, aLen) : a[j]==INT_MIN))`: il massimo può valere `INT_MIN` se quel valore è davvero nell'array.
- Array vuoto: `(aLen==0) → (maxVal==INT_MIN)`.

## Invarianti 5: array non decrescente
Si parte da `i = 1` e si confrontano `a[i-1]` e `a[i]`.
- Dentro il ciclo: `ordinato → ∀ j∈[1, i) : (a[j-1] ≤ a[j])`. Con `j` da 0 si leggerebbe `a[-1]`.
- Trovata una violazione: `!ordinato && (i < aLen) && (a[i-1] > a[i]) && (∀ j∈[1, i) : a[j-1] ≤ a[j])`.
- Dopo il ciclo, la risposta è `(ordinato && i == aLen) || (!ordinato && i < aLen)`.
- Se vero: `ordinato → ∀ j∈[1, aLen) : (a[j-1] ≤ a[j])`.
- Se falso: `!ordinato → (i > 0 && i < aLen && a[i-1] > a[i] && ∀ j∈[1, i) : a[j-1] ≤ a[j])`.
- Array con 0 o 1 elementi: `(aLen <= 1) → ordinato`. Non si può parlare di `a[1]`, che non esiste.

Attenzione: la risposta «dopo il ciclo» è l'unica sensata tra quelle proposte, ma con `aLen == 0` è falsa: `i` parte da 1 e resta 1, quindi `i == aLen` non vale. Per essere sempre vera dovrebbe dire `i >= aLen` (precisazione).
