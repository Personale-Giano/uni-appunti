# 46. Esercizi svolti dal tutorato: insiemi, relazioni, funzioni e conteggi

## La scheda

Sono gli esercizi del primo incontro di un altro gruppo di tutorato: insiemi (esercizio 1), relazioni (2), grafici di funzioni (3) e calcolo combinatorio (4-6). I testi sono riformulati; le soluzioni seguono i capitoli di teoria e i conti sono ricontrollati al calcolatore. Dove gli appunti del tutorato hanno errori importanti, qui c'è la versione corretta con una riga «Attenzione»; le piccole sviste sono corrette senza segnalarle.

Al tutorato si è fatto anche il vero o falso su «A ∩ C = B ∩ C ⟹ A = B» e su «(A ∪ B) ∩ C = A ∪ (B ∩ C)»: è svolto nel capitolo 33 (esercizio 2). Un controesempio in più per il primo: A = ℤ, B = ℕ, C = {5, 6, 7, 8, 9}. C sta sia in A sia in B, quindi A ∩ C = C = B ∩ C, ma ℤ ≠ ℕ.

## Esercizio 1: i multipli di 6 tra −30 e 30

**Testo.** A = ℤ, B = {y : ∃ x ∈ A, y = 6x}, C = {x ∈ A : −30 ≤ x ≤ 30}. Determinare B ∩ C, B ∩ A, B ∖ C.

Idea: B è l'insieme dei multipli di 6 (6ℤ); un vincolo su y = 6x diventa un vincolo su x.

**B ∩ C.** Si cercano gli y = 6x con −30 ≤ 6x ≤ 30, cioè −5 ≤ x ≤ 5 con x intero. Gli x possibili sono 0, ±1, …, ±5, quindi

B ∩ C = {0, ±6, ±12, ±18, ±24, ±30}, con 11 elementi.

**B ∩ A.** Ogni multiplo di 6 è un intero: B ⊆ A, e quando un insieme è contenuto nell'altro l'intersezione è il più piccolo (segue dalle definizioni di ⊆ e ∩, capitolo 1). Quindi B ∩ A = B.

**B ∖ C.** Si tolgono da B gli elementi comuni con C: B ∖ C = B ∖ (B ∩ C) = {6x : x ∈ ℤ, x < −5 oppure x > 5}, cioè i multipli di 6 con valore assoluto maggiore di 30 (capitolo 2).

Trappola d'esame: gli estremi. −30 e 30 sono multipli di 6 e stanno in C, quindi sono in B ∩ C; dividendo −30 ≤ 6x ≤ 30 per 6 (positivo) il verso non cambia.

Attenzione: negli appunti del tutorato l'ultimo risultato è scritto «B = …»; l'insieme descritto è B ∖ C, non B.

## Esercizio 2: tre relazioni

**Testo.** Stabilire quali proprietà (riflessiva, simmetrica, antisimmetrica, transitiva) hanno le relazioni:

1. su ℤ, m ∼ n ⟺ m^{2} ≥ n^{2};

2. sugli studenti di una scuola, a ∼ b ⟺ a e b sono compagni di classe;

3. sulle rette del piano, r ∼ s ⟺ r ⊥ s.

Idea: si controllano le definizioni del capitolo 5 una per una; per dire «no» basta un controesempio.

Attenzione: negli appunti del tutorato l'antisimmetria è scritta «a ∼ b ⟹ b ≁ a». Quella è un'altra proprietà, più forte (asimmetria): con essa nessuna relazione riflessiva sarebbe antisimmetrica, nemmeno ≤. La definizione giusta (capitolo 5) è: se a ∼ b e b ∼ a, allora a = b.

**1. Confronto dei quadrati.** Conviene leggerla come |m| ≥ |n|.

- Riflessiva: sì, m^{2} ≥ m^{2}.

- Simmetrica: no, 3 ∼ 1 (9 ≥ 1) ma 1 ≁ 3.

- Antisimmetrica: no, 5 ∼ −5 e −5 ∼ 5 (25 ≥ 25), ma 5 ≠ −5.

- Transitiva: sì, da m^{2} ≥ n^{2} e n^{2} ≥ p^{2} segue m^{2} ≥ p^{2}.

Non è di equivalenza (manca la simmetria) e non è d'ordine (manca l'antisimmetria).

