@@ dopo cap1.5
**Dalla lezione 2026.** All'esame si chiede ciò che è stato spiegato e ci si aspetta una risposta il più possibile vicina a come è stato spiegato. Il libro contiene anche argomenti che non sono d'esame.

@@ dopo cap1.12
**Dalla lezione 2026.** Gli esami si fanno su questi computer, non sul proprio portatile. Prima dell'esame conviene:

- entrare almeno una volta con le proprie credenziali: capita spesso di scoprire il giorno dell'esame che la password è scaduta;
- prendere confidenza con tastiera e ambiente.

Per una pausa breve si usa `blocca` (si rientra con la password); quando si va via, `disconnetti`. Chi non si disconnette lascia il computer aperto a proprio nome.

@@ dopo cap1.57
## Trucchi e attenzioni da terminale (lezione 2026)

- **Completamento con TAB.** Si scrive l'inizio di un nome di cartella, file o comando e si preme TAB. Se c'è una sola possibilità il nome si completa. Se ce ne sono di più, in Unix un doppio TAB le elenca.
- **Pulire lo schermo:** `clear` in Unix, `cls` in Windows.
- **Salire e scendere in un solo percorso:** da `Documents/programs`, `cd ../../Dropbox` sale di due livelli e poi entra in `Dropbox`.
- **Attenzione alle cancellazioni.** `del file`, `rm file` e `rmdir` cancellano subito, senza chiedere «sei sicuro?» (in `cmd` fa eccezione `del *.*`, che chiede conferma). `rmdir` però rifiuta una cartella non vuota: prima si cancellano i file che contiene.
- **Chiavetta USB (Windows):** ha una sua lettera, per esempio `E:`. Si scrive `E:` e poi ci si sposta con `cd`.
- `copy NUL file.txt` funziona nel prompt dei comandi (`cmd`), non in PowerShell.

@@ dopo cap2.9
## Il programma aritmetica.c spiegato (lezione 2026)
Qui `m = 99` e `n = 50` sono `int`, `d = 99` è `double`.

- `99 / 50` dà `1`; `99 % 50` dà `49`.
- `99 / 50.0` e `99.0 / 50` danno `1.980000`: basta un operando reale, l'altro viene promosso.
- `d / n` dà `1.980000`: conta il tipo, non il valore.
- `(double) m / n` dà `1.980000`: il cast agisce solo su `m`, poi `n` viene promosso.
- `(double) (m / n)` dà `1.000000`: prima la divisione intera, poi il cast.

Altri punti del programma:

- per stampare il simbolo di percentuale se ne scrivono due: `printf("99 %% 50 = %d\n", 99 % 50);`
- `puts("")` stampa la stringa e va a capo da sola, ma non accetta specificatori come `%d`;
- `INT_MAX` e `INT_MIN`, da `<limits.h>`, sono il massimo e il minimo `int`. `INT_MAX + 3` è un overflow, che per gli `int` è comportamento indefinito: nella nostra prova esce `-2147483646`. Il C non avvisa durante l'esecuzione, quindi in un programma lungo è un errore difficile da trovare;
- con `-Wall` compare `unused variable 'n1'`: variabile dichiarata e mai usata. Può essere il segno di un nome sbagliato: per esempio si è scritto `n` dove si voleva `n1`.

@@ dopo cap2.20
**Dalla lezione 2026.** Il programma completo. Il raggio può avere la virgola, quindi è `float` e si legge con `%f`. Per r² basta `r * r`, senza `pow`.
```
#include <stdio.h>

int main(void) {
    const float PI_GRECO = 3.1415926535f;
    float r;
    printf("Inserisci il raggio del cerchio: ");
    scanf("%f", &r);

    float circonferenza = 2 * PI_GRECO * r;
    float area = PI_GRECO * r * r;

    printf("La circonferenza del cerchio e': %f\n", circonferenza);
    printf("L'area del cerchio e': %f\n", area);
}
```
Con raggio 2 stampa `12.566371` in entrambi i casi.

**`const`** davanti a una dichiarazione vuol dire che il valore non può più cambiare. Scrivere dopo `PI_GRECO = PI_GRECO + 4;` è un **errore di compilazione**, non un semplice avviso. Per convenzione i nomi delle costanti sono in MAIUSCOLO.

