<!-- fonte: _sistema/fonti/Fondamenti Info/Architettura_ALU_Gaeta_2026.pdf -->
<!-- pagina 1 -->
Elementi Architettura degli Elaboratori
Il livello logico digitale:
Algebra Booleana e 
Circuiti logici digitali di base

<!-- pagina 2 -->
Livello della logica digitale
Livello della Logico-Digitale
Costituenti di base del 
computer:
porte 
registri 
memoria
Sotto questo livello ci 
sono i dispositivi 
(funzionamento interno delle 
porte: transistor) 
specific to a particular computer 
architecture
specific to a particular operating 
system like Windows or Linux or 
OS
Translation to commands for a 
particular computer, combined 
with optimization
High-order language like 
C/C++, Java, Python
Circuits

<!-- pagina 3 -->
Transistor
Il 
transistor 
si 
comporta 
come 
un 
interruttore binario molto veloce: 

quando Vin è basso, il transistor si 
disabilita (circuito aperto) e si comporta 
come un interruttore aperto; viceversa 
quando Vin è alto, il transistor si attiva e si 
comporta come un interruttore chiuso
           Transistor  
Ingresso di corrente ad alto 
voltaggio
Uscita di corrente ad alto voltaggio 
se Vin acceso
Ingresso Logico o di Controllo
a basso voltaggio attiva 
il transistor se è sopra soglia
Uscita Logica o di 
Controllo
a basso voltaggio 
sopra soglia se 
Vin spento

<!-- pagina 4 -->
Porte logiche

(0 = bassa tensione; 1= alta 
tensione)

(b) una porta NAND: due 
transistor collegati in serie

(c) una porta NOR: due 
transistor collegati in parallelo
V2
V1
Vout
0    0 
0    1 
1    0 
1    1 
1 
1 
1 
0 
(b)
V2
V1
Vout
(c)
0    0 
0    1 
1    0 
1    1 
1 
0 
0 
0 
Uscita a basso
voltaggio da Vout sotto soglia se 
tutti e due V1 e V2 sono accesi. 
In questo caso la corrente esce 
da (b)
Uscita a basso voltaggio da Vout sotto 
soglia se V1 oppure V2 sono accesi. In 
questo caso la corrente esce da una o 
emtrambe le uscite in (c)

<!-- pagina 5 -->
Porte logiche

NOT: un transistor (invertitore)

NAND e NOR: due transistor