**2. Compagni di classe.** Se «compagni» vuol dire «nella stessa classe», ognuno è nella classe di sé stesso: riflessiva, simmetrica, transitiva, quindi di equivalenza. Le classi di equivalenza sono le classi della scuola, una partizione degli studenti (capitolo 4).

**3. Perpendicolarità** (già tra gli esempi del capitolo 5). Riflessiva no: nessuna retta è perpendicolare a sé stessa. Simmetrica sì. Transitiva no: se r ⊥ s e s ⊥ t, allora r ∥ t, e due rette parallele non sono perpendicolari.

Trappola d'esame: nella relazione 2 la risposta dipende dalla lettura del testo, e va dichiarata. Se invece «compagno» esclude sé stessi (a ∼ b solo per a ≠ b), la relazione non è riflessiva e, se qualche classe ha almeno due studenti, nemmeno transitiva: a ∼ b e b ∼ a, ma a ≁ a.

## Esercizio 3: leggere un grafico

**Testo.** Per le funzioni del grafico, con codominio ℝ, determinare dominio, immagine, se sono pari o dispari, iniettive, suriettive.

![Le cinque funzioni dell'esercizio 3. a) asintoto orizzontale y = 2 a sinistra e verticale x = 5; b) campana con massimo 5 in 0; c) crescente da −∞ a +∞; d) definita su [−2, 2], costante agli estremi; e) crescente tra gli asintoti y = 1 e y = 5.](figure/mate/tutorato_C_grafici.png|14)

Idea: si usano le rette orizzontali. f è **iniettiva** se ogni retta orizzontale taglia il grafico al più una volta, **suriettiva** (su ℝ) se ogni retta orizzontale lo taglia almeno una volta (capitolo 7, capitolo 8). L'immagine è l'insieme delle altezze raggiunte.

Pari e dispari non sono nei capitoli di teoria: f è **pari** se f(−x) = f(x) per ogni x del dominio (grafico simmetrico rispetto all'asse y), **dispari** se f(−x) = −f(x) (simmetrico rispetto all'origine). In entrambi i casi il dominio deve essere simmetrico: con x deve contenere −x.

(In parole povere: pari vuol dire che il grafico è uguale al suo riflesso nello specchio dell'asse y, come una campana; dispari vuol dire che, girato di mezzo giro attorno all'origine, torna uguale.)

- **a)** Dominio ℝ ∖ {5}, immagine ℝ. Non iniettiva (la retta y = 1 taglia il grafico in più punti); suriettiva. Né pari né dispari: −5 è nel dominio e 5 no, quindi il dominio non è nemmeno simmetrico.

- **b)** Dominio ℝ, immagine (0, 5]: il massimo 5 è raggiunto in 0, lo 0 no (asintoto). Pari. Non iniettiva (f(−1) = f(1)); non suriettiva (i negativi mancano).

- **c)** Dominio ℝ, immagine ℝ, crescente: biettiva. Dispari.

- **d)** Dominio [−2, 2], immagine [−1, 1]. Dispari. Non iniettiva (è costante tra 1 e 2); non suriettiva (2 non è raggiunto).

- **e)** Dominio ℝ, immagine (1, 5), aperto. Strettamente crescente, quindi iniettiva; non suriettiva. Né pari né dispari: è crescente, quindi f(−1) < f(1) (non pari); e f(0) > 1, mentre una funzione dispari definita in 0 vale 0 lì (f(0) = −f(0)).

Attenzione: negli appunti del tutorato l'immagine della e) è scritta 1 ≤ y ≤ 5. Le rette y = 1 e y = 5 sono asintoti: la funzione si avvicina ma non le raggiunge, quindi gli estremi sono esclusi.

Trappola d'esame: la suriettività dipende dal codominio. Con codominio uguale all'immagine ogni funzione è suriettiva; qui il codominio è ℝ.

## Esercizio 4: i mazzi di rose

**Testo.** Un fiorista ha rose di 5 colori (rosse, gialle, azzurre, bianche, viola), in quantità illimitata e indistinguibili tra loro se dello stesso colore. 1) Quante coppie di colori si possono scegliere per un mazzo bicolore? 2) Quanti mazzi diversi di 12 rose contengono tutti e 5 i colori?

Idea: in un mazzo l'ordine non conta; nel secondo punto i colori si ripetono, quindi combinazioni con ripetizione.

