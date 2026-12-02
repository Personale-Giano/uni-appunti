# 59. Insiemi Completi di Connettivi: AND e NOT, NAND, NOR
## Che cosa vuol dire «completo»
Nel cap. 58 si è visto che congiunzione, disgiunzione e negazione rappresentano qualunque funzione booleana. Nella lezione 27 (30 novembre 2026) il docente si chiede se si possa fare con meno: bastano due connettivi, e addirittura uno solo. Nella prima ora, prima di andare avanti, chiede agli studenti di ragionare su quali gruppi funzionano e quali no.

**Definizione.** Un insieme di connettivi (o di porte) è **completo**, e il docente lo chiama una **base**, se con i soli connettivi dell'insieme si può definire ogni altro connettivo, cioè costruire un circuito per qualunque funzione f: ℤ₂ⁿ → ℤ₂ (il libro dice ~functionally complete~, Definizione 11.5.3).

(In parole povere: un insieme di connettivi è completo se è una «cassetta degli attrezzi» con cui si può costruire qualsiasi circuito, senza bisogno di altri pezzi.)

Il primo esempio di base è {∧, ∨, ¬}: è la forma normale disgiuntiva del cap. 58 (libro, Esempio 11.5.4). Per dimostrare che un altro insieme è completo basta far vedere che con esso si definiscono i connettivi di un insieme già noto come completo.

## Tolto il NOT non va: AND e OR da soli
Si può togliere uno dei tre? Togliere la negazione no, osserva subito il docente: AND e OR hanno in comune il fatto che, se ricevono tutti ingressi veri, restituiscono vero. Allora un circuito qualunque fatto solo di AND e OR, anche con milioni di porte, se riceve in ingresso tutti 1 restituisce 1: si dimostra per induzione sul numero di porte, perché ogni porta riceve solo 1 e quindi produce 1. Ma la negazione, su ingresso 1, deve dare 0. Quindi {∧, ∨} non può definire ¬ e non è completo. (Il libro, negli Esercizi 2-5 del §11.5, chiede di mostrare che {AND}, {NOT}, {OR} e {AND, OR} non sono completi.)

## Tolto l'OR va: AND e NOT
L'OR invece si può togliere, perché si definisce con AND e NOT grazie a una delle leggi di De Morgan:

x ∨ y = ¬(¬x ∧ ¬y)

Il docente la riprova a parole, ragionando su quando i due lati sono **falsi**, che è più facile. Il lato sinistro è falso se e solo se x e y sono entrambi falsi. Il lato destro è falso se e solo se ¬x ∧ ¬y è vero, cioè se e solo se ¬x e ¬y sono entrambi veri, cioè se e solo se x e y sono entrambi falsi. I due lati sono falsi esattamente negli stessi casi, quindi sono equivalenti. (Il docente nota quanto sia facile confondersi in questi ragionamenti a parole: basta scambiare un vero con un falso perché tutto sia sbagliato; per una macchina sarebbe più semplice.)

**Teorema.** Gli insiemi di connettivi {∧, ¬} e {∨, ¬} sono completi (libro, Teorema 11.5.5).

(In parole povere: con solo «e» e «non» si costruisce tutto, perché «oppure» si ottiene come «non (non x e non y)»; e lo stesso, allo specchio, con «oppure» e «non».)

