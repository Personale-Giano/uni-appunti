# 37. Monoide delle parole, monoidi di funzioni, gruppo simmetrico e notazioni

## Il monoide delle parole

**Definizione.** Sia A un insieme non vuoto, detto **alfabeto**, e sia 𝒫_{A} l'insieme delle stringhe finite di lettere di A, compresa la **parola vuota** [ ]: 𝒫_{A} = { [a_{1} … a_{k}] : k ∈ ℕ, a_{i} ∈ A }. Su 𝒫_{A} la **giustapposizione** (o concatenazione) è l'operazione [a_{1} … a_{k}] \* [b_{1} … b_{n}] = [a_{1} … a_{k} b_{1} … b_{n}].

(In parole povere: si scrivono due parole una dietro l'altra, senza spazi. Con A = {a, b}: [ab] \* [ba] = [abba].)

Si verifica che:

- \* è associativa (incollare tre parole dà la stessa parola comunque si raggruppi);
- la parola vuota [ ] è l'elemento neutro;
- se A ha almeno due lettere (precisazione: gli appunti scrivono |A| ≥ 1, ma serve |A| ≥ 2), \* non è commutativa: [a] \* [b] = [ab] ≠ [ba] = [b] \* [a] (con una sola lettera si ottiene un monoide commutativo, simile a (ℕ, +): [a^{k}] \* [a^{n}] = [a^{k+n}]);
- non è un gruppo: giustapponendo due parole non entrambe vuote la lunghezza aumenta, e non si ottiene mai la parola vuota; quindi solo [ ] ha inverso.

Dunque (𝒫_{A}, \*) è un **monoide** (in generale non commutativo) detto **monoide delle parole** (o monoide libero) sull'alfabeto A.

## Monoidi di funzioni e gruppo simmetrico

Sia X un insieme non vuoto e ℱ(X) = { f : X → X } l'insieme di tutte le funzioni da X in sé. Si considera (ℱ(X), ∘).

- ∘ è associativa e ha elemento neutro id_{X};
- se |X| ≥ 2 non è commutativa;
- se |X| ≥ 2 non tutti gli elementi sono invertibili.

Quindi (ℱ(X), ∘) è un **monoide non commutativo** per |X| ≥ 2. Esempio con X = {1, 2}: sia f la funzione costante 1 (f(1) = f(2) = 1) e g lo scambio (g(1) = 2, g(2) = 1). Allora f ∘ g è costantemente 1, mentre g ∘ f è costantemente 2: f ∘ g ≠ g ∘ f. Inoltre f non è biettiva, quindi non ha inversa. Per un X più grande basta far agire f e g come sopra su due elementi fissati e lasciare fisse (o mandare in un punto fisso) le altre immagini. Per |X| = 3 le funzioni sono 3^{3} = 27, di cui solo 3! = 6 sono biettive e quindi invertibili.

**Definizione.** Si pone 𝒮(X) = { f ∈ ℱ(X) : f biettiva }. Con la composizione (𝒮(X), ∘) è un gruppo, detto **gruppo simmetrico** su X. Se X = I_{n} = {1, 2, …, n}, si scrive 𝒮(X) = S_{n} (gruppo delle permutazioni su n elementi, capitolo 16).

(In parole povere: tra tutte le funzioni da X in X, le uniche che si possono «disfare» sono le biezioni, e queste formano un gruppo.)

Infatti la composizione di biezioni è una biezione (chiusura), la composizione è associativa, id_{X} è biettiva (neutro) e l'inversa di una biezione è una biezione (capitolo 9).

S_{n} non è commutativo se n ≥ 3. Per esempio in S_{3}, con composizione da destra a sinistra: (1 2) ∘ (1 3) = (1 3 2) mentre (1 3) ∘ (1 2) = (1 2 3), e le due permutazioni sono diverse. Invece S_{1} (solo l'identità) e S_{2} (id e lo scambio) sono commutativi. (Precisazione: il libro scrive che S_{n} è non commutativo per ogni n ≥ 2; gli appunti del docente dicono n ≥ 3, ed è la condizione corretta.)

## Insieme delle parti con unione e intersezione

**Esercizio** (dagli appunti del docente, testo senza soluzione). Classificare (𝒫(X), ∩) e (𝒫(X), ∪), dove 𝒫(X) è l'insieme delle parti di X.

Svolgimento (anche nel libro, cap. 6, esempio 2). Sono operazioni su 𝒫(X) (intersezione e unione di sottoinsiemi di X sono sottoinsiemi di X, capitolo 2).

- Entrambe sono associative e commutative.
- Elemento neutro: per ∩ è X (A ∩ X = A); per ∪ è ∅ (A ∪ ∅ = A).
- Inversi: in (𝒫(X), ∪) da A ∪ B = ∅ segue A = B = ∅, quindi solo ∅ è invertibile; in (𝒫(X), ∩) da A ∩ B = X segue A = B = X, quindi solo X è invertibile. Se X ≠ ∅ ci sono dunque elementi non invertibili: ogni A ≠ ∅ per ∪ (per esempio X stesso) e ogni A ≠ X per ∩ (per esempio ∅).

Dunque (𝒫(X), ∩) e (𝒫(X), ∪) sono **monoidi commutativi** che non sono gruppi (per X ≠ ∅).

## Gruppo banale e notazioni

**Definizione.** Un gruppo G con |G| = 1 si dice **gruppo banale** (ha solo l'elemento neutro).

In generale per un gruppo (G, \*) si usa la **notazione moltiplicativa**: si scrive a \* b = ab, l'inverso di a è a^{−1}, e la potenza k-esima è a^{k} = a \* a \* … \* a (k volte).

Per certi gruppi abeliani si usa la **notazione additiva**: si scrive a + b, l'inverso (detto **opposto**) è −a e la potenza k-esima, detta **multiplo**, è ka = a + a + … + a (k volte). Per ℤ^{×}, ℚ^{×}, ℝ^{×} (anche se abeliani) si continua con la notazione moltiplicativa, perché è quella naturale.

(In parole povere: le due notazioni dicono la stessa cosa. Nel gruppo (ℤ_{N}, +) la «potenza» 5·[3] significa [3] + [3] + [3] + [3] + [3] = [15].)

Trappola d'esame: a^{k} è l'operazione del gruppo applicata k volte, non una moltiplicazione tra numeri: in S_{n} significa comporre la permutazione con sé stessa k volte (capitolo 18), in (ℤ_{N}, +) significa sommare k volte. In notazione additiva il multiplo ka non è un prodotto tra elementi del gruppo (k è un intero, a un elemento).
