# 48. Esercizi svolti dal tutorato: funzioni e conteggi

## Gli esercizi

Sono gli esercizi su funzioni e calcolo combinatorio dei tutorati dei canali A e B. I testi sono riformulati, i conti sono ricontrollati al calcolatore e, dove gli appunti del tutorato sbagliano, c'è la versione corretta con una riga «Attenzione». Gli esercizi uguali a quelli dei capitoli 33, 34 e 46 non sono ripetuti: i sei amici sulle sedie e il fiorista con le rose sono svolti nel capitolo 46 (esercizi 4-6).

## Esercizio 1: la funzione (m, n) ↦ m² − n

**Testo.** f : ℤ × ℤ → ℤ, f(m, n) = m² − n. 1) f è iniettiva? 2) È suriettiva? 3) Calcolare f^{-1}({0}) ∩ A, con A = {(m, n) ∈ ℤ × ℤ : n = 4m}. 4) Calcolare f(S), con S = {(m, n) ∈ ℤ × ℤ : n = 2m − 1}.

Idea: per «non iniettiva» basta un esempio, per «suriettiva» si costruisce la controimmagine di un intero qualsiasi (capitolo 8).

1. **Non iniettiva.** (1, 0) ≠ (−1, 0), ma f(1, 0) = 1 = f(−1, 0). Gli elementi scelti devono essere diversi: con (m, 0) e (−m, 0) serve m ≠ 0.

2. **Suriettiva.** Dato a ∈ ℤ, la coppia (0, −a) dà f(0, −a) = 0 − (−a) = a.

3. f^{-1}({0}) è l'insieme delle coppie con n = m², cioè {(m, m²) : m ∈ ℤ}. Dentro A deve valere anche m² = 4m, cioè m(m − 4) = 0: m = 0 oppure m = 4. Risultato: **{(0, 0), (4, 16)}**.

4. Su S si ha f(m, 2m − 1) = m² − 2m + 1 = (m − 1)². Quando m percorre ℤ, anche m − 1 percorre tutto ℤ, quindi f(S) = {k² : k ∈ ℤ} = **{0, 1, 4, 9, 16, …}**, i quadrati perfetti.

Trappola d'esame: in 3) non si «semplifica» m² = 4m dividendo per m: si perde la soluzione m = 0. Si porta tutto a sinistra e si raccoglie.

## Esercizio 2: quali composizioni si possono fare

**Testo.** f : ℕ → ℤ, g : ℤ → ℤ, h : ℤ → ℕ. Tra g ∘ h, h ∘ f, g ∘ f, g ∘ f ∘ h, g ∘ g ∘ f, f ∘ h ∘ h, quali sono definite? Di queste, dominio e codominio.

Idea: g ∘ f si può fare solo se il codominio di f coincide con il dominio di g (capitolo 9); si controlla da destra, perché la funzione scritta a destra si applica per prima.

- g ∘ h: cod(h) = ℕ, dom(g) = ℤ. **Non definita.**

- h ∘ f: cod(f) = ℤ = dom(h). Definita, **ℕ → ℕ**.

- g ∘ f: cod(f) = ℤ = dom(g). Definita, **ℕ → ℤ**.

- g ∘ f ∘ h: prima h (ℤ → ℕ), poi f (dom ℕ, va bene), poi g (dom ℤ, va bene). Definita, **ℤ → ℤ**.

- g ∘ g ∘ f: ℕ → ℤ → ℤ → ℤ. Definita, **ℕ → ℤ**.

- f ∘ h ∘ h: già h ∘ h non si fa, perché cod(h) = ℕ ≠ ℤ = dom(h). **Non definita.**

Trappola d'esame: ℕ ⊆ ℤ, eppure g ∘ h non è definita: serve l'uguaglianza tra codominio e dominio, non l'inclusione. Si può fare g ∘ h̄, dove h̄ : ℤ → ℤ ha la stessa legge di h ma codominio ℤ; è però un'altra funzione (capitolo 8).

## Esercizio 3: la collezione di monete

