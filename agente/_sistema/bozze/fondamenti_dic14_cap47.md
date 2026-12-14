# 47. Linguaggi formali, grammatiche e derivazioni

(Libro §12.3, fino alla Definizione 12.3.8, e lezione del 14 dic 2026.)

## Linguaggi formali

**Definizione.** Sia A un insieme finito (l'alfabeto). Un **linguaggio (formale)** L su A è un sottoinsieme di A^{\*}, l'insieme di tutte le stringhe su A.

(In parole povere: si fissano le lettere ammesse; un linguaggio è semplicemente un elenco, di solito infinito, di parole scritte con quelle lettere: le parole «giuste».)

**Esempio (Esempio 12.3.2).** Su A = {a, b}, l'insieme delle stringhe con un numero dispari di a è un linguaggio: è proprio Ac(A) per l'automa di E e O del capitolo 46.

Un linguaggio si può descrivere con un automa che lo riconosce oppure con una **grammatica**, cioè un elenco di regole che producono tutte e sole le sue stringhe.

## Grammatiche

**Definizione.** Una **grammatica** (a struttura di frase, ~phrase-structure grammar~) G = (N, T, P, σ) è formata da:
- un insieme finito N di **simboli non terminali**;
- un insieme finito T di **simboli terminali**, con N ∩ T = ∅;
- un sottoinsieme finito P di [(N ∪ T)^{\*} − T^{\*}] × (N ∪ T)^{\*}, l'insieme delle **produzioni**;
- un **simbolo iniziale** σ ∈ N.

Una produzione (A, B) ∈ P si scrive **A → B**.

(In parole povere: i terminali sono le lettere che compaiono nelle stringhe finite; i non terminali sono «compiti ancora da svolgere», come «qui ci va un numero»; una produzione dice con che cosa si può sostituire un pezzo che contiene almeno un compito.)

Come legge il docente la condizione [(N ∪ T)^{\*} − T^{\*}]: la parte sinistra è una stringa di terminali e non terminali, tolte quelle fatte di soli terminali (la differenza insiemistica). Per De Morgan: la parte sinistra contiene **almeno un non terminale**. La parte destra invece può essere qualunque stringa, anche vuota o di soli terminali. È logico: quando restano solo terminali il lavoro è finito e non si applica più niente.

Il docente dà anche l'interpretazione: per un linguista i non terminali sono le parti del discorso (soggetto, predicato, nome, proposizione subordinata…), i terminali i caratteri (per un testo, i 128 caratteri ASCII, virgole comprese). Per un informatico i non terminali diventano gli **stati** del programma che controlla la frase. Convenzione: terminali in minuscolo, non terminali in maiuscolo (o, come nel libro, σ).

**Esempio (Esempio 12.3.4).** N = {σ, S}, T = {a, b}, P = {σ → bσ, σ → aS, S → bS, S → b}. Allora G = (N, T, P, σ) è una grammatica.

## Derivazioni e linguaggio generato

**Definizione.** Sia G = (N, T, P, σ) una grammatica. Se α → β è una produzione e xαy ∈ (N ∪ T)^{\*}, si dice che xβy è **direttamente derivabile** da xαy e si scrive xαy ⇒ xβy. Se α₁, …, α_{n} ∈ (N ∪ T)^{\*} e ogni α_{i+1} è direttamente derivabile da α_{i}, si dice che α_{n} è **derivabile** da α₁ e si scrive α₁ ⇒ α_{n}; la catena α₁ ⇒ α₂ ⇒ ⋯ ⇒ α_{n} è la **derivazione** di α_{n} da α₁. Per convenzione ogni stringa è derivabile da se stessa.

(In parole povere: una derivazione è una catena di sostituzioni; a ogni passo si prende un pezzo della stringa che è la parte sinistra di una produzione e lo si rimpiazza con la parte destra. Il pezzo può stare in qualunque punto, anche in mezzo.)

**Definizione.** Il **linguaggio generato** da G, L(G), è l'insieme delle stringhe di soli terminali derivabili da σ.

(In parole povere: si parte dal simbolo iniziale, si applicano le produzioni finché restano solo lettere vere; tutte le stringhe che si riescono a ottenere così formano il linguaggio.)

Per controllare se un testo è corretto si cerca di arrivare dal simbolo iniziale («testo», «programma Java») esattamente al testo dato, carattere per carattere: se ci si riesce il testo è grammaticalmente corretto. Per un programma possono servire milioni di produzioni, ma esistono algoritmi efficienti e parallelizzabili.

**Esempio (Esempio 12.3.6).** Con la grammatica dell'Esempio 12.3.4: aSbb ⇒ abSbb (con S → bS). La stringa bbab è derivabile da σ:

```
σ ⇒ bσ ⇒ bbσ ⇒ bbaS ⇒ bbab
```

Tutte le derivazioni da σ hanno questa forma: σ si riscrive n volte come bσ (n ≥ 0), poi diventa aS; S si riscrive m − 1 volte come bS e infine diventa b (m ≥ 1). Si ottiene b^{n}ab^{m} con n ≥ 0, m ≥ 1. Quindi **L(G) è l'insieme delle stringhe con esattamente una a che finiscono per b**.

Come lo spiega il docente: σ è il compito «trova esattamente una a seguita da almeno una b». Le b iniziali non contano e si scartano ricominciando da σ. Quando arriva la a si passa al compito S («d'ora in poi solo b, almeno una»). Se in S arriva una seconda a non c'è nessuna produzione: la derivazione si blocca. L'ultima b usa S → b, che non genera altri compiti, e la derivazione finisce.

## La forma di Backus-Naur

**Definizione.** Nella **forma di Backus-Naur** (BNF, ~Backus normal form~) i non terminali si scrivono tra ⟨ e ⟩, la produzione S → T si scrive S ::= T e le produzioni con la stessa parte sinistra S ::= T₁, …, S ::= T_{n} si riuniscono in S ::= T₁ | T₂ | ⋯ | T_{n}. La barra | si legge «oppure».

(In parole povere: è solo un modo più compatto di scrivere le produzioni; S ::= T₁ | T₂ vuol dire che il compito S si può svolgere in due modi.)

I linguaggi di programmazione (Java, C++) si definiscono di solito in BNF. Nei blocchi qui sotto ⟨ ⟩ e − sono scritti < > e -.

**Esempio (Esempio 12.3.7, grammatica degli interi).** Un intero è un segno facoltativo (+ o −) seguito da una stringa di cifre:

```
<digit>            ::= 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9
<integer>          ::= <signed integer> | <unsigned integer>
<signed integer>   ::= + <unsigned integer> | - <unsigned integer>
<unsigned integer> ::= <digit> | <digit> <unsigned integer>
```

Il simbolo iniziale è ⟨integer⟩. Quindi N = {⟨digit⟩, ⟨integer⟩, ⟨signed integer⟩, ⟨unsigned integer⟩}, T = {0, 1, …, 9, +, −} (12 terminali). Derivazione di −901:

```
<integer> => <signed integer>
          => - <unsigned integer>
          => - <digit> <unsigned integer>
          => - <digit> <digit> <unsigned integer>
          => - <digit> <digit> <digit>
          => - 9 <digit> <digit>
          => - 9 0 <digit>
          => - 9 0 1
```

⟨unsigned integer⟩ richiama se stesso una volta per ogni cifra in più; all'ultima cifra usa ⟨unsigned integer⟩ ::= ⟨digit⟩ e smette. Questa grammatica accetta anche −0 e 007: ridondanti ma non sbagliati. È, dice il docente, un pezzo della grammatica che C, C++, Java e Python usano per controllare un'assegnazione come x = −901.

L'idea del docente per Java, scritta per esempio così (i nomi sono indicativi): ⟨ciclo⟩ ::= while ⟨test⟩ ⟨corpo⟩; il test va tra parentesi tonde, il corpo è una lista di istruzioni tra graffe, e ⟨lista istruzioni⟩ ::= ⟨istruzione⟩ | ⟨istruzione⟩ ⟨lista istruzioni⟩. Un non terminale può richiamare se stesso.

Trappola d'esame: la parte sinistra di una produzione deve contenere almeno un non terminale; la parte destra no (può essere anche la stringa nulla, indicata con λ).
