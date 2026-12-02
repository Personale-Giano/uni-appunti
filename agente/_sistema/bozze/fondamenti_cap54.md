# 54. Le Algebre di Boole: gli Assiomi e la Seconda Legge Distributiva
## L'idea: poche leggi da cui dedurre tutte le altre
Nella seconda ora della lezione 25 (26 novembre 2026) il docente introduce l'idea che porta alle algebre di Boole: si sceglie un piccolo gruppo di **proprietà fondamentali** delle equivalenze tra formule proposizionali e si cerca di dedurre tutte le altre a partire da queste, fornendo ogni volta una **prova**, cioè una lista di passaggi che un programma scritto in poche ore può verificare. Le proprietà scelte sono quattro gruppi di leggi, che il docente numera così:
1. **associatività e commutatività** della disgiunzione e della congiunzione;
2. la doppia legge di **distributività**: della congiunzione rispetto alla disgiunzione e della disgiunzione rispetto alla congiunzione;
3. l'**elemento neutro**: il falso (0) per la disgiunzione, il vero (1) per la congiunzione;
4. il **terzo escluso** e la **non contraddizione**.

Sono tutte leggi già viste nella parte di logica (cap. 15 e 18). La novità è che con queste sole si riesce a dedurre tutto, e a scrivere le deduzioni in una forma che un computer controlla senza doversi fidare del sistema che ha prodotto la prova.

## La definizione di algebra di Boole
**Definizione.** Un'**algebra di Boole** è formata da un insieme S che contiene due elementi distinti 0 e 1, da due operazioni binarie + e · su S e da un'operazione unaria ′ su S, che soddisfano per ogni x, y, z ∈ S le leggi seguenti:
- **associative**: (x + y) + z = x + (y + z) e (x · y) · z = x · (y · z);
- **commutative**: x + y = y + x e x · y = y · x;
- **distributive**: x · (y + z) = (x · y) + (x · z) e x + (y · z) = (x + y) · (x + z);
- **di identità** (elemento neutro): x + 0 = x e x · 1 = x;
- **del complemento**: x + x′ = 1 e x · x′ = 0.

Si scrive B = (S, +, ·, ′, 0, 1) (libro, Definizione 11.3.1).

(In parole povere: un'algebra di Boole è un «sistema di calcolo» con due costanti, due operazioni che si comportano come «oppure» ed «e», e una negazione, in cui valgono le regole della logica che conosciamo. L'esempio principale sono i valori di verità {0, 1} con ∨, ∧ e ¬.)

Il caso che interessa al corso è proprio quello dei circuiti: (ℤ₂, ∨, ∧, ¬, 0, 1), dove ℤ₂ = {0, 1}. Il libro lo enuncia nel §11.2 (Teorema 11.2.1) e ne verifica con la tavola la sola prima legge distributiva; le altre sono lasciate come esercizio. Ma esistono molte altre algebre di Boole: per esempio i sottoinsiemi di un insieme, con unione, intersezione e complemento (cap. 55).

## La notazione con + e ·
Il libro, come molti testi, indica la disgiunzione con una **somma** e la congiunzione con un **prodotto**, e la negazione con un apice: x′. Il docente avverte che bisogna abituarsi a leggere anche così: «più» vuol dire «oppure», «per» vuol dire «e», l'apice vuol dire «non». Si abbrevia x · y in xy e si conviene che · si esegua prima di +, così xy + z vuol dire (xy) + z. Il libro sottolinea anche che 0 e 1 sono solo nomi: in un'algebra di Boole qualunque non hanno nulla a che fare con i numeri 0 e 1, e + e · non hanno nulla a che fare con la somma e il prodotto.

Il docente non è del tutto convinto che sia una buona idea, perché con questa scrittura vale una distributività «della somma rispetto al prodotto» che tra i numeri è falsa. E nemmeno tra i valori di verità + è una somma tra numeri: 1 + 1 fa **1**, non 2, perché vero oppure vero è vero. Le altre righe tornano come per i numeri: 1 + 0 = 1, 0 + 1 = 1, 0 + 0 = 0.