**Testo.** Una collezione ha 25 monete d'argento, 170 europee e 415 tonde; ogni moneta ha almeno una delle tre caratteristiche. Ci sono 22 monete d'argento tonde, 152 europee tonde, e le monete europee d'argento sono tutte tonde. Quante monete ci sono?

Idea: inclusione-esclusione con tre insiemi (capitolo 10); il dato «tutte tonde» fa sparire le due quantità che non si conoscono.

Siano A, E, T le monete d'argento, europee, tonde. Ogni moneta sta in almeno uno dei tre, quindi la collezione è A ∪ E ∪ T e

|A ∪ E ∪ T| = |A| + |E| + |T| − |A ∩ E| − |A ∩ T| − |E ∩ T| + |A ∩ E ∩ T|.

|A ∩ E| non è dato. Ma A ∩ E ⊆ T, quindi A ∩ E ∩ T = A ∩ E: i due termini sono uguali, con segni opposti, e si cancellano.

|A ∪ E ∪ T| = 25 + 170 + 415 − 22 − 152 = **436**.

Trappola d'esame: «le europee d'argento sono tutte tonde» non dice che sono zero; dice che A ∩ E sta dentro T. Il loro numero non serve.

## Esercizio 4: lettere e cifre in fila

**Testo.** S = {a, b, c, d, e, f, 1, 2, 3, 4}. Quanti ordinamenti di S 1) iniziano con una lettera e finiscono con una cifra, o viceversa? 2) Iniziano e finiscono con una lettera, oppure iniziano e finiscono con una cifra?

Idea: scelte successive (capitolo 10): prima gli estremi, poi gli 8 simboli rimasti in mezzo, in 8! modi (capitolo 11).

1. Lettera all'inizio e cifra alla fine: 6 · 4 · 8!. Il caso opposto dà lo stesso numero. I due casi sono disgiunti e si sommano: 2 · 6 · 4 · 8! = 48 · 40320 = **1 935 360**.

2. Sono esattamente gli ordinamenti non contati in 1), perché agli estremi c'è o un simbolo per tipo o due dello stesso tipo. Complementare: 10! − 1 935 360 = 3 628 800 − 1 935 360 = **1 693 440**.

Controllo diretto di 2): due lettere agli estremi in 6 · 5 modi, due cifre in 4 · 3 modi, quindi (30 + 12) · 8! = 42 · 40320 = 1 693 440.

Trappola d'esame: nel controllo diretto la seconda lettera si sceglie tra 5, non tra 6: un simbolo usato all'inizio non si ripete alla fine.

## Esercizio 5: due semifinali da otto

**Testo.** 16 atleti si dividono in due semifinali (prima e seconda) da 8. Quante distribuzioni ci sono 1) senza restrizioni; 2) con i 4 atleti migliori divisi 2 e 2; 3) con al più 6 europei per gara, sapendo che gli europei sono 9?

Idea: basta scegliere chi corre la prima semifinale; gli altri 8 vanno nella seconda (capitolo 13).

1. (16 su 8) = **12 870**.

2. Si scelgono i 2 migliori della prima semifinale, (4 su 2) = 6 modi, e 6 degli altri 12, (12 su 6) = 924. Totale 6 · 924 = **5544**.

3. I non europei sono 7. Se la prima gara ha j europei, la seconda ne ha 9 − j; serve j ≤ 6 e 9 − j ≤ 6, cioè j = 3, 4, 5, 6. Per ciascun j: (9 su j) · (7 su 8 − j).

- j = 3: 84 · 21 = 1764; j = 6: 84 · 21 = 1764;

- j = 4: 126 · 35 = 4410; j = 5: 126 · 35 = 4410.

Totale **12 348**. Controllo col complementare: le distribuzioni con 7 o 8 europei in una gara sono 2 · (9 su 7)(7 su 1) + 2 · (9 su 8)(7 su 0) = 504 + 18 = 522, e 12 870 − 522 = 12 348.

Se le due semifinali non si distinguono (contano solo i due gruppi), ogni distribuzione è contata due volte e si divide per 2: 6435, 2772, 6174.

Attenzione: negli appunti del tutorato (16 su 8) è scritto 12970; il valore giusto è 12 870.

## Esercizio 6: ancora gli anagrammi di MATEMATICA

