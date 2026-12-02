# 53. Circuiti Combinatori e Formule: Composizione e Traduzione
## Il nuovo argomento: deduzione specializzata e certificati
Con la lezione 25 (26 novembre 2026) il corso passa al capitolo 11 del libro di testo, «Algebre di Boole e circuiti combinatori». Il salto dal capitolo 3 al capitolo 11 è voluto: il libro è un testo di matematica discreta e informatica, e i capitoli dal 4 al 10 (numeri primi, massimo comune divisore, classi di resto e simili) sono lasciati al corso di Matematica discreta. In questo capitolo e nei successivi si riprendono i circuiti della prima parte del corso (cap. 1 e 5) con un obiettivo nuovo: **ragionare automaticamente sull'equivalenza tra circuiti**.

Il docente presenta l'argomento come un caso di deduzione automatica con due caratteristiche nuove:
- **specializzazione**: non si cerca di dimostrare qualunque enunciato della matematica (con quantificatori, uguaglianze, ≤ e così via), ma solo equivalenze tra formule proposizionali, cioè tra circuiti. È un problema molto più ristretto, che si sa risolvere meglio del caso generale, ed è importante per l'informatica: si ridisegnano continuamente i circuiti e bisogna essere sicuri che quello nuovo sia equivalente a quello vecchio; inoltre molti problemi algoritmici si riducono a equivalenze tra formule proposizionali;
- **certificazione**: un sistema di dimostrazione non si limita a dire «secondo me è vero», ma fornisce una prova, cioè una lista di passaggi molto semplici, salvata in un file, che chiunque può controllare con un programma breve, senza doversi fidare del sistema che l'ha trovata.

Per spiegare perché i certificati contano, il docente racconta un fatto di cronaca di quei giorni: una persona, facendo collaborare un sistema di intelligenza artificiale con un sistema di dimostrazione interattivo (dal nome pronunciato in aula, probabilmente Lean), aveva dichiarato di aver dimostrato l'ipotesi di Riemann, un famoso problema aperto sulla distribuzione dei numeri primi per cui è previsto un premio di un milione. Un matematico ha controllato e ha sostenuto che in un passaggio il sistema afferma qualcosa di falso. Il punto, per il corso, è che quel sistema non produce una prova controllabile in modo indipendente: bisogna fidarsi che funzioni. Le **algebre di Boole** (George Boole, ~The Laws of Thought~, 1854) danno invece un modo di scrivere prove di equivalenza verificabili passo per passo da una macchina (cap. 55). Il libro ricorda che fu C. E. Shannon, nel 1938, a osservare che l'algebra di Boole serve ad analizzare i circuiti elettrici.

## Circuiti combinatori e sequenziali
**Definizione.** Un **circuito combinatorio** è un circuito in cui l'uscita è determinata in modo unico dalla combinazione dei valori in ingresso: non ha memoria, e gli ingressi precedenti non influiscono sull'uscita. Un circuito la cui uscita dipende anche dallo **stato** del sistema, cioè da ciò che è successo prima, si chiama **circuito sequenziale**.

