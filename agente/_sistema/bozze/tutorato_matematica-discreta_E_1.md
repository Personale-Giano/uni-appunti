# 52. Esercizi svolti dal tutorato: omomorfismi, nucleo, gruppi ciclici e isomorfismi

## Gli esercizi

Sono gli esercizi del quarto incontro di un altro gruppo di tutorato (lo stesso del capitolo 46), sui gruppi. Usano il gruppo prodotto (capitolo 39), gli esercizi «è un gruppo?» (capitolo 42) e gli omomorfismi (capitolo 45). Servono anche argomenti che **non sono ancora nei riassunti**: nucleo e immagine, isomorfismi, gruppi ciclici, ordine di un elemento. Dove servono, sono enunciati in breve. I conti sono ricontrollati al calcolatore.

## Esercizio 1: un omomorfismo da ℤ a ℤ_{12} × ℤ_{20}

**Testo.** Sia f: ℤ → ℤ_{12} × ℤ_{20}, f(n) = ([3n]_{12}, [5n]_{20}). a) Dimostrare che f è un omomorfismo. b) Determinare nucleo e immagine. c) Determinare la controimmagine di ([6]_{12}, [10]_{20}) e di ([6]_{12}, [6]_{20}).

In ℤ c'è la somma; in ℤ_{12} × ℤ_{20} la somma componente per componente (capitolo 39), con neutro ([0]_{12}, [0]_{20}).

a) Idea: si confrontano le due strade del capitolo 45, usando [x + y] = [x] + [y] (capitolo 31).

f(n + m) = ([3n + 3m]_{12}, [5n + 5m]_{20}) = ([3n]_{12} + [3m]_{12}, [5n]_{20} + [5m]_{20}) = ([3n]_{12}, [5n]_{20}) + ([3m]_{12}, [5m]_{20}) = f(n) + f(m).

b) Nucleo e immagine non sono ancora nei riassunti.

**Definizione (nucleo e immagine).** Sia f: G_{1} → G_{2} un omomorfismo. Il **nucleo** è Ker f = { x ∈ G_{1} : f(x) = e_{2} }; l'**immagine** è Im f = { f(x) : x ∈ G_{1} }.

(In parole povere: il nucleo sono gli elementi che f «schiaccia» sul neutro; l'immagine sono i valori che f prende davvero.)

Sono sottogruppi di G_{1} e di G_{2} (proprietà 4 e 5 del capitolo 45, con H = G_{1} e K = {e_{2}}). Un omomorfismo è iniettivo se e solo se Ker f = {e_{1}}.

Nucleo: f(n) = ([0]_{12}, [0]_{20}) vuol dire 3n ≡ 0 (mod 12) e 5n ≡ 0 (mod 20).

- 12 | 3n ⟺ 3n = 12k ⟺ n = 4k ⟺ 4 | n;
- 20 | 5n ⟺ 5n = 20k ⟺ n = 4k ⟺ 4 | n.

Quindi **Ker f = 4ℤ = { n ∈ ℤ : n ≡ 0 (mod 4) }**. In particolare f non è iniettiva.

Immagine: si scrive n = 4k + t con 0 ≤ t ≤ 3 (divisione euclidea). Allora [3n]_{12} = [12k + 3t]_{12} = [3t]_{12} e [5n]_{20} = [20k + 5t]_{20} = [5t]_{20}: f(n) dipende solo da t. Con t = 0, 1, 2, 3:

**Im f = { ([0], [0]), ([3], [5]), ([6], [10]), ([9], [15]) }**,

4 elementi sui 240 di ℤ_{12} × ℤ_{20}: f non è suriettiva.

c) Si risolvono le due congruenze e si mettono insieme.

- ([6]_{12}, [10]_{20}): 3n ≡ 6 (mod 12) ⟺ 12 | 3n − 6 ⟺ 4 | n − 2, cioè n ≡ 2 (mod 4); 5n ≡ 10 (mod 20) ⟺ 4 | n − 2, la stessa condizione. **f^{−1} = { 2 + 4k : k ∈ ℤ }**.
- ([6]_{12}, [6]_{20}): la prima dà n = 2 + 4k; nella seconda 5(2 + 4k) = 10 + 20k ≡ 10 (mod 20), e 10 ≢ 6. **f^{−1} = ∅**. Si vede anche subito: 5n è multiplo di 5, e 5n − 6 non può essere multiplo di 20 (sarebbe multiplo di 5, quindi 5 | 6).

Il primo risultato era prevedibile: ([6], [10]) = f(2) sta nell'immagine (t = 2), e la controimmagine è 2 + Ker f. Il secondo elemento non sta nell'immagine, quindi la controimmagine è vuota.

