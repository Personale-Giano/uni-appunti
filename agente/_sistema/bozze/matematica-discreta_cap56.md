# 56. Quando un prodotto di gruppi è ciclico

## La domanda
Se G_{1} e G_{2} sono ciclici, il prodotto diretto G_{1} × G_{2} (capitolo 39) non è sempre ciclico. Per esempio in ℤ_{2} × ℤ_{2} ogni elemento ha periodo 1 o 2, mentre il gruppo ha 4 elementi: nessuno lo genera.

Per la classificazione (capitolo 54) un gruppo ciclico è isomorfo a ℤ oppure a ℤ_{N}, quindi restano tre casi: ℤ × ℤ, ℤ × ℤ_{N} e ℤ_{N} × ℤ_{M}.

## Il periodo in un prodotto
**Proposizione.** In G_{1} × G_{2}, se a e b hanno periodo finito, allora per((a, b)) = mcm(per(a), per(b)).

(In parole povere: la coppia torna al neutro solo quando ci tornano entrambe le componenti, insieme.)

**Dimostrazione.** (a, b)^{t} = (a^{t}, b^{t}) è il neutro ⟺ per(a) | t e per(b) | t (capitolo 54) ⟺ mcm(per(a), per(b)) | t. ∎

Esempio: in ℤ_{4} × ℤ_{6} l'elemento ([1], [1]) ha periodo mcm(4, 6) = 12.

## I due casi infiniti
**ℤ × ℤ non è ciclico**: i multipli di una coppia stanno su una sola retta per l'origine (capitolo 54).

**ℤ × ℤ_{N} non è ciclico se N ≥ 2.** Se lo fosse, essendo infinito sarebbe isomorfo a ℤ. Ma la coppia (0, [1]) è un elemento non neutro di periodo finito N, e in ℤ l'unico elemento di periodo finito è 0.

## Il caso finito
**Teorema (ciclicità di ℤ_{N} × ℤ_{M}).** ℤ_{N} × ℤ_{M} è ciclico se e solo se MCD(N, M) = 1. In questo caso ℤ_{N} × ℤ_{M} ≅ ℤ_{NM}.

**Dimostrazione.**

«⟹», per contrapposizione. Se N e M non sono coprimi, sia m = mcm(N, M): allora m < NM. Per ogni coppia si ha m([a], [b]) = ([ma], [mb]) = ([0], [0]), perché m è multiplo sia di N sia di M. Quindi ogni elemento ha periodo al più m < NM = |ℤ_{N} × ℤ_{M}|, e nessuno genera il gruppo.

«⟸». Sia MCD(N, M) = 1 e θ: ℤ_{NM} → ℤ_{N} × ℤ_{M}, [a]_{NM} ↦ ([a]_{N}, [a]_{M}).
- È ben definita, perché N e M dividono NM (capitolo 53).
- È un omomorfismo, componente per componente.
- È iniettiva: se a ≡ 0 modulo N e modulo M, allora NM | a, perché N e M sono coprimi.
- È suriettiva, perché i due insiemi hanno NM elementi.

Dunque θ è un isomorfismo, e ℤ_{N} × ℤ_{M} è ciclico come ℤ_{NM}. ∎

Un generatore è θ([1]) = ([1], [1]).

Esempi: ℤ_{3} × ℤ_{5} ≅ ℤ_{15} è ciclico; ℤ_{2} × ℤ_{6} non è ciclico, perché MCD(2, 6) = 2 e 6 volte ogni elemento dà zero, quindi non è isomorfo a ℤ_{12}.

Trappola d'esame: ℤ_{12} si spezza in ℤ_{3} × ℤ_{4}, non in ℤ_{2} × ℤ_{6}. Contano i fattori coprimi, non una fattorizzazione qualsiasi.

**Corollario.** Siano G_{1} e G_{2} gruppi con più di un elemento. G_{1} × G_{2} è ciclico se e solo se G_{1} e G_{2} sono ciclici, finiti e di ordini coprimi.

(precisazione) Serve «con più di un elemento»: se uno dei due è il gruppo banale, il prodotto è isomorfo all'altro, che può anche essere ℤ. Inoltre, se il prodotto è ciclico lo sono anche i fattori, perché sono le sue immagini tramite le proiezioni.

## Il sistema di resti
La suriettività di θ dice una cosa concreta: con MCD(N, M) = 1, per ogni coppia di resti esiste, ed è unica modulo NM, una classe che li ha entrambi.

Esempio: cercare a con a ≡ 2 (mod 3) e a ≡ 3 (mod 5). Tra 3, 8, 13 (quelli con resto 3 modulo 5) ha resto 2 modulo 3 il numero 8. Le soluzioni sono tutte e sole le a ≡ 8 (mod 15).

## La funzione φ è moltiplicativa
Sia ancora MCD(M, N) = 1. L'isomorfismo θ rispetta anche il prodotto, e anche θ^{−1} lo rispetta: quindi [a] è invertibile se e solo se lo sono entrambe le componenti. Si ottiene un isomorfismo ℤ_{MN}^{×} ≅ ℤ_{M}^{×} × ℤ_{N}^{×}. Contando gli elementi si ritrova **φ(MN) = φ(M) φ(N)** (capitolo 35).

Ne segue la formula generale: se N = p_{1}^{e1} ⋯ p_{k}^{ek} con primi distinti, allora φ(N) = p_{1}^{e1−1}(p_{1} − 1) ⋯ p_{k}^{ek−1}(p_{k} − 1). Si sa calcolare φ(N) quando si sa fattorizzare N.

Esempio: 59895 = 3^{2} · 5 · 11^{3}, quindi φ(59895) = (3 · 2) · 4 · (11^{2} · 10) = 29040.

(precisazione) Sugli appunti e sul libro questo esempio compare con il numero 59825, che però non è uguale a 3^{2} · 5 · 11^{3}: il prodotto fa 59895.

Trappola d'esame: ℤ_{MN}^{×} ≅ ℤ_{M}^{×} × ℤ_{N}^{×} non vuol dire che ℤ_{MN}^{×} sia ciclico. Per esempio ℤ_{15}^{×} ≅ ℤ_{3}^{×} × ℤ_{5}^{×} ha i due fattori di ordini 2 e 4, non coprimi, e quindi non è ciclico.
