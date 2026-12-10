# Capitolo 18: Laboratorio 9 extra: algoritmo di Euclide esteso e slalom sciistico

## L'algoritmo di Euclide

L'algoritmo di Euclide trova il massimo comun divisore (MCD, in inglese GCD) di due interi a e b. Si basa su una relazione ricorsiva di equivalenza e su un caso base:

- MCD(a, b) = MCD(b, a mod b);
- MCD(a, 0) = a.

La relazione riduce a ogni passo la grandezza dei due numeri, fino al caso base (a, 0): è la terminazione. Il codice è quello già visto nell'esercizio 1 (capitolo 16):

```
int mcd_euclideR(int a, int b) {
    // Caso base: b==0
    if (b == 0) {
        return a;
    }
    // Passo induttivo:
    return mcd_euclideR(b, a % b);
}
```

## Euclide esteso

**Definizione.** L'algoritmo di Euclide **esteso** trova, oltre al MCD g di a e b, una coppia di coefficienti (x, y) tali che a·x + b·y = MCD(a, b).

(In parole povere: Euclide ti dà il MCD; la versione estesa ti dice anche «come lo ottieni» sommando un po' di a e un po' di b.)

**Teorema (identità di Bézout).** Per ogni coppia di interi a, b non entrambi nulli esistono x, y interi con a·x + b·y = MCD(a, b) (MCD positivo; il codice con operandi negativi può restituirlo cambiato di segno, vedi sotto). L'algoritmo di Euclide esteso ne costruisce una coppia.

