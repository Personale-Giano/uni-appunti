# 43. Circuiti sequenziali, ritardo e macchine a stati finiti

(Libro §12.1. Le spiegazioni del docente vengono dalla registrazione 2025 della stessa parte, quella del 2026 non c'è ancora.)

## Dalla somma senza memoria alla somma con memoria

Nel capitolo 38 la somma di due numeri di 32 bit richiede 32 circuiti, uno per colonna (un mezzo addizionatore e 31 addizionatori completi), ognuno passa il riporto al successivo: sono circuiti **combinatori**, senza memoria. Un circuito **sequenziale** (capitolo 34) ha invece dei cicli, in cui continua a circolare un'informazione sul passato: l'uscita dipende da tutta la sequenza degli ingressi e non solo dall'ultimo.

Con un po' di memoria la somma si fa con **un solo** addizionatore completo, che passa a se stesso il riporto ritardandolo di un istante (registrazione 2025). Non si scopre un compito nuovo ma si svolge meglio lo stesso: un circuito invece di 32 o 64, quindi meno spazio, meno corrente consumata, meno calore. Il tempo di calcolo non cambia: anche i 32 circuiti combinatori non potevano lavorare in parallelo, perché ciascuno aspetta il riporto del precedente. Inoltre lo stesso circuito va bene anche per numeri di 128 o 256 bit, mentre la versione combinatoria andrebbe ridisegnata. Usare l'ultimo riporto come segnale di overflow richiede un po' di lavoro in più (registrazione 2025).

## Il ritardo unitario

Le operazioni di un calcolatore avvengono a istanti discreti t = 0, 1, 2, …; lo stato del sistema cambia solo in questi istanti.

**Definizione.** Un **ritardo unitario** (~unit time delay~) riceve in ingresso un bit x_{t} all'istante t e restituisce x_{t−1}, il bit ricevuto all'istante precedente.

(In parole povere: è una memoria che dura un solo istante: restituisce il bit di un momento fa.)

Il libro non dice come si realizza. Nel corso si realizzerebbe con una memoria di un bit (un flip-flop, capitolo 44), anche se a livello di tecnologia può esserci qualcosa di più semplice (registrazione 2025). Nel circuito serve un orologio interno (~clock~) che invii i nuovi dati solo dopo che i precedenti sono stati elaborati, altrimenti il riporto non fa in tempo a tornare indietro.

## L'addizionatore seriale

**Definizione.** Un **addizionatore seriale** (~serial adder~) riceve due numeri binari x = 0x_{N} x_{N−1} … x₀ e y = 0y_{N} y_{N−1} … y₀ e restituisce la somma z_{N+1} z_{N} … z₀. I numeri entrano **a coppie**, a partire dalle cifre meno significative: x₀y₀; x₁y₁; …; x_{N} y_{N}; 0 0. La somma esce una cifra per volta: z₀, z₁, …, z_{N+1}.

(In parole povere: come l'addizione in colonna, da destra a sinistra, ma con una colonna per istante e un solo circuito. L'ultima coppia 0 0 serve a far uscire il riporto finale.)

```
 xt ---->+----------+
 yt ---->|  FULL    |----> zt (somma)
     +--->|  ADDER   |--+
     |    +----------+  |  ct (riporto)
     |                   |
     |    +----------+   |
     +----| RITARDO  |<--+
          +----------+
   i = c(t-1), il riporto di prima
```

Il riporto uscente c_{t} torna, attraverso il ritardo, come terzo ingresso al successivo istante: all'istante t il terzo ingresso è i = c_{t−1}. Per cominciare, il riporto deve valere 0 (si imposta prima x = y = 0): per questo il mezzo addizionatore non serve, è un addizionatore completo con riporto 0.

**Esempio (Esempio 12.1.3 del libro).** x = 010, y = 011. Le coppie in ingresso sono (0,1), (1,1) e (0,0).

```
t=0: x0=0 y0=1 i=0  ->  z0=1  c=0
t=1: x1=1 y1=1 i=0  ->  z1=0  c=1
t=2: x2=0 y2=0 i=1  ->  z2=1  c=0
```

Somma z₂z₁z₀ = 101 (cioè 2 + 3 = 5). La terza coppia (0,0) è la coppia finale che fa uscire il riporto.

## Le macchine a stati finiti

Come i circuiti combinatori si descrivono con le formule booleane, i sequenziali, difficili da capire disegnati, si descrivono con un modello astratto, che dice **cosa fanno** e non come lo fanno: la macchina a stati finiti. Una volta data una descrizione di questo tipo, la si trasforma (in modo quasi automatico, con qualche ritocco degli ingegneri) in un circuito. Il libro non fa questa traduzione (registrazione 2025).

**Definizione.** Una **macchina a stati finiti** M = (I, O, S, f, g, σ) è formata da:
- un insieme finito I di **simboli di ingresso**;
- un insieme finito O di **simboli di uscita**;
- un insieme finito S di **stati**;
- una **funzione di stato prossimo** f : S × I → S;
- una **funzione di uscita** g : S × I → O;
- uno **stato iniziale** σ ∈ S.

(In parole povere: la macchina legge un simbolo alla volta; guardando il simbolo e ciò che si ricorda (lo stato), emette un simbolo e decide che cosa ricordare per dopo.)

**Cosa sono gli elementi, con l'addizionatore seriale.**
- Ingressi: le quattro coppie di cifre 00, 01, 10, 11. Un ingresso è il simbolo dato in **quell'istante**, non tutto il numero: la macchina riceve un flusso.
- Uscite: le cifre della somma, 0 e 1. L'uscita è ciò che esce dal circuito; i dati locali tenuti in memoria non contano.
- Stati: ciò che la macchina ricorda del passato, cioè se nella colonna precedente c'è stato un riporto o no. Due stati bastano: **NC** (nessun riporto, riporto 0) e **C** (riporto 1).
- f dice se c'è un riporto per la colonna dopo; g dice la cifra della somma.
- Stato iniziale: NC, perché all'inizio il riporto non c'è.

Uno stato è l'astrazione di ciò che circola nel circuito; non si dice come è memorizzato. L'addizionatore non ricorda le cifre già lette ma solo se c'era un riporto. Si noti la differenza tra **flusso di ingresso** (dall'esterno), **flusso di uscita** (verso l'esterno) e **flusso di stati** (interno, invisibile ma se ne vedono gli effetti).

## Definire una macchina con le tabelle

**Esempio (Esempio 12.1.5).** I = {a, b}, O = {0, 1}, S = {σ₀, σ₁}, stato iniziale σ₀, e f, g date dalla tabella:

```
        f            g
        a    b       a    b
 σ0     σ0   σ1      0    1
 σ1     σ1   σ1      1    0
```

La riga è lo stato, la colonna è il simbolo letto. Si legge così: f(σ₀, a) = σ₀ e g(σ₀, a) = 0; f(σ₀, b) = σ₁ e g(σ₀, b) = 1; f(σ₁, a) = σ₁ e g(σ₁, a) = 1; f(σ₁, b) = σ₁ e g(σ₁, b) = 0. Le quattro equazioni di f e le quattro di g descrivono le due matrici.

In σ₀ le lettere a e b diventano 0 e 1, in σ₁ si scambiano: a diventa 1 e b diventa 0. Da σ₁ non si esce più, qualunque simbolo arrivi: il passaggio da σ₀ a σ₁ è irreversibile. Per questo non è l'addizionatore, che salta in continuazione tra due stati. Il docente la presenta come un esempio senza particolare significato; il libro (Esercizio 27, capitolo 44) mostra invece che calcola il complemento a due.

Trappola d'esame: la funzione di uscita g ha due argomenti, lo stato e il simbolo. La stessa lettera può produrre uscite diverse in stati diversi.