@@ dopo cap2.30
## Soluzione di errori.c (lezione 2026)
Il codice da correggere:
```
#include <stdio.h>

int main(void) {
float f1, f2;
printf("Inserisci due numeri reali: ");
scanf("%f %d", &f1, &f2);

float risultato = (f1 + f2) / 2);
printf("Risultato = %f %d\n", &risultato);

// Calcoliamo il quadrato
// float quadrato = risultato * risultato;
printf("Il quadrato e' \n", quadrato) }
}
```
Gli otto errori:

- nella `scanf`, `%d` per `f2` che è `float`: serve `%f`;
- una parentesi tonda chiusa di troppo dopo `/ 2`;
- nella `printf` del risultato, `&risultato` è l'indirizzo: serve `risultato`;
- nella stessa `printf`, un `%d` di troppo: due specificatori ma un solo valore;
- `quadrato` non è dichiarata: la sua riga è un commento, quindi per il compilatore non esiste;
- nell'ultima `printf` manca `%f`;
- manca il `;` dopo l'ultima `printf`;
- c'è una graffa chiusa di troppo.

Metodo per la `&`: non si impara a memoria, ci si chiede che cosa serve. `scanf` deve scrivere in memoria, quindi vuole l'indirizzo `&x`. `printf` con `%d` o `%f` stampa il contenuto, quindi vuole `x`. `printf` con `%p` stampa un indirizzo, quindi vuole `&x`.

## Le domande di media.c (lezione 2026)
Con input `1 2 5` la somma è 8.

- `int media1 = (x + y + z) / 3;` dà `2`;
- `double media2 = (x + y + z) / 3;` dà `2.000000`: la divisione resta intera, la conversione arriva dopo;
- `double media3 = (x + y + z) / 3.0;` dà `2.666667`;
- `(double)(x + y + z) / 3` è corretta: converte la somma, poi divide;
- `(double)((x + y + z) / 3)` è sbagliata: converte il risultato già troncato.

Da reale a intero ci sono quattro modi (`floor`, `round` e `ceil` sono in `<math.h>`):

- `(int)v` butta via i decimali: 2.9 diventa 2;
- `floor(v)` va all'intero più basso: 2.9 diventa 2;
- `ceil(v)` va all'intero più alto: 2.3 diventa 3, ma 2.0 resta 2;
- `round(v)` va al più vicino: 2.3 diventa 2, 2.5 diventa 3.

**Perché `(int)(8.136 * 1000)` dà 8135?** Quasi nessun numero con la virgola è rappresentato in modo esatto: 8.136 in memoria è un po' meno, circa 8.135999999999999. Moltiplicato per 1000 resta appena sotto 8136 e il cast taglia i decimali. Con `(int)round(8.136 * 1000)` si ottiene 8136.

@@ dopo cap2.43
**Dalla lezione 2026.** Dimensioni e intervalli non vanno ricordati: si ottengono con `sizeof` e con le costanti di `<limits.h>` e `<float.h>`. Gli specificatori più usati invece bisogna saperli: `%d` per `int`, `%f` per `float`, `%c` per `char`. Il valore di `sizeof` si stampa con `%zu`.

@@ dopo cap2.53
**Dalla lezione 2026.** Come si scelgono i tipi: i pacchi si comprano interi, quindi `int`; il peso e i prezzi possono avere la virgola, quindi `float`. La versione che legge le quantità:
```
#include <stdio.h>

int main(void) {
    int pacchiOrecchiette;             // i pacchi sono interi
    float kgPomodori;                  // il peso puo' avere la virgola
    const float PREZZO_ORECCHIETTE = 1.50f;   // euro al pacco
    const float PREZZO_POMODORI = 2.50f;      // euro al kg

    printf("Pacchi di orecchiette: ");
    scanf("%d", &pacchiOrecchiette);
    printf("Kg di pomodori: ");
    scanf("%f", &kgPomodori);

    float totale = pacchiOrecchiette * PREZZO_ORECCHIETTE
                 + kgPomodori * PREZZO_POMODORI;
    printf("Totale: %.2f euro\n", totale);
}
```
Con `3` e `1.5` stampa `Totale: 8.25 euro`. Nella soluzione mostrata a lezione i chili erano `int`: il docente stesso ha detto che è meglio `float`.

