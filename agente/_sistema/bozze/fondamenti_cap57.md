# 57. Esercizi d'Esame: dal Circuito alla Formula
## Esercizi di ripasso sui circuiti
Nell'ultima mezz'ora della lezione 26 (27 novembre 2026) il docente lascia le prove certificate, «abbastanza pesanti», e ripassa i circuiti con alcuni esercizi della piattaforma d'esame del corso. Sono esercizi nati per il vecchio corso di Architettura, dove un tempo si facevano le algebre di Boole, e passati a Fondamenti. Il docente avverte che sullo schermo la negazione può essere scritta in un altro modo (probabilmente con un trattino), come si faceva in quel corso; e che le versioni d'esame sono di fatto randomizzate, quindi conviene rifarli per esercitarsi e non per ricordare le risposte. I circuiti erano solo proiettati: qui si riportano le formule che il docente detta in aula, mentre la forma esatta di alcune opzioni non si ricava dall'audio.

Gli esercizi sono di due tipi:
- nel primo gruppo si chiede quale formula corrisponde al circuito con una **traduzione letterale**, senza usare equivalenze: si passa dalla forma disegnata sul piano alla forma lineare, porta per porta;
- nel secondo gruppo si chiede una formula **equivalente** al circuito, che può essere stata semplificata con le leggi logiche; qui bisogna fare più attenzione.

## Come si sceglie l'opzione giusta
Il metodo del docente, nel primo gruppo, è guardare il connettivo **principale**, cioè l'ultima porta prima dell'uscita, e scartare le opzioni che non lo hanno. Per esempio, in un circuito che termina con uno XOR (il test di diversità tra due valori di verità, cap. 13), se il primo argomento è «a oppure qualcosa», restano solo le opzioni che cominciano con a ∨; tra queste si controlla il secondo argomento dell'OR (qui la congiunzione di ¬b e c) e poi gli altri argomenti dello XOR, seguendo i fan out e le negazioni. Quando tutto corrisponde, l'opzione è la traduzione letterale. Di solito, dopo una traduzione si semplifica: i circuiti ottenuti per composizione tendono a contenere passaggi ridondanti (cap. 53).

Un altro esercizio del primo gruppo è una disgiunzione di tre congiunzioni, una di tre argomenti, una di due e una di tre. Le opzioni non hanno la stessa forma, perché chi ha scritto l'esercizio, dice il docente, probabilmente ha usato la commutatività o ha raccolto qualcosa: bisogna quindi controllare, per ogni congiunzione, quali letterali contiene. Il docente nota che y compare, mai negato, in tutte e tre le congiunzioni (grazie ai fan out); poi verifica che la prima contenga anche x e z, la seconda soltanto ¬x (oltre a y) e la terza x e ¬z. Ne esce, con la ricostruzione più probabile dall'audio:

(x ∧ y ∧ z) ∨ (¬x ∧ y) ∨ (x ∧ y ∧ ¬z)

(Osservazione nostra, controllata con la tavola di verità.) Questa formula è equivalente a y da sola: raccogliendo y con la distributività resta y ∧ ((x ∧ z) ∨ ¬x ∨ (x ∧ ¬z)), e (x ∧ z) ∨ (x ∧ ¬z) = x ∧ (z ∨ ¬z) = x, quindi la parentesi diventa x ∨ ¬x = 1.

## Un circuito che si riduce a una sola variabile
Il primo esercizio del secondo gruppo chiede una formula equivalente al circuito. Il docente prima trascrive il circuito per esteso, perché così è più facile modificarlo. È una congiunzione: il primo argomento è a, il secondo è una disgiunzione di tre argomenti, cioè ¬(a ∧ c) (un AND seguito da una negazione), b ∨ c e ¬c:

a ∧ (¬(a ∧ c) ∨ (b ∨ c) ∨ ¬c)

Per semplificare:
1. con De Morgan si porta dentro la negazione, scambiando la congiunzione in disgiunzione: ¬(a ∧ c) = ¬a ∨ ¬c. Per associatività le parentesi non servono più, perché sono tutte disgiunzioni: a ∧ (¬a ∨ ¬c ∨ b ∨ c ∨ ¬c);
2. per associatività e commutatività gli argomenti di una disgiunzione si possono prendere in qualunque ordine: si comincia con c ∨ ¬c, che per il terzo escluso vale 1;
3. una volta ottenuto 1, si può continuare a disgiungere con quello che si vuole: 1 + y = 1 (legge di limitazione, cap. 56). La parentesi vale quindi 1;
4. 1 è l'elemento neutro della congiunzione: a ∧ 1 = a.