**Dimostrazione.** Ogni funzione si scrive con ∧, ∨, ¬ (cap. 58). Ogni OR si può sostituire con un AND e tre NOT, usando x ∨ y = ¬(¬x ∧ ¬y): resta un circuito con soli AND e NOT. Per {∨, ¬} si usa la legge duale x ∧ y = ¬(¬x ∨ ¬y), che si ottiene scambiando ∧ con ∨ (la negazione resta com'è, cap. 56): ogni AND si sostituisce con un OR e tre NOT.

Il docente osserva che la seconda metà è un esempio di dualità: dualizzando la prova che {∨, ¬} è completo si ottiene la prova che {∧, ¬} lo è, e viceversa.

## Lo XOR da solo non basta
Chiede poi il docente: e lo XOR? Ha l'aria di essere potente, perché è il test di diversità tra due valori di verità. Per esempio x ⊕ x vale sempre 0 (x non è mai diverso da se stesso), quindi definisce il falso. Ma non basta. In aula il docente ci arriva ragionando: partendo dalla sola variabile x si ottengono x ⊕ x = 0, poi x ⊕ 0 = 0 ⊕ x = x e 0 ⊕ 0 = 0, e poi più nulla di nuovo. Le uniche funzioni costruibili da x con il solo XOR sono x e la costante 0: non si ottengono né la costante 1 né la negazione ¬x. Quindi {⊕} non è una base. (Controllo nostro: se si potesse usare la costante 1, si avrebbe ¬x = x ⊕ 1; ma i connettivi da soli non la producono.)

## NAND e NOR
Altri due connettivi visti nella prima parte del corso sono il NAND e il NOR. Come dice il nome, il NAND è la negazione dell'AND e il NOR la negazione dell'OR.

**Definizione.** Il **NAND** di x e y è x ↑ y = ¬(x ∧ y): vale 0 solo se x e y sono entrambi 1. Il **NOR** di x e y è x ↓ y = ¬(x ∨ y): vale 1 solo se x e y sono entrambi 0 (libro, Definizione 11.5.6 per il NAND).

(In parole povere: il NAND risponde «non tutti e due», il NOR risponde «nessuno dei due». Il NAND di due interruttori accesi è spento; il NOR è acceso solo se sono entrambi spenti.)

Il libro usa le frecce: la freccia verso l'alto ↑ per il NAND ricorda la punta verso l'alto del simbolo ∧, la freccia verso il basso ↓ per il NOR ricorda la punta verso il basso di ∨. Nei disegni il NAND è un AND con un pallino sulla punta e il NOR un OR con il pallino: il pallino indica, come per l'invertitore, che si prende la versione negata. Il NAND e il NOR sono duali uno dell'altro: scambiando ∧ con ∨ nella definizione del NAND si ottiene quella del NOR, e viceversa.

## Il NAND da solo è una base
Per dimostrarlo basta definire con il solo NAND la negazione e uno tra AND e OR, perché {∧, ¬} e {∨, ¬} sono basi.

**La negazione.** Con il solo NAND e la sola variabile x, senza costanti, l'unica possibilità è x ↑ x. E funziona: x ↑ x = ¬(x ∧ x) = ¬x, perché x ∧ x = x (**idempotenza** del prodotto, cap. 56). Quindi

¬x = x ↑ x

Nel circuito questo vuol dire un fan out su x che porta lo stesso segnale sui due ingressi di un NAND.

**La congiunzione.** Conviene definire l'AND, perché il NAND è «quasi» una congiunzione: è una congiunzione con una negazione davanti. Si parte dalla doppia negazione e si riconosce dentro il NAND:

x ∧ y = ¬¬(x ∧ y) = ¬(x ↑ y)

e la negazione si sa già esprimere ripetendo l'argomento:

x ∧ y = (x ↑ y) ↑ (x ↑ y)

**Teorema.** L'insieme {NAND} è completo; per dualità lo è anche {NOR}.

(In parole povere: con un solo tipo di porta, il NAND, si può costruire qualunque circuito; e lo stesso con il solo NOR.)

Le formule sono quasi illeggibili per un essere umano, ammette il docente; ma il NAND è oggi probabilmente il connettivo più comune nella pratica, perché è facile da realizzare con i transistor, cioè da stampare: è il punto di vista dell'ingegneria, che si vedrà nella lezione di venerdì. Il libro (Teorema 11.5.7) segue una strada diversa: definisce con il NAND la negazione e l'OR, x ∨ y = (x ↑ x) ↑ (y ↑ y), e usa la base {∨, ¬}.

## Il NOR da solo è una base
Si potrebbe dualizzare la prova del NAND, ma il docente preferisce rifarla da capo: per un essere umano è più facile.

**La negazione.** Come prima si ripete l'argomento: x ↓ x = ¬(x ∨ x) = ¬x, perché x ∨ x = x (idempotenza per la somma). Quindi ¬x = x ↓ x.

**La disgiunzione.** Il NOR è «quasi» una disgiunzione, una disgiunzione con una negazione davanti; conviene quindi partire dall'OR:

x ∨ y = ¬¬(x ∨ y) = ¬(x ↓ y) = (x ↓ y) ↓ (x ↓ y)

È l'equazione del NAND con tutte le frecce girate verso il basso, cioè la sua duale. Con ¬ e ∨ definiti, il NOR genera la base {∨, ¬}.

## Esercizi: incrociare i connettivi
Per esercizio il docente propone di «incrociare»: definire la congiunzione con il NOR, che è possibile perché il NOR è completo, cercando di risparmiare.
1. Per doppia negazione, x ∧ y = ¬¬x ∧ ¬¬y.
2. Per De Morgan, una congiunzione di negazioni è la negazione di una disgiunzione: ¬¬x ∧ ¬¬y = ¬(¬x ∨ ¬y), cioè, per la definizione del NOR applicata a ¬x e ¬y, ¬x ↓ ¬y.
3. Restano le negazioni, ma la negazione con il NOR si sa fare ripetendo l'argomento: ¬x = x ↓ x e ¬y = y ↓ y.

Si ottiene

x ∧ y = (x ↓ x) ↓ (y ↓ y)

Dualizzando (la congiunzione diventa disgiunzione e le tre frecce ↓ si girano verso l'alto) si ottiene la traduzione standard della disgiunzione con il solo NAND, quella usata quando si stampano solo NAND:

x ∨ y = (x ↑ x) ↑ (y ↑ y)

Un altro esempio semplice, citato in aula, è la legge di De Morgan stessa: x ∨ y si ottiene facendo la negazione della congiunzione delle negazioni degli argomenti, ¬(¬x ∧ ¬y).

(Osservazione nostra.) Per far vedere che un insieme di connettivi **non** è completo bisogna trovare una proprietà che tutti i circuiti costruiti con quei connettivi conservano e che qualche funzione non ha: per {∧, ∨} «tutti 1 in ingresso danno 1», che la negazione non rispetta; per {⊕} «con tutti gli ingressi a 0 ogni circuito di soli ⊕ dà 0», mentre la negazione dà 1. Per far vedere che **è** completo basta definire i connettivi di una base già nota.

## Riepilogo
- Base (insieme completo): insieme di connettivi che definisce tutti gli altri. Sono basi {∧, ∨, ¬}, {∧, ¬}, {∨, ¬}, {↑}, {↓}.
- Non sono basi {∧, ∨} (con tutti 1 in ingresso danno sempre 1) e {⊕} (con tutti 0 in ingresso danno sempre 0; con una sola variabile x si ottengono solo x e 0).
- x ∨ y = ¬(¬x ∧ ¬y) e x ∧ y = ¬(¬x ∨ ¬y) (De Morgan).
- NAND: x ↑ y = ¬(x ∧ y); ¬x = x ↑ x, x ∧ y = (x ↑ y) ↑ (x ↑ y), x ∨ y = (x ↑ x) ↑ (y ↑ y).
- NOR: x ↓ y = ¬(x ∨ y); ¬x = x ↓ x, x ∨ y = (x ↓ y) ↓ (x ↓ y), x ∧ y = (x ↓ x) ↓ (y ↓ y).
- NAND e NOR sono duali; il NAND è il più usato in pratica perché è facile da realizzare con i transistor. La lezione successiva passa alla somma (completezza aritmetica).
