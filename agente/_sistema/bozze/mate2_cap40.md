# 40. Sottogruppi, criterio dei sottogruppi e gruppo alterno

## Sottogruppi

Un sottoinsieme di un gruppo non è sempre un sottogruppo: deve usare la stessa operazione e formare, da solo, un gruppo.

**Definizione.** Sia (G, \*) un gruppo e H ⊆ G. Si dice che H è un **sottogruppo** di G, e si scrive H ≤ G, se:

- a) H è chiuso (stabile) rispetto a \*: x, y ∈ H ⟹ x \* y ∈ H;
- b) (H, \*) è un gruppo.

(In parole povere: un sottogruppo è un gruppo più piccolo contenuto in un gruppo più grande, con la stessa operazione. ⊆ è solo l'inclusione tra insiemi; ≤ dice di più.)

Notazioni: H ≰ G vuol dire che H non è un sottogruppo di G; «sottogruppo» si abbrevia spesso in **sgp**.

**Esempi.**

- ℤ ≤ ℚ ≤ ℝ (con la somma).
- ℚ^{×} = ℚ ∖ {0} ⊆ ℚ ma ℚ^{×} non è un sottogruppo di ℚ: le operazioni sono diverse (prodotto contro somma), e rispetto alla somma ℚ^{×} non è nemmeno chiuso (1 + (−1) = 0). Per lo stesso motivo ℤ_{N}^{×} ⊆ ℤ_{N} non è un sottogruppo.
- In (ℤ, +): H = ℕ non è un sottogruppo (b non vale: 1 non ha opposto in ℕ); H = 2ℤ lo è (la somma di pari è pari e (2ℤ, +) è un gruppo); l'insieme dei numeri dispari non lo è (a non vale: 1 + 3 = 4 è pari).
- ℕ è chiuso per la somma e (ℕ, +) è un monoide: è un sottomonoide di ℤ, ma ℕ ≰ ℤ.
- Per ogni gruppo G, {e} e G sono sottogruppi, detti **sottogruppi banali**.
- Se G è il gruppo banale, i due sottogruppi banali coincidono ({e} = G); altrimenti sono diversi.

**Proposizione.** Sia H ≤ G. Allora l'elemento neutro di H coincide con quello di G, e per ogni x ∈ H l'inverso di x in H coincide con l'inverso di x in G.

(In parole povere: dentro il sottogruppo il «niente» e il «contrario» sono gli stessi del gruppo grande.)

(L'enunciato è negli appunti del docente senza dimostrazione; la dimostrazione che segue è standard, non dagli appunti.) Sia e_{H} il neutro di H e e quello di G. In H vale e_{H} \* e_{H} = e_{H}; in G anche e_{H} \* e = e_{H}. Quindi e_{H} \* e_{H} = e_{H} \* e e, per cancellazione in G (capitolo 38), e_{H} = e. Se y è l'inverso di x in H, allora x \* y = e_{H} = e = y \* x, cioè y è un inverso di x anche in G, e per l'unicità dell'inverso è x^{−1}. ∎

## Tre condizioni e criterio rapido

**Proposizione.** Sia G un gruppo e H ⊆ G. Allora H ≤ G se e solo se:

- A) H è chiuso rispetto all'operazione di G;
- B) l'elemento neutro e di G sta in H;
- C) se x ∈ H allora x^{−1} ∈ H.

(In parole povere: per essere un sottogruppo basta che il sottoinsieme contenga il neutro, non esca mai moltiplicando due suoi elementi, e contenga l'inverso di ogni suo elemento. L'associatività non va controllata: si eredita da G.)

Dimostrazione. «⟹»: A vale per definizione; B e C valgono per la proposizione precedente. «⟸»: per A l'operazione \* è un'operazione su H; è associativa su G, quindi lo è su H; e è neutro in G e sta in H per B, quindi è neutro in H; ogni x ∈ H ha inverso in H per C. Dunque (H, \*) è un gruppo. ∎

L'associatività si eredita perché è una proprietà del tipo «per ogni x, y, z ∈ G»: se vale per tutti gli elementi di G, vale in particolare per quelli di qualunque sottoinsieme. Per questo in A, B, C non compare.

**Teorema (criterio dei sottogruppi).** Sia G un gruppo e H ⊆ G. Allora H ≤ G se e solo se: i) H ≠ ∅; ii) per ogni x, y ∈ H si ha x \* y^{−1} ∈ H.