Il risultato è semplicemente **a**. In generale, osserva il docente, una disgiunzione, non importa quanto lunga, che contiene una formula e la sua negazione vale 1. L'esercizio è difficile perché le due c che si annullano arrivano in zone lontane del circuito e si «incontrano» solo dopo De Morgan: tutto il circuito sparisce e resta la a. La risposta giusta è quella che sembra la meno verosimile, la più corta; ed era l'unica ottenibile con le leggi di De Morgan, del terzo escluso, di limitazione e dell'elemento neutro.

## Combinatorio o sequenziale? E quali formule sono equivalenti?
L'ultimo esercizio ha più domande vero/falso sullo stesso circuito.

**Il circuito è combinatorio?** Bisogna controllare se ci sono cicli (cap. 53). Nel disegno c'è un punto in cui due rami si separano e poi si ritrovano, ma seguendo il verso delle frecce non si torna mai indietro: ogni porta manda il segnale solo in avanti, e l'unico modo di creare un ciclo è collegare un'uscita all'ingresso di una porta che sta prima. Qui non succede: il circuito è **combinatorio** e **non sequenziale**.

**Quale formula calcola?** Trascritto per esteso, il circuito è

(a ∧ ¬c) ∨ (¬c ∧ b)

Le opzioni si confrontano una per una:
- un'opzione con gli stessi due termini in ordine diverso è la stessa formula a meno della commutatività: **vera**;
- un'opzione scritta con una negazione davanti a una parentesi, «molto difficile da leggere», si controlla portando dentro le negazioni con De Morgan (una congiunzione negata diventa una disgiunzione di negazioni, e viceversa) e cancellando le doppie negazioni: si ritrovano esattamente i due termini del circuito, quindi è **vera**. La forma esatta non si ricava dall'audio; la lettura più probabile è una sola negazione davanti a una congiunzione, ¬((¬a ∨ c) ∧ (c ∨ ¬b)), che con De Morgan diventa ¬(¬a ∨ c) ∨ ¬(c ∨ ¬b) e poi (a ∧ ¬c) ∨ (¬c ∧ b) (ricostruzione nostra; l'altra lettura possibile è direttamente ¬(¬a ∨ c) ∨ ¬(c ∨ ¬b));
- un'opzione in cui congiunzione e disgiunzione hanno i posti scambiati, probabilmente (¬c ∨ a) ∧ (¬c ∨ b), «non sembra promettente». Per escluderla basta **una riga** della tavola di verità in cui le due formule differiscono. Il docente la trova ragionando: il circuito è falso quando ¬c è falso, cioè con c = 1, anche se a e b sono veri, perché entrambi i termini contengono ¬c; l'opzione invece, con a e b veri, è una congiunzione di due disgiunzioni vere, quindi è vera. Con a = b = c = 1 il circuito vale 0 e l'opzione vale 1: **falsa**.

(Controllo nostro: le due formule differiscono anche per a = b = c = 0. Infatti (¬c ∨ a) ∧ (¬c ∨ b) = ¬c ∨ (a ∧ b) per la seconda distributiva, mentre il circuito vale ¬c ∧ (a ∨ b) per la prima.)

**Trabocchetto d'Esame.** Per dire che due formule sono equivalenti bisogna controllarle su tutte le righe (o trasformare l'una nell'altra con leggi valide); per dire che non lo sono basta una riga sola in cui differiscono. E non bisogna scartare un'opzione solo perché è molto più corta del circuito: la semplificazione può essere drastica.

## Riepilogo
- Traduzione letterale: si parte dall'ultima porta e si controllano gli argomenti, seguendo fan out e negazioni.
- Traduzione equivalente: si trascrive il circuito per esteso e lo si semplifica con De Morgan, associatività e commutatività, terzo escluso, limitazione ed elemento neutro.
- Una disgiunzione che contiene una formula e la sua negazione vale 1: a ∧ (¬(a ∧ c) ∨ (b ∨ c) ∨ ¬c) = a.
- Un circuito è combinatorio se, seguendo il verso dei fili, non ci sono cicli.
- Per escludere un'opzione basta una riga della tavola in cui differisce dal circuito (qui a = b = c = 1).
