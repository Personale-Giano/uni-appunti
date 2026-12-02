# Capitolo 55: Prologo ed Epilogo, Test di Primalità Ricorsivo e Funzione Involucro
## Il ruolo delle due catene
Il capitolo 54 ha mostrato che una ricorsione lineare ha due fasi: la catena di chiamate in espansione (la **discesa**) e la catena di ritorni in contrazione (la **risalita**). Le slide approfondiscono come queste due fasi influenzano l'**ordine di esecuzione** del codice, e quindi il risultato prodotto, con un problema semplice: stampare i numeri naturali dell'intervallo [0 … n] in ordine crescente o decrescente. Servono due funzioni ricorsive:

- `stampaC(n)`, che produce `0 1 2 3 … n`;
- `stampaD(n)`, che produce `n … 3 2 1 0`.

## Prologo ed epilogo
In una funzione ricorsiva lineare il passo induttivo contiene la chiamata ricorsiva, e le istruzioni possono stare prima o dopo di essa:

```c
void funzione(int n) {
    if (caso_base)
        // soluzione semplice
    else {
        // prologo: prima della chiamata
        funzione(n-1);
        // epilogo: dopo la chiamata
    }
}
```

Lo schema è quello delle slide e non compila così com'è: `caso_base` è un segnaposto, e un `if` seguito solo da un commento non ha istruzione (servirebbe almeno `;` o un blocco `{ }`) (precisazione aggiunta).

**Definizione.** Nella ricorsione lineare il **prologo** è l'insieme delle istruzioni del passo induttivo scritte prima della chiamata ricorsiva, eseguite durante la catena di chiamate in espansione; l'**epilogo** è l'insieme di quelle scritte dopo la chiamata, eseguite durante la catena di ritorni in contrazione.

