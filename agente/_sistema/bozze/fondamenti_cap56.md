# 56. Dualità, Leggi di Limitazione e Leggi di Assorbimento
## Dimostrare x = x · x senza ricominciare da capo
Nel cap. 55 si è costruito, con cinque passaggi, il certificato di x = x + x. Ora, dice il docente nella lezione 26 (27 novembre 2026), immaginiamo di dover provare x = x · x. Anche le macchine devono risparmiare: bisogna ricominciare da zero? No, la seconda prova si può avere «a costo zero», grazie a una proprietà delle algebre di Boole già incontrata nella parte di logica: la **dualità**.

Si prendano gli assiomi e si scambino tra loro la somma e il prodotto, e 0 con 1. La legge associativa della somma diventa quella del prodotto e viceversa; lo stesso per le leggi commutative. La distributività del prodotto rispetto alla somma diventa la distributività della somma rispetto al prodotto, e viceversa. La legge x + 0 = x diventa x · 1 = x: al posto del più c'è il per, al posto di 0 c'è 1, e x resta x. Il terzo escluso x + x′ = 1 diventa la non contraddizione x · x′ = 0. In altre parole, gli assiomi sono **chiusi per dualità**: il duale di ogni assioma è ancora un assioma.

**Definizione.** Il **duale** di un'affermazione che contiene espressioni booleane si ottiene scambiando 0 con 1 e + con · (libro, Definizione 11.3.8). La negazione ′ resta com'è, e così le variabili e le parentesi.

(In parole povere: dualizzare vuol dire leggere la formula «allo specchio», con «e» al posto di «oppure», «vero» al posto di «falso», e viceversa. Il duale di x + 0 = x è x · 1 = x.)

Il docente lo dice così: la negazione si scambia con se stessa, cioè è **autoduale**. Per esempio, il duale di (x + y)′ = x′y′ è (xy)′ = x′ + y′: le due leggi di De Morgan sono una il duale dell'altra (libro, Esempio 11.3.9).

**Teorema (principio di dualità).** Il duale di un teorema sulle algebre di Boole è ancora un teorema (libro, Teorema 11.3.10).

(In parole povere: ogni volta che si dimostra una legge, la sua versione «allo specchio» è vera gratis.)

**Dimostrazione.** Un teorema T sulle algebre di Boole ha una prova P che usa solo gli assiomi. Si sostituisce ogni affermazione di P con la sua duale. Ogni passo che usava un assioma ora usa l'assioma duale, che è ancora un assioma; quindi la nuova successione P′ è una prova corretta, passo per passo, del duale di T.

Il docente insiste sul fatto che non c'è nemmeno bisogno di fidarsi del principio: la trasformazione produce un nuovo **certificato**, che si può controllare come qualunque altro. Ed è un'operazione da macchina: dualizzando una seconda volta si torna non solo all'enunciato di partenza, ma esattamente alla prova di partenza.

**Esempio (il duale della prova di x = x + x).** Dualizzando i cinque passaggi del cap. 55 si ottiene un certificato di x = x · x (libro, Esempio 11.3.11):
1. x = x · 1 (1 è neutro per il prodotto, duale di «0 è neutro per la somma»);
2. = x · (x + x′) (terzo escluso, duale della non contraddizione, usato da destra a sinistra);
3. = x · x + x · x′ (prima distributiva, duale della seconda);
4. = x · x + 0 (non contraddizione, duale del terzo escluso);
5. = x · x (0 è neutro per la somma).

Per noi esseri umani, ammette il docente, dualizzare non è sempre facile: bisogna ricordarsi di scambiare tutto e basta dimenticare un solo scambio perché il risultato sia sbagliato. Per questo a volte conviene rifare la prova da capo; per una macchina invece è un semplice algoritmo di trasformazione.

## La legge x + 1 = 1 e la sua duale
In logica x + 1 = 1 dice che **x oppure vero è vero**: una disgiunzione è vera quando anche uno solo degli argomenti lo è. A parole o con una tavola di verità è immediato. Il certificato (libro, Teorema 11.3.6(b)) è:

