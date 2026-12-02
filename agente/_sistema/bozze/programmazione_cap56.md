# Capitolo 56: La Ricorsione non Lineare: Fibonacci e l'Albero delle Chiamate
## La successione di Fibonacci
Tutti gli esempi dei capitoli 53-55 sono ricorsioni lineari: ogni chiamata ne genera al massimo un'altra. L'ultimo esempio delle slide sulla ricorsione rompe questo schema. La **successione di Fibonacci** è una sequenza di numeri in cui ogni termine è la somma dei due precedenti:

0, 1, 1, 2, 3, 5, 8, 13, 21, 34, …

La formula che la definisce è:

- F(n) = 0 se n = 0;
- F(n) = 1 se n = 1;
- F(n) = F(n − 1) + F(n − 2) se n > 1.

Per esempio F(5) = F(4) + F(3) = 3 + 2 = 5. Le slide presentano l'algoritmo ricorsivo di Fibonacci come un esempio classico di ricorsione «**inefficiente ma elegante**»: si vedrà tra poco perché.

## Due sottoproblemi per ogni passo
La definizione di F(n) è chiaramente ricorsiva, perché è data in termini di se stessa. A differenza del fattoriale, però, il problema per n genera **due** sottoproblemi ricorsivi, F(n − 1) e F(n − 2), e servono **due** casi base, perché la riduzione n − 2 da n = 1 scenderebbe sotto lo zero. Le chiamate non formano più una catena, ma un **albero di chiamate**.

**Definizione.** Una funzione ricorsiva che, nel passo induttivo, genera più di una chiamata ricorsiva si dice a **ricorsione non lineare** (o **ramificata**).

(In parole povere: nella ricorsione lineare ogni persona della fila passa il compito a un solo vicino; qui ognuno lo divide in due e lo passa a due persone diverse, che a loro volta lo dividono in due. Invece di una fila si ottiene un albero genealogico.)

La traduzione in C segue la formula:

```c
int fib(int n) {
    if (n == 0)
        return 0;      // caso base 1
    if (n == 1)
        return 1;      // caso base 2
    // passo induttivo
    return fib(n - 1) + fib(n - 2);
}
```

Il passo induttivo genera due nuove chiamate e la combinazione è la somma dei loro risultati. I due casi base sono scritti come due `if` consecutivi senza `else`: non serve, perché ogni `return` termina la funzione.

## L'albero delle chiamate di fib(5)
Le slide disegnano tutte le chiamate generate da `fib(5)`:

![L'albero delle chiamate di fib(5). Ogni nodo chiama i suoi due figli; i sottoalberi colorati compaiono più volte.](figure/prog/albero_fib.png|15)

La radice `fib(5)` chiama `fib(4)` e `fib(3)`; `fib(4)` chiama `fib(3)` e `fib(2)`; e così via, finché ogni ramo arriva a una foglia, cioè a un caso base `fib(1)` o `fib(0)`. L'osservazione delle slide è che **molte chiamate si ripetono**. Contandole (conto aggiunto, verificato con una simulazione): per calcolare `fib(5)` = 5 si fanno 15 chiamate in tutto; `fib(3)` viene calcolato 2 volte da capo, `fib(2)` 3 volte, `fib(1)` 5 volte e `fib(0)` 3 volte. Ogni volta il sottoalbero intero viene ripercorso, perché una chiamata non sa che lo stesso valore è già stato calcolato altrove.

È questa la ragione dell'«inefficiente». Il numero di chiamate cresce molto più in fretta di n: sempre con la stessa simulazione, `fib(10)` richiede 177 chiamate, `fib(20)` 21 891 e `fib(30)` 2 692 537. Il calcolo con un ciclo, che tiene in due variabili gli ultimi due termini e li fa avanzare, richiede invece solo n − 1 somme. L'«elegante» sta nel fatto che il codice ricopia la definizione matematica senza nessuno sforzo di traduzione.

## Albero e stack
Anche qui ogni chiamata ha il suo stack frame (capitolo 54), ma le chiamate non sono tutte nello stack contemporaneamente (precisazione aggiunta). Una delle due chiamate figlie parte solo quando l'altra ha finito e il suo frame è già stato rimosso (di solito prima `fib(n - 1)`, ma lo standard C non fissa l'ordine di valutazione degli operandi di `+`). In ogni istante lo stack contiene solo il cammino dalla radice al nodo che si sta calcolando: per `fib(5)` al massimo cinque frame di `fib`, lungo il ramo `fib(5)`, `fib(4)`, `fib(3)`, `fib(2)`, `fib(1)`. Lo stack resta quindi piccolo; quello che esplode è il **tempo**, cioè il numero totale di chiamate.

## Riepilogo
- La successione di Fibonacci ha due casi base, F(0) = 0 e F(1) = 1, e il passo F(n) = F(n − 1) + F(n − 2).
- Ricorsione non lineare (ramificata): il passo induttivo genera più di una chiamata ricorsiva, e le chiamate formano un albero.
- Nell'albero di `fib(5)` molte chiamate si ripetono: 15 chiamate per un risultato di 5.
- La versione ricorsiva è elegante ma inefficiente: il numero di chiamate cresce rapidamente con n, mentre lo stack contiene solo un ramo alla volta.

Il capitolo 57 applica la ricorsione ai dati: gli array visti come strutture ricorsive.
