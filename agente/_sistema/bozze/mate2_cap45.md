# 45. Omomorfismi di gruppi

Tra due gruppi ci sono moltissime funzioni, ma interessano soprattutto quelle che **rispettano le operazioni**. Gli omomorfismi stanno ai gruppi come le applicazioni lineari stanno agli spazi vettoriali di Algebra lineare: le applicazioni lineari rispettano somma e prodotto per scalare, gli omomorfismi rispettano l'operazione del gruppo.

## Definizione

**Definizione.** Siano (G_{1}, ∗_{1}) e (G_{2}, ∗_{2}) due gruppi. Una funzione f: G_{1} → G_{2} si dice **omomorfismo** se per ogni x, y ∈ G_{1}

f(x ∗_{1} y) = f(x) ∗_{2} f(y).

(In parole povere: è lo stesso operare prima in G_{1} e poi applicare f, oppure applicare prima f e poi operare in G_{2}.)

A sinistra dell'uguale l'operazione è quella di G_{1}, a destra quella di G_{2}: le due operazioni possono essere diverse.

La docente lo disegna come un quadrato che «commuta». Da una coppia (x, y) ∈ G_{1} × G_{1} si arriva in G_{2} per due strade:

- strada alta: prima x ∗_{1} y, poi f, e si ottiene f(x ∗_{1} y);
- strada bassa: prima f su entrambi (la funzione f × f manda (x, y) in (f(x), f(y))), poi ∗_{2}, e si ottiene f(x) ∗_{2} f(y).

f è un omomorfismo quando le due strade danno sempre lo stesso risultato.

## Esempi e controesempi

Per decidere se f è un omomorfismo si prendono due elementi qualsiasi e si confrontano le due strade.

- **f: ℤ → ℤ, f(k) = 3k** (con la somma): f(k_{1} + k_{2}) = 3(k_{1} + k_{2}) = 3k_{1} + 3k_{2} = f(k_{1}) + f(k_{2}). **Sì.** (Dal libro: vale per ogni f(k) = nk; con n = 0 si ottiene l'omomorfismo banale.)
- **L'identità** id: G → G è sempre un omomorfismo.
- **f: ℤ → ℤ, f(k) = k^{2}**: **no**, perché in generale (k_{1} + k_{2})^{2} ≠ k_{1}^{2} + k_{2}^{2}. Per esempio f(1 + 1) = 4, mentre f(1) + f(1) = 2.
- **L'esponenziale f: (ℝ, +) → (ℝ^{×}, ·), f(x) = e^{x}**: f(x + y) = e^{x+y} = e^{x} · e^{y} = f(x) · f(y). **Sì**: trasforma la somma in prodotto.
- **Il logaritmo** log: ℝ^{×}_{>0} → ℝ, dove ℝ^{×}_{>0} = { x ∈ ℝ : x > 0 } è un sottogruppo di (ℝ^{×}, ·). È un omomorfismo perché log(xy) = log(x) + log(y): trasforma il prodotto in somma. Il dominio va scelto così perché il logaritmo è definito solo sui reali positivi.
- **L'inclusione** di un sottogruppo, i: H → G con i(x) = x, è un omomorfismo, perché H ha la stessa operazione di G.
- **La riduzione modulo N**, f: ℤ → ℤ_{N} con f(k) = [k]_{N}: f(h + k) = [h + k]_{N} = [h]_{N} + [k]_{N} = f(h) + f(k) (capitolo 31). **Sì.**
- **La funzione segno** sg: S_{n} → {1, −1}, dove {1, −1} è un sottogruppo di (ℝ^{×}, ·): sg(σ) = 1 se σ è pari, −1 se σ è dispari. È un omomorfismo, cioè sg(σ ∘ τ) = sg(σ) · sg(τ), perché σ ∘ τ è pari quando σ e τ hanno la stessa parità ed è dispari quando hanno parità diversa (capitolo 21). È la regola dei segni: 1 · 1 = 1, (−1) · (−1) = 1, 1 · (−1) = −1.
- **L'omomorfismo banale** f: G_{1} → G_{2} con f(x) = e_{2} (l'elemento neutro di G_{2}) per ogni x ∈ G_{1}.

Altri due esempi utili per non confondersi:

- f(x) = x^{2} **è** un omomorfismo da (ℝ^{×}, ·) in sé, perché (xy)^{2} = x^{2}y^{2}. Su (ℝ, +) invece non lo è, come per ℤ. Conta quale operazione si usa.
- inv(g) = g^{−1} in generale **non** è un omomorfismo, perché (g_{1}g_{2})^{−1} = g_{2}^{−1}g_{1}^{−1} (capitolo 38). Lo è invece se G è abeliano, perché allora g_{2}^{−1}g_{1}^{−1} = g_{1}^{−1}g_{2}^{−1}.

Trappola d'esame: prima di fare i conti, scrivere bene **quale operazione** c'è a sinistra e quale a destra. Nell'esponenziale a sinistra c'è + e a destra c'è ·.

## Proprietà degli omomorfismi

**Proposizione.** Sia f: G_{1} → G_{2} un omomorfismo. Allora:

1. f(e_{1}) = e_{2}: l'elemento neutro va nell'elemento neutro;
2. f(x^{−1}) = f(x)^{−1} per ogni x ∈ G_{1} (a sinistra l'inverso in G_{1}, a destra quello in G_{2});
3. f(x^{n}) = f(x)^{n} per ogni x ∈ G_{1} e ogni n ∈ ℤ;
4. se H ≤ G_{1}, l'immagine f(H) è un sottogruppo di G_{2};
5. se K ≤ G_{2}, la controimmagine f^{−1}(K) è un sottogruppo di G_{1}.

Le proprietà 1-3 seguono direttamente dalla definizione.

(In parole povere: un omomorfismo rispetta tutto quello che riguarda la struttura di gruppo, cioè neutro, inversi, potenze e sottogruppi.)

Un controllo veloce con gli esempi: e^{0} = 1 (il neutro di + va nel neutro di ·), e^{−x} = 1/e^{x} (l'opposto va nell'inverso), e sg(id) = 1.