Trappola d'esame: da 3n ≡ 6 (mod 12) non si ottiene n ≡ 2 (mod 12): dividendo per 3 si divide anche il modulo (capitolo 51, esercizio 3).

## Esercizio 2: quali coppie di gruppi sono isomorfe

**Testo.** Quali coppie sono formate da gruppi isomorfi (tutti con la somma)? a) ℤ_{20} e ℤ_{4} × ℤ_{5}; b) ℤ_{7} e ℤ_{4} × ℤ_{3}; c) ℤ_{12} e ℤ_{2} × ℤ_{6}; d) ℤ_{12} e ℤ_{3} × ℤ_{4}.

Isomorfismi e gruppi ciclici non sono ancora nei riassunti.

**Definizione (isomorfismo).** Un omomorfismo f: G_{1} → G_{2} biiettivo si dice **isomorfismo**; G_{1} e G_{2} si dicono **isomorfi**, G_{1} ≅ G_{2}. Un omomorfismo iniettivo si dice **monomorfismo**, uno suriettivo **epimorfismo**.

(In parole povere: due gruppi isomorfi sono lo stesso gruppo con gli elementi chiamati in un altro modo: la biiezione traduce anche le operazioni.)

**Definizione (gruppo ciclico).** Un gruppo G è **ciclico** se esiste g ∈ G tale che ogni elemento di G è una potenza g^{k}, k ∈ ℤ (in notazione additiva, un multiplo kg). Si scrive G = ⟨g⟩ e g si dice **generatore**.

(In parole povere: partendo da un solo elemento e ripetendo l'operazione (e il suo inverso) si ottiene tutto il gruppo.)

Un gruppo ciclico è abeliano, perché g^{a} g^{b} = g^{a+b} = g^{b} g^{a}. ℤ_{n} è ciclico con generatore [1]: [1] + [1] + … + [1] (k volte) = [k]. Più in generale [a] genera ℤ_{n} se e solo se MCD(a, n) = 1.

Il risultato che si usa è questo.

**Proposizione.** ℤ_{n} × ℤ_{m} ≅ ℤ_{nm} se e solo se MCD(n, m) = 1.

(In parole povere: il prodotto di due ℤ è ancora un ℤ solo quando i due moduli sono coprimi.)

Perché è vera, in breve:

- Se MCD(n, m) = 1, la funzione [k]_{nm} ↦ ([k]_{n}, [k]_{m}) del capitolo 35 è biiettiva e rispetta la somma (come il prodotto): è un isomorfismo.
- Se d = MCD(n, m) > 1, sia L = nm/d, multiplo sia di n sia di m e minore di nm. Per ogni (a, b) ∈ ℤ_{n} × ℤ_{m} si ha L · (a, b) = ([La]_{n}, [Lb]_{m}) = (0, 0). In ℤ_{nm} invece L · [1] = [L] ≠ [0]. Se f: ℤ_{nm} → ℤ_{n} × ℤ_{m} fosse un isomorfismo, f([L]) = L · f([1]) = (0, 0) = f([0]) con [L] ≠ [0], contro l'iniettività.

Risposte:

- a) MCD(4, 5) = 1: **sì**, ℤ_{20} ≅ ℤ_{4} × ℤ_{5}.
- b) **No**, ma per un motivo più semplice: ℤ_{7} ha 7 elementi e ℤ_{4} × ℤ_{3} ne ha 12. Non c'è nemmeno una biiezione. (ℤ_{4} × ℤ_{3} è isomorfo a ℤ_{12}, non a ℤ_{7}.)
- c) MCD(2, 6) = 2: **no**. Concretamente, 6 · (a, b) = (0, 0) per ogni (a, b) ∈ ℤ_{2} × ℤ_{6}, mentre in ℤ_{12} si ha 6 · [1] = [6] ≠ [0].
- d) MCD(3, 4) = 1: **sì**, ℤ_{12} ≅ ℤ_{3} × ℤ_{4}.

Trappola d'esame: in c) ℤ_{12} e ℤ_{2} × ℤ_{6} hanno lo stesso numero di elementi e sono entrambi abeliani, ma non sono isomorfi. Contare gli elementi serve solo a escludere (come in b), non a concludere.

Attenzione: negli appunti del tutorato la risposta b) è data come conseguenza della proposizione; ma la proposizione confronta ℤ_{n} × ℤ_{m} con ℤ_{nm}, e qui 7 ≠ 4 · 3. Il motivo giusto è il numero di elementi.

## Esercizio 3: il gruppo ℝ^{×} × ℝ con (a, b) * (c, d) = (ac, ad + b)

**Testo.** In G = ℝ^{×} × ℝ (prima coordinata reale non nulla) si definisce (a, b) * (c, d) = (ac, ad + b). a) Calcolare ((1, 0) * (1/2, −3)) * (2, 6). b) Dimostrare che (G, *) è un gruppo non abeliano.

