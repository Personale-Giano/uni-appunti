# 58. Funzioni Booleane, Mintermini e Forma Normale Disgiuntiva
## Il programma della settimana
La lezione 27 (30 novembre 2026) si apre con un avviso. Da quest'anno i docenti di Architettura hanno chiesto che a Fondamenti si faccia una loro vecchia lezione: oltre al libro di testo ci sono quindi dei lucidi (41 pagine) del corso di Architettura del prof. Rossano Gaeta, sul sito del corso, che presentano l'**unità logico-aritmetica**: come si combinano i circuiti che calcolano le funzioni booleane e quelli che calcolano le operazioni sui numeri (somma, prodotto, divisione, potenze), insieme ai circuiti che rappresentano i **comandi**, fino a un'unità che gestisce sia operazioni logiche sia numeriche. Quei lucidi si useranno nella lezione di venerdì; il libro resta il testo per tutte le altre lezioni. Prima, in questa lezione e in quella di giovedì, si vedono la **completezza logica** (ogni funzione booleana si costruisce con pochi connettivi) e la **completezza aritmetica** (a lezione si vedrà solo la somma). Nel libro si è al §11.4, sintesi dei circuiti a partire dalle funzioni booleane.

## Funzioni booleane
Una tavola di verità con una sola uscita è una funzione: il dominio è l'insieme dei possibili ingressi, il codominio è ℤ₂ = {0, 1}. Il docente ricorda che ℤ₂ è anche l'insieme dei resti della divisione per 2 (0 se c'è divisibilità, 1 se no), e che ℤ₂³ = ℤ₂ × ℤ₂ × ℤ₂ è l'insieme delle terne di valori di verità. Una funzione f: ℤ₂³ → ℤ₂ prende tre valori e restituisce un quarto valore. In un linguaggio di programmazione diremmo che prende tre ~bool~ e restituisce un ~bool~.

**Definizione.** Una funzione f: ℤ₂ⁿ → ℤ₂ si dice **funzione booleana** se si può scrivere come f(x₁, …, xₙ) = X(x₁, …, xₙ) per un'espressione booleana X (libro, Definizione 11.4.2).

(In parole povere: una funzione booleana è una tavola di verità che si può «riassumere» in una formula con AND, OR e NOT. Per esempio la funzione che vale 1 solo quando i tre ingressi sono tutti 1 è x₁ ∧ x₂ ∧ x₃.)

Il problema è: data una funzione qualunque, cioè una tavola di verità qualunque, con n ingressi, come la si rappresenta con dei connettivi, cioè con un circuito? Se le uscite sono più di una, la soluzione più semplice (non la più efficiente, ma un punto di partenza) è risolvere il problema per ogni uscita separatamente e poi mettere insieme i circuiti facendo loro condividere gli ingressi.

## Il metodo dei mintermini
Il docente usa l'esempio del libro (Esempio 11.4.4), una funzione di tre variabili scelta a caso. Le righe sono elencate dal 111 al 000 e numerate da 1 a 8 (il libro le conta da 1); f vale 1 solo in tre righe:

```
riga  x1 x2 x3 | f
  1    1  1  1 | 1
  2    1  1  0 | 0
  3    1  0  1 | 0
  4    1  0  0 | 1
  5    0  1  1 | 0
  6    0  1  0 | 1
  7    0  0  1 | 0
  8    0  0  0 | 0
```

L'idea, che il docente aveva già accennato all'inizio del corso, è la più semplice possibile (non la più efficiente): si cercano le righe che danno 1 e si dice che **f è vera se e solo se siamo nella riga 1, oppure nella riga 4, oppure nella riga 6**, e in nessun altro caso. Basta quindi saper scrivere una formula che descrive «siamo nella riga i».

**Definizione.** Un **mintermine** (in inglese ~minterm~) nelle variabili x₁, …, xₙ è una congiunzione y₁ ∧ y₂ ∧ … ∧ yₙ in cui ogni yᵢ è xᵢ oppure ¬xᵢ (libro, Definizione 11.4.5). Il mintermine di una riga si ottiene scrivendo tutte le variabili, lasciando affermate quelle che in quella riga valgono 1 e negando quelle che valgono 0.

(In parole povere: il mintermine di una riga è la «carta d'identità» di quella riga: è vero in quella riga e falso in tutte le altre. Per la riga 1 0 0 è x₁ ∧ ¬x₂ ∧ ¬x₃: «x₁ vero, x₂ falso, x₃ falso, tutto insieme».)

Il mintermine deve essere una **congiunzione**, perché le condizioni sulle singole variabili devono valere contemporaneamente. Nell'esempio:
- riga 1 (1 1 1): x₁ ∧ x₂ ∧ x₃;
- riga 4 (1 0 0): x₁ ∧ ¬x₂ ∧ ¬x₃;
- riga 6 (0 1 0): ¬x₁ ∧ x₂ ∧ ¬x₃.

Poi si mettono in disgiunzione:

f(x₁, x₂, x₃) = (x₁ ∧ x₂ ∧ x₃) ∨ (x₁ ∧ ¬x₂ ∧ ¬x₃) ∨ (¬x₁ ∧ x₂ ∧ ¬x₃)

Le parentesi interne ai mintermini non servono: la congiunzione è associativa, quindi non importa in che ordine si eseguono le due congiunzioni di x₁ ∧ x₂ ∧ x₃ (e lo stesso vale per le disgiunzioni). Perché la formula è giusta? Se si è in una riga in cui f vale 1, uno dei tre mintermini vale 1, quindi la disgiunzione vale 1. Se si è in una riga in cui f vale 0, tutti e tre i mintermini valgono 0, quindi anche la disgiunzione.

**Teorema.** Ogni funzione f: ℤ₂ⁿ → ℤ₂ è una funzione booleana. Se f non è identicamente nulla, f è la disgiunzione dei mintermini delle righe in cui vale 1: f(x₁, …, xₙ) = m₁ ∨ m₂ ∨ … ∨ mₖ (libro, Teorema 11.4.6). Questa scrittura si chiama **forma normale disgiuntiva** di f (libro, Definizione 11.4.7).

(In parole povere: qualunque tavola di verità si può scrivere come formula, elencando con degli «oppure» le righe in cui l'uscita è 1. Se l'uscita è sempre 0, la formula è la costante 0.)

**Dimostrazione (dal libro).** Se f vale sempre 0, è rappresentata dall'espressione 0. Altrimenti, siano A₁, …, Aₖ le righe in cui f vale 1 e mᵢ il mintermine della riga Aᵢ. Per costruzione mᵢ vale 1 sulla riga Aᵢ e 0 su ogni altra riga. Su una riga A con f(A) = 1, A è una delle Aᵢ, quindi mᵢ(A) = 1 e la disgiunzione vale 1. Su una riga con f(A) = 0, tutti i mintermini valgono 0, quindi la disgiunzione vale 0. Le due funzioni coincidono su tutte le righe.

Conseguenza importante: congiunzione, disgiunzione e negazione bastano a rappresentare **ogni** funzione booleana. Se l'unità logico-aritmetica sa calcolare AND, OR e NOT (e sa ricevere i comandi che dicono come combinarli), sa calcolare qualunque funzione booleana. Il libro accenna anche alla versione duale (Esercizi 24-28 del §11.4): la **forma normale congiuntiva**, una congiunzione di ~maxterm~, cioè di disgiunzioni y₁ ∨ … ∨ yₙ con yᵢ uguale a xᵢ o ¬xᵢ.

## Quanto costa la forma normale disgiuntiva
Il metodo funziona sempre, ma è costosissimo. Con 100 ingressi la tavola di verità ha 2¹⁰⁰ righe, circa 1,27 · 10³⁰. Statisticamente circa metà di queste darà 1: servirebbero circa 6 · 10²⁹ mintermini (2⁹⁹), ciascuno fatto di 100 letterali. È chiaro, dice il docente, che i computer non sono costruiti così: la forma normale disgiuntiva serve come caso peggiore, che garantisce che una soluzione esiste; poi si cerca il più possibile di **ottimizzare** usando le leggi delle algebre di Boole.

## L'esempio dello XOR: da 5 a 4 porte
Lo XOR (or esclusivo, x ⊕ y) vale 1 quando i due ingressi sono diversi e 0 quando sono uguali. La sua tavola, con le righe da 11 a 00, ha 1 nella seconda riga (1 0) e nella terza (0 1). I mintermini sono x ∧ ¬y e ¬x ∧ y, quindi

x ⊕ y = (x ∧ ¬y) ∨ (¬x ∧ y)

Questa formula usa due congiunzioni, una disgiunzione e due negazioni: **5 porte** (libro, Esempio 11.4.8). Nel circuito x e y sono duplicati con un fan out: una copia va a sinistra e una a destra della disgiunzione; nella prima congiunzione è negato y, nella seconda è negato x.

Per ottimizzare si può partire dal significato a parole. Lo XOR è un «oppure» **esclusivo**, come quando nel linguaggio comune si dice «o l'uno o l'altro»: una scelta secca, in cui non si possono prendere entrambe le possibilità. Quindi è un OR da cui si esclude il caso in cui entrambi gli argomenti sono veri: almeno uno è vero, **ma non è vero che** lo sono entrambi:

x ⊕ y = (x ∨ y) ∧ ¬(x ∧ y)

Questa formula usa una disgiunzione, due congiunzioni e una sola negazione: **4 porte** (libro, Esempio 11.5.9). Il numero di congiunzioni e disgiunzioni non è cambiato; c'è una negazione in meno. Nel circuito, x e y vanno sia in un OR sia in un AND; l'uscita dell'AND viene negata e poi messa in AND con l'uscita dell'OR.

![Lo XOR in forma normale disgiuntiva, con 5 porte, e come (x ∨ y) ∧ ¬(x ∧ y), con 4 porte.](figure/fond/xor_cinque_quattro.png|15)

Un guadagno del 20%, che ripetuto su miliardi di circuiti conta. Qual è il minimo? Dipende dall'insieme di connettivi disponibili, e questo dipende da ciò che la tecnologia di un'epoca permette di stampare. Il problema generale si pone così: dato un gruppo di connettivi, ci si chiede prima se è completo (se sì, la soluzione esiste, per esempio con i mintermini) e poi come ottimizzare. Il libro chiama quest'ultimo **problema della minimizzazione** e ricorda che negli anni '50 si cercava di minimizzare circuiti con AND, OR e NOT, con metodi come quello di Quine-McCluskey e le mappe di Karnaugh. Quali insiemi di connettivi siano completi è l'argomento del cap. 59.

## Riepilogo
- Una funzione booleana è una funzione ℤ₂ⁿ → ℤ₂ data da un'espressione booleana; con più uscite si tratta un'uscita alla volta.
- Mintermine di una riga: congiunzione di tutte le variabili, negate quelle che valgono 0; vale 1 solo in quella riga.
- Forma normale disgiuntiva: disgiunzione dei mintermini delle righe con uscita 1. Ogni funzione ℤ₂ⁿ → ℤ₂ è booleana, quindi AND, OR, NOT bastano per tutto.
- Esempio: f = (x₁x₂x₃) ∨ (x₁¬x₂¬x₃) ∨ (¬x₁x₂¬x₃) per le righe 1, 4 e 6.
- È una soluzione di partenza, enorme per molti ingressi (2¹⁰⁰ righe con 100 ingressi): poi si ottimizza.
- XOR: (x ∧ ¬y) ∨ (¬x ∧ y) con 5 porte, (x ∨ y) ∧ ¬(x ∧ y) con 4.
