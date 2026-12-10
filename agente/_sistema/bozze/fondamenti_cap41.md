# 41. L'unità logico-aritmetica: ALU a 1 bit e a n bit

## Che cos'è un'ALU

**Definizione.** Un'**unità logico-aritmetica** (~ALU~, ~Arithmetic Logic Unit~) è un circuito combinatorio che riceve due operandi a e b, un **codice di operazione** (un numero scritto in binario, un comando) e produce il risultato di quell'operazione sui due operandi.

(In parole povere: è il «pezzo che calcola» di un calcolatore. Ogni volta che si scrive C = A op B, le cifre di A, di B e il numero di op arrivano all'ALU, che restituisce il risultato.)

L'ALU mette insieme i tre tipi di circuiti visti nei capitoli precedenti: **logici** (AND, OR), **numerici** (l'addizionatore del capitolo 38) e **di comando** (il multiplexer del capitolo 40, che sceglie l'operazione). È solo la parte di calcolo: non ha memoria e non ha cicli. Il comando completo, con la scelta dei dati in ingresso e della destinazione del risultato, è compito della CPU, argomento di un corso di Architettura. I lucidi disegnano l'ALU con la sintassi di **RISC-V**, un'architettura aperta e modulare, aggiungendo un'operazione per volta.

## L'addizionatore con ingressi e uscite

Si riprende l'addizionatore completo (capitolo 38) con questi nomi: riceve due bit a e b da sommare e un bit di riporto in ingresso **CarryIn**; restituisce un bit di somma **Sum** e un riporto in uscita **CarryOut**. Con due XOR (come nei lucidi di Architettura):

Sum = (a ⊕ b) ⊕ CarryIn

CarryOut = (a ∧ b) ∨ ((a ⊕ b) ∧ CarryIn)

## ALU a 1 bit con tre operazioni

Si parte da un'ALU molto povera: lavora su **un solo bit** e sceglie tra tre operazioni:

```
Operation   Funzione
   00       a AND b
   01       a OR b
   10       a + b  (somma, con CarryIn)
   11       (non ancora definita)
```

Dentro ci sono i tre circuiti: un AND, un OR e un addizionatore (con CarryIn in ingresso e CarryOut in uscita). Tutti e tre ricevono a e b. Un multiplexer a 4 ingressi, comandato dalle **due** linee Operation, sceglie quale uscita mandare in Result. L'ingresso 3 del multiplexer (codice 11) per ora non è collegato.

Questa è la prima cosa da capire: **tutti i risultati vengono calcolati**, ma il multiplexer ne lascia libero uno solo (gli altri sono bloccati). Si spreca un po' di corrente, ma è il prezzo di un circuito unico che fa più cose.

**Esempio.** Con a = 1, b = 1, CarryIn = 0:
- Operation = 00: Result = 1 ∧ 1 = 1;
- Operation = 01: Result = 1 ∨ 1 = 1;
- Operation = 10: Result = 1 ⊕ 1 ⊕ 0 = 0 e CarryOut = 1 (1 + 1 = 10).

## ALU a n bit

Un dato vero ha 32 o 64 bit. Si ottiene un'**ALU a n bit** collegando n ALU a 1 bit (ciascuna è un ~bit slice~, una «fetta» di bit):
- ogni ALU lavora sulla coppia di bit di a e b nella stessa posizione, a_{i} e b_{i};
- il codice Operation arriva identico a tutte le ALU (viene duplicato con fan out): se si chiede la somma, tutte fanno la somma;
- per la somma il CarryOut della fetta i diventa il CarryIn della fetta i + 1;
- per AND e OR le fette lavorano in modo indipendente, bit per bit, e il riporto non conta.

Solo la somma richiede davvero tutte le fette collegate: AND e OR su 64 bit sono semplicemente 64 AND e 64 OR separati.

```
          a63 b63        a1  b1        a0  b0
            |  |          |  |          |  |
CarryOut <- ALU63 <--c-- ... ALU1 <--c-- ALU0 <-- CarryIn
              |            |             |
           Result63      Result1       Result0
   (Operation: lo stesso codice a tutte le fette)
```

## Il riporto della prima fetta

Il libro, per la prima colonna, usa un circuito speciale (il mezzo addizionatore, senza riporto in ingresso). Nella sintassi RISC-V dei lucidi si usano invece **tutte le fette uguali**, con un ingresso CarryIn; nella prima fetta il CarryIn vale 0 per la somma. Il motivo è che la stessa somma verrà riusata per la sottrazione (capitolo 42), e in quel caso il riporto iniziale deve valere 1. Si può quindi usare CarryIn della prima fetta come segnale di «+1»: serve per calcolare a + b + 1.

Il riporto uscente dell'ultima fetta, come nella somma a n bit del capitolo 38, si può buttare (la somma è fatta modulo 2^{n}), usare come segnale di overflow (per numeri senza segno: in complemento a due l'overflow non coincide con il CarryOut, vedi capitolo 42) o passare ad un'altra ALU per sommare numeri più lunghi (il docente cita numeri di 2048 cifre).

Nei lucidi, quando gli argomenti sono singoli bit, il «+» della somma indica lo XOR (la somma modulo 2, senza riporto); il riporto viaggia sulla linea CarryOut.

## Riepilogo

- ALU = multiplexer che sceglie tra le operazioni, tutte calcolate in parallelo.
- 2 bit di controllo scelgono fino a 4 operazioni.
- ALU a n bit = n fette uguali, stesso codice Operation, riporto concatenato.
- Anche la somma a 64 bit è una catena di 64 addizionatori completi.

Da ricordare: non confondere il codice dell'operazione (un comando, che passa per il multiplexer) con i dati a, b (che passano per le porte AND, OR, addizionatore). Il comando non è mai un operando.