**1. Bicolore: 10.** Si sceglie un sottoinsieme di 2 colori su 5, senza ordine (rosso-bianco = bianco-rosso): (5 su 2) = 5 · 4/2 = **10** (capitolo 13).

**2. Dodici rose con tutti i colori: 330.** Si mette prima una rosa per colore: 5 rose fissate, ne restano 7, ciascuna di uno qualunque dei 5 colori, anche tutte uguali. Un mazzo è determinato da quante rose ci sono per colore: è una combinazione con ripetizione di k = 7 scelte fra n = 5 colori (capitolo 14):

C^{r}_{5,7} = C_{7+5−1, 5−1} = (11 su 4) = (11 · 10 · 9 · 8)/(4 · 3 · 2) = **330**.

Con il trucco dei separatori: 7 caselle per le rose e 4 separatori tra i 5 colori, 11 caselle in tutto, di cui si scelgono le 4 dei separatori.

Attenzione: negli appunti del tutorato il risultato è (11 su 5) = 462, con i ruoli di n e k scambiati: 462 = C^{r}_{7,5} conta i mazzi di 5 rose con 7 colori disponibili. Il controllo con il calcolatore, contando le soluzioni di a + g + z + b + v = 12 con ogni addendo ≥ 1, dà 330.

Trappola d'esame: nella formula si scelgono le n − 1 caselle dei separatori (o, per simmetria, le k delle scelte) fra k + n − 1; si scelgono 4 o 7 caselle su 11, mai 5. Controllo rapido su un caso piccolo: 6 rose con tutti i 5 colori sono 5 mazzi (il colore doppio), e la formula dà C^{r}_{5,1} = (5 su 4) = 5.

Altra trappola: (12 + 5 − 1 su 12) = (16 su 12) = 1820 conta tutti i mazzi da 12, anche quelli a cui manca un colore. Il vincolo «tutti i colori» si sistema prima, fissando una rosa per colore.

## Esercizio 5: quante rose per essere sicuri

**Testo.** Con le rose dell'esercizio 4, quante rose deve avere un mazzo per essere sicuri che almeno 5 siano dello stesso colore?

Idea: «sicuri» vuol dire «nel caso peggiore»: non si contano i mazzi, si cerca il mazzo più sfavorevole.

Il caso peggiore distribuisce le rose nel modo più uniforme possibile. Con 4 rose per colore, 5 · 4 = 20 rose, nessun colore arriva a 5: con 20 non si è sicuri. Con **21** rose sì: se ogni colore ne avesse al più 4, le rose sarebbero al più 20.

È la forma generale del principio dei cassetti, vista al tutorato (il capitolo 12 tratta solo il caso k = 2: n cassetti e n + 1 oggetti): con n cassetti e n · (k − 1) + 1 oggetti, un cassetto ne contiene almeno k. Qui n = 5 colori, k = 5: 5 · 4 + 1 = 21.

Trappola d'esame: non 25 (5 · 5) e non 5. La risposta è il caso peggiore più uno.

## Esercizio 6: sei amici in fila

**Testo.** Sei amici A, B, C, D, E, F si siedono su una fila di 6 sedie. In quanti modi: 1) senza vincoli; 2) con C e F sulle due sedie centrali; 3) con B e D vicini?

Idea: l'ordine conta (ABCDEF ≠ BCDEFA): ordinamenti e scelte successive (capitolo 10, capitolo 11).

**1. Senza vincoli: 720.** Per la prima sedia 6 scelte, per la seconda 5, e così via: 6! = **720**.

**2. C e F al centro: 48.** Le sedie centrali sono la terza e la quarta. C e F vi si mettono in 2 modi (CF o FC); gli altri quattro occupano le sedie rimaste in 4! = 24 modi. Totale 2 · 4! = **48**.

**3. B e D vicini: 240.** Le coppie di sedie vicine sono 5 (1-2, 2-3, 3-4, 4-5, 5-6); in ognuna B e D si dispongono in 2 modi; gli altri quattro in 4! modi. Totale 5 · 2 · 4! = **240**.

Un'altra strada: si incollano B e D in un blocco unico. Restano 5 oggetti da ordinare, 5! = 120, per i 2 ordini interni del blocco: 240.

Trappola d'esame: dimenticare il fattore 2 (BD e DB sono file diverse). Controllo: le file con B e D **non** vicini sono 720 − 240 = 480 (si conta il complementare, come nel capitolo 34, esercizio 12).