(In parole povere: il MCD si può sempre «fabbricare» come una combinazione di a e b con coefficienti interi, anche negativi; l'algoritmo trova i coefficienti.)

**Caso base.** MCD(a, 0) = a, e a·x + 0·y = a vale con (x, y) = (1, 0).

**Passo.** Sia r = a mod b = a − ⌊a/b⌋·b. Si vuole una soluzione (x, y) di a·x + b·y = MCD(a, b) = MCD(b, r). La ricorsione restituisce una coppia (x′, y′) per la coppia ridotta: b·x′ + r·y′ = MCD(b, r). Sostituendo r:

- b·x′ + r·y′ = b·x′ + (a − ⌊a/b⌋·b)·y′ = a·y′ + b·(x′ − ⌊a/b⌋·y′).

Quindi vale a·y′ + b·(x′ − ⌊a/b⌋·y′) = MCD(a, b): la coppia cercata è **x = y′, y = x′ − ⌊a/b⌋·y′**.

```
int mcd_euclideExtR(int a, int b, int* pX, int* pY) {
    // Caso base: b==0
    if (b == 0) {
        *pX = 1;
        *pY = 0;
        return a;
    }
    // Passo induttivo:
    int x1, y1;
    int mcd = mcd_euclideExtR(b, a % b, &x1, &y1);
    *pX = y1;
    *pY = x1 - (a / b) * y1;
    return mcd;
}
```

I coefficienti si calcolano **risalendo** (epilogo, capitolo 28 di Programmazione): servono `x1` e `y1` ritornati dalla chiamata ricorsiva. Esempio con a = 3 e b = 5, scendendo (3, 5) → (5, 3) → (3, 2) → (2, 1) → (1, 0), poi risalendo:

- (1, 0): MCD 1, x = 1, y = 0;
- (2, 1): x = y1 = 0, y = x1 − (2/1)·y1 = 1 − 0 = 1; infatti 2·0 + 1·1 = 1;
- (3, 2): x = 1, y = 0 − (3/2)·1 = −1; infatti 3·1 + 2·(−1) = 1;
- (5, 3): x = −1, y = 1 − (5/3)·(−1) = 2; infatti 5·(−1) + 3·2 = 1;
- (3, 5): x = 2, y = −1 − (3/5)·2 = −1; infatti 3·2 + 5·(−1) = 1.

Risultato: MCD(3, 5) = 1 con (x, y) = (2, −1).

(precisazione: le slide scrivono ⌊a/b⌋ (parte intera inferiore), il codice usa la divisione `/` del C, che tronca verso zero. Per a ≥ 0 e b > 0 coincidono; in generale il C garantisce (a/b)·b + a % b == a, quindi la relazione r = a − (a/b)·b e le formule restano giuste. Con operandi negativi il MCD restituito può essere negativo, per esempio −6 con a = 12, b = −18.)

## Problema: un'unica soluzione con x + y = c

Dati a, b, d ∈ ℤ e c ∈ ℕ, si cercano x, y ∈ ℤ tali che:

- (A) a·x + b·y = d;
- (B) x + y = c.

Siano g il MCD di (a, b) e (x_{base}, y_{base}) la coppia ottenuta con Euclide esteso, cioè a·x_{base} + b·y_{base} = g (identità di Bézout).

**Proposizione.** Siano a, b non entrambi nulli. L'equazione (A) ha soluzioni intere se e solo se g divide d. In tal caso, posti x_{0} = (d · x_{base}) / g, y_{0} = (d · y_{base}) / g, δ_{x} = b / g e δ_{y} = a / g, le soluzioni intere di (A) sono tutte e sole le coppie

x = x_{0} + k·δ_{x}, y = y_{0} − k·δ_{y}, con k ∈ ℤ.

(In parole povere: se g non divide d, il lato sinistro è sempre un multiplo di g e non può valere d; se divide, si «scala» la coppia di Bézout di d/g e poi ci si sposta lungo la retta delle soluzioni a passi (+δx, −δy).)

Dimostrazione: se g non divide d, a·x + b·y è multiplo di g per ogni x, y interi e non può essere d. Se g divide d, (x_{0}, y_{0}) è una soluzione: a·x_{0} + b·y_{0} = (d/g)·(a·x_{base} + b·y_{base}) = d. Aggiungere (k·δx, −k·δy) non cambia il valore: a·k·b/g − b·k·a/g = 0. Viceversa, se (x, y) è un'altra soluzione, a·(x − x_{0}) + b·(y − y_{0}) = 0, cioè (a/g)·(x − x_{0}) = −(b/g)·(y − y_{0}); poiché a/g e b/g sono coprimi, b/g divide x − x_{0} (lemma di Euclide), da cui x − x_{0} = k·δx e, sostituendo e semplificando per b/g, y − y_{0} = −k·δy. Se b = 0 si ha δx = 0: dalla (A) segue x = x_{0}, con y libero, coerente con la famiglia (δy = ±1).

(precisazione: le slide, nel secondo punto, scrivono «viceversa, se g divide d, allora il problema non ammette soluzioni intere»: è un refuso, la condizione è «se g **non** divide d».)

Nel piano le soluzioni intere stanno su una retta, a passi (+δx, −δy): …, (x_{0} − δx, y_{0} + δy), (x_{0}, y_{0}), (x_{0} + δx, y_{0} − δy), (x_{0} + 2·δx, y_{0} − 2·δy), …

### Imporre il vincolo B

Si cerca il valore di k per cui x + y = c:

- (x_{0} + k·δx) + (y_{0} − k·δy) = c;
- k·(δx − δy) = c − x_{0} − y_{0};
- **k = (c − x_{0} − y_{0}) / (δx − δy)**.

Se (δx − δy) divide (c − x_{0} − y_{0}), k è intero e il problema ha una soluzione intera. Altrimenti k è razionale e c'è solo una soluzione razionale, non intera. La coppia (x, y) ottenuta è **unica**: se ci sono altri vincoli, per esempio x e y non negativi, e la coppia non li rispetta, il problema non ha soluzione, perché non ce ne sono altre.

Trappole d'esame:

- se a == b allora δx = δy e il denominatore è 0: (B) diventa a·c = d e le soluzioni non sono più uniche (ogni x tra 0 e c va bene quando d = a·c): il caso va trattato a parte; anche g = 0 (a = b = 0) è un caso degenerato;
- il prodotto d·x_{base} può andare in overflow su `int`: il codice sotto calcola (d/g)·xb, che è lo stesso valore, in `long long`;
- g divide d si verifica con `d % g == 0`; la divisione (d · x_{base}) / g è esatta solo dopo questo controllo.

Esempio: a = 3, b = 5, c = 4, d = 14. Euclide esteso dà g = 1 e (x_{base}, y_{base}) = (2, −1). Allora x_{0} = 14·2 = 28 e y_{0} = 14·(−1) = −14. Poi δx = 5, δy = 3 e k = (4 − 28 + 14) / (5 − 3) = −10 / 2 = −5. Quindi x = 28 + (−5)·5 = 3 e y = −14 − (−5)·3 = 1: 3·3 + 5·1 = 14 e 3 + 1 = 4. Con d = 13: x_{0} = 26, y_{0} = −13, k = (4 − 26 + 13) / 2 = −9/2, non intero: nessuna soluzione intera.

## Es 8: slalom sciistico (Moodle: Lab09-Es3)

Un esercizio su Moodle (specifica e codice da completare non sono nelle slide). Il testo: uno sciatore affronta una discesa di lunghezza c. Per ogni unità di c può scendere a destra, spostandosi orizzontalmente di a metri, o a sinistra, spostandosi di b metri. Partendo dalla posizione orizzontale 0, si devono determinare le combinazioni di x discese a destra e y a sinistra per raggiungere una posizione finale d compresa tra d1 e d2, che sono i limiti delle porte del traguardo.

La formulazione con Euclide esteso è:

- A. a·x + b·y = d;
- B. x + y = c;
- C. x ≥ 0, y ≥ 0, d ∈ [d1, d2).

La (A) si riconduce all'identità di Bézout, con l'algoritmo esteso di questo capitolo. La (B) dice che le unità della discesa sono tutte usate o a destra o a sinistra. Per ogni d nell'intervallo [d1, d2) c'è al più una coppia (x, y), quella del problema precedente.

Ipotesi (da verificare sulla specifica): `a` e `b` sono i due spostamenti orizzontali con segno; se `b` è dato come lunghezza positiva e a sinistra si va indietro, nell'equazione si usa −b al posto di b. Funzione possibile (non nelle slide), che fa i passaggi sopra e controlla il vincolo C sulle quantità:

```
// true se a != b ed esistono x, y interi >= 0 con a*x + b*y == d e
// x + y == c; in tal caso li scrive in *pX e *pY.
// Il caso a == b non è gestito (ritorna false). Servono <stdbool.h> e <stdio.h>.
bool slalom_soluzione(int a, int b, int c, int d, int* pX, int* pY) {
    if (a == b) {
        return false;            // caso degenerato (denominatore 0): a parte
    }
    int xb, yb;
    int g = mcd_euclideExtR(a, b, &xb, &yb);
    if (d % g != 0) {
        return false;            // g non divide d: (A) senza soluzioni intere
    }
    const long long x0 = (long long)(d / g) * xb;   // d / g è esatto
    const long long y0 = (long long)(d / g) * yb;
    const long long dx = b / g;
    const long long dy = a / g;
    const long long num = c - x0 - y0;
    const long long den = dx - dy;   // != 0 perché a != b
    if (num % den != 0) {
        return false;            // k non intero
    }
    const long long k = num / den;
    const long long x = x0 + k * dx;
    const long long y = y0 - k * dy;
    if (x < 0 || y < 0) {
        return false;            // vincolo C
    }
    *pX = (int)x;
    *pY = (int)y;
    return true;
}
```

Per le porte del traguardo si prova ogni d da d1 a d2 − 1 e si stampano le coppie trovate (se la specifica vieta i cicli si può scrivere la scansione di d in modo ricorsivo, con lo schema del capitolo 17, adattato):

```
for (int d = d1; d < d2; d++) {
    int x, y;
    if (slalom_soluzione(a, b, c, d, &x, &y)) {
        printf("d=%d: %d destra, %d sinistra\n", d, x, y);
    }
}
```

Esempio con a = 3, b = 5, c = 4 e porte [12, 21): le posizioni raggiungibili sono d = 12 (x = 4, y = 0), 14 (3, 1), 16 (2, 2), 18 (1, 3) e 20 (0, 4); le altre non hanno soluzione, perché con x + y = 4 vale d = 3x + 5(4 − x) = 20 − 2x, sempre pari.

## Riepilogo

- Euclide: MCD(a, 0) = a, MCD(a, b) = MCD(b, a mod b). Euclide esteso: caso base (x, y) = (1, 0); passo x = y′, y = x′ − (a/b)·y′, calcolato risalendo.
- Se g divide d, a·x + b·y = d ha come soluzioni x = x_{0} + k·δx, y = y_{0} − k·δy, con x_{0} = d·x_{base}/g, y_{0} = d·y_{base}/g, δx = b/g, δy = a/g; se g non divide d non ne ha.
- Con il vincolo x + y = c: k = (c − x_{0} − y_{0}) / (δx − δy), intero oppure niente soluzione; la coppia è unica, poi si controllano x, y ≥ 0.
- Casi degenerati: a == b (denominatore 0), a = b = 0 (g = 0), overflow di d·x_{base}.
- Slalom: per ogni d in [d1, d2) si applica la funzione; il testo preciso dell'esercizio sta su Moodle.
