# 61. Base ortonormale di autovettori: metodo ed esercizi

Il teorema spettrale (capitolo 60) garantisce che una matrice reale simmetrica, o una complessa hermitiana, ha una base ortonormale di autovettori. Qui si vede come trovarla in pratica, con il prodotto euclideo (reale o hermitiano).

## Il metodo

Data A simmetrica (o hermitiana), a lezione (registrazione 2025) il calcolo è diviso in quattro passi:
- (1) si calcolano gli autovalori λ₁, …, λ_{m} (radici del polinomio caratteristico, capitolo 33); sono tutti reali;
- (2) per ogni autovalore λ si calcola l'autospazio E_{λ} = Ker(A − λI) e una sua base B_{λ} (capitolo 34);
- (3) per ogni λ si ortonormalizza B_{λ} con Gram-Schmidt (capitolo 44), ottenendo una base ortonormale B̂_{λ} di E_{λ};
- (4) si mettono insieme B̂_{λ₁}, …, B̂_{λ_{m}}: è una base ortonormale di autovettori.

Il passo (4) funziona senza altri conti perché autospazi di autovalori diversi sono già ortogonali fra loro (passo 2 della dimostrazione nel capitolo 60). Gram-Schmidt serve solo **dentro** ciascun autospazio, e lascia i vettori dentro E_{λ}, quindi restano autovettori. Se un autovalore ha molteplicità 1, il passo (3) è solo una normalizzazione.

