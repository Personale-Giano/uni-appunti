# 54. Gruppi ciclici e periodo di un elemento

## Il sottogruppo generato da un elemento
Si fissa un elemento x di un gruppo G e si considerano tutte le sue potenze, anche negative: {x^{n} : n ∈ ℤ}.

**Proposizione.** L'insieme {x^{n} : n ∈ ℤ} è un sottogruppo di G.

**Dimostrazione.** Contiene x, quindi non è vuoto. Se y = x^{n} e z = x^{m}, allora y z^{−1} = x^{n}x^{−m} = x^{n−m} è ancora una potenza di x. Si conclude con il criterio dei sottogruppi (capitolo 40). ∎

**Definizione.** Questo sottogruppo si chiama **sottogruppo ciclico generato da x** e si indica con ⟨x⟩. In notazione additiva ⟨x⟩ = {nx : n ∈ ℤ}.

(In parole povere: è tutto quello che si ottiene partendo da x e ripetendo l'operazione, avanti e indietro.)

Esempi:
- in S_{5}, ⟨(1 2 3)⟩ = {(1), (1 2 3), (1 3 2)};
- in (ℤ, +), ⟨3⟩ = 3ℤ;
- in ℤ_{19}^{×}, le potenze di [2] sono in ordine 2, 4, 8, 16, 13, 7, 14, 9, 18, 17, 15, 11, 3, 6, 12, 5, 10, 1: sono tutte le 18 classi invertibili.

## Gruppi ciclici
**Definizione.** Un gruppo G si dice **ciclico** se esiste x ∈ G con ⟨x⟩ = G. Un tale x si dice **generatore** di G.

(In parole povere: un solo elemento, ripetuto, basta a costruire tutto il gruppo.)

- ℤ è ciclico: ℤ = ⟨1⟩ = ⟨−1⟩, e non ha altri generatori.
- ℤ_{N} è ciclico: ℤ_{N} = ⟨[1]⟩, perché [k] = [1] + … + [1].
- ℤ_{19}^{×} è ciclico: [2] è un generatore, e lo è anche [13] = [2]^{5}. Il generatore non è unico.

Trappola d'esame: non tutti i gruppi ℤ_{N}^{×} sono ciclici. In ℤ_{8}^{×} = {[1], [3], [5], [7]} ogni elemento al quadrato dà [1], quindi nessuno genera i 4 elementi.

**Proposizione.** Ogni gruppo ciclico è abeliano.

**Dimostrazione.** Se y = x^{n} e z = x^{m}, allora yz = x^{n+m} = x^{m+n} = zy. ∎

Il viceversa è falso. Tre gruppi non ciclici:
- **S_{n} con n ≥ 3**: non è abeliano, quindi non può essere ciclico;
- **(ℝ, +)**: ⟨x⟩ = {nx : n ∈ ℤ} è numerabile, ℝ non lo è;
- **ℤ × ℤ**, abeliano: i multipli n(a, b) = (na, nb) sono punti allineati con l'origine (se (a, b) ≠ (0, 0)), e non riempiono tutto il reticolo.

## I generatori di ℤ_{N}
In ℤ_{6} si ha ⟨[0]⟩ = {[0]}, ⟨[2]⟩ = ⟨[4]⟩ = {[0], [2], [4]}, ⟨[3]⟩ = {[0], [3]}, mentre ⟨[1]⟩ = ⟨[5]⟩ = ℤ_{6}. I generatori sono [1] e [5].

**Teorema (generatori di ℤ_{N}).** I generatori di (ℤ_{N}, +) sono esattamente le classi di ℤ_{N}^{×}, cioè le [a] con MCD(a, N) = 1.

**Dimostrazione.** Poiché [1] genera tutto, [a] è un generatore ⟺ [1] ∈ ⟨[a]⟩ ⟺ esiste n ∈ ℤ con n[a] = [1] ⟺ [n][a] = [1] ⟺ [a] è invertibile. ∎

Quindi ℤ_{N} ha **φ(N)** generatori (capitolo 35).

## Il periodo di un elemento
**Definizione.** Il **periodo** (o ordine) di x ∈ G è per(x) = |⟨x⟩|, il numero di elementi del sottogruppo generato da x. Può essere finito o infinito.

(In parole povere: quanti elementi diversi si vedono ripetendo x, prima di ricominciare il giro.)

**Proposizione.** Se esiste k > 0 con x^{k} = e, sia d il minimo. Allora ⟨x⟩ = {e, x, x^{2}, …, x^{d−1}}, per(x) = d, e x^{k} = e se e solo se d | k. Se un tale k non esiste, le potenze di x sono tutte distinte e per(x) = ∞.

**Dimostrazione.** Si divide n per d: n = qd + r con 0 ≤ r < d, e x^{n} = (x^{d})^{q}x^{r} = x^{r}. Le potenze e, …, x^{d−1} sono distinte: x^{i} = x^{j} con 0 ≤ i < j < d darebbe x^{j−i} = e con 0 < j − i < d. Infine x^{r}, con 0 ≤ r < d, è il neutro se e solo se r = 0: quindi x^{n} = e se e solo se d | n. Nel secondo caso, x^{i} = x^{j} con i < j darebbe x^{j−i} = e, escluso. ∎

È la stessa nozione di periodo delle permutazioni (capitolo 18). Esempi:
- l'elemento neutro è l'unico di periodo 1;
- in ℤ, per(2) = ∞, e lo stesso per ogni n ≠ 0;
- in ℤ_{6}: per([1]) = per([5]) = 6, per([2]) = per([4]) = 3, per([3]) = 2;
- in ℤ_{19}^{×}, per([2]) = 18; in ℤ_{11}^{×}, ⟨[4]⟩ = {1, 4, 5, 9, 3}, quindi per([4]) = 5;
- in (ℝ^{×}, ·), per(−1) = 2: un gruppo infinito può avere elementi di periodo finito.

## Periodo e ordine del gruppo
**Teorema (periodo in un gruppo finito).** Se G è finito con |G| = n, il periodo d di ogni x ∈ G divide n, e x^{n} = e.

**Dimostrazione.** ⟨x⟩ è un sottogruppo con d elementi, quindi d | n per Lagrange (capitolo 43). Scrivendo n = dk si ha x^{n} = (x^{d})^{k} = e. ∎

Negli esercizi: in un gruppo di 12 elementi il periodo può essere solo 1, 2, 3, 4, 6 o 12. Se si sa che x^{m} = e, il periodo divide m, quindi divide MCD(m, n).

**Proposizione.** Se |G| = p con p primo, allora G è ciclico, ogni x ≠ e è un generatore e G è abeliano.

**Dimostrazione.** Per x ≠ e, |⟨x⟩| divide p ed è diverso da 1, quindi è p: ⟨x⟩ = G. ∎

**Proposizione (periodo di una potenza).** Se per(x) = d, allora per(x^{k}) = d / MCD(d, k).

**Dimostrazione.** Sia m = MCD(d, k). (x^{k})^{t} = e ⟺ d | kt ⟺ (d/m) | (k/m)t ⟺ (d/m) | t, perché d/m e k/m sono coprimi (capitolo 27). Il minimo t > 0 è d/m. ∎

Di conseguenza, se G = ⟨x⟩ ha n elementi, x^{k} è un generatore se e solo se MCD(n, k) = 1: i generatori sono φ(n). Esempio: con n = 10 i generatori sono x, x^{3}, x^{7}, x^{9}; il periodo di x^{4} è 10/2 = 5.

## Classificazione dei gruppi ciclici
**Teorema (classificazione).** Sia G un gruppo ciclico. Se è infinito, G ≅ ℤ. Se ha N elementi, G ≅ ℤ_{N}.

(In parole povere: di gruppi ciclici ce n'è uno solo per ogni grandezza, e sono i soliti ℤ e ℤ_{N}.)

**Dimostrazione.** Sia G = ⟨x⟩.
- **Infinito.** f: ℤ → G, n ↦ x^{n}, è un omomorfismo perché x^{n+m} = x^{n}x^{m}, ed è suriettivo. È iniettivo perché le potenze di x sono tutte distinte.
- **Con N elementi.** Qui per(x) = N. Si pone g: ℤ_{N} → G, [m] ↦ x^{m}. È ben definita e iniettiva insieme, perché x^{m} = x^{m'} ⟺ N | m − m' ⟺ [m] = [m']. È suriettiva perché i due insiemi hanno N elementi, ed è un omomorfismo per la legge delle potenze. ∎

Esempio: ℤ_{19}^{×} è ciclico con 18 elementi, quindi ℤ_{19}^{×} ≅ ℤ_{18}. Un isomorfismo è [n]_{18} ↦ [2]_{19}^{n}: 0 ↦ 1, 1 ↦ 2, 2 ↦ 4, 3 ↦ 8, 4 ↦ 16, 5 ↦ 13.

Trappola d'esame: l'isomorfismo porta la **somma** di ℤ_{18} nel **prodotto** di ℤ_{19}^{×}, e l'esponente si legge modulo 18, non modulo 19.

## Omomorfismi da un gruppo ciclico
**Proposizione.** Un omomorfismo f: ⟨x⟩ → H è determinato dal solo valore h = f(x), perché f(x^{k}) = h^{k}. Se per(x) = ∞, ogni h ∈ H va bene. Se per(x) = N, il valore h è ammesso se e solo se h^{N} = e_{H}.

(In parole povere: basta dire dove va il generatore. Se il periodo è finito, però, non lo si può mandare dove si vuole.)

**Dimostrazione.** La formula segue dalle proprietà degli omomorfismi (capitolo 53). Se f esiste, h^{N} = f(x^{N}) = f(e) = e_{H}. Viceversa, se h^{N} = e_{H}, la formula x^{k} ↦ h^{k} è ben definita, cioè non dipende dall'esponente scelto per scrivere l'elemento (esponenti che differiscono di un multiplo di N danno lo stesso h^{k}), ed è un omomorfismo. ∎

Esempio: da ℤ_{4} a ℤ l'unico omomorfismo è quello nullo, perché 4h = 0 in ℤ forza h = 0. Da ℤ_{4} a ℤ_{6} si può mandare [1] in [0] o in [3], che sono le classi con 4h = [0].
