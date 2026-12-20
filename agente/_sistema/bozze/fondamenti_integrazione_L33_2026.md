@@ dopo cap17.34
(lezione 2026) Nel 2026 la domanda aperta è descritta così: si fa in 30 minuti e vale **da −1 a 6 punti**; in bianco vale 0, mentre una risposta del tutto priva di senso vale −1. Le regole complete sono nel capitolo 51.
@@ dopo cap49.12
**Che cosa significano i non terminali (lezione 2026).** La traduzione è meccanica e rovescia il punto di vista: lo stato dell'automa parla dei simboli **già letti**, il non terminale parla dei simboli **ancora da generare**. Nell'automa lo stato E vuol dire «finora un numero pari di a»; nella grammatica da E si derivano le stringhe con un numero **dispari** di a, e da O quelle con un numero **pari**. Il simbolo iniziale resta E, come lo stato iniziale, e la grammatica è corretta: all'inizio le a lette sono zero (un numero pari), quindi quelle da generare devono essere dispari. I nomi «pari» e «dispari», però, nella grammatica traggono in inganno.
@@ dopo cap49.30
**Perché il rimpiazzo è lecito (lezione 2026).** Con A → aF e F → λ si fa A ⇒ aF ⇒ a, come con A → a; e non si ottiene altro, perché F è un non terminale **nuovo**: compare solo passando da A → aF e può soltanto sparire. La nuova grammatica è quindi equivalente a quella di partenza.
@@ dopo cap49.48
## Le espressioni regolari (lezione 2026)
**Definizione.** Le **espressioni regolari** sono una scrittura compatta delle grammatiche regolari, usata per cercare parole e nomi di file: ciò che descrivono si controlla con un automa a stati finiti.
(In parole povere: un modello di parola con dei jolly, del tipo «color, con o senza la u».)
I simboli visti:
- `x?`: x compare zero o una volta;
- `x*`: zero o più volte;
- `x+`: una o più volte;
- `x{10}`, `x{7,10}`: esattamente 10 volte, da 7 a 10 volte;
- `.`: un carattere qualunque;
- `(a|e)`: a oppure e; le parentesi raggruppano e non fanno parte della parola;
- `[sz]`: **un solo** carattere tra quelli elencati, s oppure z (precisazione: non è un «o esclusivo» tra espressioni intere, per quelle si usa la barra);
- `^` e `$`: inizio e fine riga;
- `\d`: una cifra; `\.` e `\?`: il punto e il punto interrogativo presi alla lettera.

**Esempi.**
- `colou?r`: color oppure colour.
- `ab*c`: ac, abc, abbc, …; con `ab+c` ac è escluso.
- `.*colou?r.*`: ogni testo che contiene una delle due grafie.
- `seriali[sz]e`: serialise oppure serialize.
- `H(ä|ae?)ndel`: Händel, Handel, Haendel.
- `[+-]?\d+`: un intero con segno facoltativo e almeno una cifra.
- `\d+\.?\d*`: 12, 12., 12.34 sì; la stringa vuota e .5 no.

Il docente le presenta come un primo passo per capire che cos'è un linguaggio e come motivazione per passare agli automi: nel 2025 ha detto che all'esame si parte dalle grammatiche regolari e le espressioni regolari non si chiedono.