AND e OR: tre transistor 
(quelli del NAND e NOR, rispettivamente, più un invertitore

XOR: 8 transistor (A XOR B) =  (A OR B) AND (A NAND B)
AND = NOT NAND
OR   = NOT NOR

<!-- pagina 6 -->
Algebra Booleana 
(George Boole, 1815-1864)
L’analisi e la progettazione del comportamento dei circuiti 
digitali si fonda sull’Algebra di Boole
Analisi: modo sintetico di descrivere le funzioni dei circuiti 
digitali
Progettazione: data una funzione del circuito digitale 
sviluppo di implementazione semplificata (o ottimizzata)

<!-- pagina 7 -->
Circuiti combinatori
Circuito combinatorio: 
       l'output viene determinato solo dagli input
Convenzione: l’incrocio tra due linee non implica alcuna 
connessione a meno che non sia presente il simbolo • 
nel punto di intersezione
Succede quando non c'è nessun ciclo nelle connessioni 
tra i circuiti e gli input ricevuti in passato non possono 
lasciare una traccia circolante nel circuito.
 Il simbolo • indica una duplicazione di un input e si chiama 
"fan out"
(In queste lezioni NON consideriamo la gestione della memoria)

<!-- pagina 8 -->
Circuiti combinatori: decoder
Un input x sceglie in quale output tra y0 e y1 viene spedito il 
valore 1. Nell'altro output viene spedito il valore 0.
Un decoder SCEGLIE LA PROSSIMA AZIONE di una CPU: 
• leggere/scrivere un dato non immediatamente utile dalla/nella RAM
• scrivere un dato immediatamente utile in un accumulatore della CPU
• accedere a una Unità Logico Aritmetica (ALU) per eseguire una operazione 
• incrementare un Program Counter
• ... ... ... 

<!-- pagina 9 -->
Circuiti combinatori: DECODER

Decoder: prende un numero di n bit come ingresso e lo usa per selezionare 
(mettere a 1, asserire) una delle 2n linee di uscita

Interpretiamo gli ingressi A B C (o I2 I1 I0) come le cifre di un numero in base 2 
con A (I2) quella più significativa
"Decodifichiamo" un numero i in binario come l'ordine di attivare l'output di 
numero i.
, le altre emettono 0.

<!-- pagina 10 -->
Circuiti combinatori: DECODER
Esattamente uno tra D9-D7
emette 1, tutti gli altri emettono 0
Fine Lezione 28
ESEMPIO. Se A=1, 
nonB = 1, C=1 allora 
l'uscita D5 di indice 101 
riceve tre 1 e viene 
accesa. Tutte le altre 
ricevono almeno uno 0 
e vengono spente

<!-- pagina 11 -->
Circuiti combinatori: MULTIPLEXER
MULTIPLEXER = SELETTORE. Riceviamo una cifra binaria s=0,1 e la 
traduciamo come l'ordine di ricopiare l'input numero xs=x0,x1 nell'output. 

<!-- pagina 12 -->
Circuiti combinatori: MULTIPLEXER
In questo caso riceviamo un numero s = s0s1 in forma binaria e lo traduciamo 
come l'ordine di ricopiare l'input numero xs=x00,x01,x10,x11 nell'output. 
In questa lezione, utilizzaremo un multiplexer:
• SIA per scegliere una operazione da far eseguire ad una ALU
• SIA per inviare gli input per l'operazione scelta 

<!-- pagina 13 -->
Circuiti combinatori: MULTIPLEXER

Multiplexer (o selettore): 
2 ingressi, 1 uscita e 1 ingresso di controllo

La linea di controllo determina quale dei 2 ingressi deve essere 
selezionato per essere inviato all’uscita

Esempio con 2 ingressi (A e B), un uscita (C) ed un ingresso di 
controllo (S)
NOT

<!-- pagina 14 -->
Circuiti combinatori: MULTIPLEXER

Multiplexer (o selettore): 
2 ingressi da 64 line 
ciascuno, 1 uscita da 64 
line e 1 ingresso di 
controllo

La linea di controllo 
determina quale dei 2 
ingressi da 64 line deve 
essere selezionato per 
essere inviato all’uscita 
da 64 linee

Esempio con 2 ingressi 
(A e B), un uscita (C) ed 
un ingresso di controllo 
(Select)

<!-- pagina 15 -->
Circuiti combinatori: MULTIPLEXER

Multiplexer: In generale, 
possiamo avere 2n ingressi, 1 
uscita e n ingressi di controllo

Le linee di controllo determinano 
quale dei 2n ingressi deve essere 
selezionato per essere inviato 
all’uscita

Esempio con 8 ingressi (D0,.. D7), 
un uscita (F) e tre ingressi di 
controllo (A,B e C)
FINE 
LEZIONE 28

<!-- pagina 16 -->
Multiplexer
Un multiplexer è 
composto da un 
decoder dove ogni 
AND accoglie un 
ingresso e l'OR finale
Un multiplexer è definito da
un decoder collegando 
ogni uscita all'ingresso 
corrispondente tra D0-D7 
e raccogliendo tutte le 
uscite con un OR
Esattamente uno tra D0-
D7 viene inviato a F, tutti 
gli altri inviano 0
ESEMPIO. Se A=1, 
nonB = 1, C=1 allora 
l'ingresso D5 di indice 
101 viene combinato 
con tre 1 e invia D5 
verso F. Tutte le altre 
vengono combinate con 
almeno uno 0 e inviano 
0 verso F.

<!-- pagina 17 -->
Circuiti combinatori: DEMULTIPLEXER
Riceviamo un numero s = s0s1 in forma binaria e lo traduciamo come l'ordine di 
ricopiare l'input x nell'output ys = x00,x01,x10,x11 y. 
Noi non vedremo in dettaglio l'uso di un Demultiplexer: serve per inviare il risultato di 
un calcolo a un output in una CPU.

<!-- pagina 18 -->
Circuiti combinatori: DEMULTIPLEXER
Riceviamo un numero s = s0s1 in forma binaria e lo traduciamo come l'ordine 
di ricopiare l'input x nell'output ys=y00,y01,y10,y11. 

<!-- pagina 19 -->
Circuiti numerici: addizionatori

riceve in ingresso due bit (cifre in base 2) da sommare, a e b nello schema

riceve in ingresso un bit (cifra in base 2) di riporto, CarryIn nello schema

restituisce un bit (cifra in base 2) in uscita che rappresenta il risultato, Sum 
nello schema

restituisce un bit (cifra in base 2) in uscita che rappresenta il riporto, 
CarryOut nello schema

<!-- pagina 20 -->
Circuiti numerici: addizionatori con XOR

<!-- pagina 21 -->
RISC-V: ALU ad 1 bit

Dati a e b è in grado di calcolare:

Result = a AND b

Result = a OR b

Result = a + b (somma)

Un ingresso di controllo 
(Operation)  seleziona 
l'operazione desiderata. 
Dovendo selezionare 3 possibili 
ingressi in realtà abbiamo 2 linee 
Operation di controllo.

Un terzo ingresso fornisce in 
CarryIn per la somma

Una seconda uscita rappresenta 
il CarryOut
Multiplexer
Addizionatore
Operation
Function
00
AND
01
OR
10
SUM
11
??
+ CarryIn
RISC-V is an open-
source, modular 
instruction set 
architecture

<!-- pagina 22 -->
RISC-V: ALU a 64 bit

Dati a e b su 64 bit è in grado di 
calcolare:

Result = a AND b (bit a bit)

Result = a OR b (bit a bit)

Result = a + b (somma su 64 cifre)

Un ingresso di controllo 
(Operation)  seleziona 
l'operazione desiderata. 
Dovendo selezionare 3 possibili 
ingressi in realtà abbiamo 2 
linee Operation di controllo.
Operation
Function
00
AND
01
OR
10
SUM
11
??
= 0

<!-- pagina 23 -->
RISC-V: ALU a 64 bit

Una ALU per operandi a e b ad n bit 
si ottiene utilizzando n ALU ad 1 bit

Ogni ALU esegue l’operazione sulla 
coppia di bit degli operandi a e b nella 
stessa posizione (bit slice)

Per sommare due operandi a e b di n 
bit il CarryOut dell’ALU per il bit in 
posizione i diventa il CarryIn del bit in 
posizione i + 1

Il CarryIn del bit meno significativo 
(a0 e b0) può essere usato come 
segnale di incremento per calcolare 
a + b + 1 (servirà per le sottrazioni)
Operation
Function
00
AND
01
OR
10
SUM
11
??
= 0
(dove + con argomenti da 1 bit = xor)

<!-- pagina 24 -->
RISC-V: ALU ad 1 bit (sub)
Multiplexer
Addizionatore
Multiplexer

Dati a e b è in grado di calcolare 
le funzioni precedenti con  o 

Un ingresso di controllo 
aggiuntivo (Binvert) seleziona 
l’operazione desiderata

Serve, ad esempio, per le 
sottrazioni (a - b)

Ricordare il complemento a 2

Con l’uso di 

CarryIn = 1 per il bit meno 
significativo
= a + (not b) + 1
Vediamo ora come l'architettura RISC-V definisce i circuiti per sottrazione, NOR, 
test per < e per = RIUTILIZZANDO dei circuiti precedenti.
(con RIUTILIZZO)
se ci sono più cifre ripetere il not su ogni 
per rappresentare il +1
 alla fine sommare 1
 per -b: 

<!-- pagina 25 -->
RISC-V: ALU ad 1 bit (nor)
Multiplexer
Addizionatore
Multiplexer
Multiplexer

Dati a e b è in grado di calcolare 
le funzioni precedenti con 
 o 

Un ingresso di controllo 
aggiuntivo (Ainvert) seleziona 
l’operazione desiderata

Serve, ad esempio, per funzioni 
NOR: con l’uso di 
 in più il NOR
Ainvert = 1, Binvert = 1 possiamo 
negare a,b, e rappresentare il NOR 
scegliendo di calcolare 
              (non a) AND (non b) 
dove AND = operazione numero 00)
Dunque NOR richiede 4 bit di controllo 
uguali a: 1100
due controlli
In questo caso: RIUTILIZZIAMO l'AND per calcolare il NOR.
(RIUTILIZZANDO altre funzioni)

