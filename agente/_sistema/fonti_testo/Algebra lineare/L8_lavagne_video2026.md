# Algebra lineare, Lezione 8: Matrici I (lavagne dalla registrazione Webex del 2026, prof. Radeschi)

Fonte: video della registrazione «Sala riunioni personale di Marco Radeschi-20261023 0857-1», file `audio/algebra_L8_2026.mp4` (92 min 31 s, 1920×1080). È la stessa lezione del 23 ott 2026 di `L8_appunti_23ott.md`. A 00:05 il titolo è già scritto. La pausa è tagliata fra 49:40 e 50:05 (a 50:05 tutte le lavagne sono cancellate). Finisce poco dopo l'enunciato Tr(AB) = Tr(BA): la dimostrazione non compare alla lavagna.
Audio: non trascritto (20 dic 2026).
Fotogrammi ogni 25 s (222), letti tutti in 56 tavole di 4; ritagli a piena risoluzione a 34:40, 38:40, 90:50 e 92:28.

## Contenuto, in ordine

- 00:05 – 05:00 «Lezione 8: Matrici, I». Prev.: M(m, n; 𝕂) = { A = (a_ij) | a_ij ∈ 𝕂 }; M(n) = M(n, n, 𝕂) matrici quadrate; A + B e λ·A entrata per entrata.
- 05:30 – 10:00 Trasposta: A ∈ M(m, n) → ᵗA ∈ M(n, m), (ᵗA)_ij = A_ji. Es.: A = (3 0 ; 2 5 ; 1 6), ᵗA = (3 2 1 ; 0 5 6), A_21 = 2 cerchiato nelle due matrici.
- 10:30 – 13:50 Proprietà: ① ᵗ(ᵗA) = A; ② ᵗ(A+B) = ᵗA+ᵗB; ③ ᵗ(λA) = λ·ᵗA; ④ A ∈ M(n) ⇒ ᵗA ∈ M(n), e A = ᵗA «è simmetrica» (il resto della riga esce dall'inquadratura).
- 14:40 – 20:00 Notazione: colonne A¹, …, Aⁿ ∈ 𝕂^m, A = (A¹|A²|…|Aⁿ); righe A_1, …, A_m ∈ 𝕂ⁿ, A scritta a righe una sopra l'altra.
- 20:55 – 23:30 «Rango: A ∈ M(m, n, 𝕂), A = (A¹|…|Aⁿ). Il rango (per colonne) di A è rk(A) = dim Span(A¹, …, Aⁿ) ∈ ℤ»; a 26:20 aggiunto «∈ ℕ».
- 23:50 – 26:00 Prop.: rk(A) = massimo numero di colonne linearmente indipendenti. Prop.: rk(A) = rk(ᵗA).
- 26:45 – 30:30 Conseguenze: rk(A) ≤ n; rk(A) = rk(ᵗA) ≤ m.
- 32:35 – 38:50 Es.: matrice nulla 0 ∈ M(m, n, 𝕂): rk(0) = dim Span(0¹|…|0ⁿ) = dim {0} = 0, con Span = {λ₁·0 + … + λₙ·0}. **Svista alla lavagna:** la colonna nulla è indicata 0_{𝕂ⁿ}; ha m entrate, quindi è 0_{𝕂^m}.
- 39:40 – 44:00 Es. 2: A = (1 1 ; 1 1 ; 1 1) ∈ M(3, 2): rk(A) ≤ min(3, 2) = 2; rk(A) = dim Span((1,1,1), (1,1,1)) = 1.
- 45:55 – 49:40 Es.: I_n ∈ M(n): colonne e₁, …, eₙ ∈ 𝕂ⁿ; rk(I_n) = dim Span(e₁, …, eₙ) = dim 𝕂ⁿ = n («e₁ … eₙ sono generatori di 𝕂ⁿ»).
- 50:55 – 55:05 A = (3 1 2 ; 1 0 1), ᵗA = (3 1 ; 1 0 ; 2 1), rk A ≤ 2; (3 ; 1) = (1 ; 0) + (2 ; 1).
- 53:00 – 54:40 Prop.: V spazio vettoriale di dim = n; se m > n, v₁, …, v_m sono linearmente dipendenti (nessuna dimostrazione scritta).
- 55:55 – 61:45 Prodotto di matrici: A ∈ M(m, n, 𝕂), B ∈ M(n, p, 𝕂) ⇒ AB ∈ M(m, p), (AB)_ij = a_i1 b_1j + a_i2 b_2j + … = Σ_{k=1}^{n} a_ik b_kj, 1 ≤ i ≤ m, 1 ≤ j ≤ p; riga A_i e colonna B^j evidenziate in azzurro.
- 62:35 – 70:55 Es.: A = (3 1 1 ; 2 0 5) ∈ M(2, 3), B = (1 2 ; −1 0) ∈ M(2, 2): A·B non esiste (3 ≠ 2). C = (2 −1 ; 1 1 ; 0 1): AC ∈ M(2, 2), AC = (7 −1 ; 4 3); schema con C scritta sopra il risultato.
- 71:20 – 77:30 Proprietà: 1) (AB)C = A(BC) (associativa); 2) A(B+C) = AB+AC (distributiva); 3) λ(AB) = (λA)B = A(λB); 4) ᵗ(AB) = ᵗB·ᵗA.
- 78:00 – 85:30 Oss.: AB ≠ BA. Es. 1: A = (2 1 ; 1 2), B = (3 ; −1): AB = (5 ; 1), BA «non si può fare». Es. 2: A = (1 ; 2), B = (0 3): AB = (0 3 ; 0 6), BA = (6).
- 85:55 – 86:45 Sotto BA = (6): «c₁₁ = b₁₁a₁₁ + b₁₂a₂₁ + … + b_1n a_n1» (la formula con i ruoli scambiati).
- 87:10 – 90:30 Traccia: A ∈ M(n), Tr(A) = a₁₁ + a₂₂ + … + a_nn = Σ_{k=1}^{n} a_kk. Tr (3 0 1 ; 2 1 0) «non ben definita, non è quadrata». Tr (3 0 1 ; −1 −2 −3 ; 7 0 5) = 3 − 2 + 5 = 6 (negli appunti e nel capitolo la terza riga è 4 0 5: la traccia non cambia).
- 90:55 – 92:31 Prop.: A, B ∈ M(n) ⇒ AB, BA ∈ M(n) ⇒ Tr(AB) = Tr(BA).

## Confronto con i capitoli 11 e 12

Tutto il contenuto scritto è già nei capitoli. Di nuovo solo: il nome «rango (per colonne)» con rk(A) ∈ ℕ, la svista 0_{𝕂ⁿ} e la formula di c₁₁ per BA (blocchi «(lezione 2026)» aggiunti il 20 dic 2026).