Nella notazione del libro le leggi di identità diventano x + 0 = x («x oppure falso equivale a x») e x · 1 = x («x e vero equivale a x»); le leggi del complemento diventano x + x′ = 1 (terzo escluso: x oppure non x è sempre vero) e x · x′ = 0 (non contraddizione: x e non x è sempre falso). Il libro chiama «leggi di identità» quelle dell'elemento neutro e «leggi del complemento» le ultime due.

## La prima legge distributiva
La prima legge, x ∧ (y ∨ z) = (x ∧ y) ∨ (x ∧ z), somiglia alla distributività del prodotto rispetto alla somma tra i numeri: x · (y + z) = x · y + x · z. L'«x per» si porta dentro la disgiunzione. Il docente la verifica in due modi.

**Con la tavola di verità.** Si elencano gli otto casi per a, b, c nell'ordine del libro, dal valore massimo al minimo: 111 (cioè 7 in binario), 110 (6), 101, 100, 011, 010, 001, 000. Così si è sicuri di prenderli tutti senza dimenticarne nessuno e senza ripeterne. Per ognuno si calcolano i due lati:

```
a b c | a∧(b∨c) | (a∧b)∨(a∧c)
1 1 1 |    1    |      1
1 1 0 |    1    |      1
1 0 1 |    1    |      1
1 0 0 |    0    |      0
0 1 1 |    0    |      0
0 1 0 |    0    |      0
0 0 1 |    0    |      0
0 0 0 |    0    |      0
```

Le due colonne sono identiche. Per una macchina è un attimo; per un essere umano richiede pochi minuti.

**Con un ragionamento a parole**, più lungo ma più vicino a una spiegazione. Il lato sinistro dice che a è vero e che è vero b oppure c. Si ragiona per casi: se b è vero, siccome anche a lo è, a ∧ b è vero e quindi tutta la disgiunzione di destra è vera; se è vero c, allo stesso modo a ∧ c è vero. Viceversa, se vale il lato destro, è vero a ∧ b oppure a ∧ c: in entrambi i casi a è vero, e anche b ∨ c è vero (perché lo è b nel primo caso e c nel secondo), quindi la congiunzione di sinistra è vera. Un'uguaglianza tra formule corrisponde a un'equivalenza, e per questo bisogna provare le implicazioni nei due versi.

Questa verifica fa parte del lavoro da fare **prima** di cominciare: gli assiomi devono essere controllati una volta per tutte, e solo dopo si possono usare per dedurre.

## La seconda legge distributiva
La seconda legge è x ∨ (y ∧ z) = (x ∨ y) ∧ (x ∨ z): l'«x oppure» entra dentro la congiunzione. Il docente la chiama la legge «folle», perché tra i numeri non ha nessun analogo. Se + fosse la somma e · il prodotto, direbbe che x + y · z = (x + y) · (x + z), e basta provare due numeri a caso per vedere che è falso: con x = 2, y = 3, z = 5 il lato sinistro vale 2 + 15 = 17, il destro 5 · 7 = 35.

Per le formule proposizionali invece vale, ed è l'ultima legge da controllare per concludere che i circuiti formano un'algebra di Boole. Si potrebbe usare di nuovo una tavola di verità, la via più sicura. Il docente sceglie un'altra strada: dedurla dalla prima legge distributiva e dalle leggi di De Morgan, di cui ci si fida già (non fanno parte degli assiomi, ma da qualche parte bisogna partire).

1. Si scrive la prima legge distributiva con tutte le variabili negate: ¬a ∧ (¬b ∨ ¬c) = (¬a ∧ ¬b) ∨ (¬a ∧ ¬c). Vale perché la prima legge vale per tutti i valori di verità, e ¬a, ¬b, ¬c sono valori di verità particolari.
2. Si negano entrambi i lati: se due formule sono equivalenti, lo sono anche le loro negazioni. Si ottiene ¬(¬a ∧ (¬b ∨ ¬c)) = ¬((¬a ∧ ¬b) ∨ (¬a ∧ ¬c)).
3. Con De Morgan si porta dentro la negazione esterna, scambiando ∧ con ∨: a sinistra ¬¬a ∨ ¬(¬b ∨ ¬c), a destra ¬(¬a ∧ ¬b) ∧ ¬(¬a ∧ ¬c).
4. Con De Morgan ancora una volta si portano le negazioni accanto alle variabili: ¬¬a ∨ (¬¬b ∧ ¬¬c) = (¬¬a ∨ ¬¬b) ∧ (¬¬a ∨ ¬¬c).
5. Si cancellano le doppie negazioni: a ∨ (b ∧ c) = (a ∨ b) ∧ (a ∨ c), che è proprio la seconda legge distributiva.