@@ dopo cap2.74
**Dalla lezione 2026.** Altri due casi in cui la catena dà il risultato sbagliato: `3 < 8 < 7` in C è vero, perché diventa `1 < 7`. Anche `3 > 8 < 7` è vero, perché diventa `0 < 7`. Con `-Wall` il compilatore segnala queste catene, quindi con `-Wall -Werror` il programma non compila.

@@ dopo cap2.78
**Dalla lezione 2026: l'ordine conta.** In `booleani.c` c'è questa riga, che funziona:
```
bool b9 = false && (10 / 0) == 1;
```
La prima parte è falsa, quindi `10 / 0` non viene mai calcolato. Se si scambiano i due termini, la divisione per zero viene eseguita: è comportamento indefinito e di solito il programma si interrompe. Con `||` vale lo stesso quando la prima parte è `true`.

Conseguenza per le prove: un errore nella seconda parte di un `&&` si vede solo con input che rendono vera la prima. Bisogna provare anche quei casi, altrimenti il codice sembra giusto e non lo è.

@@ dopo cap2.87
**Dalla lezione 2026.** Se il secondo `if` diventa `else if (c > max)`, il programma è sbagliato. Con `a = 1`, `b = 2`, `c = 3` il primo confronto è vero, `max` diventa 2 e `c` non viene più guardato: stampa 2 invece di 3.

@@ dopo cap3.9
**Dalla lezione 2026.** All'esame si usa lo stesso ambiente, con le stesse schermate. Verosimilmente ci sarà già un pezzo di codice da completare.

- Prima si sistemano gli errori di compilazione: finché il codice non compila, i test non partono.
- Riquadro verde: tutti i test passati. Riquadro rosso: almeno un test fallito, spesso un caso limite.
- **Un programma quasi corretto è un programma sbagliato**: la soluzione deve funzionare su tutti gli input.

@@ dopo cap3.13
## Saluti: ora non valida, e if al posto di else if (lezione 2026)
**Controllo dell'input.** Si mette un primo ramo, poi la catena continua come prima:
```
if (ora < 0 || ora > 23) {
    printf("L'ora inserita non e' valida\n");
}
else if (ora >= 6 && ora < 12) {
    printf("Buongiorno\n");
}
```
Serve `||`: l'ora è sbagliata se è troppo piccola **oppure** troppo grande. Con `&&` la condizione sarebbe sempre falsa. Se invece si controlla che l'ora sia valida, serve `&&`: `ora >= 0 && ora <= 23`.

A lezione dopo il messaggio c'era `return 1;`, che termina subito il programma e segnala un errore al sistema operativo (`return 0` vuol dire «tutto bene»). Con l'`else if` si ottiene lo stesso comportamento sulle stampe senza un secondo punto di uscita.

**Errore tipico.** Qui gli `if` sono separati:
```
if (ora >= 0 && ora < 12) {
    printf("Buongiorno\n");
}
if (ora >= 12 && ora < 18) {
    printf("Buon pomeriggio\n");
}
if (ora >= 18 && ora < 22) {
    printf("Buonasera\n");
}
else {
    printf("Buona notte\n");
}
```
Con `10` stampa sia `Buongiorno` sia `Buona notte`: l'`else` è legato **solo all'ultimo `if`**.

- Casi alternativi, se ne esegue uno solo: `else if`.
- Controlli indipendenti, da fare tutti: `if` separati, come nel massimo di tre numeri.


@@ dopo cap4.23
**Dalla lezione 2026: `++i` e `i++`.** Nel `for` sono equivalenti: a ogni giro `i` aumenta di 1. Cambia qualcosa solo se si usa il valore nella stessa istruzione. Con `i` uguale a 2, `int n = ++i;` prima incrementa e poi usa il valore (`n` vale 3); `int n = i++;` prima lo usa e poi incrementa (`n` vale 2). In tutti e due i casi `i` diventa 3.

@@ dopo cap4.34
**Dalla lezione 2026.** Per le stampe e per il fattoriale il docente consiglia il `for`: il numero di giri è noto. Per i dispari si può partire da 1 con passo 2, senza controllare la parità. Soluzione completa:

```
#include <stdio.h>

int main(void) {
    int n;
    if (scanf("%d", &n) != 1 || n <= 0) {
        printf("Serve un intero positivo\n");
    }
    else {
        for (int i = 0; i <= n; i++)         // da 0 a n
            printf("%d ", i);
        printf("\n");

        for (int i = n; i >= 0; i--)         // da n a 0
            printf("%d ", i);
        printf("\n");

        for (int i = 1; i <= n; i += 2)      // solo i dispari
            printf("%d ", i);
        printf("\n");

        int fattoriale = 1;                  // 1, non 0: è un prodotto
        for (int i = 2; i <= n; i++)
            fattoriale *= i;
        printf("%d\n", fattoriale);
    }
}
```