Per scrivere la diagonalizzazione si mettono i vettori trovati in colonna in una matrice P, nello stesso ordine degli autovalori in D: allora P è ortogonale e ᵗP A P = D (nel caso complesso: ᵗP̄ A P = D, vedi l'ultimo esercizio).

## Esempio svolto: una matrice 3 × 3 simmetrica

**Esempio (dispensa e registrazione 2025).** Trovare una base ortonormale di autovettori di

A = ( 1 0 1 ; 0 2 0 ; 1 0 1 ).

A è simmetrica, quindi la base esiste.

**1. Autovalori.** Si sviluppa lungo la colonna centrale, che ha un solo elemento non nullo:

p_{A}(t) = det( 1−t  0  1 ; 0  2−t  0 ; 1  0  1−t ) = (2 − t) det( 1−t  1 ; 1  1−t ) = (2 − t)((1 − t)² − 1) = (2 − t)(t² − 2t) = −t(t − 2)².

Gli autovalori sono 0, con molteplicità algebrica 1, e 2, con molteplicità algebrica 2.

**2. Autospazi.**
- λ = 0: E₀ = Ker A. Il sistema è x + z = 0, 2y = 0 (la terza equazione è uguale alla prima), quindi i vettori sono (−z, 0, z) e E₀ = Span(v₁) con v₁ = (−1, 0, 1).
- λ = 2: A − 2I = ( −1 0 1 ; 0 0 0 ; 1 0 −1 ). Il sistema si riduce a x = z, con y libero: i vettori sono (z, y, z) = z(1, 0, 1) + y(0, 1, 0), quindi E₂ = Span(v₂, v₃) con v₂ = (1, 0, 1) e v₃ = (0, 1, 0). La molteplicità geometrica è 2, uguale a quella algebrica, come il teorema garantisce.

**3. Ortonormalizzazione.** In E₂ i vettori v₂ e v₃ sono già ortogonali (⟨v₂, v₃⟩ = 0): Gram-Schmidt si riduce a normalizzare. Con ‖v₁‖ = ‖v₂‖ = √2 e ‖v₃‖ = 1:

u₁ = (1/√2)(−1, 0, 1),   u₂ = (1/√2)(1, 0, 1),   u₃ = (0, 1, 0).

**4. Risultato.** {u₁, u₂, u₃} è una base ortonormale di autovettori. Controllo: v₁ è ortogonale a v₂ e v₃ senza bisogno di conti (autovalori diversi), e infatti ⟨v₁, v₂⟩ = −1 + 1 = 0. Con

P = ( u₁ | u₂ | u₃ ) = ( −1/√2  1/√2  0 ; 0  0  1 ; 1/√2  1/√2  0 )

si ha ᵗP P = I₃ e ᵗP A P = diag(0, 2, 2), cioè A = P diag(0, 2, 2) ᵗP.

La dispensa sceglie u₁ = (1/√2)(1, 0, −1), con il segno opposto: va bene lo stesso, perché anche −u₁ è un autovettore di norma 1.

Se per E₂ si fosse trovata un'altra base, per esempio {(1, 0, 1), (1, 1, 1)}, i due vettori non sarebbero ortogonali (prodotto 2) e servirebbe davvero Gram-Schmidt: (1, 1, 1) − (2/2)(1, 0, 1) = (0, 1, 0), poi si normalizza e si ritrova la stessa base.

Trappola d'esame: gli autovettori vanno **normalizzati**. Con v₁, v₂, v₃ in colonna la matrice diagonalizza A, ma non è ortogonale (ᵗP P = diag(2, 2, 1) ≠ I) e la sua inversa non è la trasposta.

## Esercizio: simmetrica sì, non simmetrica no

**Esercizio (dispensa).** Verificare, senza usare il teorema spettrale, che A = ( 3 1 ; 1 1 ) ha una base ortonormale di autovettori, mentre B = ( 3 1 ; 0 1 ) no.

Il teorema darebbe subito la risposta (A è simmetrica, B no), ma conviene vederlo con i conti.

- A: p_{A}(t) = (3 − t)(1 − t) − 1 = t² − 4t + 2, autovalori 2 ± √2, con autovettori v₁ = (1 + √2, 1) e v₂ = (1 − √2, 1). Si ha ⟨v₁, v₂⟩ = (1 + √2)(1 − √2) + 1 = −1 + 1 = 0: sono ortogonali e, divisi per la norma, ortonormali.
- B: è triangolare, autovalori 3 e 1, con autovettori v₁ = (1, 0) e v₂ = (−1, 2) (infatti B(−1, 2) = (−1, 2)). È diagonalizzabile, ma ⟨v₁, v₂⟩ = −1 ≠ 0. Ogni autovettore di autovalore 3 è multiplo di v₁ e ogni autovettore di autovalore 1 è multiplo di v₂, quindi due autovettori indipendenti formano sempre lo stesso angolo ϑ ≈ 116,6° (cos ϑ = −1/√5) o il supplementare ≈ 63,4°, mai π/2: non esiste una base ortonormale di autovettori.

Trappola d'esame: diagonalizzabile non basta. B è diagonalizzabile (due autovalori distinti) ma non ha autovettori ortogonali; la base ortonormale esiste solo per le simmetriche.

## Esercizio: una matrice hermitiana

**Esercizio (dispensa).** Diagonalizzare con una base ortonormale

A = ( 2  i  i ; −i  1  0 ; −i  0  1 ).

A è hermitiana (le entrate sulla diagonale sono reali e A_{ji} = Ā_{ij}), quindi esiste una base ortonormale di autovettori per il prodotto hermitiano euclideo, e gli autovalori sono reali. Risultano λ₁ = 0, λ₂ = 1, λ₃ = 3, tutti con molteplicità algebrica 1, con autospazi E_{λ_{k}} = Span(v_{k}):

v₁ = (1, i, i),   v₂ = (0, 1, −1),   v₃ = (2i, 1, 1).

Controllo di v₁: A v₁ = (2 + i·i + i·i, −i + i, −i + i) = (2 − 1 − 1, 0, 0) = 0 = 0 · v₁. Controllo di v₃: A v₃ = (4i + i + i, 2 + 1, 2 + 1) = (6i, 3, 3) = 3v₃.

I vettori sono già ortogonali per il prodotto hermitiano (autovalori diversi); per esempio ⟨v₁, v₃⟩ = ᵗv₁ v̄₃ = 1·(−2i) + i·1 + i·1 = 0. Basta normalizzare: ‖v₁‖² = 1 + 1 + 1 = 3, ‖v₂‖² = 2, ‖v₃‖² = 4 + 1 + 1 = 6. Con i vettori normalizzati in colonna

W = ( √3/3  0  i√6/3 ; √3i/3  √2/2  √6/6 ; √3i/3  −√2/2  √6/6 )

si ha Λ = W⁻¹ A W = diag(0, 1, 3) e ᵗW̄ · W = I₃, quindi W⁻¹ = ᵗW̄.

Trappola d'esame: nel caso complesso l'inversa è la **trasposta coniugata** ᵗW̄, non la trasposta: qui ᵗW · W ≠ I₃. Anche le norme si calcolano con i moduli: ‖v₁‖² = |1|² + |i|² + |i|² = 3, non 1 + i² + i² = −1.
