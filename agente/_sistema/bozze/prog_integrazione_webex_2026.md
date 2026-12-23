@@ dopo cap8.29
**Dalla lezione 2026.** Quando in un'espressione si mescolano calcoli, confronti e operatori logici, il docente consiglia di scrivere sempre le parentesi: `(numTentativi < 3) && !accountBloccato`. Così l'ordine è quello che si vede, non quello che si crede di ricordare. Con tre o più condizioni, soprattutto se AND e OR sono mischiati, si passa alle variabili booleane con un nome.

@@ dopo cap8.64
## Errori tipici con if ed else (lezione 2026)
**Ordine sbagliato.** Le condizioni di una catena si provano dall'alto in basso e ci si ferma alla prima vera. Se in cima si mette `num % 2 == 0`, un successivo `else if (num == 0)` non viene mai raggiunto, perché anche 0 è pari. Si va dal caso più specifico al più generale:
```
if (num == 0) {
    printf("Zero\n");
}
else if (num % 2 == 0) {
    printf("Pari non nullo\n");
}
else {
    printf("Dispari\n");
}
```
**Condizione mai vera.** In `if (x > 10) { ... } else if (x > 20) { ... }` il secondo blocco è morto: se x supera 20, supera anche 10 ed è già entrato nel primo.

**Due if opposti al posto di else.** Non si scrive `if (x > 10) { ... }` e poi `if (x <= 10) { ... }`: si usa `else`. È più chiaro e più sicuro: se il primo blocco modifica x, possono essere eseguiti tutti e due (nota nostra: con x = 12 e `x = x - 5;` nel primo blocco succede proprio questo).

**Annidamento inutile.** Se le condizioni riguardano la stessa cosa (età sotto 6, sotto 18, tutti gli altri) si scrive una catena `else if`, non un `if` dentro l'`else`.

**Un else che confonde due casi.** Con `if (inputOk && 0 <= temperatura && temperatura <= 100)` si arriva all'`else` per due motivi diversi: lettura fallita oppure valore fuori intervallo. Per dare due messaggi diversi si separano i casi (codice ricostruito dalla spiegazione):
```
float temperatura;
bool inputOk = scanf("%f", &temperatura) == 1;
if (!inputOk) {
    printf("Lettura errata\n");
}
else if (0 <= temperatura && temperatura <= 100) {
    printf("Temperatura entro i limiti\n");
}
else {
    printf("Temperatura fuori intervallo\n");
}
```
Prove: 25 dà «entro i limiti», 150 dà «fuori intervallo», `ciao` dà «Lettura errata».

@@ dopo cap9.24
**Dalla lezione 2026.** Dopo il ciclo `i` vale 6, non 5: è il primo valore che rende falsa `i <= n`. Quando si sceglie la condizione conviene chiedersi: qual è l'ultimo valore per cui voglio ancora eseguire il blocco? Per quello deve essere vera, per il successivo falsa.

A ogni controllo della condizione `somma` contiene la somma dei numeri già visti, da 1 a `i - 1`. Ogni giro parte da un risultato parziale giusto e ne lascia uno giusto, più avanti di un passo. È l'idea che a fine corso diventa l'invariante (capitolo 35).

@@ dopo cap9.83
**Dalla lezione 2026.** Due regole pratiche:

- la variabile di controllo si modifica solo nell'intestazione del for. Chi legge si aspetta di trovare tutto lì; se serve un avanzamento più complicato si usa il while;
- se l'indice serve anche dopo il ciclo, si dichiara prima e nel for si inizializza soltanto:

```
int i;
for (i = 0; i < 10; i++) {
    // blocco
}
printf("%d\n", i);   // corretto: stampa 10
```

@@ dopo cap9.99
**All'esame (lezione 2026).** Il docente dice che all'esame chiederà di scrivere in modo esplicito la variabile sentinella, cioè la prima versione, anche quando quella compatta funziona. I motivi:

- si legge subito perché il ciclo si ferma;
- dopo il ciclo la variabile esiste ancora e dice come è finito;
- la stessa tecnica permette di fermare anche un ciclo esterno da dentro uno interno.

