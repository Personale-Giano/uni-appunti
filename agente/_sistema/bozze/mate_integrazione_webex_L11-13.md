@@ dopo cap17.5
**Lo stesso conto con i binomiali (lezione 2026).** Si scelgono gli ℓ elementi ((n su ℓ) modi), si ordinano (ℓ! modi) e si divide per ℓ, perché ogni ciclo è stato contato ℓ volte: gli ℓ-cicli in S_{n} sono (n su ℓ) · ℓ!/ℓ = (n su ℓ) · (ℓ − 1)!. In S₅ i 3-cicli sono (5 su 3) · 2! = 20. **Errore tipico:** per gli scambi non si divide ancora per 2. Il sottoinsieme {a, b} non è ordinato e dà già un solo scambio: in S₅ sono (5 su 2) = 10, non 5.

@@ dopo cap17.32
**All'esame.** Le dimostrazioni dei teoremi non vengono chieste (lezione 2026). Nei problemi dei compiti passati si trovano però richieste come «dimostrare che 35 è invertibile in ℤ_{97}» o «dimostrare che la funzione … è un omomorfismo»: lì bisogna giustificare i passaggi. La dimostrazione dell'esistenza va comunque capita, perché è anche il metodo di calcolo: si apre una parentesi, si segue un numero finché il ciclo si chiude, si riparte da un numero non ancora scritto.

@@ dopo cap17.55
**L'inversa di un prodotto di cicli (lezione 2026).** Se i cicli sono disgiunti basta leggere ognuno al contrario, e l'ordine dei cicli non conta: ((2 5 7) ∘ (3 4 6 8))^{−1} = (7 5 2) ∘ (8 6 4 3). Se non sono disgiunti bisogna anche rovesciare l'ordine dei fattori, perché (f ∘ g)^{−1} = g^{−1} ∘ f^{−1} (capitolo 9): ((1 2) ∘ (1 3))^{−1} = (1 3) ∘ (1 2) = (1 2 3), mentre (1 2) ∘ (1 3) = (1 3 2).

@@ dopo cap19.45
**Allungare una scrittura (lezione 2026).** Poiché s ∘ s = id, in qualunque punto di una scrittura si può inserire due volte lo stesso scambio senza cambiare la permutazione: (2 3 1 5 4) = (2 4)(2 5)(2 1)(2 3) = (2 4)(1 2)(1 2)(2 5)(2 1)(2 3). Da 4 scambi si passa a 6, poi a 8, e così via: se ne aggiungono sempre due alla volta.

@@ dopo cap21.26
**Scorciatoia (lezione 2026).** I cicli di lunghezza dispari sono pari e non cambiano la parità: basta contare i cicli di lunghezza pari. π è pari se e solo se il loro numero è pari. Per esempio, nel tipo (5, 5, 4, 3, 3, 3) l'unica lunghezza pari è 4: la permutazione è dispari (controllo: 4 + 4 + 3 + 2 + 2 + 2 = 17).

@@ dopo cap21.29
**All'esame (lezione 2026).** Data una permutazione, le richieste tipiche sono: scriverla in cicli disgiunti, trovarne il tipo e la parità. Se si chiede direttamente il tipo o il periodo, il primo passo è comunque la scrittura in cicli disgiunti. Per la parte di Matematica discreta si possono portare libri e appunti su carta, ma una formula ricopiata senza spiegare perché si applica non viene valutata.
