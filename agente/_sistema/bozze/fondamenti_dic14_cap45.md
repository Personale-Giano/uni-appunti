# 45. Automi a stati finiti: definizione, diagramma e stringhe accettate

(Libro §12.2 e lezione dell'11 dic 2026.)

## A cosa servono

Una macchina a stati finiti (capitolo 43) ha solo la memoria fissata all'inizio: i suoi stati. Non può chiederne altra, come fa invece un programma, quindi non risolve problemi che richiedono una memoria potenzialmente illimitata (per esempio ordinare un vettore di lunghezza qualunque). Va bene invece per i problemi in cui tutti gli stati possibili si conoscono dall'inizio: a lezione la porta di un garage con i semafori, un ascensore, un allarme, un condizionatore, un forno a microonde, una macchina del caffè.

In informatica gli automi a stati finiti servono a controllare la **correttezza grammaticale** di una stringa rispetto alle grammatiche più semplici, le grammatiche regolari (capitolo 48): non dicono se una frase è vera, solo se è scritta bene. Le grammatiche regolari, e gli automi che le controllano, sono servite per decenni per cercare dati in un database (per esempio «tutti i file il cui nome finisce per z»); oggi ci sono strumenti più efficienti, ma restano il punto di partenza per capire come l'informatica descrive i linguaggi.

## La definizione

**Definizione.** Un **automa a stati finiti** A = (I, O, S, f, g, σ) è una macchina a stati finiti in cui l'insieme dei simboli di uscita è {0, 1} e lo stato corrente determina l'ultima uscita. Gli stati per cui l'ultima uscita è stata 1 si chiamano **stati di accettazione**.

(In parole povere: una macchina che risponde solo sì (1) o no (0), e la risposta dipende soltanto dallo stato in cui si arriva, non da dove si viene né dal simbolo letto.)

Le due restrizioni rispetto a una macchina qualunque sono quindi: uscite solo 0 e 1; tutte le frecce che **entrano** nello stesso stato hanno la stessa uscita. Uno stato in cui entrano solo frecce «/1» è di accettazione, uno in cui entrano solo frecce «/0» no.

Le risposte intermedie sono provvisorie: dicono se la parte di stringa letta finora andrebbe bene se finisse lì. Conta solo lo stato in cui si è quando la stringa è finita. Il docente lo paragona a un programma letto fino a un certo punto: fermandosi dopo un'assegnazione completa va bene, fermandosi a metà di «x =» no.

**Esempio (Esempio 12.2.2).** I = {a, b}, S = {σ₀, σ₁, σ₂}, stato iniziale σ₀:

```
        f            g
        a    b       a    b
 σ0     σ1   σ0      1    0
 σ1     σ2   σ0      1    0
 σ2     σ2   σ0      1    0
```

Le frecce che entrano in σ₀ (da σ₀, σ₁ e σ₂, sempre con b) emettono tutte 0; l'unica che entra in σ₁ (da σ₀ con a) emette 1; quelle che entrano in σ₂ (da σ₁ e da σ₂ con a) emettono 1. Quindi è un automa, con stati di accettazione σ₁ e σ₂. Il docente nota che sulla tabella questo controllo è faticoso, sul diagramma molto più facile.

## Il diagramma di un automa

Nel diagramma di un automa le uscite non si scrivono più: gli stati di accettazione si disegnano con un **doppio cerchio**, gli altri con un cerchio singolo. Sulle frecce resta solo il simbolo letto.

![(a) L'automa dell'Esempio 12.2.2 (Figura 12.2.2 del libro): σ₁ e σ₂ sono di accettazione. (b) La versione a due stati proposta a lezione: accetta le stesse stringhe.](figure/fond/automa_termina_a.png|15)

Per tornare al diagramma della macchina si fa il contrario: su ogni freccia che entra in uno stato di accettazione si scrive /1, sulle altre /0 (Esempio 12.2.3).

**Che cosa fa.** Con b si torna sempre in σ₀ (rifiuto), con a si va in σ₁ o σ₂ (accettazione). Quindi l'automa accetta esattamente le stringhe **non vuote che finiscono per a** (Esercizio 18 del libro); la stringa vuota è rifiutata perché σ₀ non è di accettazione.

A lezione il docente fa notare che l'automa si può migliorare, perché σ₂ non serve: basta un solo stato di accettazione in cui si resta finché si legge a e da cui si torna a σ₀ con b (figura (b)). I due automi accettano le stesse stringhe: sono **equivalenti** (capitolo 46).

## La definizione alternativa

**Definizione.** In modo equivalente, un automa a stati finiti A = (I, S, f, 𝒜, σ) è formato da:
- un insieme finito I di **simboli di ingresso**;
- un insieme finito S di **stati**;
- una **funzione di stato prossimo** f : S × I → S;
- un sottoinsieme 𝒜 ⊆ S di **stati di accettazione**;
- uno **stato iniziale** σ ∈ S.

(In parole povere: si butta via la funzione di uscita, che ormai è inutile, e si dice solo quali stati sono «sì».)

**Esempio (Esempio 12.2.4).** I = {a, b}, S = {σ₀, σ₁, σ₂}, 𝒜 = {σ₂}, σ = σ₀ e f data da: σ₀: a→σ₀, b→σ₁; σ₁: a→σ₀, b→σ₂; σ₂: a→σ₀, b→σ₂. Ogni a riporta in σ₀, ogni b fa avanzare di uno stato fino a σ₂: l'automa accetta le stringhe che **finiscono per bb** (Esercizio 19). Per esempio aabaabb è accettata.

## Stringa accettata e linguaggio accettato

**Definizione.** Sia A = (I, S, f, 𝒜, σ) un automa e α = x₁ ⋯ x_{n} una stringa su I. Se esistono stati σ₀, …, σ_{n} con
- σ₀ = σ (si parte dallo stato iniziale),
- f(σ_{i−1}, x_{i}) = σ_{i} per i = 1, …, n,
- σ_{n} ∈ 𝒜,

si dice che α è **accettata** da A. La stringa nulla è accettata se e solo se σ ∈ 𝒜. **Ac(A)** è l'insieme delle stringhe accettate da A. Il cammino (σ₀, …, σ_{n}) si chiama **cammino che rappresenta α**.

(In parole povere: si parte dallo stato iniziale, si seguono le frecce leggendo un simbolo alla volta e alla fine si guarda se si è in un doppio cerchio. Ac(A) è l'elenco, di solito infinito, di tutte le stringhe che ricevono un sì.)

**Esempio (Esempio 12.2.6).** abaa nell'automa della figura (a): σ₀ →a σ₁ →b σ₀ →a σ₁ →a σ₂. Il cammino è (σ₀, σ₁, σ₀, σ₁, σ₂) e finisce in σ₂, stato di accettazione: abaa è accettata.

**Esempio (Esempio 12.2.7).** L'automa della Figura 12.2.3 ha σ₀: a→σ₁, b→σ₂; σ₁: a→σ₂, b→σ₁; σ₂: a→σ₁, b→σ₀; solo σ₂ è di accettazione.

![L'automa della Figura 12.2.3 del libro: σ₀ iniziale, σ₂ unico stato di accettazione.](figure/fond/automa_12_2_3.png|8)

La stringa abbabba dà il cammino σ₀ →a σ₁ →b σ₁ →b σ₁ →a σ₂ →b σ₀ →b σ₂ →a σ₁: finisce in σ₁, che non è di accettazione, quindi è **rifiutata**. Anche abbaa è rifiutata (finisce in σ₁), mentre nella figura (a) abbaa è accettata (Esercizi 13 e 14).

Trappola d'esame: l'accettazione si decide **solo alla fine** della stringa. Passare per stati di accettazione a metà lettura non conta, e la stringa vuota va controllata a parte guardando se lo stato iniziale è di accettazione.

Trappola d'esame: per riconoscere se una macchina è un automa si controllano le frecce **entranti** in ciascuno stato (stessa uscita), non quelle uscenti.
