# 39. Il gruppo prodotto

## Prodotto diretto di due gruppi

Dati due gruppi si può costruirne uno nuovo mettendo le loro operazioni «in parallelo».

**Definizione.** Siano (G_{1}, \*_{1}) e (G_{2}, \*_{2}) due gruppi. Sul prodotto cartesiano G_{1} × G_{2} = { (a, b) : a ∈ G_{1}, b ∈ G_{2} } si definisce l'operazione **componente per componente**: (a_{1}, b_{1}) \* (a_{2}, b_{2}) = (a_{1} \*_{1} a_{2}, b_{1} \*_{2} b_{2}). La struttura (G_{1} × G_{2}, \*) si dice **gruppo prodotto** (o **prodotto diretto**) di G_{1} e G_{2}.

(In parole povere: una coppia si compone con un'altra coppia facendo lavorare la prima coordinata con la prima e la seconda con la seconda, ciascuna con la propria operazione. Se i due gruppi sono (ℤ, +) la somma di coppie è (a, b) + (c, d) = (a + c, b + d), come per i vettori del piano.)

Convenzione: quando si scrive «il gruppo G_{1} × G_{2}» senza indicare l'operazione, si intende sempre il gruppo prodotto, cioè l'operazione componente per componente; e su ogni componente vale la convenzione del capitolo 36 (in ℤ_{2} × ℤ_{3} entrambe le componenti si sommano).

**Proposizione.** (G_{1} × G_{2}, \*) è un gruppo. Il neutro è (e_{1}, e_{2}) e l'inverso di (a, b) è (a^{−1}, b^{−1}). Inoltre |G_{1} × G_{2}| = |G_{1}| · |G_{2}| se i gruppi sono finiti.

(In parole povere: se si mettono insieme due gruppi in questo modo, si ottiene ancora un gruppo; il neutro e l'inverso si prendono coordinata per coordinata.)

Dimostrazione.

- Associatività: (a_{1}, b_{1}) \* ((a_{2}, b_{2}) \* (a_{3}, b_{3})) = (a_{1} \*_{1} (a_{2} \*_{1} a_{3}), b_{1} \*_{2} (b_{2} \*_{2} b_{3})), che coincide con ((a_{1}, b_{1}) \* (a_{2}, b_{2})) \* (a_{3}, b_{3}) = ((a_{1} \*_{1} a_{2}) \*_{1} a_{3}, (b_{1} \*_{2} b_{2}) \*_{2} b_{3}) per l'associatività di \*_{1} e \*_{2}.
- Neutro: (a, b) \* (e_{1}, e_{2}) = (a \*_{1} e_{1}, b \*_{2} e_{2}) = (a, b), e allo stesso modo (e_{1}, e_{2}) \* (a, b) = (a, b).
- Inverso: (a, b) \* (a^{−1}, b^{−1}) = (a \*_{1} a^{−1}, b \*_{2} b^{−1}) = (e_{1}, e_{2}), e lo stesso nell'altro ordine. Quindi (a, b)^{−1} = (a^{−1}, b^{−1}). ∎

**Proposizione.** G_{1} × G_{2} è abeliano se e solo se G_{1} e G_{2} sono abeliani.

(In parole povere: il prodotto è commutativo solo se lo sono entrambi i pezzi.)

(Enunciato dagli appunti del docente; la dimostrazione è aggiunta, non è negli appunti.) Se G_{1} e G_{2} sono abeliani, (a_{1} \*_{1} a_{2}, b_{1} \*_{2} b_{2}) = (a_{2} \*_{1} a_{1}, b_{2} \*_{2} b_{1}) per commutatività su ogni componente. Viceversa, se G_{1} × G_{2} è abeliano, per a_{1}, a_{2} ∈ G_{1} si confrontano (a_{1}, e_{2}) \* (a_{2}, e_{2}) = (a_{1} \*_{1} a_{2}, e_{2}) e (a_{2}, e_{2}) \* (a_{1}, e_{2}) = (a_{2} \*_{1} a_{1}, e_{2}): sono uguali, quindi a_{1} \*_{1} a_{2} = a_{2} \*_{1} a_{1}; analogamente per G_{2}. ∎

## Esempio: ℤ_{2} × ℤ_{3}

Con ℤ_{2} = {[0], [1]} e ℤ_{3} = {[0], [1], [2]} (le classi mod 2 e mod 3, scritte per brevità con la sola cifra) il prodotto ha 2 · 3 = 6 elementi: (0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2). L'operazione è la somma componente per componente: la prima coordinata si somma modulo 2, la seconda modulo 3. Tavola completa (negli appunti è solo parziale):

```
 +     | (0,0) (0,1) (0,2) (1,0) (1,1) (1,2)
(0,0)  | (0,0) (0,1) (0,2) (1,0) (1,1) (1,2)
(0,1)  | (0,1) (0,2) (0,0) (1,1) (1,2) (1,0)
(0,2)  | (0,2) (0,0) (0,1) (1,2) (1,0) (1,1)
(1,0)  | (1,0) (1,1) (1,2) (0,0) (0,1) (0,2)
(1,1)  | (1,1) (1,2) (1,0) (0,1) (0,2) (0,0)
(1,2)  | (1,2) (1,0) (1,1) (0,2) (0,0) (0,1)
```

Per esempio (1, 1) + (1, 1) = (0, 2) e (0, 2) + (0, 1) = (0, 0), quindi (0, 2) è l'opposto di (0, 1). Il gruppo è abeliano, perché ℤ_{2} e ℤ_{3} lo sono.

Per scrivere a mano senza confondere i moduli si può usare ā per [a]_{2} e a con doppia barra per [a]_{3}. Poiché il gruppo è abeliano la tavola è simmetrica rispetto alla diagonale: basta riempirne metà e poi ribaltarla.

Osservazione (non dagli appunti del docente: i multipli di (1,1) sono un calcolo aggiunto, il legame con ℤ_{6} è dal libro, cap. 7, prop. 7.16). Sommando (1, 1) a sé stesso si ottengono in ordine (1, 1), (0, 2), (1, 0), (0, 1), (1, 2), (0, 0): tutti i sei elementi. La funzione ℤ_{6} → ℤ_{2} × ℤ_{3}, [n]_{6} ↦ ([n]_{2}, [n]_{3}) del capitolo 35 è una biezione che rispetta la somma: quando MCD(a, b) = 1, ℤ_{ab} e ℤ_{a} × ℤ_{b} si comportano allo stesso modo.

## Esempio: S_{3} × ℤ_{2}

Gli elementi sono le coppie (σ, [a]) con σ ∈ S_{3} e [a] ∈ ℤ_{2}: in tutto 6 · 2 = 12. L'operazione è (σ, [a]) \* (τ, [b]) = (σ ∘ τ, [a] + [b]), con la composizione in S_{3} nella prima componente e la somma in ℤ_{2} nella seconda. Ricordare che in S_{3} la composizione si fa da destra a sinistra.

- ((1 2), [1]) \* ((1 2 3), [1]) = ((1 2) ∘ (1 2 3), [1] + [1]) = ((2 3), [0]).
- Inverso: ((1 2 3), [1])^{−1} = ((1 2 3)^{−1}, −[1]) = ((1 3 2), [1]), perché in ℤ_{2} l'opposto di [1] è [1] stesso.
- L'inverso di un ciclo si ottiene leggendolo al contrario: (1 2 3)^{−1} = (3 2 1) = (1 3 2).
- Non è abeliano, perché S_{3} non lo è: ((1 2), [0]) \* ((1 3), [0]) = ((1 3 2), [0]) ≠ ((1 2 3), [0]) = ((1 3), [0]) \* ((1 2), [0]).

## Tre o più gruppi, e potenze di un gruppo

La costruzione si estende: dati (G_{1}, \*_{1}), (G_{2}, \*_{2}), (G_{3}, \*_{3}), il prodotto G_{1} × G_{2} × G_{3} = { (a, b, c) } con (a_{1}, b_{1}, c_{1}) \* (a_{2}, b_{2}, c_{2}) = (a_{1} \*_{1} a_{2}, b_{1} \*_{2} b_{2}, c_{1} \*_{3} c_{2}) è un gruppo, e così per G_{1} × ⋯ × G_{n}. In particolare G × G × ⋯ × G (n volte) si indica con G^{n}.

**Esempio.** ℤ^{5} = { (a, b, c, d, e) : a, b, c, d, e ∈ ℤ } è un gruppo con la somma componente per componente: (7, 5, 0, −1, −1) + (2, −4, 0, 1, 12) = (9, 1, 0, 0, 11). Il suo neutro è (0, 0, 0, 0, 0) e l'opposto di (7, 5, 0, −1, −1) è (−7, −5, 0, 1, 1).

Attenzione (aggiunta, non dagli appunti del docente): nel prodotto diretto ogni coordinata usa la propria operazione, anche quando i due gruppi hanno operazioni diverse (per esempio ℤ_{5}^{×} × ℤ_{5}: prodotto nella prima coordinata, somma nella seconda). Se l'operazione non è componente per componente (per esempio (a, b) \* (c, d) = (ac + 7bd, ad + bc), capitolo 42), non è un prodotto diretto e va verificata dai fondamenti: associatività, neutro e inversi.

Un conteggio utile per i problemi: |ℤ_{5}^{×} × ℤ_{5}| = 4 · 5 = 20, |S_{3} × ℤ_{2}| = 12, |ℤ_{N}^{×} × ℤ_{M}^{×}| = φ(N) φ(M).