(In parole povere: un circuito combinatorio è come una calcolatrice senza memoria, a parità di tasti premuti dà sempre lo stesso risultato. Un circuito sequenziale è come un interruttore a levetta: la risposta dipende anche da com'era rimasto prima.)

Nella lezione 26 il docente lo dice con i cicli: un circuito combinatorio si ottiene **combinando** circuiti di base e non ha cicli, perché non si può collegare un circuito con se stesso; un circuito sequenziale ha almeno un ciclo, in cui può continuare a circolare un'informazione precedente. Così si costruiscono le memorie, come il flip-flop del cap. 1. I circuiti combinatori ricevono l'ingresso, producono l'uscita e dentro non resta niente.

Le porte di base sono quelle del cap. 5: AND (uscita 1 solo se entrambi gli ingressi sono 1), OR (uscita 0 solo se entrambi gli ingressi sono 0) e NOT, o **invertitore**, disegnato come un triangolo con un pallino sulla punta (a volte basta il pallino). Il libro osserva che l'AND è il minimo dei due bit e l'OR il massimo. Il docente ricorda come distinguerle a colpo d'occhio: l'AND ha la punta **smussata**, arrotondata; l'OR ha la punta **acuta**.

## Da un circuito a una formula
Ogni circuito combinatorio con una sola uscita si può descrivere con una formula della logica proposizionale, che il libro chiama **espressione booleana**: si segue il percorso dei segnali e si scrive, porta per porta, che cosa esce. Per esempio, nel circuito con ingressi x₂, x₃ in cui x₂ passa da un invertitore e poi entra in un OR insieme a x₃, l'uscita è ¬x₂ ∨ x₃. (Il libro scrive la negazione con una sopralineatura sopra la variabile; il docente usa ¬.)

Perché preferire la formula? Secondo il docente:
- una formula si legge molto più facilmente: guardandola si capisce subito che cosa fa il circuito, mentre sul disegno bisogna seguire i fili e provare dei valori;
- per decidere se due circuiti sono **equivalenti** basta scrivere le due formule e confrontare le tavole di verità: con tre variabili si elencano gli otto casi, si calcolano due colonne di 0 e 1 e si controlla che siano identiche. È molto più semplice che simulare i circuiti, compresa la loro forma disegnata sul piano;
- una volta scritta la formula, si possono usare gli algoritmi che la trasformano in una formula equivalente più breve, e poi ritradurla in un circuito più piccolo.

Il passaggio dal circuito alla formula è automatico. Il passaggio inverso, dalla formula al circuito stampato, è più complicato, perché bisogna decidere dove mettere le porte sul piano, evitare che i fili si sovrappongano o gestire le sovrapposizioni: un problema di cui si occupa l'ingegnere più che l'informatico. Anche per questo esistono metodi automatici.

**Definizione.** Le **espressioni booleane** nei simboli x₁, …, xₙ sono definite ricorsivamente: 0, 1, x₁, …, xₙ sono espressioni booleane; se X₁ e X₂ sono espressioni booleane, lo sono anche (X₁), ¬X₁, X₁ ∨ X₂ e X₁ ∧ X₂. Un simbolo x o ¬x si chiama **letterale**.

(In parole povere: un'espressione booleana è una formula costruita a partire dalle variabili e dalle costanti 0 e 1 usando solo AND, OR, NOT e parentesi. Per esempio (x₁ ∧ x₂) ∨ ¬x₃.)

Il libro fissa anche una convenzione: senza parentesi, ∧ si esegue prima di ∨. Con x₁ = 0, x₂ = 0, x₃ = 1 si ha x₁ ∧ x₂ ∨ x₃ = 0 ∨ 1 = 1 (libro, Esempio 11.1.12).

## Composizione di circuiti = sostituzione nelle formule
I circuiti si possono collegare tra loro: l'uscita di un circuito diventa l'ingresso di un altro. Il docente usa l'esempio del libro (Esempio 11.1.7) con tre circuiti:
- C₁, con uscita y₁ = ¬(x₁ ∧ x₂): un AND seguito da un invertitore;
- C₂, con uscita y₂ = ¬x₃ ∨ x₄;
- C₃, con uscita y₃ = ¬((x₅ ∧ x₆) ∨ x₅).

Nel circuito C₃ la variabile x₅ compare due volte. Nella formula basta scriverla due volte; nel circuito serve un **fan out**, un punto in cui il filo si biforca e il segnale viene duplicato. Sono due realizzazioni diverse della stessa operazione logica: il riutilizzo di un valore. Il docente aggiunge più avanti che il fan out non è gratis: per duplicare il segnale serve corrente, quindi nel contare il costo di un circuito andrebbe contato anche lui.

Ora si vuole che l'ingresso x₅ di C₃ sia fornito dall'uscita y₁ di C₁ e l'ingresso x₆ dall'uscita y₂ di C₂. Nel disegno si collegano i fili. Nella formula si **sostituisce**: al posto di x₅ si scrive la formula di y₁, al posto di x₆ quella di y₂. Si ottiene il circuito composto:

C = ¬((¬(x₁ ∧ x₂) ∧ (¬x₃ ∨ x₄)) ∨ ¬(x₁ ∧ x₂))

![La composizione dell'Esempio 11.1.7 del libro: l'uscita di C₁ entra in x₅ (con un fan out, perché x₅ si usa due volte) e l'uscita di C₂ entra in x₆.](figure/fond/composizione_circuiti.png|14)

In sintesi: **la composizione di circuiti corrisponde alla sostituzione di una variabile con la formula che le fornisce il valore**. C'è un prezzo: la formula si allunga. Qui la formula di y₁ è stata scritta due volte, perché x₅ compariva due volte. Il docente osserva che a volte conviene non eseguire la sostituzione, per evitare una crescita eccessiva della notazione; ma spesso queste formule vengono passate a programmi che controllano l'equivalenza tra circuiti, e lì il prezzo è accettabile. Aggiunge anche che il circuito ottenuto non è in forma ottimale: si potrebbe ridurre, per esempio spostando le negazioni sulle variabili con De Morgan.

(Osservazione nostra, controllata con la tavola di verità.) La riduzione qui è drastica: C₃ vale ¬x₅, perché (x₅ ∧ x₆) ∨ x₅ = x₅ (legge di assorbimento, cap. 56). Quindi C = ¬¬(x₁ ∧ x₂) = x₁ ∧ x₂: tutto il circuito C₂ non serve.

## Da una formula a un circuito
Per il passaggio inverso si parte dalle sottoformule **più interne**, che sono le più piccole, e si costruisce il circuito a tappe. Conviene prima portare la formula in una forma con le negazioni solo davanti alle variabili, cosa sempre possibile con le leggi di De Morgan e cancellando le doppie negazioni (cap. 15 e 18).

L'esempio del libro (Esempio 11.1.13) è (x₁ ∧ (¬x₂ ∨ x₃)) ∨ x₂:
1. la sottoformula più interna è ¬x₂ ∨ x₃: un invertitore su x₂ e un OR con x₃;
2. l'uscita di questo OR entra, come secondo ingresso, in un AND il cui primo ingresso è x₁: si ottiene x₁ ∧ (¬x₂ ∨ x₃);
3. l'uscita dell'AND entra in un OR il cui secondo ingresso è x₂. Ma x₂ è già stato usato al passo 1: serve un fan out su x₂.

In aula il docente si accorge di un'incongruenza: a voce aveva duplicato x₃ invece di x₂, e la figura che aveva davanti corrispondeva a una formula leggermente diversa. La regola resta che il fan out va sulla variabile che compare due volte. Ricorda anche di mettere le parentesi intorno a tutta la formula che esce da un filo quando la si inserisce in un'altra: con un AND dentro un AND non cambia nulla (associatività), ma con un AND e un OR l'ordine delle operazioni conta.

La tavola di verità del circuito (libro) vale 1 in tutte le righe tranne x₁ = 0, x₂ = 0 (con x₃ qualunque). (Osservazione nostra: quindi la formula è equivalente a x₁ ∨ x₂, che richiede una porta sola.)

## Esercizi del libro: tradurre e semplificare
In aula il docente svolge alcuni degli Esercizi 1-5 del §11.1, in cui si chiede la formula di un circuito disegnato:
- **Esercizio 1**: un AND seguito da un invertitore, cioè ¬(x₁ ∧ x₂);
- **Esercizio 2**: (x₁ ∧ x₂) ∨ ¬x₃, che si legge a occhio;
- **Esercizio 3**: x₁ passa da un invertitore, entra in un OR con x₂ e l'uscita è negata: ¬(¬x₁ ∨ x₂);
- **Esercizio 5**: due formule che si uniscono in un AND finale.

L'esercizio 3 mostra il vantaggio della formula. Con De Morgan la negazione entra nella disgiunzione, che diventa una congiunzione, e si posa sugli argomenti: ¬(¬x₁ ∨ x₂) = ¬¬x₁ ∧ ¬x₂ = x₁ ∧ ¬x₂, cancellando la doppia negazione. Prima servivano tre porte (NOT, OR, NOT), ora due (un AND e un NOT). Su un circuito solo la differenza non si nota; su milioni o miliardi di circuiti, dice il docente, una porta in meno riduce il consumo di corrente e il calore dissipato, e quindi anche l'usura: meno un circuito consuma, più dura.

Nell'esercizio 5 il circuito ha quattro ingressi; x₂ e x₄ hanno un fan out. Da una parte si forma (¬x₁ ∨ x₂) ∧ (¬x₃ ∨ x₄), una formula «lunga» con quattro variabili; dall'altra ¬x₂ ∨ x₄, una formula «breve» con due. L'uscita della breve è il primo ingresso dell'AND finale, quella della lunga il secondo:

(¬x₂ ∨ x₄) ∧ ((¬x₁ ∨ x₂) ∧ (¬x₃ ∨ x₄))

Qui le parentesi esterne si possono togliere, perché l'AND è associativo: una congiunzione di tre o più termini è vera quando lo sono tutti e falsa appena uno è falso.

## Un circuito con un ciclo
Alla fine della prima ora il docente mostra, «tanto per sorridere», un circuito con un ciclo che chiama un «flip-flop fatto male»: è quello degli Esercizi 7-9 del §11.1. L'ingresso x entra in un AND insieme all'uscita y; l'uscita dell'AND passa da un invertitore e dà y, che torna indietro nell'AND. Quindi y deve soddisfare y = ¬(x ∧ y).

![Il circuito degli Esercizi 7-9 del §11.1: l'uscita y torna come secondo ingresso dell'AND.](figure/fond/circuito_ciclo.png|8)

Non è un circuito combinatorio, perché ha un ciclo. Il docente lo analizza alla fine della seconda ora:
- con **x = 0**, l'AND riceve uno 0 e dà 0 qualunque cosa circoli, l'invertitore dà 1: circola un 1 e l'uscita resta stabilmente y = 1;
- con **x = 1**, l'uscita dell'AND è uguale a y, e l'invertitore la rovescia: se circolava 1 esce 0, poi circola 0 ed esce 1, e così via. Il circuito **oscilla** senza fermarsi.

Quindi lo 0 lo stabilizza su 1 e l'1 lo rende instabile. Come memoria non funziona: non c'è modo di comandare la scrittura di uno 0. Al più, dice il docente, produce un lampeggio, troppo rapido perché l'occhio lo veda. Il libro dice la stessa cosa in forma statica: con x = 0 l'uscita è determinata (y = 1), con x = 1 non esiste un valore di y che soddisfi y = ¬y, quindi l'uscita è indeterminata. I cicli nei circuiti torneranno più avanti nel corso, per memorie e automi.

## Riepilogo
- Il capitolo 11 del libro tratta un caso **specializzato** di deduzione automatica, l'equivalenza tra circuiti, con l'idea di **certificato**: una prova che una macchina può controllare in modo indipendente.
- Un circuito combinatorio non ha cicli e la sua uscita dipende solo dagli ingressi; uno sequenziale ha cicli e dipende anche dallo stato.
- Ogni circuito con un'uscita si scrive come espressione booleana; due circuiti sono equivalenti se le loro formule hanno la stessa tavola di verità.
- Comporre circuiti = sostituire nelle formule; il fan out del circuito corrisponde a scrivere due volte la stessa variabile o sottoformula.
- Da formula a circuito: dalle sottoformule più interne verso l'esterno, con le negazioni portate sulle variabili; dopo la traduzione conviene semplificare (¬(¬x₁ ∨ x₂) = x₁ ∧ ¬x₂ fa risparmiare una porta).
- Il circuito y = ¬(x ∧ y) con x = 1 oscilla: non è una memoria.