Il nome deve rispondere a una domanda sì/no: `trovato`, `esiste`, `continua`. Nomi come `flag` o `sentinella` dicono poco. `continue` non si può usare come nome, perché è una parola chiave del C.

La sentinella cambia in una sola direzione: `trovato` passa da falso a vero, `continua` da vero a falso, e non torna mai indietro.

@@ dopo cap9.103
**Dalla lezione 2026.** Il docente preferisce questa versione alla prima. Lì `altezza = 0` era un valore finto, messo solo per entrare nel ciclo; qui `continua = true` dice una cosa vera, e `altezza` può stare dentro il blocco.

Resta un difetto, segnalato a lezione: se il primo numero è già negativo, `count` vale 0 e si divide per zero. In una prova la stampa è stata `Media = -nan(ind)`, cioè «non è un numero» (il testo esatto dipende dal sistema). Si corregge con un controllo (aggiunta nostra):
```
if (count > 0) {
    printf("Media = %f\n", somma / (float)count);
}
else {
    printf("Nessuna altezza inserita\n");
}
```

@@ dopo cap9.112
**Dalla lezione 2026.** C'è anche un limite pratico: `break` e `continue` agiscono solo sul ciclo più interno che li contiene. Da un ciclo annidato non si può fermare quello esterno con un `break`; con una variabile sentinella nella condizione del ciclo esterno sì (esempi nel capitolo 23).

@@ dopo cap10.24
**Meno valori che posti (lezione 2026).** Se nella lista ci sono meno valori degli elementi, gli altri diventano 0: `int v[5] = {18, 19};` contiene 18, 19, 0, 0, 0. Per questo `{0}` azzera tutto l'array. O si inizializza tutto o niente: in un array locale senza lista, nessun elemento ha un valore noto.

@@ dopo cap10.28
**Perché una costante (lezione 2026).** La lunghezza torna in tanti punti: dichiarazione, cicli, media. Con `#define` si cambia in un posto solo e tutto il programma resta coerente. Regola di buona programmazione del docente: a parte valori ovvi come 0 e 1, ogni numero che indica una quantità deve avere un nome.

@@ dopo cap10.41
**L'array vuoto (lezione 2026).** Una sequenza con zero elementi è legittima e il codice deve gestirla: semplicemente non si fa nessun giro. Per questo nella scansione all'indietro la conversione va fatta prima di sottrarre: con `length` uguale a 0, `(ptrdiff_t)length - 1` vale -1 e il ciclo non parte. Invece `length - 1`, calcolato in `size_t`, non può essere negativo e diventa il numero più grande possibile (a 64 bit 18446744073709551615).


@@ dopo cap10.56
## Contatore e massimo: cosa contengono a metà del ciclo (lezione 2026)
Il docente si ferma su una domanda: è chiaro quanto vale `conta` all'inizio (0) e alla fine (il totale), ma che cosa significa **in mezzo**?

- `conta` è un contatore parziale: quando si controlla la condizione con un certo `i`, è il numero di elementi sopra soglia fra quelli già visti, cioè in [0, i).
- `max` allo stesso modo è il massimo parziale degli elementi già visti. Questo algoritmo si chiama **emersione del massimo**.

La differenza sta nel caso limite:

- il conteggio funziona anche con l'array vuoto: zero giri, risposta 0, corretta;
- il massimo no: di una sequenza vuota il massimo non esiste. Il suo caso limite è l'array con **un** elemento: il ciclo parte da `i = 1`, fa zero giri e `numeri[0]` è la risposta giusta.

@@ dopo cap11.20
**Dalla lezione 2026.** Il docente avverte che questo programma «non è ben scritto»: manca il controllo su `scanf`. Se la lettura fallisce, `n` resta non inizializzata e l'array viene creato con una lunghezza a caso. La lunghezza si controlla **prima** di dichiarare il VLA (codice ricostruito dalla spiegazione):

```
size_t n;
printf("Quante persone? ");
if (scanf("%zu", &n) == 1 && n > 0) {
    int altezze[n];        // qui n ha di sicuro un valore valido
    // ... uso di altezze ...
}
else {
    printf("Numero non valido\n");
}
```