È la stessa operazione dell'esercizio d'esame su ℤ_{5}^{×} × ℤ_{5} (capitolo 42), ma sui reali; lì era dato che fosse un gruppo, qui va dimostrato con il metodo del capitolo 42.

a) (1, 0) * (1/2, −3) = (1/2, 1 · (−3) + 0) = (1/2, −3); poi (1/2, −3) * (2, 6) = (1, (1/2) · 6 − 3) = **(1, 0)**. Si scoprirà in b) che (1, 0) è il neutro: il primo prodotto non cambia nulla, e (1/2, −3) e (2, 6) sono uno l'inverso dell'altro.

b) Le quattro condizioni di gruppo, poi la non commutatività.

- Chiusura: se a ≠ 0 e c ≠ 0, allora ac ≠ 0, e ad + b ∈ ℝ. Quindi (ac, ad + b) ∈ ℝ^{×} × ℝ.
- Associatività: ((a, b) * (c, d)) * (e, f) = (ac, ad + b) * (e, f) = (ace, acf + ad + b); (a, b) * ((c, d) * (e, f)) = (a, b) * (ce, cf + d) = (ace, a(cf + d) + b) = (ace, acf + ad + b). Sono uguali.
- Neutro (1, 0): (a, b) * (1, 0) = (a, a · 0 + b) = (a, b) e (1, 0) * (a, b) = (a, 1 · b + 0) = (a, b).
- Inverso: da (a, b) * (c, d) = (ac, ad + b) = (1, 0) si ricava c = 1/a e d = −b/a, che esistono perché a ≠ 0. Controllo nell'altro ordine: (1/a, −b/a) * (a, b) = (1, b/a − b/a) = (1, 0). Quindi (a, b)^{−1} = (1/a, −b/a).
- Non abeliano: basta una coppia che non commuta. (2, 0) * (1, 1) = (2, 2 · 1 + 0) = (2, 2), mentre (1, 1) * (2, 0) = (2, 1 · 0 + 1) = (2, 1).

Dunque (G, *) è un **gruppo non abeliano**.

Trappola d'esame: la chiusura qui dipende da a ≠ 0: in ℝ × ℝ la coppia (0, b) non ha inverso (servirebbe 0 · c = 1). Per lo stesso motivo il controesempio alla commutatività va scelto con prime coordinate diverse da 0.

Attenzione: negli appunti del tutorato la chiusura è scritta «∈ ℝ × ℝ» (va ℝ^{×} × ℝ, con il motivo ac ≠ 0) e il controesempio usa (0, b) e (0, 0), che non stanno in G. Il controesempio corretto è quello sopra.

## Esercizio 4: g^{7} = g^{−5}, quanti elementi ha ⟨g⟩?

**Testo.** Sia G un gruppo e g ∈ G con g^{7} = g^{−5}. Solo uno di questi valori è possibile per |⟨g⟩|: 3, 15, 7, 18, 24. Quale?

L'ordine di un elemento non è ancora nei riassunti; è il periodo del capitolo 51 (esercizio 6), in un gruppo qualsiasi.

**Definizione (ordine di un elemento).** Sia g ∈ G. Se esiste m > 0 con g^{m} = e, il minimo di questi m si dice **ordine** (o periodo) di g. ⟨g⟩ = { g^{k} : k ∈ ℤ } è il **sottogruppo generato** da g.

(In parole povere: l'ordine è dopo quanti passi g torna al neutro, come il periodo di una permutazione nel capitolo 18.)

Due fatti, se g ha ordine m:

- g^{k} = e se e solo se m | k. Infatti, diviso k = qm + r con 0 ≤ r < m, g^{k} = (g^{m})^{q} g^{r} = g^{r}, e g^{r} = e con r < m forza r = 0.
- |⟨g⟩| = m: le potenze e, g, …, g^{m−1} sono distinte, e dopo si ripetono.

Idea: da g^{7} = g^{−5} si ricava una potenza di g uguale a e.

Moltiplicando per g^{5}: g^{12} = g^{−5} g^{5} = e. Quindi l'ordine di g divide 12, e |⟨g⟩| ∈ {1, 2, 3, 4, 6, 12}. Tra 3, 15, 7, 18, 24 solo **3** divide 12. Esiste davvero: in ℤ_{3} con g = [1] la condizione 7 · [1] = −5 · [1] vale, perché 7 − (−5) = 12 ≡ 0 (mod 3).

Trappola d'esame: 24 è multiplo di 12, ma non va: se l'ordine fosse 24, g^{12} non sarebbe e. Conta che l'ordine **divida** 12, non il contrario.
