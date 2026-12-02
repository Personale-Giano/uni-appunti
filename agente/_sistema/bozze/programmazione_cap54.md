# Capitolo 54: La Ricorsione nello Stack: Espansione e Contrazione
## Un frame per ogni chiamata
Nei capitoli 30 e 31 si è visto che, quando una funzione viene chiamata, il sistema crea nello stack un **record di attivazione** (o **stack frame**) che contiene i parametri della funzione, le sue variabili locali e i dati di controllo che servono per «tornare indietro» al chiamante. Con la ricorsione non cambia nulla: ogni chiamata ricorsiva genera un **nuovo frame**, anche se la funzione chiamata è la «stessa».

Questo funziona grazie alla **proprietà di indipendenza del codice**, già incontrata: il codice della funzione è unico e condiviso, ma può essere eseguito più volte contemporaneamente, ogni volta con un proprio insieme indipendente di dati nello stack. Così il parametro `n` di `fattoriale(2)` e il parametro `n` di `fattoriale(1)` sono due variabili diverse, in due frame diversi, che non si disturbano.

(In parole povere: il codice è come una ricetta scritta una volta sola; ogni chiamata è un cuoco diverso che segue la stessa ricetta con il proprio tagliere e i propri ingredienti. Se un cuoco si ferma ad aspettare un collega, il suo tagliere resta lì com'è.)

## Il fattoriale passo per passo
Le slide seguono nello stack il programma

```c
int fattoriale(int n) {
    if (n == 0) {
        return 1;
    }
    else {
        int result = fattoriale(n - 1);
        return n * result;
    }
}

int main(void) {
    int num = 2;
    int fatt = fattoriale(num);
}
```

che è il fattoriale del capitolo 53 con il risultato della chiamata ricorsiva salvato in una variabile locale `result`, così da vederlo nello stack. Gli stati sono questi:

- `main` dichiara `num = 2` e chiama `fattoriale(2)`: sopra il frame di `main` (dove `fatt` è ancora indeterminata) si prepara lo spazio per il valore di ritorno, il parametro `n = 2` e i dati di controllo;
- in `fattoriale(2)` la condizione `n == 0` è falsa, quindi si entra nel passo induttivo; si dichiara `result` (ancora indeterminata) e, per la riduzione, si chiama `fattoriale(1)`;
- nasce un nuovo frame con `n = 1`; di nuovo passo induttivo, nuova `result` indeterminata, chiamata a `fattoriale(0)`;
- nel frame di `fattoriale(0)` la condizione `n == 0` è vera: è il caso base, e la funzione scrive 1 come valore di ritorno, senza altre chiamate;
- il frame di `fattoriale(0)` sparisce e il valore 1 finisce nella `result` di `fattoriale(1)`, che esegue la combinazione 1 · 1 = 1 e restituisce 1;
- il frame di `fattoriale(1)` sparisce, la `result` di `fattoriale(2)` diventa 1, la combinazione dà 2 · 1 = 2;
- il frame di `fattoriale(2)` sparisce e in `main` si ottiene `fatt = 2`.

Nella slide che mostra la riduzione dentro `fattoriale(1)` la didascalia dice «n=1, calcola fattoriale(1)»: la chiamata è a `fattoriale(0)`, cioè n − 1 (precisazione aggiunta).

![Gli stati dello stack per fatt = fattoriale(2). A sinistra la catena di chiamate in espansione, a destra la catena di ritorni in contrazione.](figure/prog/stack_fattoriale.png|16)

Nel momento più profondo (stato 4) nello stack ci sono quattro frame contemporaneamente: `main` e tre attivazioni di `fattoriale`, ognuna con il proprio `n`. Le attivazioni `fattoriale(2)` e `fattoriale(1)` sono **sospese** (come `main`): hanno già fatto la riduzione e aspettano il risultato della chiamata sottostante per poter fare la combinazione.

## Lo stack cresce con la profondità
Ne seguono due fatti importanti. Il primo: lo stack cresce con la **profondità ricorsiva**, cioè con il numero di chiamate in sospeso nello stesso momento. Per `fattoriale(n)` ci sono n + 1 frame di `fattoriale` uno sopra l'altro.

**Definizione.** Lo **stack overflow** è l'errore di esecuzione che si verifica quando lo stack supera la sua dimensione massima. Con la ricorsione accade se manca il caso base, o se non viene mai raggiunto: ogni chiamata aggiunge un frame e nessuna ritorna.

(In parole povere: è una pila di piatti che non smette mai di crescere finché non tocca il soffitto. Una ricorsione senza caso base continua a chiedere «fammi il resto» senza che nessuno risponda mai, e ogni richiesta occupa un piatto in più.)

Per esempio `fattoriale(-1)` chiama `fattoriale(-2)`, che chiama `fattoriale(-3)`, e così via: n non arriva mai a 0 e il programma termina con un errore (capitolo 53).

## Espansione e ritorno
Il secondo fatto riguarda l'ordine in cui avviene il lavoro. La struttura a due fasi del passo induttivo, riduzione e combinazione, produce due fasi nella vita della catena di chiamate.

**Definizione.** La **catena di chiamate in espansione** è la fase in cui lo stack cresce: ogni chiamata riduce il problema corrente, isolando una porzione minima (per esempio il fattore n, o un elemento di un array) e trasformando il resto in un sottoproblema più piccolo affidato a una nuova chiamata. La **catena di ritorni in contrazione** è la fase in cui lo stack decresce: raggiunto il caso base, ogni frame termina, restituisce il proprio risultato e viene rimosso, e la chiamata in sospeso sottostante riceve quel risultato e completa il lavoro.

(In parole povere: prima si scende, accumulando richieste in sospeso; poi si risale, e a ogni gradino della risalita qualcuno riceve la risposta che aspettava, aggiunge il suo pezzo e la passa a chi sta più su.)

Durante l'espansione ogni frame è una nuova istanza della funzione, con le sue variabili locali, e la catena continua finché si raggiunge la condizione di arresto. In questa fase **non si ottiene ancora il risultato finale**: si stanno solo accumulando chiamate in sospeso. Quando si arriva al caso base la funzione non si richiama più e restituisce direttamente la soluzione semplice: da lì comincia la risalita, ed è durante la risalita che avviene la **combinazione**, cioè l'unione della porzione minima calcolata localmente con il risultato del sottoproblema. Lo stack si svuota progressivamente fino a tornare al livello iniziale.

Nell'esempio di `fattoriale(2)` gli stati 1-4 della figura sono l'espansione, gli stati 4-7 la contrazione: le moltiplicazioni 1 · 1 e 2 · 1 avvengono tutte in salita.

## Ricorsione e iterazione hanno lo stesso potere
Ci si può chiedere se esistano problemi che si risolvono solo con la ricorsione, o solo con i cicli. Le slide rispondono con un principio.

**Proposizione (principio di equivalenza di potere computazionale).** Ogni algoritmo ricorsivo può essere riscritto in forma iterativa, e viceversa, purché sia disponibile una memoria (uno stack) per conservare lo stato intermedio.

(In parole povere: ricorsione e cicli sanno fare esattamente le stesse cose. Quello che la ricorsione tiene nei frame dello stack, la versione con il ciclo lo deve tenere in qualche variabile o struttura dati preparata a mano.)

Le slide ricordano che l'equivalenza tra i principali modelli di calcolo, cioè le funzioni ricorsive, le macchine di Turing e il λ-calcolo, fu dimostrata da Alonzo Church e Alan Turing nel 1936: tutti descrivono la stessa nozione di **funzione calcolabile**. Di conseguenza vale anche per l'architettura di Von Neumann (capitolo 4), sviluppata circa un decennio dopo, che è la realizzazione pratica di questi principi.

## Fattoriale e produttoria
Il fattoriale mostra bene l'equivalenza. Accanto alla definizione ricorsiva (capitolo 53) lo si può scrivere come **produttoria**, cioè come moltiplicazione di una sequenza di termini:

n! = ∏_{k=1}^{n} k = 1 × 2 × 3 × … × n

con la convenzione che il prodotto di zero termini (n = 0) vale 1. La produttoria è la versione **iterativa** della stessa idea che la definizione esprime **ricorsivamente**: descrive il calcolo come una sequenza, «moltiplico tutti i numeri da 1 a n». Le due versioni in C, una accanto all'altra:

```c
// Versione ricorsiva
int fattorialeR(int n) {
    if (n == 0) {
        return 1;
    }
    else {
        return n * fattorialeR(n - 1);
    }
}

// Versione iterativa
int fattoriale_iterativo(int n) {
    int prodotto = 1;
    for (int k = 1; k <= n; k++) {
        prodotto *= k;
    }
    return prodotto;
}
```

Nella versione ricorsiva ogni chiamata calcola una porzione del prodotto (n), delega il resto ((n − 1)!) alla chiamata successiva e poi combina con il prodotto. Nella versione iterativa non c'è ricorsione: il ciclo `for` esegue esplicitamente la stessa sequenza di moltiplicazioni che la versione ricorsiva costruiva implicitamente tramite lo stack. Per n = 4 il ciclo calcola 1 · 1 = 1, 1 · 2 = 2, 2 · 3 = 6, 6 · 4 = 24; la versione ricorsiva fa le stesse moltiplicazioni in salita, nell'ordine 1 · 1, 2 · 1, 3 · 2, 4 · 6, ottenendo anch'essa 24. Con n = 0 il ciclo non esegue nessun giro e restituisce 1, come il caso base.

## Esercizi
Le slide propongono quattro esercizi, dati con la loro definizione ricorsiva. Le soluzioni in C qui sotto non sono nelle slide: sono traduzioni dirette delle definizioni, controllate a mano.

**Somma dei primi n numeri naturali.** sum(n) = 0 se n = 0; sum(n) = n + sum(n − 1) se n > 0.

```c
int sum(int n) {
    if (n == 0)
        return 0;
    return n + sum(n - 1);
}
```

Per esempio sum(4) = 4 + 3 + 2 + 1 + 0 = 10.

**Potenza con esponente positivo.** power(a, n) = 1 se n = 0; power(a, n) = a × power(a, n − 1) se n > 0.

```c
int power(int a, int n) {
    if (n == 0)
        return 1;
    return a * power(a, n - 1);
}
```

La riduzione agisce solo su n; `a` resta uguale in tutte le chiamate. Per esempio power(2, 5) = 2 · 2 · 2 · 2 · 2 · 1 = 32.

**Conteggio delle cifre decimali.** contaCifre(n) = 1 se n < 10; contaCifre(n) = 1 + contaCifre(n/10) altrimenti.

```c
int contaCifre(int n) {
    if (n < 10)
        return 1;
    return 1 + contaCifre(n / 10);
}
```

La divisione intera per 10 toglie l'ultima cifra: contaCifre(2026) = 1 + contaCifre(202) = 1 + 1 + contaCifre(20) = 1 + 1 + 1 + contaCifre(2) = 1 + 1 + 1 + 1 = 4. Il caso base è n < 10 e non n = 0, così anche 0 risulta avere una cifra.

**Somma delle cifre decimali.** sommaCifre(n) = 0 se n = 0; sommaCifre(n) = (n mod 10) + sommaCifre(n/10) se n > 0.

```c
int sommaCifre(int n) {
    if (n == 0)
        return 0;
    return n % 10 + sommaCifre(n / 10);
}
```

L'operatore `%` dà l'ultima cifra, `/ 10` la toglie: sommaCifre(2026) = 6 + 2 + 0 + 2 + 0 = 10. Tutte e quattro le funzioni presuppongono argomenti non negativi, come il fattoriale.

## Riepilogo
- Ogni chiamata ricorsiva ha il suo stack frame; il codice è uno solo, i dati sono separati.
- La profondità ricorsiva è il numero di frame in sospeso: senza un caso base raggiungibile lo stack cresce fino allo stack overflow.
- Espansione: lo stack cresce, si accumulano chiamate in sospeso e non c'è ancora risultato. Contrazione: dal caso base si risale e ogni frame fa la sua combinazione.
- Ricorsione e iterazione hanno lo stesso potere computazionale; il fattoriale ricorsivo e la produttoria con il `for` fanno le stesse moltiplicazioni.

Il capitolo 55 mostra come la posizione di un'istruzione, prima o dopo la chiamata ricorsiva, decide se viene eseguita in discesa o in risalita.
