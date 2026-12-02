# 55. L'Algebra di Boole dei Sottoinsiemi e le Prove Certificate
## Ripasso: che cos'è un'algebra di Boole
La lezione 26 (27 novembre 2026) si apre con un ripasso del cap. 54: un'algebra di Boole ha due costanti 0 e 1, una «somma» che rappresenta la disgiunzione, un «prodotto» che rappresenta la congiunzione e una negazione, e soddisfa quattro gruppi di leggi (associatività e commutatività, le due distributività, elemento neutro, terzo escluso e non contraddizione). Il docente ricorda che + va letto come disgiunzione e non come somma tra numeri: per questo, oltre alla distributività del prodotto rispetto alla somma, che vale anche per interi, reali e complessi, vale la distributività della somma rispetto al prodotto, x + yz = (x + y)(x + z). E ripete che le leggi sono **complete**: permettono di dedurre tutte e sole le uguaglianze vere in tutte le algebre di Boole, e in particolare tutte e sole le equivalenze vere della logica proposizionale.

## Un'altra algebra di Boole: i sottoinsiemi di un insieme
Per mostrare che lo strumento non è legato all'informatica, il docente (seguendo il libro, Esempio 11.3.3) mostra un'algebra di Boole che non è quella dei valori di verità.

**Proposizione.** Sia U un insieme (l'insieme universo) e sia P(U) l'insieme delle sue parti. Con X + Y = X ∪ Y, X · Y = X ∩ Y e X′ = complemento di X in U, la struttura (P(U), ∪, ∩, ′, ∅, U) è un'algebra di Boole: l'insieme vuoto fa la parte dello 0 e l'universo U quella dell'1.

(In parole povere: anche con gli insiemi si può «fare logica»: l'unione è un «oppure» (sto in X o in Y), l'intersezione un «e», il complemento un «non». Il vuoto è il «falso», perché non contiene nulla, e l'universo è il «vero», perché contiene tutto.)

Il docente fa notare le parentele: l'unione è imparentata con la disgiunzione, l'intersezione con la congiunzione, il complemento con la negazione. Nella nuova algebra le leggi diventano proprietà degli insiemi, per esempio X ∪ ∅ = X e X ∩ U = X (elemento neutro), X ∪ X′ = U e X ∩ X′ = ∅ (complemento), X ∩ (Y ∪ Z) = (X ∩ Y) ∪ (X ∩ Z) (prima distributiva).

Il libro le riconduce alle proprietà degli insiemi (Teorema 1.1.22); il docente ne sceglie una, la prima legge distributiva, per mostrare il metodo. Un'uguaglianza tra insiemi è una **doppia inclusione**: ogni elemento del lato sinistro sta nel destro e viceversa (cap. 32). Quindi bisogna provare che, per ogni x:

x ∈ X ∩ (Y ∪ Z) ⟺ x ∈ (X ∩ Y) ∪ (X ∩ Z)

Si **espandono le definizioni** (cap. 49): l'intersezione diventa una congiunzione e l'unione una disgiunzione.
- A sinistra: x ∈ X ∩ (Y ∪ Z) se e solo se x ∈ X ∧ x ∈ Y ∪ Z, cioè x ∈ X ∧ (x ∈ Y ∨ x ∈ Z).
- A destra: x ∈ (X ∩ Y) ∪ (X ∩ Z) se e solo se (x ∈ X ∧ x ∈ Y) ∨ (x ∈ X ∧ x ∈ Z).

Ora il docente evidenzia con colori diversi le tre affermazioni «x ∈ X», «x ∈ Y», «x ∈ Z» e le sostituisce con tre proposizioni p, q, r. Quello che resta da provare è

p ∧ (q ∨ r) ⟺ (p ∧ q) ∨ (p ∧ r)

cioè la prima legge distributiva della **logica proposizionale**, già verificata nella lezione precedente con la tavola di verità (cap. 54). Quindi la legge vale anche per gli insiemi.

Il trucco funziona per tutte le leggi: espandendo le definizioni, ogni legge di P(U) (elemento neutro, terzo escluso, non contraddizione, associatività e così via) si riduce alla stessa legge per il calcolo proposizionale, che è già stata controllata. Per questo P(U) risulta un'algebra di Boole. Il docente chiude la parentesi: esistono algebre di Boole di molti tipi e dimensioni, ma in questo corso interessa quella dei valori di verità, che è la stessa cosa dell'algebra dei circuiti, perché le formule e i circuiti si corrispondono uno a uno (cap. 53). Le equivalenze tra formule sono il modo di sostituire un circuito con un altro equivalente, magari scritto in modo diverso e con un costo diverso.

## Come è fatta una prova nell'algebra di Boole
Una prova di un'uguaglianza nell'algebra di Boole parte da un'espressione e arriva all'espressione che si vuole ottenere, con una catena di uguaglianze. A ogni passo si può fare **una sola cosa**:
- si individua una sottoespressione dell'espressione corrente che coincide con il lato sinistro di una legge (con al posto delle variabili delle espressioni qualunque) e la si sostituisce con il lato destro;
- oppure, al contrario, si individua un lato destro e lo si sostituisce con il lato sinistro, perché l'uguaglianza è simmetrica: se a = b, allora b = a.

Le leggi utilizzabili sono gli assiomi della definizione, che sono stati verificati prima di cominciare (e, come si vedrà nel cap. 56, i teoremi già dimostrati). Il risultato è pesante da leggere, ammette il docente: queste prove, fin dall'inizio, erano pensate non per la lettura umana ma per la **verifica meccanica**, e a tutt'oggi nessuno ha risolto davvero il problema di renderle leggibili.

**Definizione.** Un **certificato** di un'uguaglianza tra due espressioni (per esempio tra le formule di due circuiti) è una prova scritta in questo modo: una successione di espressioni in cui ciascuna si ottiene dalla precedente applicando una sola legge a una sola sottoespressione. Controllare un certificato vuol dire verificare, passo per passo, che ogni passaggio sia davvero un'applicazione corretta di una legge.

(In parole povere: un certificato è come lo scontrino dettagliato di una dimostrazione. Non serve fidarsi di chi l'ha fatta: si ricontrollano le righe una per una, e ogni riga è così semplice che lo può fare anche un programma banale.)

Trovare la prova, cioè una catena di passaggi che porti dalla partenza all'obiettivo, è difficile; controllarla invece è facile, anche se noioso.

## Il certificato di x = x + x
Il docente svolge la prova del libro (Teorema 11.3.6(a), legge di **idempotenza**). Nella logica proposizionale dice che x oppure x equivale a x, cosa già vista nella lezione precedente con la tavola di verità o a parole: se x è vero, la disgiunzione di x con qualunque cosa è vera, e se x ∨ x è vera almeno uno dei due argomenti è vero, cioè x. Il libro giustifica i passaggi con sigle come «Definizione 11.3.1(c)» e non dice a quale sottoespressione si applica la legge: il docente ha riscritto la prova evidenziando a ogni passo la parte sostituita (in blu) e quella nuova (in rosso). Eccola, con le giustificazioni per nome:

1. x = x + 0, perché 0 è l'elemento neutro della somma (legge di identità);
2. = x + x · x′, perché x · x′ = 0 (non contraddizione), usata **da destra a sinistra**: lo 0 viene sostituito con x · x′;
3. = (x + x) · (x + x′), per la seconda legge distributiva applicata a **tutta** l'espressione: l'«x +» entra nel prodotto;
4. = (x + x) · 1, perché x + x′ = 1 (terzo escluso);
5. = x + x, perché 1 è l'elemento neutro del prodotto.

Al passo 3 la macchina non «porta dentro» niente: controlla che l'espressione del passo 2 sia il lato sinistro della legge distributiva, con x, x, x′ al posto di x, y, z, e che quella del passo 3 sia il lato destro corrispondente. A quel punto, osserva il docente, si è già vicini all'obiettivo: c'è x + x, ma anche un fattore x + x′ da far sparire, e qui anche un essere umano capisce come proseguire.

Si è ottenuto con fatica un risultato che a parole o con una tavola di verità si ottiene subito. Ma se questi cinque passaggi fanno parte di un certificato di centomila o trenta milioni di passi, per esempio per l'equivalenza tra due circuiti con diecimila ingressi e diecimila uscite (le dimensioni reali sono queste), è bene che il controllo sia automatico e non si fermi al passo 700.000 con un dubbio. Una macchina produce il certificato, un'altra lo controlla.

## Perché i certificati sono importanti
Il docente descrive come lavorano i sistemi moderni: un programma (non del 1854, ma di oggi) cerca la prova di un'uguaglianza con i metodi che vuole, poi la traduce in una prova nell'algebra di Boole o in un altro formalismo semplice, non per trovarla ma per **certificarla**, così che qualcun altro possa controllarla in modo indipendente, usando solo gli assiomi e in modo meccanico. Molti sistemi non lo fanno, perché produrre certificati è costoso e richiede un grosso impegno al programmatore.

In certi rami dell'informatica, aggiunge, non si sa nemmeno come farlo: le risposte dei sistemi di intelligenza artificiale nascono da correlazioni statistiche su enormi quantità di testi, con dettagli innumerevoli, e il sistema non tiene traccia del perché ha fatto una scelta. Quindi, quando gli si chiede qualcosa di impegnativo, arriva una risposta ma non una giustificazione controllabile: allo stato attuale della ricerca le affermazioni dell'intelligenza artificiale non si sanno certificare. Per la deduzione automatica invece si sa, anche se è ancora costoso; e il caso della presunta dimostrazione dell'ipotesi di Riemann (cap. 53) mostra che cosa succede quando un sistema non certifica i suoi risultati: uno crede alla prova, un altro no, e la decisione spetta a una commissione.

## Riepilogo
- I sottoinsiemi di U formano un'algebra di Boole: + = ∪, · = ∩, ′ = complemento, 0 = ∅, 1 = U.
- Una legge per gli insiemi si dimostra espandendo le definizioni (∩ diventa ∧, ∪ diventa ∨) e sostituendo le appartenenze con proposizioni: si ritrova la stessa legge della logica proposizionale, già verificata.
- Una prova nell'algebra di Boole è una catena di espressioni; a ogni passo si sostituisce una sottoespressione con l'altro lato di una legge, in un verso o nell'altro.
- Un certificato è una prova di questo tipo: trovarla è difficile, controllarla è meccanico.
- x = x + 0 = x + xx′ = (x + x)(x + x′) = (x + x)1 = x + x (idempotenza).
- I certificati permettono di controllare in modo indipendente equivalenze enormi; le risposte dell'intelligenza artificiale, oggi, non si sanno certificare.