Il controllo `n > 0` è una nostra aggiunta: nel C standard un VLA deve avere almeno un elemento.

@@ dopo cap11.30
**Dalla lezione 2026.** Prova dal vivo: con una sola altezza inserita, la stampa di `altezze[n]` ha dato `0`, senza nessun errore. È il caso peggiore, perché il programma sembra funzionare. Scrivendo invece di leggere, si può rovinare un'altra variabile senza accorgersene. Un'esecuzione senza errori quindi non dimostra che gli indici siano giusti: prima di ogni accesso ci si chiede «questo indice è valido?».

@@ dopo cap11.35
**Dalla lezione 2026.** Due coppie da non confondere:

- `'\n'` (apici singoli) è **un carattere**, cioè il numero 10; `"\n"` (apici doppi) è **una stringa**, cioè un array con quel carattere più il terminatore;
- `NUL`, con una L, è il carattere `'\0'` che chiude le stringhe; `NULL`, con due L, è il puntatore nullo.

@@ dopo cap12.21
## A cosa serve il prototipo (lezione 2026)
Il compilatore legge il file dall'alto in basso: una funzione deve essergli nota **prima** della riga che la chiama. Senza prototipi bisogna definire ogni funzione prima di usarla. Con i prototipi in cima, le definizioni si scrivono nell'ordine che si vuole.

Per il docente il prototipo è un **contratto**: a chi chiama basta sapere il nome, che cosa entra e che cosa esce, non come la funzione è fatta dentro.

**Errore tipico: prototipo senza definizione.** Se si dichiara `square`, la si chiama e ci si dimentica di scriverla, la compilazione del file va bene ma fallisce il **linker**, cioè la fase che collega le funzioni. Il messaggio è del tipo `undefined symbol: square` (con gcc `undefined reference`). Non indica dove andava scritta la funzione: dice solo che è usata e non esiste. Si controlla di averla definita, e con lo stesso nome.

**Usare o no il risultato.**

- Una chiamata a funzione non void è un'espressione: si può assegnare o usare in un calcolo, per esempio `square(x) * x` per il cubo.
- Il risultato si può anche ignorare: `square(a);` è valido, ma qui è inutile perché il valore va perso.
- Una funzione `void` non ha valore: `int y = saluto();` è un errore.

@@ dopo cap12.40
## Il return che manca in un ramo (lezione 2026)
```
int positivo(int a) {
    if (a > 0) {
        return 1;
    }
}   // SBAGLIATO: se a <= 0 non c'è nessun return
```
Il compilatore dà l'avviso `non-void function does not return a value in all control paths`: esiste almeno un percorso che arriva in fondo senza `return`. Il programma si compila lo stesso, ma usare il valore che manca è comportamento indefinito. La riga indicata è quella della graffa finale, non quella dell'`if`.

Si corregge raccogliendo il risultato in una variabile, con un unico punto di uscita:
```
int positivo(int a) {
    int r = 0;
    if (a > 0) {
        r = 1;
    }
    return r;
}
```
A lezione l'uscita unica è presentata come una scelta di ordine; all'esame, nelle funzioni iterative, è obbligatoria (capitolo 37).

@@ dopo cap12.83
## Se l'utente scrive una parola (lezione 2026)
Uno studente nota che `leggiRaggio` si blocca se si scrive `ciao`. `scanf("%f", …)` non riesce a leggere la `c`, la lascia nel buffer di input e al giro dopo la ritrova: il ciclo non finisce più. Bisogna buttare via il resto della riga prima di riprovare. Il docente dice che questo dettaglio non serve nel corso e cita `fflush(stdin)`, che però per lo standard C è comportamento indefinito (precisazione). Una versione sicura, nostra:
```
void svuotaRiga(void) {
    int c = getchar();              // legge un carattere
    while (c != '\n' && c != EOF) {
        c = getchar();
    }
}
```
Si chiama `svuotaRiga();` nel ramo `esito != 1`, prima di `ripeti = true;`. Provata con `ciao`, `-2`, `1.5`: due messaggi di errore, poi il raggio 1.50.

@@ dopo cap13.60
## Tre conseguenze dello stack frame (lezione 2026)
Prologo ed epilogo li aggiunge il compilatore: nel codice C non si vedono.