Il trucco funziona perché De Morgan **scambia** congiunzione e disgiunzione: applicato a una legge distributiva produce l'altra. Il docente aggiunge che vale anche il viceversa (dalla seconda si deduce la prima); per sicurezza una delle due la si controlla con la tavola di verità e l'altra la si deduce.

## Equivalenza di circuiti
**Definizione.** Due espressioni booleane X₁(x₁, …, xₙ) e X₂(x₁, …, xₙ) sono **uguali**, e si scrive X₁ = X₂, se X₁(a₁, …, aₙ) = X₂(a₁, …, aₙ) per tutti i valori aᵢ ∈ ℤ₂. Due circuiti combinatori con ingressi x₁, …, xₙ e una sola uscita sono **equivalenti** se, ricevendo gli stessi ingressi, producono sempre la stessa uscita (libro, Definizioni 11.2.3 e 11.2.5).

(In parole povere: due formule sono uguali se hanno la stessa tavola di verità, anche se sono scritte in modo diverso; due circuiti sono equivalenti se, visti da fuori come scatole chiuse, non si distinguono.)

**Teorema.** Due circuiti combinatori rappresentati dalle espressioni booleane X₁ e X₂ sono equivalenti se e solo se X₁ = X₂ (libro, Teorema 11.2.7).

(In parole povere: per controllare che due circuiti facciano la stessa cosa basta controllare le loro formule.)

La dimostrazione è immediata: il valore X₁(a₁, …, aₙ) è proprio l'uscita del primo circuito sugli ingressi a₁, …, aₙ, e lo stesso per il secondo. Il libro osserva che sia «uguali» tra espressioni sia «equivalenti» tra circuiti sono relazioni di equivalenza (cap. 51).

La seconda legge distributiva dice quindi che il circuito per a ∨ (b ∧ c) e quello per (a ∨ b) ∧ (a ∨ c) sono equivalenti (libro, Esempio 11.2.2). Il primo ha due porte (un AND e un OR); il secondo ne ha tre (due OR e un AND) e in più un fan out su a, che ha anch'esso un costo, perché per duplicare il segnale serve corrente: in tutto quattro elementi contro due. Di solito conviene il primo; ma se il problema è, per esempio, la disposizione dei fili sul piano, potrebbero esserci motivi per scegliere l'altro. All'informatico interessa sapere che i due circuiti sono equivalenti: la scelta dipende da che cosa si vuole risparmiare.

## Correttezza e completezza
Le leggi della definizione sono **corrette**: sono vere, quindi deducono solo equivalenze vere. E sono **complete**: si dimostra che con esse si può provare un'equivalenza tra formule se e solo se vale per tutti i valori delle variabili. Il docente non mostra il perché della completezza. Sottolinea invece che il teorema non dice **come** trovare la prova né **quanto** sarà lunga, che sono problemi importanti; ma data la semplicità delle regole, una prova trovata si può salvare e controllare senza fidarsi della macchina che l'ha trovata (cap. 55).

## Riepilogo
- Algebra di Boole: insieme con 0, 1, + (oppure), · (e), ′ (non), con leggi associative, commutative, distributive, di identità e del complemento.
- Nella notazione del libro: x + 0 = x, x · 1 = x, x + x′ = 1 (terzo escluso), x · x′ = 0 (non contraddizione); tra i valori di verità 1 + 1 = 1.
- Prima distributiva: a(b + c) = ab + ac, come tra i numeri; si verifica con la tavola (otto righe, da 111 a 000) o per casi.
- Seconda distributiva: a + bc = (a + b)(a + c), falsa tra i numeri (17 ≠ 35), vera per le formule; si deduce dalla prima negando tutto e usando De Morgan.
- Due circuiti sono equivalenti se e solo se le loro formule sono uguali, cioè hanno la stessa tavola di verità.
- Le leggi sono corrette e complete, ma non dicono come trovare una prova né quanto è lunga.