Con 5 stampa `0 1 2 3 4 5`, `5 4 3 2 1 0`, `1 3 5` e `120`.

Trappola d'esame: l'accumulatore di un prodotto parte da 1, quello di una somma da 0. Se non lo si inizializza, contiene il valore che si trovava già in memoria: il programma può funzionare durante le prove e sbagliare su un altro computer.

@@ dopo cap4.50
**Dalla lezione 2026.** Leggere valori finché non arriva quello che ferma la lettura è uno schema che, dice il docente, capiterà verosimilmente anche all'esame. Va capito il meccanismo, non imparato a memoria l'esercizio. Soluzione di `media_seq.c`:

```
#include <stdio.h>

int main(void) {
    int n, somma = 0, contatore = 0;

    while (1 == scanf("%d", &n) && n != 0) {
        somma += n;
        contatore++;
    }

    if (contatore > 0)
        printf("Media: %f\n", (double)somma / contatore);
    else
        printf("La sequenza e' vuota\n");
}
```

Con `4 8 10 2 0` stampa `Media: 6.000000`, con il solo `0` stampa `La sequenza e' vuota`.

- Prima di dividere si controlla `contatore > 0`: se il primo numero è 0 il ciclo non parte e si dividerebbe per zero.
- La media si calcola una volta sola, dopo il ciclo. Non si può fare la media tra la media precedente e il nuovo numero: con 2, 4, 9 si avrebbe (3 + 9) / 2 = 6, mentre la media giusta è 15 / 3 = 5.

@@ dopo cap4.54
**Dalla lezione 2026.** Il docente scrive la stessa regola con la parità. La distanza `(5 + g2 - g1) % 5` vale da 1 a 4 quando le scelte sono diverse: se è dispari (1 o 3) vince il primo giocatore, se è pari (2 o 4) vince il secondo. Il `5 +` serve perché `g2 - g1` può essere negativo. Va bene anche confrontare tutte le combinazioni una per una: è solo più lungo.

@@ dopo cap5.6
**Dalla lezione 2026.** Si stampa una riga alla volta: dopo l'a capo non si può tornare indietro ad aggiungere valori. Servono quindi due cicli annidati, righe fuori e colonne dentro. Il ciclo interno si ferma all'indice della riga, e una variabile a parte tiene il prossimo numero:

```
#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);

    int valore = 1;                          // prossimo numero da stampare
    for (int r = 0; r < n; r++) {            // righe
        for (int c = 0; c <= r; c++) {       // la riga r ha r + 1 valori
            printf("%d ", valore);
            valore++;
        }
        printf("\n");                        // fine riga
    }
}
```

Trappola d'esame: con `c < n` nel ciclo interno ogni riga avrebbe `n` valori e verrebbe un quadrato, non un triangolo. Il docente usa `unsigned int`, ma `int` non è un errore, a meno che il testo chieda un tipo preciso.

@@ dopo cap5.10
**Dalla lezione 2026.** Prima di scrivere il codice si guarda che relazione c'è tra riga `r` e colonna `c`: sulla diagonale sono uguali, sopra `c` è maggiore di `r`, sotto è minore.

```
#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);

    for (int r = 0; r < n; r++) {
        for (int c = 0; c < n; c++) {
            if (c == r)
                printf("\\");                // diagonale
            else if (c > r)
                printf(":");                 // sopra la diagonale
            else
                printf("*");                 // sotto la diagonale
        }
        printf("\n");
    }
}
```

Il ciclo interno arriva a `n`, non a `r`, perché la figura è un quadrato. La barra rovesciata si scrive `\\`: da sola, in una stringa, introduce un carattere speciale come `\n`.

@@ dopo cap5.18
**Dalla lezione 2026: perché si parte da vero.** Per «tutti maggiori di 5» si potrebbe pensare di partire da `false` e cambiare valore a ogni numero: vero se è maggiore di 5, falso se no. Con 7, 3, 8 la variabile diventa vera, falsa e di nuovo vera: alla fine racconta solo l'ultimo numero, e la risposta è sbagliata. La variabile deve invece cambiare al massimo una volta e non tornare più indietro:

