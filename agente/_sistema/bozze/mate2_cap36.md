# 36. Strutture algebriche: semigruppi, monoidi, gruppi

## Strutture algebriche e operazioni

Dopo ℤ_{N} (capitoli 29-32) si cambia punto di vista: invece di studiare un insieme di numeri, si studia l'insieme insieme alle sue operazioni.

**Definizione.** Una **struttura algebrica** è un insieme X con una o più operazioni (X, \*_{1}, \*_{2}, …, \*_{k}), dove ogni \*_{i} è una funzione \*_{i} : X × X → X, (x, y) ↦ x \*_{i} y.

(In parole povere: un insieme in cui si possono «combinare» due elementi qualsiasi e il risultato resta nell'insieme.)

Esempi: (ℤ_{N}, +, ·), (ℤ, +, ·), (ℚ, +, ·), (ℝ, +, ·), (S_{n}, ∘). Da qui in poi si considerano le strutture con una sola operazione, (X, \*).

Il punto che si dimentica più spesso: **X deve essere chiuso rispetto a \***, cioè x, y ∈ X ⟹ x \* y ∈ X. Altrimenti \* non è un'operazione su X e non si può nemmeno parlare di semigruppo, monoide o gruppo. Esempio: (ℤ ∖ {0}, +) non è una struttura algebrica, perché 1 e −1 stanno in ℤ ∖ {0} ma 1 + (−1) = 0 no.

## Semigruppi, monoidi, gruppi

**Definizione.** Una struttura algebrica (X, \*) si dice:

- **semigruppo** se \* è associativa: x \* (y \* z) = (x \* y) \* z per ogni x, y, z ∈ X;
- **monoide** se \* è associativa e esiste un **elemento neutro** e ∈ X con e \* x = x \* e = x per ogni x ∈ X;
- **gruppo** se \* è associativa, esiste l'elemento neutro e, e ogni elemento ha un **inverso**: per ogni x ∈ X esiste y ∈ X con x \* y = y \* x = e.

(In parole povere: un semigruppo è un insieme con una combinazione ordinata; un monoide ha anche un «elemento che non cambia niente»; un gruppo permette anche di «tornare indietro», annullando ogni elemento con il suo inverso.)

Ogni gruppo è un monoide e ogni monoide è un semigruppo: gruppo ⟹ monoide ⟹ semigruppo. Se vale anche x \* y = y \* x per ogni x, y, la struttura si dice **commutativa**; un gruppo commutativo si dice anche **abeliano**.

Per riconoscere la struttura si controllano in ordine: chiusura, associatività, neutro, inversi, e alla fine la commutatività.

## Esempi con i numeri

- (ℕ, +): chiuso, associativo, commutativo, neutro 0; solo 0 ha opposto, quindi è un **monoide commutativo**, non un gruppo.
- (ℕ ∖ {0}, +): chiuso (somma di positivi è positiva), associativo e commutativo, ma senza neutro (0 non c'è): è un **semigruppo commutativo**, non un monoide.
- (ℤ, +): gruppo abeliano (neutro 0, opposto −a).
- (ℤ, ·): monoide commutativo (neutro 1); non è un gruppo, perché solo 1 e −1 hanno inverso moltiplicativo.
- (ℚ, +), (ℝ, +), (ℂ, +): gruppi abeliani.
- (ℚ, ·), (ℝ, ·), (ℂ, ·): monoidi commutativi, non gruppi: 0 non è invertibile.
- Posto ℚ^{×} = ℚ ∖ {0}, ℝ^{×} = ℝ ∖ {0}, ℂ^{×} = ℂ ∖ {0}: sono chiusi rispetto al prodotto e (ℚ^{×}, ·), (ℝ^{×}, ·), (ℂ^{×}, ·) sono gruppi abeliani (l'inverso di x è 1/x).
- (ℤ_{N}, +): gruppo abeliano con N elementi (neutro [0], opposto [−a]; associatività e commutatività ereditate da ℤ, perché la somma è ben definita: capitolo 31).
- (ℤ_{N}, ·): monoide commutativo (neutro [1]), non un gruppo (per N ≥ 2) perché [0] non è invertibile (e, per N non primo, anche altre classi: capitolo 32).
- (ℤ_{N}^{×}, ·): vedi sotto, è un gruppo abeliano.
- (ℤ_{N}^{×}, +): non è una struttura algebrica, perché ℤ_{N}^{×} non è chiuso per la somma ([1] + [−1] = [0] ∉ ℤ_{N}^{×}).

Convenzione di lettura: se si scrive «il gruppo ℤ, ℚ, ℝ, ℂ, ℤ_{N}» l'operazione sottintesa è +; se si scrive «il gruppo ℚ^{×}, ℝ^{×}, ℂ^{×}, ℤ_{N}^{×}» è il prodotto.

La ragione della convenzione: ℤ, ℤ_{N}, ℚ, ℝ, ℂ sono gruppi **solo** con la somma (con il prodotto lo 0 non è invertibile); le versioni ℚ^{×}, ℝ^{×}, ℂ^{×} («senza lo zero») e ℤ_{N}^{×} (i soli elementi invertibili) sono gruppi **solo** con il prodotto (con la somma non sono nemmeno chiuse: 1 + (−1) = 0). Quindi l'operazione si capisce dal simbolo: senza il × in apice è +, con il × in apice è ·. I primi si chiamano **gruppi additivi**, i secondi **gruppi moltiplicativi**.

## Il gruppo (ℤ_{N}^{×}, ·)

**Proposizione.** (ℤ_{N}^{×}, ·) è un gruppo abeliano.

Dimostrazione.

- Chiusura: se MCD(a, N) = 1 e MCD(b, N) = 1, allora MCD(ab, N) = 1 (un primo che divide N e ab divide a o b, per il lemma di Euclide del capitolo 27: contraddizione). Equivalentemente il prodotto di due invertibili è invertibile, con inversa [b]^{−1}[a]^{−1}.
- Il prodotto in ℤ_{N} è associativo e commutativo (capitolo 31), quindi lo è anche su ℤ_{N}^{×}.
- Il neutro [1] sta in ℤ_{N}^{×}.
- Ogni [a] ∈ ℤ_{N}^{×} è invertibile per definizione, e l'inversa [a]^{−1} sta ancora in ℤ_{N}^{×} (è a sua volta invertibile, con inversa [a]). ∎

(In parole povere: moltiplicando fra loro classi che si possono «dividere», si ottiene ancora una classe che si può «dividere».)

**Esempio.** In ℤ_{10}^{×} = {[1], [3], [7], [9]}: [3][7] = [21] = [1], [9][9] = [81] = [1]; quindi [3]^{−1} = [7], [9]^{−1} = [9], [1]^{−1} = [1]. È un gruppo abeliano con 4 elementi (φ(10) = 4).

## Esempi tipo esame: riconoscere la struttura

Gli esami chiedono spesso «(X, \*) è un gruppo?» con un'operazione definita ad hoc. Si segue la lista chiusura, associatività, neutro, inverso. I due esempi seguenti sono aggiunti per esercizio (non sono negli appunti del docente) e si verificano direttamente.

**Esempio.** Su ℤ si definisce a \* b = a + b − 1. Chiusura: ovvia. Associativa: (a \* b) \* c = (a + b − 1) + c − 1 = a + b + c − 2 = a \* (b \* c). Neutro: a \* e = a + e − 1 = a ⟺ e = 1. Inverso di a: a \* y = 1 ⟺ y = 2 − a ∈ ℤ. Commutativa (a + b − 1 = b + a − 1). Quindi (ℤ, \*) è un gruppo abeliano. Prova numerica: 5 \* 7 = 11, e 5 \* (2 − 5) = 5 \* (−3) = 1.

**Esempio.** (ℤ, −) non è un semigruppo: (1 − 2) − 3 = −4, mentre 1 − (2 − 3) = 2. La sottrazione non è associativa.

Gli invertibili e il teorema MCD(a, N) = 1 sono nel capitolo 32. Il monoide delle parole, i monoidi di funzioni, il gruppo simmetrico e le notazioni sono nel capitolo 37; le proprietà generali dei gruppi nel capitolo 38.

Trappola d'esame: tre errori comuni. (1) Dimenticare la chiusura: (ℤ ∖ {0}, +) non è una struttura (1 + (−1) = 0), e nemmeno (ℕ, −), perché 3 − 5 = −2 ∉ ℕ. (2) Confondere neutro e inverso: il neutro è uno solo per tutta la struttura, l'inverso dipende da ogni elemento. (3) Dire «gruppo» per (ℤ, ·) o (ℚ, ·): per essere gruppo serve che ogni elemento sia invertibile, e 0 non lo è.