Da qui si capiscono tre cose:

- **Perché basta il prototipo.** Tipo di ritorno e parametri sono tutto ciò che il chiamante deve sapere della funzione per preparare lo stack.
- **Perché una locale non inizializzata contiene valori a caso.** Lo stack viene riusato: in quelle celle restano i valori lasciati dalle chiamate precedenti.
- **Perché conviene dividere in funzioni.** Una chiamata costa solo poche istruzioni della CPU: la velocità non è un motivo per scrivere tutto in `main`.

@@ dopo cap14.28
## Che cosa può cambiare la funzione (lezione 2026)
Domanda del docente: con `fn(SZ, dati)` la funzione riceve una copia dell'array? **No.** Viene copiato il puntatore al primo elemento; l'array è uno solo, quello del chiamante.

```
void azzera(size_t aLen, int a[]) {
    for (size_t i = 0; i < aLen; i++) {
        a[i] = 0;      // cambia l'array del chiamante
    }
    aLen = 0;          // cambia solo la copia locale
}
```
Con `n = 3` e `v = {4, 5, 6}`, dopo `azzera(n, v)` si ha `n = 3` e `v = {0, 0, 0}` (esempio nostro).

- `const` su un **array** è importante per chi chiama: promette che gli elementi non cambiano.
- `const` su un parametro **copiato**, come `const size_t aLen`, per chi chiama non cambia nulla: è un impegno interno della funzione.
- Convenzione del corso: prima la lunghezza e poi l'array, e `const` sempre, tranne quando lo scopo è proprio modificare l'array. Così, se `const` manca, chi legge capisce che l'array verrà modificato. Se il testo dà un prototipo diverso, si usa quello.

**`const` non è `#define`.** Con `#define N 5` il compilatore vede `5` al posto di `N`: in memoria non esiste nessuna cella `N`. Una variabile `const` invece sta in memoria e può avere un valore deciso durante l'esecuzione, ma si può solo leggere. Secondo il docente il nome giusto sarebbe stato «readonly».

@@ dopo cap15.22
## esistePari come funzione, e perché non si usa break (lezione 2026)
A lezione la ricerca del primo pari diventa una funzione che dà due informazioni: l'esito con `return`, la posizione tramite un puntatore. Le due `assert` iniziali scrivono il contratto (codice completato da noi sulla spiegazione):
```
bool esistePari(size_t aLen, const int a[], size_t *indexFound) {
    assert(aLen == 0 || a != NULL);
    assert(indexFound != NULL);
    bool esiste = false;       // non ho ancora visto nulla
    size_t i = 0;
    while (i < aLen && !esiste) {
        if (a[i] % 2 == 0) {
            esiste = true;
        }
        else {
            i++;
        }
    }
    *indexFound = i;           // indice del primo pari, oppure aLen
    return esiste;
}
```
Prove: `{1, 3, 5, 7, 9}` dà esito 0 e indice 5; `{1, 3, 5, 8, 9}` dà 1 e 3; `{2, 3, 4, 7, 9}` dà 1 e 0 (si ferma al primo); con lunghezza 0 e `NULL` dà 0 e 0.

**Trappola d'esame:** al posto della sentinella si potrebbe mettere un `break`. Il docente dice che non lo usiamo e che chiederà di scrivere con la sentinella. I motivi:

- con `break`, usciti dal ciclo, non c'è una variabile che dica se l'elemento è stato trovato;
- le condizioni di arresto finiscono in due punti diversi. Con la sentinella si leggono tutte nel `while`: «ci sono ancora indici validi **e** non ho ancora trovato».


@@ dopo cap15.45
## Il test d'ipotesi all'esame (lezione 2026)

Il docente lo ha detto chiaramente: un esercizio dell'esame chiede di scrivere una funzione che verifica una proprietà. Le forme possibili sono:

- «esiste un elemento tale che…»;
- «per tutti gli elementi vale…»;
- una condizione doppia, per esempio «per ogni elemento esiste un altro elemento tale che…» (capitoli 23 e 26).

Bisogna saperlo scrivere in fretta, senza doverci ripensare ogni volta.