- «tutti»: parte da `true` e diventa `false` al primo numero che non va bene;
- «esiste»: parte da `false` e diventa `true` al primo numero che va bene.

Il docente consiglia di provare lo schema sbagliato su carta: capito perché non funziona, lo schema giusto si ricorda senza impararlo a memoria.

@@ dopo cap5.25
**Dalla lezione 2026.** Soluzione completa, con il vecchio `n` salvato in `old_n`:

```
#include <stdio.h>
#include <assert.h>

int main(void) {
    int k;
    scanf("%d", &k);
    assert(k >= 2);                  // se è falsa il programma termina qui

    int n = 0, m = 1;
    printf("%d %d", n, m);
    for (int i = 2; i < k; i++) {    // i primi due sono già stampati
        const int old_n = n;         // salvo il vecchio n
        n = m;
        m = old_n + m;
        printf(" %d", m);
    }
    printf("\n");
}
```

Con 10 stampa `0 1 1 2 3 5 8 13 21 34`. A ogni giro `n` e `m` sono gli ultimi due termini: la «finestra» si sposta in avanti di uno. `assert` (capitolo 14 di Programmazione) controlla l'ipotesi sull'input: se è falsa il programma termina subito.

@@ dopo cap5.34
**Dalla lezione 2026: il gioco in tre varianti.** Ogni variante estende la precedente: 1) si chiede un numero finché l'utente non indovina, dicendo se è troppo grande o troppo piccolo; 2) si contano i tentativi; 3) si mette un numero massimo di tentativi. Nella terza basta aggiungere una condizione al `while`. Codice ricostruito dalla spiegazione; `numero` è il valore già sorteggiato:

```
const int MAX_TENTATIVI = 7;
int tentativi = 0;
bool indovinato = false;

while (!indovinato && tentativi < MAX_TENTATIVI) {
    int t;
    printf("Prova: ");
    scanf("%d", &t);
    tentativi++;

    if (t == numero)
        indovinato = true;
    else if (t > numero)
        printf("Troppo grande\n");
    else
        printf("Troppo piccolo\n");
}

if (indovinato)
    printf("Indovinato in %d tentativi\n", tentativi);
else
    printf("Tentativi finiti: era %d\n", numero);
```

Il ciclo finisce quando una delle due condizioni diventa falsa, quindi dopo si guarda `indovinato` per sapere quale. Con `numero` uguale a 62 e i tentativi 50, 75, 63, 57, 60, 62 si indovina al sesto.

@@ dopo cap5.115
**Dalla lezione 2026.** Uno studente chiede se si può usare un `for`, visto che i tentativi sono al massimo 7. Sì, ma nella condizione va aggiunto «non ho ancora indovinato», altrimenti il ciclo continua a chiamare `tentativo` anche dopo la risposta giusta. Codice ricostruito dalla spiegazione, con `left` e `right` come sopra e `bool indovinato = false;`:

```
for (int i = 0; i < 7 && !indovinato; i++) {
    const int t = left + (right - left) / 2;
    const int esito = tentativo(t);
    if (esito == 1000)
        indovinato = true;
    else if (esito == +1)
        right = t;
    else
        left = t + 1;
}
```

Provato con tutti i numeri da 0 a 99: li indovina sempre.

@@ dopo cap5.119
**Dalla lezione 2026.** Trappola d'esame: il minimo parte da `a[0]`, non da 0, perché 0 potrebbe non essere nell'array. Con 3 4 10 il minimo è 3, la soglia 9 e la somma 10; partendo da 0 il minimo resterebbe 0, la soglia sarebbe 0 e la somma 17.

@@ dopo cap6.23
**Dalla lezione 2026.** La soluzione mostrata dal docente si ferma alla radice quadrata: è una variante più veloce di quella esaustiva chiesta sopra. Codice ricostruito dalla spiegazione:

```
bool verifica_primalita(int n) {
    bool primo = (n >= 2);
    for (int d = 2; d * d <= n && primo; d++) {
        if (n % d == 0)
            primo = false;
    }
    return primo;
}
```

Dà gli stessi risultati della versione esaustiva (confrontate per tutti gli `n` fino a 4999).

