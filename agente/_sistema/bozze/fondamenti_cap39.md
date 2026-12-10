# 39. Transistor, comandi e decoder

## Dai transistor alle porte

Finora le porte logiche erano scatole nere. Il docente le apre per curiosità (è ingegneria, non logica) e perché spiega una cosa: **perché i circuiti si fanno quasi tutti di NAND**.

**Definizione.** Un **transistor** è un interruttore comandato da un segnale a bassa tensione (l'ingresso logico), inserito in una linea di alimentazione ad alta tensione che arriva al transistor e prosegue verso la terra.

(In parole povere: è un rubinetto che si apre o si chiude a seconda che il segnale di controllo sia sopra o sotto una soglia.)

- Ingresso sopra la soglia (lo chiamiamo 1): l'interruttore si chiude, la corrente va verso la terra e l'uscita viene «prosciugata»: uscita sotto soglia, cioè 0.
- Ingresso sotto la soglia (0): l'interruttore è aperto, la corrente non passa verso la terra e una parte arriva all'uscita, sopra soglia: 1.

Con un solo transistor si ottiene quindi la negazione: 1 dà 0 e 0 dà 1. «Acceso» e «spento» vanno intesi come sopra o sotto soglia; non c'è mai assenza totale di corrente.

- **NAND**: due transistor **in serie**. La corrente raggiunge la terra, e prosciuga l'uscita, solo se entrambi gli interruttori sono chiusi, cioè se entrambi gli ingressi sono 1. Quindi l'uscita è 0 solo con 1, 1: è la tavola del NAND.
- **NOR**: due transistor **in parallelo** (la corrente si biforca). Basta un interruttore chiuso perché la corrente arrivi alla terra e l'uscita sia 0; l'uscita è 1 solo se entrambi gli ingressi sono 0: è la tavola del NOR.

```
 V1 V2 | NAND  NOR
  0  0 |  1     1
  0  1 |  1     0
  1  0 |  1     0
  1  1 |  0     0
```

**Quanti transistor costa una porta**, con le soluzioni dei lucidi di Architettura:

```
NOT          1  (invertitore)
NAND, NOR    2
AND = NOT NAND, OR = NOT NOR   3  (NAND o NOR più un invertitore)
XOR          8  (x ⊕ y = (x ∨ y) ∧ ¬(x ∧ y): OR 3 + AND 3 + NAND 2)
```

Il NAND è la porta più economica da stampare (il NOR occupa più area), ed è un insieme completo (capitolo 37): da solo basta per costruire qualunque circuito. Per questo, pur essendo un connettivo poco naturale per un essere umano, è il più usato. Lo XOR costa tanto: più transistor vuol dire più spazio, più calore dissipato e più usura dei circuiti. È anche il motivo per cui conta scegliere tra formule equivalenti, ma la scelta spetta agli ingegneri.

Il docente la presenta come una parentesi: l'idea da portarsi dietro è che NAND e NOR sono transistor in serie o in parallelo e che con i NAND si realizza tutto.

## Incroci tra fili

Nei disegni un incrocio tra due linee **senza pallino** non è un collegamento: è solo un modo comodo di disegnare un circuito che in realtà si stampa senza incroci (due correnti che si incrociano si disturberebbero: le linee vanno su piani diversi o si spostano). Il pallino ● è il **fan out**: il segnale arriva e viene duplicato sui due rami. Tutti i circuiti di questi capitoli sono combinatori (senza cicli): l'unità aritmetica non ricorda niente, a ogni nuovo dato riparte da zero.

## Da C = A − B all'unità aritmetica

Come arriva un comando ad un'**unità logico-aritmetica** (~ALU~, ~Arithmetic Logic Unit~)? Si scrive in un linguaggio come C un'istruzione, per esempio C = A − B. Poi:

1. il compilatore la traduce in un assembler «generico», per una classe di architetture;
2. il sistema operativo (Windows, Linux, macOS, Android…) la traduce nell'assembler della macchina concreta;
3. l'ottimizzazione automatica elimina i giri inutili accumulati dalle traduzioni (per esempio un dato copiato di memoria in memoria prima di essere usato: A in B, B in C, C in D diventa A in D);
4. il codice, ormai una sequenza di 0 e 1, arriva alla CPU, che smista i dati all'ALU.

All'ALU servono tre tipi di informazione, tutte codificate in binario:
- **quali dati** usare come ingressi (dove sono A e B);
- **quale operazione** eseguire (qui la sottrazione);
- **dove scrivere** il risultato (la memoria che rappresenta C).

I circuiti coinvolti sono di tre tipi: **logici** (AND, OR, NOT), **numerici** (addizionatori, capitolo 38) e **di comando**, che scelgono. I comandi non sono dati da elaborare: servono ad attivare o a spegnere linee. Il più semplice è il decoder. La CPU (che organizza tutto: program counter eccetera) è materia di Architettura e non si studia qui.

## Il decoder

Il caso più semplice: un solo bit di comando x e due uscite y₀, y₁. Se x = 0 parte y₀, se x = 1 parte y₁. Le uscite non vengono da calcoli precedenti: nascono ora, sono costanti 1 su una linea sola e 0 sull'altra (y₀ = ¬x e y₁ = x).

**Definizione.** Un **decoder** (~decodificatore~) con n ingressi di controllo ha 2^{n} uscite D₀, …, D_{2^{n}−1}. Legge gli ingressi come le cifre di un numero i in binario e mette a 1 l'uscita D_{i}; tutte le altre uscite valgono 0.

(In parole povere: è un «scegli il filo numero i». Dentro non passano dati, solo un 1 sul filo scelto; è come lo scambio di una ferrovia che apre un solo binario.)

Con n = 3 ingressi A, B, C (A è la cifra più significativa), l'ingresso ABC è un numero tra 000 e 111, cioè da 0 a 7, e le uscite sono D₀, …, D₇. Con n = 6 ingressi si scelgono tra 64 uscite.

**Realizzazione.** Si dice a ogni uscita «tu sei il numero i»: D_{i} riceve, per ogni cifra di i, l'ingresso affermato se la cifra è 1 e negato se la cifra è 0, e li congiunge. Per esempio 5 = 101 in binario, quindi

D₅ = A ∧ ¬B ∧ C

```
D0 = ¬A ∧ ¬B ∧ ¬C      D4 = A ∧ ¬B ∧ ¬C
D1 = ¬A ∧ ¬B ∧ C       D5 = A ∧ ¬B ∧ C
D2 = ¬A ∧ B ∧ ¬C       D6 = A ∧ B ∧ ¬C
D3 = ¬A ∧ B ∧ C        D7 = A ∧ B ∧ C
```

Ciascuna uscita D_{i} è proprio il mintermine della riga i (capitolo 37). Il circuito ha tre negatori, i fan out che duplicano A, B, C e otto AND a tre ingressi: con 1 transistor per negatore e 3 per AND a tre ingressi sono 3 · 1 + 8 · 3 = 27 transistor (calcolo nostro). Un decoder serve a scegliere la prossima azione di una CPU: leggere o scrivere un dato nella RAM, scrivere in un accumulatore, accedere all'ALU, incrementare il program counter.

**Esempio.** Se A = 1, B = 0, C = 1 (il numero 5): D₅ riceve 1, ¬0 = 1 e 1, quindi tre 1 e vale 1. Ogni altra uscita differisce da 101 in almeno una cifra e quindi riceve almeno uno 0: la sua congiunzione vale 0. Esattamente un'uscita su otto è accesa.

Trappola d'esame: gli ingressi di un decoder sono **controlli**, non dati. I controlli dicono cosa fare, i dati sono ciò su cui si opera. Il decoder da solo è poco utile perché non copia nessun dato: emette solo costanti 1. Per scegliere un dato serve il multiplexer (capitolo 40).
