# 44. Diagrammi di transizione, flip-flop SR ed esercizi

(Libro §12.1. Le parti segnate «registrazione 2025» vengono dalla registrazione della stessa parte dell'anno scorso, quella del 2026 non c'è ancora.)

## Il diagramma di transizione

**Definizione.** Il **diagramma di transizione** di una macchina a stati finiti M = (I, O, S, f, g, σ) è un grafo orientato i cui vertici sono gli stati. Una freccia che arriva dal nulla indica lo stato iniziale. C'è un arco da σ a σ′ se esiste un simbolo i con f(σ, i) = σ′, e se g(σ, i) = o l'arco si etichetta **i/o**.

(In parole povere: è la tabella disegnata. Un cerchio per ogni stato; una freccia con la scritta «leggo i / emetto o» da uno stato a quello in cui si finisce. Le frecce sono la funzione f, le etichette dopo la barra sono la funzione g.)

**Esempio (Esempio 12.1.6).** Per la macchina del capitolo 43 (tabella dell'Esempio 12.1.5): in σ₀, leggendo a si emette 0 e si resta in σ₀ (un cappio a/0); leggendo b si emette 1 e si va in σ₁ (arco b/1). In σ₁ si resta sempre: a/1 e b/0 sono due cappi.

```
                 b/1
 --> (s0) ------------> (s1)
      ^ |                ^ |
      +-+                +-+
      a/0            a/1 , b/0
```

I cappi sono gli archi che tornano sullo stesso stato; sopra σ₁ i due cappi si scrivono a/1 e b/0.

Dal diagramma si ricostruisce la tabella e viceversa: sono due modi di scrivere la stessa cosa (corrispondenza uno a uno).

## L'uscita per una stringa di ingresso

**Definizione.** Sia M una macchina a stati finiti. Alla stringa di ingresso α = x₁x₂…x_{n} corrisponde la stringa di uscita y₁y₂…y_{n} se esistono stati σ₀, …, σ_{n} con σ₀ = σ (lo stato iniziale), σ_{i} = f(σ_{i−1}, x_{i}) e y_{i} = g(σ_{i−1}, x_{i}) per i = 1, …, n.

(In parole povere: si parte dallo stato iniziale e si legge un simbolo alla volta. A ogni passo si guarda la tabella nella riga dello stato in cui si è e nella colonna del simbolo letto: si scrive l'uscita e si cambia stato.)

**Esempio (Esempio 12.1.9).** Macchina dell'Esempio 12.1.5 con ingresso aababba.

```
stato  letto  esce  nuovo stato
 s0      a     0      s0
 s0      a     0      s0
 s0      b     1      s1
 s1      a     1      s1
 s1      b     0      s1
 s1      b     0      s1
 s1      a     1      s1
```

L'uscita è 0011001. Si cambia fase alla prima b: prima il comportamento è «a = 0, b = 1», dopo è scambiato. Il docente la usa solo per far vedere la macchina in funzione.

**Curiosità (Esercizio 27 del libro).** La macchina non è casuale: calcola il **complemento a due**. Se si dà in ingresso un numero con le cifre dalla meno significativa, scrivendo a per 0 e b per 1, copia le cifre fino alla prima b compresa e poi le inverte; l'uscita (letta nello stesso ordine) è il numero cambiato di segno in complemento a due.

## L'addizionatore seriale come macchina

**Esempio (Esempio 12.1.10).** Si progetta la macchina dell'addizione seriale (capitolo 43): ingressi {00, 01, 10, 11}, uscite {0, 1}, stati NC (iniziale) e C. Si segue la somma in colonna: la cifra è la somma modulo 2 di x, y e dell'eventuale riporto, e il nuovo stato dice se c'è riporto.

```
da NC:  00/0 -> NC    01/1 -> NC    10/1 -> NC    11/0 -> C
da C :  00/1 -> NC    01/0 -> C     10/0 -> C     11/1 -> C
```

Gli unici passaggi di stato sono 11 da NC (1 + 1 = 10: scrivo 0, riporto 1 e passo a C) e 00 da C (0 + 0 + 1 = 1 senza riporto: torno a NC). Negli altri casi si conserva lo stato.

**Esempio.** 6 + 7, cioè x = 110 e y = 111: le coppie, dalle cifre meno significative, sono 01, 11, 11, 00 (l'ultima è la coppia di zeri finale). Uscite: 1, 0, 1, 1, cioè la somma 1101 = 13. Gli stati attraversati sono NC, NC, C, C, NC.

L'addizionatore non è legato a un numero di bit: la stessa macchina somma numeri lunghi quanto si vuole.

## Il flip-flop SR come macchina a stati finiti

**Definizione.** Il **flip-flop SR** (~set-reset~) è una cella di memoria da **un bit**, con due ingressi S (set) e R (reset) e un'uscita Q:

```
 S R | Q
 1 1 | non ammesso
 1 0 | 1
 0 1 | 0
 0 0 | 1 se S è stato l'ultimo a valere 1
       0 se R è stato l'ultimo a valere 1
```

(In parole povere: S scrive 1, R scrive 0 e con 0 0 la cella ricorda l'ultimo valore scritto. Non ricorda tutto il passato, solo quale dei due, S o R, ha valso 1 per ultimo.)

Come macchina a stati finiti: due stati, «S è stato l'ultimo a valere 1» (Q = 1) e «R è stato l'ultimo a valere 1» (Q = 0). L'ingresso è la coppia sr (per esempio 10 vuol dire S = 1, R = 0) e l'uscita è Q. Per fissare uno stato iniziale si sceglie arbitrariamente quello con S.

```
stato                      sr    esce Q   nuovo stato
S è stato l'ultimo (Q=1)   00      1      S
                           10      1      S
                           01      0      R
R è stato l'ultimo (Q=0)   00      0      R
                           01      0      R
                           10      1      S
```

- Con 00 («cosa ricordi?») la macchina risponde e resta dov'è.
- Riscrivere lo stesso valore (10 in S, 01 in R) non cambia niente.
- Scrivere il valore opposto cambia stato: da S con 01 si va in R, da R con 10 si va in S. La macchina rimbalza tra due stati.

**Esempio.** Ingresso 00, 10, 00, 01, 00, 00, 10, 00: uscita 1, 1, 1, 0, 0, 0, 1, 1. All'inizio si risponde 1 per convenzione, anche se nulla è stato scritto: serve per evitare una memoria indefinita (registrazione 2025). Nell'hardware reale una memoria non inizializzata può dare un valore casuale, ed è per questo che alcuni linguaggi di programmazione impediscono di leggere variabili non inizializzate (registrazione 2025; in C no: il valore è indeterminato).

**L'ingresso 11 non è ammesso.** Chiede di scrivere insieme 1 e 0, una richiesta contraddittoria. Cosa fa un circuito reale in questo caso dipende da come è costruito: alcuni oscillano tra due valori, altri danno un valore sbagliato senza segnalare errore, il che è peggio di un messaggio di errore (registrazione 2025).

**Astrazione.** Questa macchina descrive **qualunque** memoria da un bit, senza dire come è fatta. Il circuito reale ha dei cicli (Figura 12.1.8 del libro) e per essere realizzato ci sono più modi. La memoria è «circolante»: finché c'è corrente l'informazione circola, allo spegnimento si perde (registrazione 2025).

## Cosa le macchine a stati finiti non descrivono

Gli stati sono un insieme **finito**: quando la macchina è realizzata, sono le stringhe di bit di una memoria di dimensione fissa. Un calcolatore reale ha una memoria che si può ampliare: se un calcolo non ci sta, si aggiunge memoria e lo si riprende. Alcuni compiti, anche semplici, richiedono una memoria che nel caso peggiore cresce con l'ingresso, e una macchina a stati finiti non può farli (registrazione 2025). Il libro lo propone come esercizio da dimostrare: non esiste una macchina a stati finiti che riceva una stringa di bit ed emetta 1 quando il numero di 1 ricevuti è uguale al numero di 0 (Esercizio 28), né una che faccia la moltiplicazione seriale (Esercizio 29).

## Esercizi

**Esercizio 1 (Esercizio 11 del libro).** Macchina dell'Esercizio 1 del libro (I = {a, b}, O = {0, 1}, S = {σ₀, σ₁}: da σ₀ si va in σ₁ sia con a sia con b, emettendo 1; da σ₁, con a si va in σ₀ emettendo 0 e con b si resta in σ₁ emettendo 1). Ingresso abba.
- σ₀, a: esce 1, nuovo stato σ₁.
- σ₁, b: esce 1, resta σ₁.
- σ₁, b: esce 1, resta σ₁.
- σ₁, a: esce 0, nuovo stato σ₀.

Uscita 1110 (coincide con la soluzione del libro).

**Esercizio 2 (Esercizio 14 del libro).** Macchina dell'Esercizio 4 del libro (I = {a, b, c}, S = {σ₀, σ₁, σ₂}; f e g: da σ₀: a→σ₀/0, b→σ₁/1, c→σ₂/0; da σ₁: a→σ₁/1, b→σ₁/1, c→σ₀/1; da σ₂: a→σ₂/1, b→σ₁/0, c→σ₀/0). Ingresso aabbcc: uscita 001110 (coincide con la soluzione).

**Esercizio 3 (Esercizio 21 del libro).** Progettare una macchina con ingresso un bit che emette 1 se finora ha ricevuto un numero **pari** di 1 e altrimenti 0. Bastano due stati: E (numero pari, iniziale) e O (numero dispari). Ogni 1 scambia lo stato, ogni 0 lo lascia com'è. L'uscita è 1 se si arriva in E e 0 se si arriva in O.

```
E: 0/1 -> E    1/0 -> O
O: 0/0 -> O    1/1 -> E
```

Con ingresso 1101 l'uscita è 0, 1, 1, 0.

**Metodo.** Per progettare una macchina: (1) chiedersi che cosa serve ricordare del passato (gli stati); (2) scegliere lo stato iniziale, cioè la situazione prima di leggere qualunque simbolo; (3) per ogni stato e ogni simbolo decidere uscita e nuovo stato; (4) controllare con una stringa di prova.

Trappola d'esame: l'uscita si scrive nell'**arco**, cioè dipende dallo stato in cui si è **e** dal simbolo letto: in un diagramma da ogni stato esce un'etichetta i/o per ciascun simbolo di I (se due simboli portano nello stesso stato possono stare sulla stessa freccia, come a/1, b/0 su σ₁).