@@ dopo cap16.26
**Dalla lezione 2026.** Finita la funzione, rileggila immaginando di eseguirla con 0 elementi, con 1 e con tanti. Il valore iniziale della sentinella deve essere già la risposta giusta se il ciclo non fa nessun giro.

Un programma di prova fatto di `assert` è silenzioso: se non stampa niente, i test sono passati. Per controllare che i test servano davvero, il docente rompe apposta la funzione (la fa ritornare sempre `false`) e guarda quale `assert` scatta.

@@ dopo cap16.56
**Dalla lezione 2026.** Si può fare a meno della variabile locale `aLen` e lavorare direttamente su `*p_aLen`. Attenzione però all'incremento:

```
*p_aLen += 1;    // giusto: aumenta la dimensione
(*p_aLen)++;     // giusto: stessa cosa
*p_aLen++;       // SBAGLIATO: sposta il puntatore, la dimensione non cambia
```

Il `++` si applica prima del `*`. Il docente consiglia di non usare `++` insieme a `*` e di scrivere `+= 1`.

@@ dopo cap17.47
**Dalla lezione 2026: le fasi su un esempio.** Con `{6, 2, -8, 10, 4}` l'array alla fine di ogni fase è:

```
fase 1:   2 -8 6 4 10
fase 2:  -8 2 4 6 10
fase 3:  -8 2 4 6 10   (nessuno scambio: fine)
```

L'array è già ordinato dopo la fase 2, ma l'algoritmo non lo sa. Serve sempre un'ultima fase senza scambi che lo confermi.

**Una soluzione dell'esercizio.** Il docente ha dato solo l'idea: codice ricostruito dalla spiegazione, compilato e provato. `swap` è quella di sopra.

```
void bubbleSort(const size_t aLen, int a[]) {
    bool ordinato = false;
    size_t last = aLen;           // coppie da confrontare: i in [1, last)
    while (!ordinato) {
        ordinato = true;
        size_t new_last = 0;      // ultimo scambio di questa fase
        for (size_t i = 1; i < last; i++) {
            if (a[i-1] > a[i]) {
                swap(&a[i-1], &a[i]);
                ordinato = false;
                new_last = i;
            }
        }
        last = new_last;          // da new_last in poi è già a posto
    }
}
```

Sull'esempio i confronti scendono da 12 a 9.

@@ dopo cap18.62
**Dalla lezione 2026.** L'esempio mostra perché un puntatore appeso è pericoloso. Il blocco di `p2` è stato liberato e può essere riusato per `p4`: se `p2` non fosse stato azzerato, scrivendo con `p2` si rovinerebbero i dati di `p4`.

I blocchi ancora allocati invece non si spostano mai: l'indirizzo dato da `malloc` resta valido fino alla `free`. Per questo i «buchi» restano, e lo heap si frammenta un po'.

**Stack e heap pieni.** Se finisce lo stack, il programma viene terminato e non può farci niente. Se finisce lo heap, `malloc` ritorna `NULL` e il programma può gestire l'errore. Succede di rado, ma il controllo va scritto sempre.

@@ dopo cap19.58
## Domande e chiarimenti sullo heap (lezione 2026)

- **Un memory leak è per sempre?** No, dura quanto il programma: quando termina, il sistema operativo recupera tutta la sua memoria. Resta comunque un errore, perché nel frattempo la memoria usata cresce. Una `malloc` che ritorna `NULL` è spesso il sintomo di un leak.
- **Come fa `free` a sapere quanto è grande il blocco, se riceve solo il puntatore?** Lo heap tiene, nascoste, informazioni su ogni blocco, compresa la dimensione. Il programma non le vede: la lunghezza dell'array deve ricordarla lui.
- **Il C può liberare i blocchi da solo?** No. Altri linguaggi hanno un garbage collector, che cerca i blocchi abbandonati e li libera. Il C non lo ha, perché costerebbe tempo durante l'esecuzione.
- **Dal prototipo si capisce chi deve fare la `free`?** No. `int*` non dice nemmeno se il puntatore va allo stack o allo heap: va scritto nei commenti o nella documentazione.
- **Come si dichiara un array nello heap?** Solo come puntatore, `int* a = malloc(...)`. La forma `int a[n]` crea un array nello stack. Poi `a[i]` si usa allo stesso modo.