(In parole povere: due condizioni sole: H non è vuoto, e fare «x per l'inverso di y» non fa mai uscire da H.)

(Enunciato dagli appunti del docente; la dimostrazione, che non è negli appunti, è adattata dal libro, cap. 6, prop. 6.10.) Dimostrazione. «⟹»: H contiene il neutro, quindi non è vuoto; se x, y ∈ H, per C l'inverso y^{−1} ∈ H e per A il prodotto x \* y^{−1} ∈ H. «⟸»: per i) esiste h ∈ H; con x = y = h si ottiene h \* h^{−1} = e ∈ H (condizione B). Con x = e e y ∈ H si ottiene e \* y^{−1} = y^{−1} ∈ H (condizione C). Infine, se x, y ∈ H allora y^{−1} ∈ H e x \* (y^{−1})^{−1} = x \* y ∈ H (condizione A). Valgono A, B, C. ∎

Quale usare negli esercizi: il criterio raccoglie in una sola condizione (ii) la chiusura rispetto all'operazione e quella rispetto agli inversi, ma proprio per questo la ii) è spesso più difficile da dimostrare. In pratica conviene di solito verificare separatamente A, B, C: chiusura, neutro, inversi.

Trappola d'esame: il criterio chiede «H ≠ ∅», non solo la chiusura. Il sottoinsieme vuoto soddisfa ii) a vuoto ma non è un sottogruppo (non contiene il neutro). Per un H dato per elenco basta spesso verificare che contiene il neutro e che non è chiuso: per esempio H = {[1], [2]} ⊆ ℤ_{5}^{×} non è un sottogruppo, perché [2][2] = [4] ∉ H.

## Il gruppo alterno A_{n}

**Esempio.** Sia A_{n} ⊆ S_{n} l'insieme delle permutazioni pari. È un sottogruppo, con il criterio:

- i) A_{n} ≠ ∅ perché l'identità (1) è pari;
- ii) siano σ, τ ∈ A_{n}, con σ = c_{1} ⋯ c_{h} e τ = c'_{1} ⋯ c'_{k} prodotti di trasposizioni, h e k pari. L'inversa di una trasposizione è la trasposizione stessa ((a b)^{−1} = (b a) = (a b)), quindi τ^{−1} = c'_{k} ⋯ c'_{1} (stesse trasposizioni in ordine inverso) e στ^{−1} = c_{1} ⋯ c_{h} c'_{k} ⋯ c'_{1} si scrive con h + k scambi, un numero pari. Dunque στ^{−1} ∈ A_{n}.

Perciò A_{n} ≤ S_{n}, e si chiama **sottogruppo alterno**. Per n ≥ 2 ha |A_{n}| = n!/2 elementi (metà delle permutazioni di S_{n} sono pari: fatto dato dagli appunti senza dimostrazione): |A_{3}| = 3, |A_{4}| = 12. Per esempio A_{3} = {(1), (1 2 3), (1 3 2)}.

La stessa conclusione si ottiene con A, B, C: il neutro (1) è pari perché è il prodotto di zero trasposizioni, e se σ = τ_{1} ⋯ τ_{k} con k pari, allora σ^{−1} = τ_{k} ⋯ τ_{1} (ogni trasposizione è inversa di sé stessa) ha ancora k trasposizioni.

Le permutazioni dispari invece **non** formano un sottogruppo di S_{n}: non sono chiuse rispetto alla composizione (il prodotto di due dispari è pari) e non contengono l'identità.

## Tipo esame: il centralizzatore

(Esame 18 gennaio 2024, punto c, in versione generale.) **Testo.** Sia σ ∈ S_{n}. Dimostrare che G = { τ ∈ S_{n} : τσ = στ } è un sottogruppo di S_{n}.

Criterio dei sottogruppi.

- i) (1) ∈ G, perché (1)σ = σ(1); quindi G ≠ ∅ (anche σ ∈ G, perché σσ = σσ).
- ii) Siano τ_{1}, τ_{2} ∈ G. Da τ_{2}σ = στ_{2}, moltiplicando a sinistra e a destra per τ_{2}^{−1}, si ottiene στ_{2}^{−1} = τ_{2}^{−1}σ. Allora (τ_{1}τ_{2}^{−1})σ = τ_{1}(τ_{2}^{−1}σ) = τ_{1}(στ_{2}^{−1}) = (τ_{1}σ)τ_{2}^{−1} = (στ_{1})τ_{2}^{−1} = σ(τ_{1}τ_{2}^{−1}), quindi τ_{1}τ_{2}^{−1} ∈ G.

Dunque G ≤ S_{n}. Tre elementi di G: (1), σ, σ^{2} (le potenze di σ commutano con σ); sono distinti se σ ha periodo almeno 3, come nell'esame (dove σ ha periodo 10).

Trappola d'esame: quando una domanda dice «dimostrare che è un sottogruppo», non basta controllare un paio di elementi: serve il criterio (o A, B, C) con x, y generici. Quando invece dice «dire se è un sottogruppo» e la risposta è no, basta un controesempio concreto (chiusura che fallisce, neutro assente, inverso fuori dall'insieme).