(In parole povere: quello che metti prima della chiamata lo fai scendendo le scale, quello che metti dopo lo fai risalendo. La scelta di dove collocare il lavoro decide l'ordine in cui le cose accadono.)

Attenzione al nome: nel capitolo 31 «prologo» ed «epilogo» indicano la preparazione e la chiusura dello stack frame in ogni chiamata di funzione. Qui le stesse parole indicano invece le due parti del codice della funzione ricorsiva, prima e dopo la chiamata a se stessa.

Con `funzione(5)` la discesa visita gli argomenti 5, 4, 3, 2, 1 fino al caso base 0, e la risalita li rivisita al contrario, 1, 2, 3, 4, 5. Ne segue la regola delle slide:

- un'istruzione nel **prologo** segue la catena di chiamate in espansione, e l'ordine degli argomenti è **decrescente**;
- un'istruzione nell'**epilogo** segue la catena di ritorni in contrazione, e l'ordine degli argomenti è **crescente**.

## Stampa in ordine decrescente
Per stampare da n a 0 la stampa va nel prologo, durante la catena di chiamate in espansione:

```c
void stampaD(int n) {
    if (n == 0) {
        printf("0 "); // Caso base: stampa e termina
    } else {
        // Prologo: la funzione stampa il valore corrente
        printf("%d ", n);

        // Si procede con il sottoproblema (n-1)
        stampaD(n - 1);
        // Epilogo: vuoto
    }
}
```

Con `stampaD(5)` ogni chiamata stampa il proprio n e poi scende: stampa 5, chiama `stampaD(4)`, stampa 4, … fino a `stampaD(0)`, che stampa 0. Poi tutte le chiamate ritornano senza fare altro. L'uscita è `5 4 3 2 1 0`. Il titolo della slide dice che la stampa avviene nel prologo «durante la catena di ritorni in contrazione»: il prologo è eseguito durante la catena di chiamate in **espansione**, come dice la regola sopra (precisazione aggiunta).

## Stampa in ordine crescente
Per stampare da 0 a n basta spostare la stampa nell'epilogo:

```c
void stampaC(int n) {
    if (n == 0) {
        printf("0 "); // Caso base: stampa e termina
    } else {
        // Prologo: vuoto

        // Si procede con il sottoproblema (n-1)
        stampaC(n - 1);
        // Epilogo: quando le chiamate tornano indietro,
        // si stampa il valore corrente
        printf("%d ", n);
    }
}
```

Ora `stampaC(5)` scende senza stampare nulla fino a `stampaC(0)`, che stampa 0 e ritorna; a quel punto `stampaC(1)` riprende dopo la chiamata e stampa 1, poi `stampaC(2)` stampa 2, e così via. L'uscita è `0 1 2 3 4 5`. Nella traccia disegnata sulla slide le chiamate sono etichettate `stampaD(5)`, `stampaD(4)`, …: si tratta di `stampaC` (precisazione aggiunta).

Le due funzioni differiscono solo per la posizione di una riga, eppure producono uscite opposte: è la dimostrazione più semplice di quanto conti l'ordine fra prologo, chiamata ed epilogo.

## Funzioni ricorsive con più parametri
Finora la ricorsione ha agito su un solo parametro, l'indice n che si riduce a ogni chiamata fino al caso base. Una funzione ricorsiva può però avere più parametri, e conviene distinguerli:

- il parametro che **controlla la ricorsione**, che si riduce a ogni passo;
- eventuali parametri **costanti** o **di contesto**, che non cambiano e servono a calcolare o costruire il risultato.

L'esempio delle slide: scrivere una funzione `void multipliC(int n, const int m);` che stampi in ordine crescente i primi n multipli non nulli di m. Il problema assomiglia alla stampa crescente di [0 … n], con due differenze: ogni valore stampato è moltiplicato per m (`printf("%d ", m * n);`), e l'intervallo è (0, n] anziché [0, n], quindi il caso base è «vuoto» e non stampa nulla. La stampa va nell'epilogo, perché l'ordine deve essere crescente:

```c
void multipliC(int n, const int m) {
    if (n == 0) {
        return;  // Caso base: nessuna stampa
    } else {
        // Espansione: scende nella ricorsione
        multipliC(n - 1, m);

        // Contrazione: stampa durante la risalita
        printf("%d ", m * n);
    }
}

int main(void) {
    multipliC(3, 4);
    return 0;
}
```

L'uscita è `4 8 12`: la discesa porta n da 3 a 0 passando sempre lo stesso m = 4, e la risalita stampa 4 · 1, 4 · 2, 4 · 3. Il `const` su `m` dichiara che il parametro di contesto non viene modificato (capitolo 33); `return;` in una funzione `void` termina la chiamata senza restituire valori.

## Il test di primalità ricorsivo
Un esempio più ricco riprende un'idea dei capitoli 35-37. Dato un intero m ≥ 0, per sapere se è **primo** bisogna controllare che nessun intero d nel dominio dei possibili divisori divida m. La quantificazione «per tutti i divisori» si trasforma in una ricorsione che scorre i divisori in discesa e si ferma appena ne trova uno:

- **caso base** d < 2: non è rimasto nessun divisore valido da provare, quindi m è primo;
- **passo ricorsivo**: test locale su d, in AND con la ricorsione su d − 1.

C'è un vincolo: per concludere che m è primo bisogna aver verificato tutto il dominio dei divisori possibili, cioè d ∈ [2, m). Per questo la ricorsione deve partire da d = m − 1.

## Il test d'ipotesi ricorsivo
Come la ricerca lineare del capitolo 35, la funzione si può leggere come un test d'ipotesi:

- **ipotesi nulla** H₀: m è primo, cioè H₀ : ∀d ∈ [2, m) : d non divide m («non esiste un divisore non banale di m»);
- **ipotesi alternativa** (di ricerca) H₁: m è composto, cioè H₁ : ∃d ∈ [2, m) : d divide m («esiste almeno un divisore non banale, quindi m non è primo»).

La ricorsione realizza H₀ come **congiunzione ricorsiva**. Eliminando il quantificatore, «per ogni d ∈ [2, m), d non divide m» diventa la congiunzione (2 non divide m) ∧ (3 non divide m) ∧ … ∧ (m − 1 non divide m), cioè l'AND aggregativo ⋀_{d ∈ [2, m)} (d non divide m) dei capitoli 36 e 37. Da qui si ricava la forma ricorsiva

H₀(d) = (d non divide m) ∧ H₀(d − 1), con d ∈ [2, m).

La funzione verifica H₀ un divisore alla volta e termina in uno di due modi: appena trova un divisore conclude H₁ (m è composto); quando il dominio dei divisori è esaurito senza averne trovati, conclude H₀ (m è primo). In codice il caso base, che corrisponde ad aver confermato H₀, è `return true;`, e il passo induttivo, che cerca un controesempio per confutare H₀, è

```c
return (m % d != 0) && primoR(m, d - 1);
```

Il test di primalità è quindi una ricorsione lineare in cui la **riduzione** verifica la divisibilità per d e definisce il sottoproblema per d − 1, e la **combinazione** unisce in AND logico il risultato locale con quello del sottoproblema: l'AND traduce la quantificazione universale. La **cortocircuitazione** di `&&` (capitolo 18) interrompe la combinazione appena un test fallisce: se `m % d != 0` è falso, la chiamata `primoR(m, d - 1)` non viene nemmeno eseguita e la catena si ferma lì.

```c
#include <stdbool.h>
#include <stdio.h>

// Test ricorsivo di primalità:
//  H0: "m è primo" (ipotesi da confermare)
//  H1: "m è composto" (ipotesi alternativa)
bool primoR(int m, int d) {
    if (d < 2)
        return true; // Caso base: nessun divisore rimasto (H0 valida)
    return (m % d != 0) && primoR(m, d - 1); // AND logico, cortocircuitato
}

int main(void) {
    for (int m = 1; m <= 12; m++)
        printf("%2d -> %s\n", m, primoR(m, m-1) ? "primo" : "composto");
}
```

Per esempio `primoR(9, 8)` prova d = 8, 7, 6, 5, 4 (nessuno divide 9) e poi d = 3, che divide 9: il test locale è falso, `&&` si ferma e il risultato `false` risale la catena. `primoR(7, 6)` invece prova d = 6, 5, 4, 3, 2 senza trovare divisori e arriva al caso base d = 1: risultato `true`.

Il `main` di questa slide però stampa `1 -> primo`: con m = 1 la chiamata è `primoR(1, 0)`, e d = 0 < 2 fa scattare subito il caso base (precisazione aggiunta: le slide lo correggono subito dopo con l'involucro). Per m da 2 a 12 l'uscita è corretta: primi 2, 3, 5, 7, 11.

## La funzione involucro
La funzione `primoR(m, d)` ha due difetti di interfaccia. Va inizializzata con il valore giusto di d, il punto di partenza della catena: chi la chiama deve sapere che va scritto `m - 1`. E non esclude i casi banali m ≤ 1, che non hanno senso matematico per il test di primalità e, come si è visto, danno la risposta sbagliata.

**Definizione.** Una **funzione involucro** (**wrapper**) è una funzione che prepara la chiamata ricorsiva impostando correttamente gli indici della ricorsione, gestisce i casi speciali o non validi e nasconde i dettagli non rilevanti, offrendo un'interfaccia semplice e naturale.

(In parole povere: è il portiere che accoglie la richiesta, controlla che abbia senso, la completa con i dati che il cliente non dovrebbe conoscere e solo allora la passa a chi fa il lavoro vero.)

Per la primalità l'involucro è `bool primo(int m);`:

```c
#include <stdbool.h>
#include <stdio.h>

// Test ricorsivo di primalità:
//   H0: "m è primo" (ipotesi da confermare)
//   H1: "m è composto" (ipotesi alternativa)
bool primoR(int m, int d) {
    if (d < 2)
        return true; // Caso base: nessun divisore rimasto (H0 valida)
    return (m % d != 0) && primoR(m, d - 1); // AND logico, cortocircuitato
}

bool primo(int m) {
    if (m <= 1) return false;   // casi non primi
    return primoR(m, m - 1);    // inizializza d = m-1
}

int main(void) {
    for (int m = 0; m <= 12; m++)
        printf("%2d -> %s\n", m, primo(m) ? "primo" : "composto");
}
```

Nella slide la chiamata ricorsiva dentro `primoR` è scritta `primoR(m, n - 1)`: in questa funzione non esiste nessuna variabile `n`, e il codice non compila; va scritto `d - 1`, come nella versione precedente (precisazione aggiunta).

Ora 0 e 1 sono classificati come non primi (la slide li stampa come «composto», anche se 0 e 1 non sono né primi né composti), e da 2 a 12 l'uscita è quella di prima. Come nota la slide, `primo` non è ricorsiva: chiama `primoR` perché ne è l'involucro; è `primoR` a chiamare se stessa. Questo schema, una funzione ricorsiva con un parametro in più e un involucro che lo inizializza, tornerà in tutti gli algoritmi ricorsivi su array dei capitoli 57 e 58.

Un'osservazione che le slide non fanno (precisazione aggiunta): quando m è primo la catena arriva fino a d = 1, quindi la profondità ricorsiva cresce con m. Per numeri molto grandi lo stack potrebbe non bastare, mentre la versione con un ciclo non avrebbe questo limite.

## Riepilogo
- Prologo: istruzioni prima della chiamata ricorsiva, eseguite in discesa; epilogo: istruzioni dopo, eseguite in risalita.
- Con un parametro che decresce, una stampa nel prologo dà l'ordine decrescente, nell'epilogo quello crescente.
- Una funzione ricorsiva può avere, oltre al parametro di ricorsione, parametri costanti di contesto (`multipliC(n, m)`).
- Il test di primalità è un test d'ipotesi: H₀(d) = (d non divide m) ∧ H₀(d − 1), tradotto con `&&`, che si ferma al primo divisore.
- La funzione involucro inizializza i parametri della ricorsione e gestisce i casi non validi (`primo` chiama `primoR(m, m - 1)` solo se m > 1).

Il capitolo 56 presenta una ricorsione in cui ogni chiamata ne genera due: la successione di Fibonacci.