@@ dopo cap20.21
## Lo schema in tre fasi all'esame (lezione 2026)

Il docente lo ha anticipato: un esercizio dell'esame è tipicamente di questo genere. Si parte da un array e si chiede una selezione o una trasformazione, con il risultato nello heap. Bisogna ragionare in tre fasi: conta, alloca, copia (esercizi svolti nel capitolo 39).

**Perché non basta una scansione sola?** Per copiare serve l'array di destinazione, per allocarlo serve la dimensione, e la dimensione si conosce solo dopo aver guardato tutti gli elementi. Quindi la prima scansione conta soltanto.

**Si può togliere `count`?** Sì, si può contare direttamente in `*out_len` (azzerato prima del conteggio), scrivendo `(*out_len)++` con le parentesi. In quel caso, se `malloc` fallisce, bisogna rimettere `*out_len = 0`. L'indice `j` invece serve sempre, perché avanza solo quando si copia.

@@ dopo cap22.40
**Dalla lezione 2026.** Il docente ci arriva per gradi. Prima scandisce tutta la matrice e vede che resta uguale; poi aggiunge una condizione, così di ogni coppia si scambia un elemento solo:

```
for (size_t i = 0; i < n; i++) {
    for (size_t j = 0; j < n; j++) {
        if (i > j) {              // solo sotto la diagonale
            swap(&a[i][j], &a[j][i]);
        }
    }
}
```

`swap` riceve indirizzi (capitolo 14), quindi serve `&` davanti a tutti e due gli elementi. Questa versione è corretta, ma metà dei giri non fa niente. Con `j = i + 1` si visitano solo gli elementi da scambiare: qui il ciclo interno dipende da quello esterno e a ogni riga fa un giro in meno. Nell'ultima riga non ne fa nessuno, ed è giusto così.


@@ dopo cap23.41
**Dalla lezione 2026.** Matrice vuota: basta che una delle due dimensioni sia 0. È un input legittimo e la funzione deve rispondere bene senza casi speciali, solo grazie ai valori iniziali:
- `verificaTuttiPari` ritorna `true`: nessun elemento può smentire il «tutti» (vero per vacuità);
- `ricercaMaxPos` ritorna `false` e lascia le sentinelle: con `rows == 0` e `cols == 3` gli indici sono (0, 3).

Perché la sentinella e non `break`: `break` ferma solo il ciclo più interno, quello esterno continuerebbe. La sentinella ferma quanti cicli si vuole e lascia scritta in un punto solo la condizione di continuazione.

@@ dopo cap25.41
**Dalla lezione 2026.** Il docente presenta questa sintassi come una stranezza del C da prendere così com'è, e chiude con «non lo useremo questo» (dalla registrazione non è chiaro se intenda solo questa sintassi o anche le matrici nello heap). Avverte anche che `leggiMatrice` è semplificata: non tratta a parte il caso di dimensioni 0, in cui non ci sarebbe niente da allocare.

@@ dopo cap26.44
## L'esercizio 1 in una sola funzione (lezione 2026)
A lezione l'esercizio è stato scritto dal vivo con i due test annidati nella stessa funzione. Codice riscritto dalla spiegazione:
```
bool tutteRigheInRange(size_t rows, size_t cols, const int m[rows][cols],
                       int minVal, int maxVal) {
    bool tutteOk = true;                  // H0 esterna: tutte le righe vanno bene
    for (size_t i = 0; i < rows && tutteOk; i++) {
        bool esiste = false;              // H0 interna: riparte a ogni riga
        for (size_t j = 0; j < cols && !esiste; j++) {
            if (minVal <= m[i][j] && m[i][j] <= maxVal) {
                esiste = true;
            }
        }
        if (!esiste) {                    // aggancio: esito interno -> esterno
            tutteOk = false;
        }
    }
    return tutteOk;
}
```
Il punto da non sbagliare è l'**aggancio** dopo il ciclo interno: se la riga va bene non si fa niente, se non va cade l'ipotesi esterna. Con la matrice 3×4 dell'esercizio 1 (righe 7, 8, 1, −2 / −3, −1, −5, 0 / 10, 99, 13, 42), [0, 10] dà `true` e [7, 8] dà `false`.

