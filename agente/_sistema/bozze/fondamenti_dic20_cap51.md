# 51. Esercizi d'esame su grammatiche e automi e regole dello scritto
(Quiz di ripasso del sito d'esame, svolti nelle lezioni del 17 e 18 dic 2026.)

## Come è fatto l'esame
La **prima parte** ha 9 domande a risposta chiusa, da 0 a 3 punti ciascuna (27 in tutto), da fare in **45 minuti**, senza punteggi negativi. È corretta automaticamente: appena si consegna si vede il risultato. Il voto si arrotonda all'intero più vicino, quindi servono almeno **17,5** punti (diventa 18); con 17,4 si resta a 17, insufficiente.

La **seconda parte** è facoltativa e riservata a chi ha almeno **24** punti: una domanda aperta, di solito una definizione o una breve dimostrazione, in 30 minuti. Vale **da −1 a 6 punti**: la risposta in bianco vale 0, una del tutto priva di senso vale −1. Chi ha meno di 24 punti può solo tenere il voto o rifiutarlo.

Gli appelli sono a gennaio, febbraio, aprile, giugno e settembre (niente luglio). Ci si può iscrivere a tutti, ma si può **consegnare al massimo tre volte** in un anno. Ritirarsi prima di conoscere il voto non conta, rifiutare un voto conosciuto sì. Il rifiuto va fatto entro 5 giorni, altrimenti il voto è accettato e l'esame non si può più ripetere.

Esempio di domanda aperta detto a lezione: «Perché tutti gli automi definiscono grammatiche regolari?».

**Traccia di risposta.** Dato un automa, si prendono come non terminali i suoi stati, come terminali i simboli di ingresso, come simbolo iniziale lo stato iniziale; per ogni freccia x da S a S′ si scrive S → xS′ e per ogni stato di accettazione S si scrive S → λ. Sono tutte produzioni regolari. Una stringa porta l'automa dallo stato iniziale a uno stato di accettazione se e solo se, seguendo le stesse frecce, è derivabile nella grammatica: quindi i due linguaggi coincidono.

## Classificare una grammatica
Si controllano **le produzioni**, una per una:
- a sinistra c'è sempre un solo non terminale: è context-free;
- in più la parte destra è sempre λ, un terminale, oppure un terminale seguito da un non terminale: è **regolare**;
- a sinistra c'è anche un contesto intorno al non terminale: può essere al massimo context-sensitive (capitolo 48).

Basta una produzione fuori forma (tre simboli a destra, due terminali, un non terminale per primo) per perdere la regolarità.

La domanda riguarda la **grammatica**, non il linguaggio. Per esempio S → aa | a non è regolare (aa ha un terminale al secondo posto), ma il suo linguaggio {a, aa} lo è, perché è generato anche da S → a | aT, T → a.

## Trovare la grammatica di un linguaggio
Strategia per la scelta multipla: eliminare le grammatiche sbagliate. Prima si guarda la stringa vuota (deve esserci oppure no), poi si cerca una stringa vietata che la grammatica riesce a produrre, o una richiesta che non riesce a produrre. Alla fine si controlla la rimasta.

**Esercizio 1.** Lettere a e b alternate, a partire da a, anche la stringa vuota.
```
S → aB | λ      B → bS | λ
```
**Esercizio 2.** Lettere alternate, con la prima lettera libera. A vuol dire «ora tocca ad a», B «ora tocca a b».
```
S → aB | bA | λ      A → aB | λ      B → bA | λ
```
**Esercizio 3.** Una stringa qualunque di a e b (anche vuota) seguita da c.
```
S → aS | bS | c
```
**Esercizio 4.** Una stringa **alternata** di a e b (anche vuota) seguita da c.
```
S → aA | bB | c      A → bB | c      B → aA | c
```
Qui A vuol dire «ho appena scritto a». La differenza con l'esercizio 3 è che dopo a non si torna in S, che permetterebbe un'altra a.

**Esercizio 5.** Lettere x e y alternate (anche nessuna) seguite da z.
```
S → xY | yX | z      X → xY | z      Y → yX | z
```
Si deve escludere la stringa vuota e ogni grammatica che produce xx o una stringa senza z finale.

## Vero o falso
- Ogni grammatica regolare è context-free: **vero**.
- Ogni produzione context-free è anche regolare: **falso** (S → SS, o una destra di tre simboli).
- Ci sono produzioni context-free che non sono regolari: **vero**.
- Ci sono grammatiche regolari non context-free: **falso**.
- Il linguaggio accettato da un automa finito può essere generato da una grammatica regolare: **vero**.
- Esiste un linguaggio accettato da un automa finito che nessuna grammatica regolare genera: **falso**.
- Un automa deterministico riconosce solo linguaggi regolari: **vero**.
- Esistono automi deterministici che riconoscono linguaggi non regolari: **falso**.
- Ogni automa non deterministico con n stati ha un equivalente deterministico con al più 2^{n} stati: **vero**.
- Ci sono automi non deterministici con n stati senza un equivalente deterministico con al più 2^{n} stati: **falso**.

Consiglio dato a lezione: se l'enunciato è contorto («ci sono…», «non esiste…»), si scrive la sua **negazione** con le leggi di De Morgan sui quantificatori (capitolo 11), di solito più facile da giudicare, poi si **inverte** il valore di verità.

## Scambiare gli stati di accettazione
In un automa **deterministico**, se diventano di accettazione esattamente gli stati che prima non lo erano, le frecce non cambiano: ogni stringa finisce nello stesso stato di prima e cambia solo la risposta. Il nuovo automa accetta il **complemento** del linguaggio.

Trappola d'esame: con un automa non deterministico lo scambio in generale non dà il complemento. Se una stringa ha un cammino che accetta e uno che rifiuta, viene accettata sia prima sia dopo.

## Quali stringhe accetta un automa non deterministico
Automa del quiz: stati A, B, C; A è iniziale; A e C sono di accettazione.
```
stato      leggo a     leggo b
A (acc.)   {A, C}      {B}
B          {C}         {B, C}
C (acc.)   ∅           ∅
```
Si provano tutte le strade; ne basta una che finisca in A o in C dopo l'ultimo simbolo.
- Stringa vuota: **accettata**, perché lo stato iniziale accetta.
- a: **accettata** (restando in A, o andando in C).
- ab: **rifiutata**. Da A si arriva in B, che non accetta; la strada che passa da C si blocca.
- bb: **accettata** con A → B → C.
- aabb: **accettata** con A → A → A → B → C.
- aab: **rifiutata**: tutte le strade finiscono in B o si bloccano.
- baa: **rifiutata**: A → B → C, poi la seconda a blocca.

Con gli insiemi di stati (capitolo 50) la risposta si trova senza tornare indietro. Per aabb: {A} → {A,C} → {A,C} → {B} → {B,C}, che contiene C.

## Da una grammatica a un automa deterministico
Domanda tipica: «Data questa grammatica, esiste un automa a stati finiti che ne riconosce il linguaggio?». Se la grammatica è **regolare**, la risposta è sì, senza fare conti: si traduce nell'automa non deterministico (capitolo 49) e questo in quello deterministico (capitolo 50).

Se la grammatica non è regolare non si può concludere subito: il linguaggio potrebbe essere regolare lo stesso, come {a, aa} qui sopra.

Trappola d'esame: nelle domande vero o falso si leggano con cura i quantificatori: «ci sono» non è «per ogni».