<!-- pagina 26 -->
RISC-V: ALU per slt

L’istruzione Set on Less Than (slt) restituisce 1 se rs1 < rs2 e 0 altrimenti

Il valore di tutti i bit in uscita tranne quello meno significativo deve essere 0

Il valore del bit meno significativo dipende dal confronto

Idea: usare la sottrazione
(a - b) < 0 implica a < b

Per vedere se (a - b) è negativo verifico se il bit più significativo vale 1
(Set on Less 
Than)
RIUTILIZZIAMO la sottrazione per calcolare il test "slt" su < 
 (segno 
meno)

<!-- pagina 27 -->
RISC-V: ALU per slt
ALU estesa per ognuno dei 63 bit meno significativi degli operandi
Multiplexer
esteso
Ingresso
aggiuntivo
Operation
Function
00
AND
01
OR
10
SUM
11
LESS

<!-- pagina 28 -->
RISC-V: ALU per slt
ALU estesa per il 64-esimo bit, quello più significativo degli operandi
Multiplexer
esteso
Ingresso
aggiuntivo
: questo bit 
diventa il 
risultato di less
: questo bit diventa 
il risultato di less

<!-- pagina 29 -->
RISC-V: ALU per slt
L’ingresso Less dell’ALU per i bit da 1 a 63 deve essere uguale a 0
L’ingresso Less dell’ALU per il bit 0 (il meno significativo) deve essere uguale al bit 
di segno del risultato della differenza a – b
ovvero il bit della somma dell’ALU del bit 63
Per questo l’ALU per il bit 63 ha un’uscita Set per il risultato dell’addizionatore
Ingresso a 0 per tutti tranne che 
per il bit meno significativo
Ingresso a 0