Due errori segnalati dal docente:
- dichiarare tutte le variabili all'inizio della funzione e poi non reinizializzarle: è un errore che vede spesso all'esame. La sentinella interna si dichiara dentro il ciclo esterno;
- dare a una variabile lo stesso nome della funzione: il C lo permette, ma non va fatto.

@@ dopo cap27.85
**Dalla lezione 2026.** Errore tipico: pensare che `n` sia condivisa tra le chiamate. Ogni chiamata ha la sua copia, quindi modificarla non serve: il risultato arriva al chiamante solo con il `return`. Questa versione compila senza avvisi ma è sbagliata, perché butta via il risultato della chiamata ricorsiva (esempio nostro):
```
int sommaSbagliata(int n) {
    if (n == 0)
        return 0;
    sommaSbagliata(n - 1);   // risultato buttato via
    return n;
}
```
`sommaSbagliata(4)` dà 4 invece di 10.

@@ dopo cap28.43
## L'ordine nell'AND conta (lezione 2026)
A lezione la funzione è stata scritta prima così, con la chiamata ricorsiva salvata in una variabile (codice riscritto dalla spiegazione):
```
bool primoLento(int m, int d) {
    if (d < 2)
        return true;
    bool altri = primoLento(m, d - 1);   // chiamata fatta comunque
    return (m % d != 0) && altri;
}
```
Il risultato è giusto, ma si scende sempre fino in fondo: quando si arriva a `&&` la chiamata è già stata fatta. Con m = 12 e d = 11 le chiamate sono 11 (d da 11 a 1); con `return (m % d != 0) && primoR(m, d - 1);` sono 6, perché ci si ferma a d = 6, che divide 12.

**Trappola d'esame:** per uscire prima, il test locale va a sinistra di `&&` (o di `||`) e la chiamata ricorsiva a destra, nella stessa espressione.

@@ dopo cap28.79
**Dalla lezione 2026.** Fibonacci è mostrato solo come esempio di ricorsione non lineare: il docente dice che nel corso non se ne scriveranno altre.

@@ dopo cap29.41
**Dalla lezione 2026.** Per stampare 3 elementi si fanno 4 chiamate: l'ultima trova la coda vuota ed esce subito. È giusto così. Non serve un trucco per fermarsi all'ultimo elemento: il caso base «array vuoto» fa funzionare la funzione anche quando l'array è vuoto fin dall'inizio.

@@ dopo cap30.2
**Dalla lezione 2026.** Il salto mentale da fare: non si risolve il problema sulla coda, lo si **delega**. Si assume che la chiamata sul problema più piccolo dia la risposta giusta, e si pensa solo a come unirla con `a[i]`. È il ragionamento per induzione.

@@ dopo cap30.9
**Dalla lezione 2026.** La stessa funzione senza operatore ternario, separando il contributo della testa:
```
size_t countNonNegR(const size_t aLen, const int a[], size_t i) {
    if (i == aLen)
        return 0;
    size_t contributo;                   // contributo della testa
    if (a[i] >= 0)
        contributo = 1;
    else
        contributo = 0;
    return contributo + countNonNegR(aLen, a, i + 1);
}
```
Funziona anche scrivere due chiamate ricorsive, una nell'`if` e una nell'`else` (se ne esegue una sola), ma il docente lo sconsiglia: meglio una chiamata in un unico punto.

@@ dopo cap30.52
## Esercizio: l'ultimo indice, findLast (lezione 2026)
Il docente lo lascia da scrivere: trovare l'**ultimo** elemento che soddisfa `Cond`. Il suggerimento è lavorare nell'epilogo: prima si scende, poi al ritorno si guarda `a[i]`. Codice ricostruito dalla spiegazione:
```
size_t findLastR(size_t aLen, const int a[], size_t i) {
    if (i == aLen)
        return aLen;                     // base: non trovato
    size_t k = findLastR(aLen, a, i + 1);
    // EPILOGO: a[i] conta solo se nella coda non c'era niente
    if (k == aLen && Cond(a[i]))
        k = i;
    return k;
}

size_t findLast(size_t aLen, const int a[]) {
    return findLastR(aLen, a, 0);
}
```
Con `Cond(x)` = «x è pari» e a = [4, 3, 8, 7] dà 2 (`findFirst` darebbe 0); con [3, 5, 7] dà 3, cioè `aLen`.