**Testo.** Quanti anagrammi di MATEMATICA 1) iniziano e finiscono con una consonante? 2) Hanno A, E, I in tre posizioni consecutive, in un ordine qualsiasi? (Il numero totale, 151 200, è svolto nel capitolo 34.)

Lettere: A tre volte, M e T due volte, E, I, C una volta. Consonanti: M, M, T, T, C.

**1. Consonanti agli estremi: 33 600.** Si divide secondo la coppia (prima, ultima) e si ordinano le 8 lettere centrali con la formula degli anagrammi (capitolo 11).

- M…M e T…T: al centro restano tre A e due lettere uguali, 8!/(3! 2!) = 3360 ciascuno, 6720 in tutto.

- M…T e T…M: al centro tre A e tutte le altre diverse, 8!/3! = 6720 ciascuno, 13 440 in tutto.

- M…C, C…M, T…C, C…T: al centro tre A e una coppia uguale, 3360 ciascuno, 13 440 in tutto.

Totale 6720 + 13 440 + 13 440 = **33 600**.

**2. A, E, I consecutive: 27 720.** Si incolla una A con E e I in un blocco (3! ordini interni) e si ordinano 8 oggetti, il blocco e A, A, M, M, T, T, C: 3! · 8!/(2! 2! 2!) = 30 240.

Questo conto però prende due volte le parole con quattro lettere consecutive A E I A oppure A I E A: il blocco può essere formato dalle prime tre o dalle ultime tre. Quelle parole si contano incollando le quattro lettere (2 ordini interni) e ordinando 7 oggetti, il blocco e A, M, M, T, T, C: 2 · 7!/(2! 2!) = 2520. Risultato 30 240 − 2520 = **27 720** (confermato contando tutti gli anagrammi al calcolatore).

Attenzione: negli appunti del tutorato il risultato è 30 240, perché le parole con A E I A o A I E A sono contate due volte.

Trappola d'esame: quando nel blocco entra una lettera che compare anche fuori, bisogna chiedersi se la stessa parola si ottiene con due blocchi diversi.

## Esercizio 7: commissioni da due gruppi

**Testo.** 7 studenti del gruppo A e 5 del gruppo B, tutti distinti; commissioni di 4. Quante sono a) in tutto; b) con 2 di A e 2 di B; c) con almeno uno per gruppo; d) contate secondo quanti membri vengono da A? Confrontare d) con a).

- a) (12 su 4) = **495**.

- b) (7 su 2)(5 su 2) = 21 · 10 = **210** (scelte indipendenti, si moltiplicano: capitolo 13).

- c) Complementare: si tolgono le commissioni tutte di A, (7 su 4) = 35, e tutte di B, (5 su 4) = 5. Restano 495 − 35 − 5 = **455**.

- d) Con k membri di A ce ne sono 4 − k di B; i casi k = 0, …, 4 sono disgiunti e si sommano: 5 + 7 · 10 + 21 · 10 + 35 · 5 + 35 = 5 + 70 + 210 + 175 + 35 = **495**, come in a).

L'uguaglianza (7 su 0)(5 su 4) + (7 su 1)(5 su 3) + … + (7 su 4)(5 su 0) = (12 su 4) è un caso di questa identità, che non è ancora nei riassunti:

**Proposizione (identità di Vandermonde).** Per m, n, k naturali: (m su 0)(n su k) + (m su 1)(n su k − 1) + … + (m su k)(n su 0) = (m + n su k).

(In parole povere: per scegliere k persone da due gruppi messi insieme, si conta separatamente quante ne vengono dal primo gruppo e quante dal secondo, e si sommano tutti i casi.)

Attenzione: negli appunti del tutorato la somma è chiamata identità di Stiefel. La formula di Stiefel (capitolo 15) è un'altra: (n su k) = (n − 1 su k − 1) + (n − 1 su k).

Trappola d'esame: in c) non si conta «uno di A, uno di B, gli altri 2 a caso» con 7 · 5 · (10 su 2): le commissioni con più membri per gruppo verrebbero contate più volte. Con «almeno» la strada sicura è il complementare (capitolo 10).
