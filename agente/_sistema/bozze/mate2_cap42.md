# 42. Esercizi: verificare se un'operazione definisce un gruppo

## Il metodo

Quando un esercizio definisce un'operazione strana su un insieme, e chiede «è un gruppo?», non si può dare niente per scontato (soprattutto se non è «componente per componente»: capitolo 39). Si controllano, nell'ordine:

1. **chiusura**: il risultato sta ancora nell'insieme?
2. **associatività**: si sviluppano a mano i due lati;
3. **elemento neutro**: si risolve un sistema nelle incognite (x, y);
4. **inversi**: per ogni elemento si risolve un altro sistema;
5. **commutatività**, se serve.

Se anche una sola condizione fallisce, non è un gruppo, e basta indicare quale (e un elemento).

## Esercizio: (ℚ × ℚ, \*) con (a, b) \* (c, d) = (ac + 7bd, ad + bc)

**Testo** (dagli appunti del docente). In ℚ × ℚ si considera l'operazione (a, b) \* (c, d) = (ac + 7bd, ad + bc). 1) Dire se (ℚ × ℚ, \*) è un gruppo. 2) Sia X = (ℚ × ℚ) ∖ {(0, 0)}: dire se (X, \*) è un gruppo.

**1) Su ℚ × ℚ.**

- Chiusura: ac + 7bd e ad + bc sono razionali.
- Associativa: sì. Con tre coppie (a, b), (c, d), (e, f):
  - (a, b) \* ((c, d) \* (e, f)) = (a, b) \* (ce + 7df, cf + de) = (a(ce + 7df) + 7b(cf + de), a(cf + de) + b(ce + 7df)) = (ace + 7adf + 7bcf + 7bde, acf + ade + bce + 7bdf);
  - ((a, b) \* (c, d)) \* (e, f) = (ac + 7bd, ad + bc) \* (e, f) = ((ac + 7bd)e + 7(ad + bc)f, (ac + 7bd)f + (ad + bc)e) = (ace + 7bde + 7adf + 7bcf, acf + 7bdf + ade + bce).
  Le due coppie hanno gli stessi termini: sono uguali.
- Commutativa: l'espressione di (a, b) \* (c, d) è simmetrica scambiando (a, b) con (c, d), quindi sì.
- Elemento neutro: sì, (1, 0). Si cerca (x, y) con (a, b) \* (x, y) = (a, b) per ogni (a, b), cioè (ax + 7by, ay + bx) = (a, b), cioè a(x − 1) + 7by = 0 e b(x − 1) + ay = 0 per ogni a, b. Si trova x = 1 e y = 0. Controllo: (a, b) \* (1, 0) = (a · 1 + 7b · 0, a · 0 + b · 1) = (a, b).
- Inversi: no. Per (a, b) = (0, 0) il sistema (a, b) \* (x, y) = (1, 0) diventa 0 = 1 (prima equazione): non ha soluzione, quindi (0, 0) non ha inverso. Dunque (ℚ × ℚ, \*) **non è un gruppo**.

Attenzione alla differenza tra neutro e inverso: il neutro deve andare bene **per ogni** (a, b), mentre per l'inverso (a, b) è fissato e si cerca (x, y) che dipende da (a, b). Inoltre, avendo verificato subito che \* è commutativa, neutro e inversi si controllano in un solo ordine.

**2) Su X = (ℚ × ℚ) ∖ {(0, 0)}.** Ora (0, 0) è tolto, ma bisogna verificare che X sia chiuso.

- Chiusura. Siano (a, b), (c, d) ∈ X. Si deve mostrare (ac + 7bd, ad + bc) ≠ (0, 0). Si supponga per assurdo ac + 7bd = 0 e ad + bc = 0. Allora (c, d) è una soluzione non nulla del sistema lineare omogeneo ax + 7by = 0, bx + ay = 0 nelle incognite x, y, la cui matrice dei coefficienti ha determinante a² − 7b². Un sistema omogeneo con una soluzione non nulla ha determinante 0, quindi a² − 7b² = 0 con a, b ∈ ℚ. Se b = 0 allora a = 0 e (a, b) = (0, 0), assurdo. Se b ≠ 0, (a/b)² = 7, cioè a/b = ±√7 ∈ ℚ, assurdo (√7 è irrazionale: se a/b = p/q in forma ridotta con p² = 7q², allora 7 | p, quindi 49 | p², quindi 7 | q², quindi 7 | q: contraddice la riduzione). Quindi X è chiuso.
- Associativa e neutro: già provati su ℚ × ℚ; (1, 0) ∈ X.
- Inversi. Per (a, b) ∈ X il sistema (a, b) \* (x, y) = (1, 0), cioè ax + 7by = 1 e ay + bx = 0, ha matrice con determinante a² − 7b² ≠ 0 (appena dimostrato), quindi ha una soluzione. Si può scriverla: (a, b)^{−1} = (a/(a² − 7b²), −b/(a² − 7b²)). Esempio: (3, 1) ha a² − 7b² = 2 e inverso (3/2, −1/2): (3, 1) \* (3/2, −1/2) = (9/2 − 7/2, −3/2 + 3/2) = (1, 0).

Dunque (X, \*) è un **gruppo abeliano**.