Il docente consiglia anche come procedere: prima si scrive solo la funzione e la si prova con un numero primo e uno non primo di cui si conosce la risposta; quando funziona si scrive il ciclo nel `main()`. Con più funzioni si fa lo stesso: una alla volta, provando ognuna prima di passare alla successiva.

@@ dopo cap7.47
**Dalla lezione 2026.** Il docente mostra una `leggi_array` diversa: l'array si riempie tramite il parametro e la lunghezza è il valore di ritorno. Codice ricostruito dalla spiegazione:

```
// legge N e poi N interi in a[]; ritorna N
size_t leggi_array(int a[]) {
    size_t n = 0;
    scanf("%zu", &n);
    for (size_t i = 0; i < n; i++) {
        scanf("%d", &a[i]);
    }
    return n;
}
```

Nel `main()` si dichiara `int a[NMAX];` e si chiama `const size_t aLen = leggi_array(a);`. Trappola d'esame: l'array va dichiarato nel `main()`, con la capacità massima. Dichiarato dentro `leggi_array` sparirebbe alla fine della funzione (capitolo 18 di Programmazione). Per crearlo davvero dentro la funzione serve lo heap (capitolo 9).

@@ dopo cap8.14
**Dalla lezione 2026.** Se si vuole un secondo puntatore allo stesso intero, la correzione è togliere la `&`, perché `pC` contiene già l'indirizzo di `count`:

```
int* pC2 = pC;
```

Ora `pC` e `pC2` puntano tutti e due a `count`: dopo `*pC2 = 8;` anche `count` e `*pC` valgono 8. Per non confondersi, il docente consiglia di dichiarare un puntatore per riga e, nel dubbio, di mettere le parentesi, come in `(*p)++`. Bisogna però saper leggere anche il codice scritto senza.

@@ dopo cap9.16
**Dalla lezione 2026.** Per il docente l'Es 1, `modifica_array.c`, è uno dei più importanti, perché riassume tutti gli schemi: chi ha poco tempo faccia quello, prima senza guardare le slide e poi confrontando. Due errori tipici, per esempio in `copia_nonnegativi`:

- dimenticare `bLen++` dopo la copia: il `for` fa avanzare solo l'indice di `a`, quello di `b` va incrementato a mano;
- scrivere `p_bLen = bLen;` invece di `*p_bLen = bLen;`: si assegna un intero a un puntatore e il compilatore dà un avviso o un errore.

@@ dopo cap16.25
**Dalla lezione 2026.** L'errore più comune all'inizio è una chiamata ricorsiva che non si avvicina mai al caso base: ci si dimentica di passare `n - 1`, oppure, con le stringhe, di far avanzare il puntatore. Prima di eseguire conviene controllare che cosa cambia tra una chiamata e la successiva.

Se la funzione sembra complicata si procede a passi: per il prodotto dei multipli di `k` in un intervallo, prima si scrive e si prova il prodotto di tutti i numeri, poi si aggiunge la condizione. Un buon allenamento è riscrivere in forma ricorsiva gli esercizi iterativi già fatti, e viceversa.

@@ dopo cap19.15
**Dalla lezione 2026: il minimo passo per passo.** Per seguire l'esecuzione il docente separa la chiamata dal confronto. È la stessa funzione, scritta con due variabili in più:

```
int ricerca_minimoR(const int a[],
                    const size_t left, const size_t right) {
    if (left >= right) {
        return INT_MAX;
    }
    const int risultato = ricerca_minimoR(a, left + 1, right);  // prima scendo
    const int minimo = min(a[left], risultato);                 // poi confronto
    return minimo;
}
```

Con 9, 5, 15 le chiamate scendono con `left` uguale a 0, 1, 2 e 3 senza confrontare niente. Con `left` uguale a 3 l'intervallo è vuoto e torna `INT_MAX`. I confronti si fanno risalendo:

- `left` 2: `risultato` è `INT_MAX`, il minimo con 15 è 15;
- `left` 1: `risultato` è 15, il minimo con 5 è 5;
- `left` 0: `risultato` è 5, il minimo con 9 è 5, che arriva al `main()`.

Nella versione su una riga succede lo stesso: `min` ha bisogno dei due valori, quindi la chiamata ricorsiva finisce prima del confronto. Per vedere lo stack a ogni istruzione il docente usa il sito Python Tutor (pythontutor.com), che accetta anche programmi C brevi. In alternativa si disegnano i record di attivazione su un foglio.


