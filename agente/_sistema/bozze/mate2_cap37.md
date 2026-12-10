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

Si dice «libero» perché la giustapposizione non impone nessuna regola tra le lettere (per esempio non si può scambiare [ab] con [ba]): è l'operazione con meno vincoli possibile che dà un monoide. È anche il primo esempio di struttura **non commutativa**: tutte le strutture viste con i numeri (capitolo 36) erano commutative.

## Monoidi di funzioni e gruppo simmetrico

Sia X un insieme non vuoto e ℱ(X) = { f : X → X } l'insieme di tutte le funzioni da X in sé. Si considera (ℱ(X), ∘).

- ∘ è associativa e ha elemento neutro id_{X};
- se |X| ≥ 2 non è commutativa;
- se |X| ≥ 2 non tutti gli elementi sono invertibili.

Quindi (ℱ(X), ∘) è un **monoide non commutativo** per |X| ≥ 2. Esempio con X = {1, 2}: sia f la funzione costante 1 (f(1) = f(2) = 1) e g lo scambio (g(1) = 2, g(2) = 1). Allora f ∘ g è costantemente 1, mentre g ∘ f è costantemente 2: f ∘ g ≠ g ∘ f. Inoltre f non è biettiva, quindi non ha inversa. Per un X più grande basta far agire f e g come sopra su due elementi fissati e lasciare fisse (o mandare in un punto fisso) le altre immagini. Per |X| = 3 le funzioni sono 3^{3} = 27, di cui solo 3! = 6 sono biettive e quindi invertibili.

In generale, se |X| ≥ 2, ogni funzione costante f_{a} (f_{a}(x) = a per ogni x ∈ X) manda almeno due elementi nello stesso punto: non è iniettiva, quindi non è invertibile. Se invece |X| = 1, l'unica funzione X → X è id_{X}: ℱ(X) = {id_{X}} è commutativo ed è il gruppo banale (vedi sotto).

**Definizione.** Si pone 𝒮(X) = { f ∈ ℱ(X) : f biettiva }. Con la composizione (𝒮(X), ∘) è un gruppo, detto **gruppo simmetrico** su X. Se X = I_{n} = {1, 2, …, n}, si scrive 𝒮(X) = S_{n} (gruppo delle permutazioni su n elementi, capitolo 16).

(In parole povere: tra tutte le funzioni da X in X, le uniche che si possono «disfare» sono le biezioni, e queste formano un gruppo.)

Infatti la composizione di biezioni è una biezione (chiusura), la composizione è associativa, id_{X} è biettiva (neutro) e l'inversa di una biezione è una biezione (capitolo 9).