Osservazione (aggiunta, non dagli appunti del docente): identificando (a, b) con il numero a + b√7, il prodotto (a + b√7)(c + d√7) = (ac + 7bd) + (ad + bc)√7 è proprio \*. Il gruppo X è quindi l'insieme dei numeri non nulli della forma a + b√7 con il prodotto; la condizione a² − 7b² ≠ 0 è la ragione per cui l'inverso esiste: 1/(a + b√7) = (a − b√7)/(a² − 7b²).

Trappola d'esame: togliere (0, 0) non basta a «rendere gruppo»: bisogna verificare la chiusura, perché togliendo un elemento un prodotto potrebbe finire proprio sull'elemento tolto. Qui non succede perché √7 ∉ ℚ; sostituendo 7 con un quadrato, per esempio 4, il risultato cambierebbe: con (a, b) = (2, 1) e (c, d) = (2, −1) si avrebbe (4 − 4, −2 + 2) = (0, 0).

## Variante: (a, b) \* (c, d) = (ac + 2bd, ad + bc)

Lo stesso esercizio si dà anche con 2 al posto di 7 (è la versione svolta in aula nel 2026), e si risolve allo stesso modo.

- Su ℚ × ℚ: \* è associativa e commutativa, il neutro è (1, 0), ma (0, 0) non ha inverso (il sistema ax + 2by = 1, bx + ay = 0 con a = b = 0 dà 0 = 1): non è un gruppo.
- Su X = (ℚ × ℚ) ∖ {(0, 0)}: la matrice dei coefficienti del sistema è (a 2b ; b a), con determinante a² − 2b². Se fosse a² − 2b² = 0 con (a, b) ≠ (0, 0), sarebbe b ≠ 0 e (a/b)² = 2, cioè √2 ∈ ℚ, assurdo. Quindi X è chiuso, ogni elemento ha inverso e (X, \*) è un **gruppo abeliano**. L'inverso è (a, b)^{−1} = (a/(a² − 2b²), −b/(a² − 2b²)); per esempio (1, 1)^{−1} = (−1, 1), e infatti (1, 1) \* (−1, 1) = (−1 + 2, 1 − 1) = (1, 0).
- Su ℝ × ℝ senza (0, 0) la chiusura fallisce: (√2, 1) \* (√2, −1) = (2 − 2, −√2 + √2) = (0, 0). Tutto dipende dal fatto che √2 non è razionale.

All'esame: un esercizio di questo tipo (chiusura dimostrata con il determinante e l'irrazionalità di una radice) è più difficile di quanto viene richiesto di solito; serve come allenamento.

## Tipo esame: il gruppo ℤ_{5}^{×} × ℤ_{5} con prodotto non diretto

(Esame 4 febbraio 2025.) **Testo.** X = ℤ_{5}^{×} × ℤ_{5} con (a, b) \* (c, d) = (ac, ad + b). Si sa che (X, \*) è un gruppo con neutro ([1], [0]). a) Calcolare ([2], [3]) \* ([1], [4]), ([1], [4]) \* ([2], [3]), ([2], [3])^{3}, ([2], [3])^{−1}. b) Quali tra H_{1} = ℤ_{5}^{×} × {[0]} e H_{2} = ℤ_{5}^{×} × {[1]} sono sottogruppi? c) (X, \*) è abeliano?

Si scrivono le classi con la sola cifra, tutto modulo 5.

- a) (2, 3) \* (1, 4) = (2 · 1, 2 · 4 + 3) = (2, 11) = (2, 1). Nell'ordine inverso (1, 4) \* (2, 3) = (1 · 2, 1 · 3 + 4) = (2, 7) = (2, 2). (2, 3)^{2} = (2 · 2, 2 · 3 + 3) = (4, 9) = (4, 4); (2, 3)^{3} = (4, 4) \* (2, 3) = (8, 4 · 3 + 4) = (3, 16) = (3, 1). Inverso: si cerca (x, y) con (2, 3) \* (x, y) = (2x, 2y + 3) = (1, 0): 2x = 1 dà x = 3; 2y = −3 = 2 dà y = 1. Quindi (2, 3)^{−1} = (3, 1). Prova: (2, 3) \* (3, 1) = (6, 2 + 3) = (1, 0).
- b) H_{1} contiene il neutro (1, 0); (a, 0) \* (c, 0) = (ac, 0) ∈ H_{1}; l'inverso di (a, 0) è (a^{−1}, 0) ∈ H_{1}. Quindi H_{1} ≤ X. H_{2} non lo è: non contiene il neutro (1, 0) (la seconda coordinata è sempre 1); anche la chiusura fallisce: (a, 1) \* (c, 1) = (ac, a + 1), con a + 1 = 1 impossibile in ℤ_{5}^{×}.
- c) Per a), (2, 3) \* (1, 4) = (2, 1) ≠ (2, 2) = (1, 4) \* (2, 3): non è abeliano. Il prodotto diretto ℤ_{5}^{×} × ℤ_{5} (capitolo 39) è invece abeliano (prodotto di gruppi abeliani), e la commutatività non può cambiare passando da un gruppo a uno che ha la stessa struttura: quindi (X, \*) non è «lo stesso gruppo» del prodotto diretto, pur avendo gli stessi 20 elementi. (L'esame lo chiede con il linguaggio degli isomorfismi: un gruppo abeliano non è isomorfo a uno non abeliano.)

Trappola d'esame: nell'ordine (a, b) \* (c, d) = (ac, ad + b), il primo elemento «agisce» sul secondo: per questo il prodotto non è commutativo. Quando l'operazione è data così, si calcolano sempre separatamente i due ordini prima di dire «abeliano».
