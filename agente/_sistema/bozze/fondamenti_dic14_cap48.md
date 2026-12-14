# 48. Tipi di grammatiche e gerarchia di Chomsky

(Libro §12.3, Definizione 12.3.8, e lezione del 14 dic 2026.)

## La gerarchia di Chomsky

Il linguista Noam Chomsky ha classificato le grammatiche in quattro livelli, numerati per **restrizioni crescenti**: più alto il numero, più semplice la grammatica e più efficiente il controllo. La classificazione nata per le lingue umane è diventata fondamentale in informatica.
- **Tipo 0**: nessuna restrizione. Si sa solo che esiste un programma che le tratta: elencando tutte le derivazioni, se una stringa è generata prima o poi la trova.
- **Tipo 1, context-sensitive** (dipendente dal contesto): un pezzo prende significato anche da ciò che gli sta intorno. Serve per l'interpretazione (semantica): per esempio, per tradurre una variabile in un indirizzo bisogna sapere quali indirizzi sono già occupati. La generazione del codice assembler è fatta così.
- **Tipo 2, context-free** (libera dal contesto): un pezzo ha significato indipendentemente da dove si trova. La sintassi dei linguaggi di programmazione (C, C++, Java, Python; secondo il docente proprio di tutti) è context-free: un ciclo while si definisce allo stesso modo ovunque compaia. Chomsky sosteneva che le lingue umane fossero context-free: non è vero, ma le eccezioni sono pochissime.
- **Tipo 3, regolari**: quelle controllabili da un **automa a stati finiti**, senza memoria aggiuntiva. Le più efficienti; per decenni il modo per cercare dati in un database.

## Le definizioni

Sia λ la stringa nulla.

**Definizione.** Una grammatica G è **context-sensitive** (o di **tipo 1**) se ogni produzione è della forma

```
αAβ → αδβ    con α, β ∈ (N ∪ T)*,  A ∈ N,  δ ∈ (N ∪ T)* − {λ}
```