S_{n} non è commutativo se n ≥ 3. Per esempio in S_{3}, con composizione da destra a sinistra: (1 2) ∘ (1 3) = (1 3 2) mentre (1 3) ∘ (1 2) = (1 2 3), e le due permutazioni sono diverse. Invece S_{1} (solo l'identità) e S_{2} (id e lo scambio) sono commutativi. (Precisazione: il libro scrive che S_{n} è non commutativo per ogni n ≥ 2; gli appunti del docente dicono n ≥ 3, ed è la condizione corretta.)

## Un altro gruppo non commutativo: GL_{n}(ℝ)

**Definizione.** Si indica con GL_{n}(ℝ) l'insieme delle matrici quadrate n × n a coefficienti reali con determinante diverso da 0 (cioè le matrici invertibili), con il prodotto righe per colonne. È un gruppo, detto **gruppo lineare**: il prodotto è chiuso perché det(AB) = det A · det B ≠ 0, il prodotto di matrici è associativo, il neutro è la matrice identica I_{n} (1 sulla diagonale principale, 0 altrove) e ogni A ∈ GL_{n}(ℝ) ha l'inversa A^{−1}, che sta ancora in GL_{n}(ℝ) perché det(A^{−1}) = 1/det A ≠ 0.

(In parole povere: tra le matrici quadrate si tengono solo quelle che si possono «disfare», come per le funzioni si tengono solo le biezioni.)

GL_{n}(ℝ) non è commutativo per n ≥ 2. Esempio in GL_{2}(ℝ): con A = (1 1 ; 0 1) e B = (1 0 ; 1 1) (righe separate da «;», determinante 1 per entrambe) si ha AB = (2 1 ; 1 1) e BA = (1 1 ; 1 2), quindi AB ≠ BA. Per n = 1 le matrici 1 × 1 con determinante non nullo sono i numeri reali non nulli: GL_{1}(ℝ) è ℝ^{×}, commutativo.

## Insieme delle parti con unione e intersezione

**Esercizio** (dagli appunti del docente, testo senza soluzione). Classificare (𝒫(X), ∩) e (𝒫(X), ∪), dove 𝒫(X) è l'insieme delle parti di X.

Svolgimento (anche nel libro, cap. 6, esempio 2). Sono operazioni su 𝒫(X) (intersezione e unione di sottoinsiemi di X sono sottoinsiemi di X, capitolo 2).

- Entrambe sono associative e commutative.
- Elemento neutro: per ∩ è X (A ∩ X = A); per ∪ è ∅ (A ∪ ∅ = A).
- Inversi: in (𝒫(X), ∪) da A ∪ B = ∅ segue A = B = ∅, quindi solo ∅ è invertibile; in (𝒫(X), ∩) da A ∩ B = X segue A = B = X, quindi solo X è invertibile. Se X ≠ ∅ ci sono dunque elementi non invertibili: ogni A ≠ ∅ per ∪ (per esempio X stesso) e ogni A ≠ X per ∩ (per esempio ∅).

Dunque (𝒫(X), ∩) e (𝒫(X), ∪) sono **monoidi commutativi** che non sono gruppi (per X ≠ ∅).

Caso limite X = ∅: 𝒫(∅) = {∅} ha un solo elemento (𝒫(X) non è mai vuoto, perché contiene sempre ∅), e ∅ ∪ ∅ = ∅ ∩ ∅ = ∅. In questo caso entrambe le strutture sono il **gruppo banale**.

## Gruppo banale e notazioni

**Definizione.** Un gruppo G con |G| = 1 si dice **gruppo banale** (ha solo l'elemento neutro).

In generale per un gruppo (G, \*) si usa la **notazione moltiplicativa**: si scrive a \* b = ab, l'inverso di a è a^{−1}, e la potenza k-esima è a^{k} = a \* a \* … \* a (k volte).

Si usano anche le potenze negative: per k ∈ ℕ, a^{−k} = a^{−1} \* a^{−1} \* … \* a^{−1} (k volte), cioè la potenza k-esima dell'inverso.

Per certi gruppi abeliani si usa la **notazione additiva**: si scrive a + b, l'inverso (detto **opposto**) è −a e la potenza k-esima, detta **multiplo**, è ka = a + a + … + a (k volte). Per ℤ^{×}, ℚ^{×}, ℝ^{×} (anche se abeliani) si continua con la notazione moltiplicativa, perché è quella naturale.

In notazione additiva il neutro si scrive 0 e la potenza negativa diventa −ka = (−a) + (−a) + … + (−a) (k volte). La notazione additiva serve per gruppi come (ℤ, +): ℤ ha anche il prodotto, e scrivere ab per indicare a + b creerebbe confusione.

(In parole povere: le due notazioni dicono la stessa cosa. Nel gruppo (ℤ_{N}, +) la «potenza» 5·[3] significa [3] + [3] + [3] + [3] + [3] = [15].)

Trappola d'esame: a^{k} è l'operazione del gruppo applicata k volte, non una moltiplicazione tra numeri: in S_{n} significa comporre la permutazione con sé stessa k volte (capitolo 18), in (ℤ_{N}, +) significa sommare k volte. In notazione additiva il multiplo ka non è un prodotto tra elementi del gruppo (k è un intero, a un elemento).