**Trappola d'esame:** senza `k == aLen` ogni elemento buono più a sinistra sovrascriverebbe il risultato, e si otterrebbe il primo indice invece dell'ultimo.

@@ dopo cap32.9
**Dalla lezione 2026: che cosa serve per l'esame.** Il docente dice che la ricerca binaria di questo capitolo e del 33, con la sua dimostrazione, **non è chiesta all'esame**: la mostra per far vedere come si ragiona su un algoritmo. Nel laboratorio 10 c'è però un esercizio sulla ricerca dicotomica, costruito apposta perché non si possa risolvere senza dimezzamenti.

@@ dopo cap32.34
**Dalla lezione 2026.** La ricerca di k è anche un mattoncino dell'**insertion sort**: l'array è diviso in una parte già ordinata, all'inizio vuota, e una ancora da ordinare. A ogni passo si prende un elemento della seconda, si cerca la sua posizione k nella prima e lo si inserisce lì, spostando a destra quelli che vengono dopo.

@@ dopo cap33.39
**Dalla lezione 2026.** Nel codice ci sono due chiamate ricorsive, ma se ne esegue una sola: o a destra o a sinistra. La ricorsione è quindi ancora lineare, a differenza di Fibonacci che le esegue entrambe. Il numero di chiamate è quello dei dimezzamenti più una, il caso base: con 7 elementi sono 4, con 22 elementi al massimo 6.

@@ dopo cap34.47
**Dalla lezione 2026.** Tre chiarimenti:
- Caso limite e input sbagliato sono cose diverse. L'array vuoto è legittimo e la funzione deve gestirlo; `aLen > 0` con `a == NULL` è un errore di chi chiama.
- La funzione non deve riparare un input non valido: si ferma subito con l'`assert`, così l'errore si cerca nel chiamante.
- In `left <= right && right <= aLen` manca `0 <= left` perché è implicito: `left` è un `size_t`, mai negativo.

@@ dopo cap35.41
## La stessa funzione con un solo return (lezione 2026)
Il docente osserva che l'algoritmo è corretto anche con meno di due elementi: il caso a parte iniziale non è indispensabile. Conviene toglierlo, perché all'esame una funzione iterativa deve avere un solo `return` (codice nostro):
```
bool ordinatoNonDecr(size_t aLen, const int a[]) {
    assert(aLen == 0 || a != NULL);
    size_t i = 1;
    bool ordinato = true;
    while (i < aLen && ordinato) {
        if (a[i-1] > a[i])
            ordinato = false;
        else
            i++;
    }
    assert((ordinato && i >= aLen) || (!ordinato && i < aLen));
    return ordinato;
}
```
Con 0 o 1 elementi il ciclo non parte e il risultato è `true`. Nella postcondizione serve `i >= aLen` e non `i == aLen`: con l'array vuoto `i` vale 1 e `aLen` vale 0.

@@ dopo cap37.22
**Dalla lezione 2026.** Il docente descrive così l'esercizio sulle matrici: due test d'ipotesi annidati, ognuno con la sua sentinella, e un punto di aggancio in cui l'esito di quello interno decide quello esterno. A volte c'è un compito in più che dipende dall'esito («se esiste ritorna questo, altrimenti quest'altro»). Prima di scrivere, individua i due test e come si collegano.

I test automatici provano di solito anche i casi estremi. Controllali prima di consegnare:
- nessuna riga che va bene, e una riga che va bene;
- una sola riga;
- una sola colonna;
- matrice vuota, che c'è quasi sempre.


@@ dopo cap37.16
- il voto di un esercizio non è solo zero o il massimo: se il codice compila ma passa solo una parte dei test, si valuta caso per caso con punteggi intermedi; se passa tutti i test ma contiene errori, non prende il massimo.