(In parole povere: si rimpiazza un solo non terminale A con una stringa non vuota δ, ma la regola vale solo quando A ha intorno il contesto α prima e β dopo, che resta com'è.)

**Definizione.** G è **context-free** (o di **tipo 2**) se ogni produzione è della forma A → δ con A ∈ N e δ ∈ (N ∪ T)^{\*}.

(In parole povere: a sinistra c'è un solo non terminale e basta; lo si può rimpiazzare ovunque si trovi, senza guardare i vicini. Per questo, osserva il docente, è l'ideale per il parallelismo: ogni sottocompito va avanti da solo.)

**Definizione.** G è **regolare** (o di **tipo 3**) se ogni produzione è di una delle forme

```
A → a     A → aB     A → λ      con A, B ∈ N,  a ∈ T
```

(In parole povere: un non terminale produce una sola lettera, oppure una lettera seguita da un nuovo compito, oppure niente. La parte destra ha 0, 1 o 2 simboli; se c'è, il primo è un terminale; se c'è il secondo, è un non terminale.)

Ogni grammatica regolare è anche context-free, come un intero è anche un numero reale: è un caso particolare. Il contrario è falso. Allo stesso modo una produzione context-free A → δ è context-sensitive con contesto vuoto (α e β vuote): il docente la chiama caso degenere, come una quantità che vale 0 è comunque non negativa. Attenzione (precisazione): con la definizione del libro una produzione A → λ non è context-sensitive, perché lì δ deve essere non vuota.

**Come si classifica una grammatica.** Si guarda prima la parte sinistra di ogni produzione: se è sempre un solo non terminale, la grammatica è context-free. Poi la parte destra: se è sempre λ, un terminale, o un terminale seguito da un non terminale, è regolare. Basta una produzione fuori forma per scendere di livello.

**Definizione.** Un linguaggio è **context-sensitive**, **context-free** o **regolare** se esiste una grammatica di quel tipo che lo genera.

(In parole povere: lo stesso linguaggio può essere generato da molte grammatiche; il suo livello è quello della grammatica **più semplice** che lo genera, cioè il numero di tipo più alto possibile.)

## Esempi

**Esempio 1 (la grammatica dell'Esempio 12.3.4).** σ → bσ, σ → aS, S → bS, S → b. A sinistra c'è sempre un solo non terminale (σ o S): è context-free. A destra: bσ, aS, bS (terminale seguito da non terminale) e b (un terminale): è **regolare**. Il linguaggio (una sola a, finale b) è quindi regolare.

**Esempio 2 (a^{n}b^{n}, context-free e non regolare).** Il linguaggio {a^{n}b^{n} | n ≥ 1}: n a seguite da altrettante b (l'esponente vuol dire «ripetuto n volte», non è una potenza). Vanno bene ab, aabb, aaabbb; non vanno bene aab, abb e nemmeno abab, che ha due a e due b ma non tutte le a prima delle b. Due produzioni:

```
σ → aσb     σ → ab
```

Derivazione di a^{4}b^{4}: σ ⇒ aσb ⇒ aaσbb ⇒ aaaσbbb ⇒ aaaabbbb. La grammatica è context-free (a sinistra solo σ) ma non regolare: aσb ha tre simboli e ab ha come secondo simbolo un terminale. Non solo: **nessuna** grammatica regolare genera questo linguaggio (come per le parentesi del capitolo 46, servirebbe contare senza limite). Il linguaggio è di tipo 2 e non di tipo 3. Se al posto di a e b si mettono ( e ), è il linguaggio delle espressioni ((…)), primo passo verso le parentesi bilanciate.

**Esempio (dalle soluzioni del libro, Esercizio 24).** S → aSa | bSb | a | b | λ genera le stringhe **palindrome** su {a, b} (uguali lette da sinistra e da destra), per esempio S ⇒ aSa ⇒ abSba ⇒ ababa. È context-free ma non regolare: aSa ha tre simboli.

**Esempio 3 (a^{n}b^{n}c^{n}, context-sensitive).** Il linguaggio {a^{n}b^{n}c^{n} | n ≥ 1} ha una grammatica context-sensitive del libro, con una decina di produzioni, che non si può semplificare a context-free. Il docente la mostra solo per controllare che le produzioni sono context-sensitive (alcune valgono solo con un certo vicino, per esempio un non terminale che si trasforma solo se è seguito da un certo simbolo) e non spiega come genera le stringhe. Avverte che è un esempio poco naturale: un programmino che conta le a in una variabile n e poi controlla n b e n c fa lo stesso lavoro molto meglio.

**Esempio 4 (la grammatica degli interi, capitolo 47).** È context-free: ogni produzione ha a sinistra un solo non terminale. Non è regolare: ⟨integer⟩ ::= ⟨signed integer⟩ manda un non terminale in un non terminale, ⟨unsigned integer⟩ ::= ⟨digit⟩ ⟨unsigned integer⟩ comincia con un non terminale. Il docente: «queste sono le tipiche domande d'esame».

## Rendere regolare la grammatica degli interi (svolto a lezione)

Il linguaggio degli interi è però regolare: basta un'altra grammatica. L'idea del docente (che indica come quella del libro) è un non terminale ⟨digits⟩, una lista di cifre **anche vuota**, con 11 casi: le 10 cifre seguite da ⟨digits⟩ e la stringa vuota.

```
<integer>  ::= + <unsigned> | - <unsigned> | 0 <digits> | 1 <digits> | ... | 9 <digits>
<unsigned> ::= 0 <digits> | 1 <digits> | ... | 9 <digits>
<digits>   ::= 0 <digits> | 1 <digits> | ... | 9 <digits> | λ
```

Ogni produzione è della forma A → aB o A → λ: la grammatica è regolare. La prima cifra è obbligatoria (dopo + o − si passa per ⟨unsigned⟩, che ne chiede una), le altre sono facoltative grazie a λ. Le righe ⟨integer⟩ ::= 0 ⟨digits⟩ | … servono per gli interi senza segno (precisazione: a lezione ⟨integer⟩ aveva solo i casi con + e −, e così gli interi senza segno andavano persi). Le due grammatiche generano le stesse stringhe: per esempio quelle di al più 3 caratteri sono 1330 in entrambe. La versione regolare è meno leggibile ma il calcolatore la controlla con meno sforzo, e su miliardi di controlli conta.

Trappola d'esame: per dire che un linguaggio **non** è regolare non basta che **una** grammatica non lo sia: bisogna che non esista alcuna grammatica regolare che lo genera (gli interi lo sono, a^{n}b^{n} no).

Trappola d'esame: una produzione regolare con due simboli a destra deve avere **prima il terminale e poi il non terminale** (aB). Ba, ab e AB non sono ammesse; tre o più simboli neppure.