<!-- pagina 30 -->
RISC-V: ALU per slt
Complessivamente
il bit meno significativo dell'output di 
Less è il risultato del confronto e viene
restituito da Set, gli altri sono posti a 0

<!-- pagina 31 -->
RISC-V: overflow
Figura: Nella somma o differenza di due interi con segno in complemento a 
due, abbiamo overflow se I due operandi hanno lo stesso segno ma il 
risultato ha segno opposto.

<!-- pagina 32 -->
Controllo operazioni dell’ALU
Per il controllo dell’ALU, possiamo pensare alla combinazione di
1 bit per l’ingresso Ainvert
1 bit per l’ingresso Bnegate
2 bit per gli ingressi Operation
come a linee di controllo a 4 bit per fare in modo che l’ALU esegua la somma, 
la sottrazione, l’AND, l’OR, la NOR o la slt
(la linea che contiene Binvert)
Sottrazione e less vengono definite 
ponendo Binvert = 1 mentre il NOR 
richiede anche Ainvert = 1

<!-- pagina 33 -->
Controllo operazioni dell’ALU

Ogni volta che vogliamo che l’ALU esegua sottrazioni dobbiamo asserire 
(porre a 1) sia CarryIn sia Binvert
Operazione
Funzione
Binvert
CarryIn0
0
AND
0
0
1
OR
0
0
2
ADD
0
0
2
SUB
1
1
3
SLT
1
1
CarryIn0 = Binvert
Usiamo una sola linea chiamata Bnegate

<!-- pagina 34 -->
RISC-V: ALU

Il simbolo comunemente usato per 
rappresentare una ALU

Anche comunemente usato per 
indicare un addizionatore, quindi è 
prassi indicare esplicitamente con 
una scritta quale di questi due 
componenti si intende.
FINE LEZIONE 29
(test eguaglianza)

<!-- pagina 35 -->
An intuitive explanation of
 how a CPU works

<!-- pagina 36 -->
Minimal CPU 

<!-- pagina 37 -->
RISC-V: ALU per beq
L’istruzione Branch if Equal (beq) realizza un 
salto se due registri sono uguali
Si realizza il salto eseguendo (a - b) e 
controllando se il risultato è uguale a 0
L’ALU fornisce il valore 1 quando tutti i bit del 
risultato sono a zero, in quanto:
(a-b)==0 -> a==b
“Zero” vale 1 quando il risultato (a-b) è zero!
(un altro esempio di riuso di circuiti)

<!-- pagina 38 -->
RISC-V: ALU per beq

<!-- pagina 39 -->
https://davidefalco.github.io/appunti-informatica/architettura-degli-elaboratori/
03-logica-digitale/reti-combinatorie/alu-a-1-bit.html
Riassunto del Corso di Architettura
Di qualche anno fa:
Fatto da uno studente e non 
verificato nei dettagli

<!-- pagina 40 -->
Clock
Clock: un circuito che 
emette una serie di 
impulsi con una specifica 
larghezza e intermittenza
Tempo di ciclo di clock: 
intervallo fra i fronti 
corrispondenti di due 
impulsi consecutivi
Fronte di salita di C1 
fronte di discesa di C1 
fronte di salita di C2
fronte di discesa di C2
500 MHz = 2 nsec di tempo
                  di ciclo di clock

<!-- pagina 41 -->
Clock
Tempo di ciclo di clock 
Il tempo si misura nei calcolatori in 
sottomultipli di secondo: 

1 ms (millisecondo) = 1*10-3 sec.

1 µs (microsecondo) = 1*10-6 sec.

1 ns (nanosecondo) = 1*10-9 sec.
  
Frequenza di clock 
La frequenza specifica il numero di 
periodi di clock per unità di tempo 
(ovvero per secondo). 
La frequenza si calcola come 
inverso del tempo di ciclo di clock. 
L’unità di misura è l’Hertz, di cui si 
utilizzano per i calcolatori, i multipli: 
1 KHz (KiloHertz) = 1*103 Hertz 
1 MHz (MegaHertz) = 1*106 Hertz 
1 GHz (GigaHertz) = 1*109 Hertz 
Frequenza = 1/Tempo di ciclo