1. x + 1 = (x + 1) · 1 (1 è neutro per il prodotto);
2. = (x + 1) · (x + x′) (terzo escluso, da destra a sinistra: l'1 diventa x + x′);
3. = x + 1 · x′ (seconda distributiva, **da destra a sinistra**: l'«x +» comune ai due fattori viene raccolto fuori);
4. = x + x′ · 1 (commutatività del prodotto);
5. = x + x′ (1 è neutro per il prodotto: la legge x · 1 = x applicata con x′ al posto di x);
6. = 1 (terzo escluso).

I passaggi sembrano fatti alla cieca, ma non lo sono: l'idea è far comparire x′, che poi «si annulla» con x lasciando 1. Al passo 5, osserva il docente, la legge dell'elemento neutro vuole l'1 a destra del prodotto: per questo al passo 4 si usa la commutatività. Visto come circuito, x + 1 è un OR che ha su un ingresso il filo x e sull'altro un filo che porta sempre 1: l'uscita ignora x e vale sempre 1.

Dualizzando si ottiene **x · 0 = 0**: in una congiunzione, se un argomento è falso il risultato è falso, qualunque sia l'altro. La prova è la stessa con gli scambi: la commutatività del prodotto diventa quella della somma, il fatto che 1 è neutro per il prodotto diventa che 0 è neutro per la somma, il terzo escluso diventa la non contraddizione:

1. x · 0 = x · 0 + 0 (0 è neutro per la somma);
2. = x · 0 + x · x′ (non contraddizione, da destra a sinistra: lo 0 diventa x · x′);
3. = x · (0 + x′) (prima distributiva, da destra a sinistra: si raccoglie «x ·»);
4. = x · (x′ + 0) (commutatività della somma);
5. = x · x′ (0 è neutro per la somma);
6. = 0 (non contraddizione).

Queste due leggi il libro le chiama **leggi di limitazione** (~bound laws~): x + 1 = 1 e x · 0 = 0.

## Usare i teoremi già dimostrati
Prima di passare all'assorbimento il docente aggiunge un'osservazione importante: anche le macchine devono risparmiare tempo e spazio. Quando hanno dimostrato una proprietà importante non la ridimostrano ogni volta, ma la memorizzano **insieme al suo certificato** e la usano nelle prove successive. Una prova certificata può quindi usare gli assiomi oppure un **teorema precedente**, a patto che:
- del teorema sia stata salvata la prova;
- quella prova non usi il teorema stesso, ma solo risultati giustificati prima, cioè gli assiomi e i teoremi ancora precedenti.

Così, man mano che si va avanti, si accumulano nuove uguaglianze utilizzabili come se fossero assiomi, ciascuna dimostrata con ciò che si sapeva fino a quel momento, e tutto resta controllabile meccanicamente. Due «moltiplicatori» gratuiti: per simmetria dell'uguaglianza, ogni volta che si prova a = b si ha anche b = a; per dualità, ogni volta che si prova a = b si ha anche il duale di a uguale al duale di b.

## Le leggi di assorbimento
**Teorema (assorbimento).** In ogni algebra di Boole, per ogni x, y: x + xy = x e x(x + y) = x (libro, Teorema 11.3.6(c)).

(In parole povere: aggiungere a x una condizione che contiene già x non cambia niente. «Piove, oppure piove e fa freddo» equivale a «piove».)

Il docente lo spiega prima a parole, per x ∨ (x ∧ y) = x. Se vale il lato sinistro, o vale x da solo, o vale x insieme a y: in entrambi i casi vale x. Se vale il lato destro, cioè x, vale la disgiunzione di x con qualunque cosa, quindi vale il lato sinistro. Con una tavola di verità sono solo quattro righe. Il certificato usa il teorema appena dimostrato, y + 1 = 1:

1. x + xy = x · 1 + xy (1 è neutro per il prodotto);
2. = x · (1 + y) (prima distributiva, da destra a sinistra: si raccoglie «x ·»);
3. = x · (y + 1) (commutatività della somma);
4. = x · 1 (teorema precedente: y + 1 = 1);
5. = x (1 è neutro per il prodotto).

L'aggiunta del fattore 1 al passo 1 è il trucco: così entrambi gli addendi cominciano con «x ·» e si può raccogliere con la distributività. Al passo 3 serve la commutatività perché il teorema salvato è y + 1 = 1 e non 1 + y = 1. Dualizzando si ottiene x(x + y) = x: una congiunzione della forma «x e (x o qualcos'altro)» è sempre equivalente a x, perché ciò che si aggiunge non cambia la verità di x.

## Le altre leggi del libro
Il libro (Teorema 11.3.6) elenca altre leggi, ma ne dimostra solo alcune (le altre sono esercizi); il docente accenna a De Morgan e ad altri principi senza svolgerli («è abbastanza pesante») e passa agli esercizi (cap. 57). Le leggi del teorema sono:
- **idempotenza**: x + x = x, xx = x;
- **limitazione**: x + 1 = 1, x0 = 0;
- **assorbimento**: x + xy = x, x(x + y) = x;
- **involuzione**: (x′)′ = x;
- **leggi di 0 e 1**: 0′ = 1, 1′ = 0;
- **De Morgan**: (x + y)′ = x′y′, (xy)′ = x′ + y′.

Ogni legge compare con la sua duale, tranne l'involuzione, che è duale di se stessa.

## Riepilogo
- Duale: si scambiano + con · e 0 con 1; la negazione resta (è autoduale). Gli assiomi sono chiusi per dualità.
- Principio di dualità: il duale di un teorema è un teorema; la prova duale si ottiene dualizzando ogni passaggio ed è ancora un certificato.
- x + 1 = 1 e x · 0 = 0 (limitazione): «x oppure vero» è vero, «x e falso» è falso.
- Una prova può citare teoremi precedenti, purché ne sia salvata la prova e non ci siano circoli.
- Assorbimento: x + xy = x e x(x + y) = x; il trucco è scrivere x come x · 1 e raccogliere.
