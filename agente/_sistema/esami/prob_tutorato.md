# Problemi delle simulazioni del tutorato MDAG, Matematica Discreta (a.a. 2023/24-2025/26)

Nota: problemi delle simulazioni del tutorato MDAG dal 2023/24 al 2025/26 (2023/24: simulazioni MDSIM1, MDSIM2, MDSIM3 di gennaio 2024 e simulazione del 30 gennaio 2024; 2024/25: simulazione del 28 gennaio 2025 e Problemi versione B dell'esame del 14 gennaio 2025 svolti nel tutorato; 2025/26: simulazione dell'8 gennaio 2026). La simulazione MDAG1 del 2024/25 (riproposta nel 2025/26) è la stessa del 2023/24, quindi non è ripetuta. Soluzioni verificate con Python; gli errori dei tutor sono corretti e segnalati con «Attenzione». Dove il PDF ha solo il testo la soluzione è nostra. Convenzione: le permutazioni si compongono da destra a sinistra (si applica prima il ciclo più a destra), come nel Quaderno e come fanno i tutor.

## [TUT2324-MDSIM1-P1] argomenti: permutazioni, cicli-tipo-periodo, omomorfismi, nucleo-immagine
**Testo:** (Simulazione del tutorato 2023/24) Si considerino le seguenti permutazioni di S₇: σ = (1 2 3 4 5 6 7 / 1 3 5 6 2 7 4), τ = (1 2 3 4 5 6 7 / 5 3 2 6 4 7 1) (prima riga i punti, seconda riga le immagini).
1) Trovare le inverse di σ e τ.
2) Decomporre σ e τ in cicli disgiunti.
3) Determinare i periodi di σ e τ.
4) Verificare che ϕ : (ℤ₉, +) → (S₇, ∘), [n]₉ ↦ σⁿ è ben definita ed è un omomorfismo di gruppi, determinandone il nucleo.
5) Dire se ψ : (ℤ₅, +) → (S₇, ∘), [n]₅ ↦ σⁿ è ben definita. Si tratta di un omomorfismo di gruppi?
**Soluzione:**
1) Si scambiano le due righe e si riordinano le colonne: σ⁻¹ = (1 2 3 4 5 6 7 / 1 5 2 7 3 4 6), τ⁻¹ = (1 2 3 4 5 6 7 / 7 3 2 5 1 4 6).
2) σ: 1 fisso, 2→3→5→2, 4→6→7→4: σ = (2 3 5)(4 6 7). τ: 1→5→4→6→7→1, 2→3→2: τ = (1 5 4 6 7)(2 3).
3) per(σ) = mcm(3, 3) = 3; per(τ) = mcm(5, 2) = 10.
4) Ben definita: se [n]₉ = [m]₉ allora n = m + 9h e σⁿ = σᵐ ∘ (σ³)^(3h) = σᵐ, perché per(σ) = 3 divide 9. Omomorfismo: ϕ([n]₉ + [m]₉) = σ^(n+m) = σⁿ ∘ σᵐ = ϕ([n]₉) ∘ ϕ([m]₉). Nucleo: σⁿ = id ⟺ 3 | n, quindi Ker ϕ = {[0]₉, [3]₉, [6]₉}.
5) ψ non è ben definita: [0]₅ = [5]₅ ma σ⁰ = id mentre σ⁵ = σ² ≠ id (5 non è multiplo di 3). Quindi ψ non è nemmeno una funzione e non può essere un omomorfismo. (Criterio: [n]ₘ ↦ σⁿ è ben definita se e solo se per(σ) | m.)
**Concetti usati:** inversa con la notazione a due righe, decomposizione in cicli disgiunti, periodo = mcm delle lunghezze, buona definizione di una funzione su ℤₘ (per(σ) | m), omomorfismo [n] ↦ σⁿ e suo nucleo.

## [TUT2324-MDSIM1-P2] argomenti: MCD-euclide, Z_N-moltiplicativo, aritmetica-modulare, sottogruppi
**Testo:** (Simulazione del tutorato 2023/24)
1) L'elemento 24 ∈ ℤ₄₂₁ è invertibile? In caso affermativo determinarne l'inverso.
2) Determinare tutte le soluzioni della congruenza 56x ≡ 28 mod 77 in ℤ₇₇.
3) Determinare un sottogruppo di (ℤ₁₂, +) di ordine 2 e un sottogruppo di ordine 4.
**Soluzione:**
1) Euclide: 421 = 24·17 + 13; 24 = 13·1 + 11; 13 = 11·1 + 2; 11 = 2·5 + 1. Quindi MCD(421, 24) = 1 e 24 è invertibile. Risalendo: 1 = 11 − 5·2 = 6·11 − 5·13 = 6·24 − 11·13 = 193·24 − 11·421. L'inverso è [193]₄₂₁ (verifica: 24·193 = 4632 = 11·421 + 1).
2) MCD(56, 77) = 7 e 7 | 28: ci sono 7 soluzioni in ℤ₇₇. Dividendo per 7: 8x ≡ 4 (mod 11). 8·7 = 56 ≡ 1 (mod 11), quindi 8⁻¹ = 7 e x ≡ 28 ≡ 6 (mod 11). In ℤ₇₇: x ∈ {6, 17, 28, 39, 50, 61, 72}.
3) ℤ₁₂ è ciclico: per ogni divisore d di 12 c'è un solo sottogruppo di ordine d, generato da [12/d]. Ordine 2: ⟨[6]⟩ = {[0], [6]}; ordine 4: ⟨[3]⟩ = {[0], [3], [6], [9]}.
**Concetti usati:** algoritmo di Euclide esteso e identità di Bézout, inverso in ℤₙ, congruenze lineari (MCD(a, n) | b, divisione per il MCD, numero di soluzioni modulo n), sottogruppi di un gruppo ciclico.

## [TUT2324-MDSIM1-P3] argomenti: combinatoria, disposizioni, combinazioni, coefficienti-binomiali
**Testo:** (Simulazione del tutorato 2023/24) Un gruppo di 8 persone, tra cui Simone e Roberta, deve sedersi in una fila composta da 8 sedie.
1) In quanti modi diversi possono sedersi sapendo che Simone è seduto all'estrema destra e Roberta è seduta all'estrema sinistra?
2) In quanti modi possono sedersi in modo che Simone e Roberta siano seduti nei posti centrali?
3) Sapendo che nel gruppo ci sono 4 donne e 4 uomini, in quanti modi diversi possono sedersi in modo che due donne non siano mai sedute vicine e due uomini non siano mai seduti vicini?
4) Supponiamo che, per creare confusione, un uomo malvagio abbia creato una macchina per clonare persone. Adesso abbiamo 8 persone, tra cui c'è Roberta e 3 dei suoi cloni e Simone e 3 dei suoi cloni. Quanti sono i modi diversi per sedersi?
**Soluzione:**
1) Simone e Roberta hanno il posto fissato; gli altri 6 si permutano nei 6 posti rimasti: 6! = 720.
2) I posti centrali sono il 4° e il 5°: Simone e Roberta li occupano in 2 modi, gli altri 6 si permutano: 2·6! = 1440.
3) Uomini e donne devono alternarsi: 2 schemi (UDUDUDUD o DUDUDUDU); in ciascuno gli uomini si dispongono nei loro 4 posti in 4! modi e le donne in 4! modi: 2·4!·4! = 1152.
4) Attenzione: il testo è ambiguo. Se le 8 persone sono tutte distinguibili (i cloni restano persone diverse), il risultato è 8! = 40320, come senza cloni. Il tutor intende invece che Roberta e i suoi cloni siano indistinguibili, e così Simone e i suoi: allora basta scegliere i 4 posti delle «Roberte», gli altri vanno ai «Simoni»: C(8, 4) = 70 (anagrammi di RRRRSSSS: 8!/(4!·4!)).
**Concetti usati:** permutazioni con posti vincolati, principio di moltiplicazione, alternanza, permutazioni con ripetizione (oggetti indistinguibili) = coefficiente binomiale.

## [TUT2324-MDSIM1-P4] argomenti: gruppi, sottogruppi, omomorfismi, nucleo-immagine
**Testo:** (Simulazione del tutorato 2023/24) Si consideri il gruppo degli interi di Gauss ℤ[i] = {a + ib | a, b ∈ ℤ} con l'operazione di somma.
1) Dire se i sottoinsiemi A = {2h + 3ih | h ∈ ℤ}, B = {3 + 5ik | k ∈ ℤ} sono sottogruppi di ℤ[i].
2) Data la funzione f : ℤ[i] → ℤ, a + ib ↦ a + b provare che f è un omomorfismo di gruppi e determinare Ker(f) ed Im(f) precisando se f è iniettivo e/o suriettivo.
3) Sia (G, ∗) un gruppo ciclico di ordine 30 con generatore g, dimostrare che la funzione ϕ : G → ℤ₁₈, gᵏ ↦ [6k]₁₈ è ben definita ed è un omomorfismo di gruppi. Dire se si tratta di un omomorfismo iniettivo e/o suriettivo.
**Soluzione:**
1) A = {h(2 + 3i) | h ∈ ℤ} è il sottogruppo ciclico generato da 2 + 3i: è non vuoto e, presi a₁ = h₁(2 + 3i), a₂ = h₂(2 + 3i), a₁ − a₂ = (h₁ − h₂)(2 + 3i) ∈ A. B non è un sottogruppo: 0 ∉ B (la parte reale degli elementi di B è sempre 3); inoltre b₁ − b₂ = 5i(k₁ − k₂) ∉ B.
2) f((a + ib) + (c + id)) = (a + c) + (b + d) = f(a + ib) + f(c + id): omomorfismo. Ker f = {a + ib | a + b = 0} = {a − ia | a ∈ ℤ} ≠ {0}: f non è iniettivo. Per ogni n ∈ ℤ, f(n) = n: Im f = ℤ, f è suriettivo.
3) Ben definita: gᵏ = gʰ ⟺ k ≡ h (mod 30); allora 6k − 6h = 6·30q = 180q = 18·10q, quindi [6k]₁₈ = [6h]₁₈. Omomorfismo: ϕ(gᵏ ∗ gʰ) = ϕ(g^(k+h)) = [6k + 6h] = ϕ(gᵏ) + ϕ(gʰ). Im ϕ = ⟨[6]⟩ = {[0], [6], [12]}: non suriettivo. Non iniettivo (|G| = 30 > 18 = |ℤ₁₈|); precisamente Ker ϕ = {gᵏ | 3 | k} = ⟨g³⟩, di ordine 10 (e 30/10 = 3 = |Im ϕ|).
**Concetti usati:** criterio dei sottogruppi (elemento neutro, chiusura per differenza), sottogruppo ciclico generato, omomorfismo, nucleo e immagine, buona definizione su un gruppo ciclico (n·ordine ≡ 0 nel codominio), iniettività ⟺ nucleo banale.

## [TUT2324-MDSIM2-P1] argomenti: permutazioni, parita, cicli-tipo-periodo
**Testo:** (Simulazione del tutorato 2023/24)
1) Invertire le seguenti permutazioni in S₆: σ = (1 3 5)(2 4), τ = (1 3 5 6)(2 3 5)(4 2 6).
2) Date σ = (1 3 5) e τ = (1 4 2 3) in S₅, calcolarne la parità. Determinare inoltre la parità di σ⁴⁰⁰, τ¹⁷ e στ.
3) Si dimostri che τ ∈ Sₙ è una permutazione pari se e solo se per ogni σ ∈ Sₙ, la permutazione στσ⁻¹ è pari.
**Soluzione:**
1) σ è già in cicli disgiunti: σ⁻¹ = (1 5 3)(2 4). Per τ conviene prima decomporre (si applica per primo (4 2 6)): 1→3, 3→6, 6→4, 4→5, 5→2, 2→1, quindi τ = (1 3 6 4 5 2) e τ⁻¹ = (1 2 5 4 6 3). Equivalentemente τ⁻¹ = (4 2 6)⁻¹(2 3 5)⁻¹(1 3 5 6)⁻¹ = (4 6 2)(2 5 3)(1 6 5 3), che in cicli disgiunti dà lo stesso 6-ciclo.
2) σ = (1 3 5) = (1 5)(1 3): pari. τ = (1 4 2 3) = (1 3)(1 2)(1 4): dispari (un 4-ciclo è prodotto di 3 scambi). σ⁴⁰⁰ è pari (potenza di una pari). τ¹⁷ ha parità 17·(dispari) = dispari. στ ha parità pari + dispari = dispari (infatti στ = (1 4 2 5), un 4-ciclo).
3) La funzione segno sgn : Sₙ → {±1} è un omomorfismo e {±1} è abeliano, quindi sgn(στσ⁻¹) = sgn(σ)·sgn(τ)·sgn(σ)⁻¹ = sgn(τ). Dunque στσ⁻¹ è pari ⟺ τ è pari, per ogni σ. (Per «⇐» basta anche prendere σ = id.)
Nota: nelle soluzioni il tutor aggiunge una domanda che non è nel testo: non esiste σ ∈ S₇ con σ(1 2 3)(3 4)σ⁻¹ = (3 4 5)(5 6 7), perché (1 2 3)(3 4) è dispari e (3 4 5)(5 6 7) è pari.
**Concetti usati:** inversa di un prodotto di cicli (ordine invertito, cicli rovesciati), decomposizione in cicli disgiunti, scrittura di un k-ciclo come k − 1 scambi, parità di potenze e composizioni, omomorfismo segno, coniugio.

## [TUT2324-MDSIM2-P2] argomenti: MCD-euclide, aritmetica-modulare, Z_N-moltiplicativo
**Testo:** (Simulazione del tutorato 2023/24)
1) Calcolare il MCD(340, 817) e determinare la corrispondente identità di Bézout.
2) Calcolare il resto della divisione di 4⁸⁰⁰³ + 7³⁰⁰⁸ per 15.
3) Trovare le soluzioni in ℤ della congruenza lineare 6x ≡ 18 mod 28.
**Soluzione:**
1) 817 = 340·2 + 137; 340 = 137·2 + 66; 137 = 66·2 + 5; 66 = 5·13 + 1. MCD = 1. Risalendo: 1 = 66 − 13·5 = 27·66 − 13·137 = 27·340 − 67·137 = 161·340 − 67·817 (verifica: 54740 − 54739 = 1).
2) MCD(4, 15) = MCD(7, 15) = 1 e φ(15) = 8: per Eulero 4⁸ ≡ 7⁸ ≡ 1 (mod 15). 8003 = 8·1000 + 3 e 3008 = 8·376, quindi 4⁸⁰⁰³ + 7³⁰⁰⁸ ≡ 4³ + 1 = 65 ≡ 5 (mod 15). Il resto è 5. (Più veloce: 4² = 16 ≡ 1, quindi 4⁸⁰⁰³ ≡ 4; 7⁴ = 2401 ≡ 1 e 4 | 3008, quindi 7³⁰⁰⁸ ≡ 1.)
3) MCD(6, 28) = 2 | 18: si divide per 2: 3x ≡ 9 (mod 14). 3⁻¹ ≡ 5 (mod 14) (3·5 = 15), quindi x ≡ 45 ≡ 3 (mod 14). Soluzioni in ℤ: x = 3 + 14k, k ∈ ℤ.
**Concetti usati:** algoritmo di Euclide esteso, identità di Bézout, teorema di Eulero e riduzione dell'esponente modulo φ(n) (o modulo il periodo), congruenze lineari con MCD > 1.

## [TUT2324-MDSIM2-P3] argomenti: combinatoria, combinazioni, coefficienti-binomiali
**Testo:** (Simulazione del tutorato 2023/24) Adriana, Berto e Camilla giocano con un mazzo di 40 carte, 10 di ciascun seme.
1) Scelte 12 carte coperte dal mazzo, quanti modi ci sono per distribuirle fra i tre giocatori?
2) Adriana ha ricevuto 2 carte e sono entrambe di cuori. Quante sono le possibili mani di Adriana?
3) Berto ha ricevuto 3 carte e Camilla 7. Quante possono essere complessivamente le loro mani se entrambi hanno ricevuto lo stesso numero di carte di cuori?
**Soluzione:**
1) Attenzione: il testo è ambiguo e ammette tre letture. (a) Carte coperte, quindi indistinguibili: conta solo quante carte riceve ciascun giocatore, cioè le terne (a, b, c) di naturali con a + b + c = 12: combinazioni con ripetizione C^r_{3,12} = C(12 + 3 − 1, 3 − 1) = C(14, 2) = 91 (è la risposta del tutor). (b) Le 12 carte sono già scelte e sono distinte: ogni carta va a uno dei 3 giocatori, 3¹² = 531441 distribuzioni. (c) Si conta anche quali 12 carte vengono scelte dal mazzo: C(40, 12)·3¹² = 5586853480·531441 = 2969083000264680.
2) Le 2 carte sono un sottoinsieme di 2 delle 10 carte di cuori: C(10, 2) = 45.
3) Attenzione: il testo non dice da dove vengono le carte. Qui le mani di Berto e Camilla vengono dallo stesso mazzo di 40 carte e sono disgiunte (nessuna carta in comune); le carte di Adriana non contano. Sia k il numero comune di cuori, 0 ≤ k ≤ 3. Berto: k cuori su 10 e 3 − k non-cuori su 30: C(10, k)·C(30, 3 − k). Camilla: k cuori fra i 10 − k rimasti e 7 − k non-cuori fra i 30 − (3 − k) = 27 + k rimasti: C(10 − k, k)·C(27 + k, 7 − k). Totale Σ_{k=0}^{3} C(10, k)C(30, 3 − k)C(10 − k, k)C(27 + k, 7 − k) = C(30,3)C(27,7) + 10·C(30,2)·9·C(28,6) + C(10,2)·30·C(8,2)·C(29,5) + C(10,3)·C(7,3)·C(30,4) = 3 605 401 800 + 14 749 371 000 + 4 488 939 000 + 115 101 000 = 22 958 812 800. Attenzione: nella formula generale il tutor scrive C(27 + k, 7 − 3), refuso per 7 − k; i quattro addendi sono giusti.
**Concetti usati:** combinazioni con ripetizione (stelle e barre), combinazioni semplici, somma sui casi (stesso numero di cuori), principio di moltiplicazione con estrazioni successive senza reinserimento.

## [TUT2324-MDSIM2-P4] argomenti: gruppi, sottogruppi, omomorfismi, prodotto-cartesiano
**Testo:** (Simulazione del tutorato 2023/24) Sia H un gruppo di ordine 6. Dire quali delle seguenti affermazioni sono vere e quali false motivando la risposta: 1) H è ciclico, 2) H è abeliano, 3) H non possiede sottogruppi di ordine 5, 4) esiste g ∈ H tale che g¹² ≠ 1_H, 5) ogni omomorfismo di gruppi f : H → ℤ₆ è biettivo.
Dato il gruppo (ℝ × ℝ, +) dire quale dei seguenti è un suo sottogruppo motivando la risposta: A = {(x, y) ∈ ℝ×ℝ | y = x²}, B = {(x, y) ∈ ℝ×ℝ | y = x + 1}, C = {(x, y) ∈ ℝ×ℝ | y = 2x}.
**Soluzione:**
1) e 2) False in generale (vere per ℤ₆, false per S₃): ℤ₆ ha ordine 6 ed è ciclico, quindi abeliano; S₃ ha ordine 6 e non è abeliano, quindi nemmeno ciclico. Poiché H è un gruppo qualsiasi di ordine 6, non si può affermare né che sia ciclico né che sia abeliano.
3) Vera: per Lagrange l'ordine di un sottogruppo divide 6, e 5 ∤ 6.
4) Falsa: per ogni g ∈ H il periodo di g divide 6, quindi g⁶ = 1_H e g¹² = (g⁶)² = 1_H.
5) Falsa per ogni H: qualunque sia H, la funzione nulla f(h) = [0] per ogni h ∈ H è un omomorfismo H → ℤ₆ (f(hk) = [0] = [0] + [0] = f(h) + f(k)), e non è biettiva (manda tutti i 6 elementi in [0]: non è iniettiva né suriettiva). Quindi non è vero che ogni omomorfismo H → ℤ₆ sia biettivo. Un altro controesempio, con H = ℤ₆: f([k]) = [2k] (ben definita perché 2·6 ≡ 0 mod 6) ha immagine {[0], [2], [4]}.
A non è un sottogruppo: (1, 1) ∈ A ma (1, 1) + (1, 1) = (2, 2) ∉ A (2 ≠ 2²). B non lo è: (0, 0) ∉ B. C è un sottogruppo: (0, 0) ∈ C, (a, 2a) + (b, 2b) = (a + b, 2(a + b)) ∈ C, −(a, 2a) = (−a, 2(−a)) ∈ C.
**Concetti usati:** teorema di Lagrange, periodo di un elemento divide l'ordine del gruppo, S₃ come gruppo non abeliano di ordine 6, omomorfismo nullo, controesempi, criterio dei sottogruppi in ℝ × ℝ.

## [TUT2324-MDSIM3-P1] argomenti: permutazioni, cicli-tipo-periodo, omomorfismi, nucleo-immagine
**Testo:** (Simulazione del tutorato 2023/24) In S₇ si considerino: σ = (1 2 4)(2 7)(4 5), τ = (3 5)(1 2 4 7 6)(1 3 5 7).
1) Determinare la decomposizione in cicli disgiunti di σ e τ.
2) Determinare i periodi di σ, τ e στ.
3) Verificare che la funzione f : ℤ₁₀ → S₇, [k]₁₀ ↦ σᵏ è un omomorfismo di gruppi e determinare il nucleo. Il morfismo f è suriettivo e/o iniettivo?
**Soluzione:**
1) Applicando i cicli da destra a sinistra: σ: 1→2, 2→7, 7→4, 4→5, 5→1 (3, 6 fissi), quindi σ = (1 2 7 4 5). τ: 1→5, 5→6, 6→1, 2→4, 4→7, 7→2 (3 fisso), quindi τ = (1 5 6)(2 4 7).
2) per(σ) = 5, per(τ) = mcm(3, 3) = 3. στ = (1 2 7 4 5)(1 5 6)(2 4 7): 1→5→1, 2→4→5, 5→6, 6→1→2, 3, 4, 7 fissi: στ = (2 5 6), periodo 3.
3) Ben definita perché per(σ) = 5 divide 10: se k = h + 10q allora σᵏ = σʰ(σ⁵)^(2q) = σʰ. Omomorfismo: f([k] + [h]) = σ^(k+h) = σᵏ ∘ σʰ. Ker f = {[k] | 5 | k} = {[0], [5]}: non iniettivo. Non suriettivo: |ℤ₁₀| = 10 < 7! = |S₇| (Im f = ⟨σ⟩ ha 5 elementi).
**Concetti usati:** prodotto di cicli non disgiunti (da destra a sinistra), periodo = mcm delle lunghezze, omomorfismo [k] ↦ σᵏ ben definito se per(σ) | n, nucleo, primo teorema di isomorfismo (|Im| = 10/|Ker|).

## [TUT2324-MDSIM3-P2] argomenti: MCD-euclide, gruppi, generatori, prodotto-cartesiano
**Testo:** (Simulazione del tutorato 2023/24)
1) Trovare tutte le soluzioni (x, y) ∈ ℤ × ℤ dell'equazione 8x − 11y = 6.
2) Dire quali tra i seguenti gruppi abeliani è ciclico e, in caso affermativo, esibire due generatori espliciti: (ℤ₁₀ × ℤ₂₂, +), (ℤ₁₅ × ℤ₂₆, +), (ℤ₁₈ × ℤ₂₁, +).
**Soluzione:**
1) MCD(8, 11) = 1 | 6: ci sono soluzioni. Euclide: 11 = 8 + 3; 8 = 2·3 + 2; 3 = 2 + 1. Bézout: 1 = 3 − 2 = 3·3 − 8 = 3·11 − 4·8, cioè 8·(−4) − 11·(−3) = 1. Moltiplicando per 6: 8·(−24) − 11·(−18) = 6, soluzione particolare (−24, −18). Omogenea 8u = 11v: v = 8k, u = 11k. Tutte le soluzioni: (x, y) = (−24 + 11k, −18 + 8k), k ∈ ℤ (equivalentemente (9 + 11k, 6 + 8k): 72 − 66 = 6).
2) ℤₙ × ℤₘ è ciclico ⟺ MCD(n, m) = 1. MCD(10, 22) = 2 e MCD(18, 21) = 3: non ciclici. MCD(15, 26) = 1: ℤ₁₅ × ℤ₂₆ ≅ ℤ₃₉₀ è ciclico. ([a], [b]) è un generatore ⟺ [a] genera ℤ₁₅ e [b] genera ℤ₂₆ ⟺ MCD(a, 15) = MCD(b, 26) = 1. Ad esempio ([1]₁₅, [1]₂₆) e ([7]₁₅, [9]₂₆).
**Concetti usati:** equazioni diofantee lineari (soluzione particolare con Bézout + soluzioni dell'omogenea), criterio di ciclicità di ℤₙ × ℤₘ (teorema cinese), generatori di un prodotto diretto.

## [TUT2324-MDSIM3-P3] argomenti: combinatoria, combinazioni, coefficienti-binomiali
**Testo:** (Simulazione del tutorato 2023/24) Si consideri un mazzo di 40 carte (10 carte distinte per ciascun seme). Anna, Bruno e Carla estraggono dal mazzo rispettivamente 2, 3 e 5 carte.
1) Quante sono le possibili estrazioni in cui nessuno dei tre ha estratto spade?
2) Quante sono le possibili estrazioni in cui Anna e Bruno non hanno estratto coppe, mentre Carla ne ha estratte esattamente 2?
3) Quante sono le possibili estrazioni in cui Bruno ha estratto 2 carte di bastoni e 1 di spade?
**Soluzione:**
1) Tutte le 10 carte estratte vengono dalle 30 non di spade: Anna C(30, 2), Bruno C(28, 3), Carla C(25, 5). Totale C(30, 2)C(28, 3)C(25, 5) = 30!/(2!·3!·5!·20!) = 75 713 437 800.
2) Carla: 2 coppe su 10 e 3 non-coppe; Anna e Bruno solo non-coppe. Scegliendo nell'ordine Anna, Bruno, Carla fra le 30 non-coppe: C(30, 2)C(28, 3)C(25, 3)·C(10, 2) = 147 493 710 000.
3) Bruno: C(10, 2)·C(10, 1) (2 bastoni e 1 spade); poi Anna sceglie 2 delle 37 carte rimaste e Carla 5 delle 35 rimaste: C(10, 2)·10·C(37, 2)·C(35, 5) = 97 292 210 400.
**Concetti usati:** combinazioni semplici, estrazioni successive senza reinserimento (principio di moltiplicazione), vincoli per seme.

## [TUT2324-MDSIM3-P4] argomenti: omomorfismi, nucleo-immagine, prodotto-cartesiano, Z_N-additivo
**Testo:** (Simulazione del tutorato 2023/24) Si consideri il gruppo ℤ₁₂ × ℤ₂₀ con l'usuale operazione di somma componente per componente. Sia f : ℤ → ℤ₁₂ × ℤ₂₀ la funzione definita da f(n) = ([3n]₁₂, [5n]₂₀), per ogni n ∈ ℤ.
1) Dimostrare che f è un omomorfismo di gruppi, determinare il suo nucleo e la sua immagine.
2) Determinare la controimmagine di ([6]₁₂, [10]₂₀) e la controimmagine di ([6]₁₂, [6]₂₀).
3) Stabilire quali delle seguenti coppie sono costituite da gruppi isomorfi: a) ℤ₂₀ e ℤ₄ × ℤ₅, b) ℤ₇ e ℤ₄ × ℤ₃, c) ℤ₁₂ e ℤ₂ × ℤ₆, d) ℤ₁₂ e ℤ₃ × ℤ₄.
**Soluzione:**
1) f(n + m) = ([3n] + [3m], [5n] + [5m]) = f(n) + f(m). Ker f: 3n ≡ 0 (mod 12) ⟺ 4 | n e 5n ≡ 0 (mod 20) ⟺ 4 | n, quindi Ker f = 4ℤ. Im f = ⟨f(1)⟩ = ⟨([3], [5])⟩ = {([0], [0]), ([3], [5]), ([6], [10]), ([9], [15])} (4 elementi, coerente con ℤ/4ℤ).
2) f(n) = ([6], [10]) ⟺ 3n ≡ 6 (mod 12) e 5n ≡ 10 (mod 20) ⟺ n ≡ 2 (mod 4): controimmagine {2 + 4k | k ∈ ℤ}. ([6], [6]) ∉ Im f: da 3n ≡ 6 (mod 12) segue n = 2 + 4k, ma allora 5n = 10 + 20k ≡ 10 ≢ 6 (mod 20). Controimmagine vuota.
3) ℤₙ × ℤₘ ≅ ℤₙₘ ⟺ MCD(n, m) = 1. a) Sì (MCD(4, 5) = 1). b) No: 7 ≠ 12 elementi. c) No: MCD(2, 6) = 2, ℤ₂ × ℤ₆ non ha elementi di periodo 12. d) Sì (MCD(3, 4) = 1).
**Concetti usati:** omomorfismo verso un prodotto diretto, nucleo come intersezione di condizioni, immagine di ℤ = sottogruppo ciclico generato da f(1), controimmagine (classe laterale del nucleo o vuota), teorema cinese / isomorfismo ℤₙ × ℤₘ ≅ ℤₙₘ.

## [TUT2324-MD30GEN-P1] argomenti: MCD-euclide, Z_N-moltiplicativo, aritmetica-modulare
**Testo:** (Simulazione del tutorato 2023/24, 30 gennaio 2024)
1. Dopo aver verificato che MCD(75, 1156) = 1, calcolare l'inverso di 75 in ℤ₁₁₅₆ con rappresentante canonico.
2. Calcolare il numero degli elementi invertibili in (ℤ × ℤ₂₀, ·), dove · è il prodotto componente per componente.
3. Calcolare il resto della divisione di 1382³⁴ per 60.
4. (Esercizio extra) Dire se la seguente equazione congruenziale ammette soluzione ed in caso affermativo esibire l'insieme di tutte le soluzioni modulo 30 usando i rappresentanti canonici in ℤ₃₀: 15x ≡ 12 mod 21.
**Soluzione:**
1. 1156 = 75·15 + 31; 75 = 31·2 + 13; 31 = 13·2 + 5; 13 = 5·2 + 3; 5 = 3 + 2; 3 = 2 + 1: MCD = 1. Risalendo si ottiene 447·75 − 29·1156 = 1, quindi 75⁻¹ = [447]₁₁₅₆ (verifica: 33525 − 33524 = 1).
2. (a, [b]) è invertibile ⟺ a è invertibile in ℤ (a = ±1) e [b] ∈ ℤ₂₀^× (φ(20) = 8 elementi: 1, 3, 7, 9, 11, 13, 17, 19). Totale 2·8 = 16.
3. 1382 ≡ 2 (mod 60) e MCD(2, 60) ≠ 1, quindi Eulero non si applica direttamente. 2⁶ = 64 ≡ 4, quindi 2³⁴ = (2⁶)⁵·2⁴ ≡ 4⁵·16; 4⁵ = 1024 ≡ 4, quindi 2³⁴ ≡ 4·16 = 64 ≡ 4 (mod 60). Il resto è 4.
4. Attenzione: la domanda è anomala, perché chiede le soluzioni «modulo 30» di una congruenza modulo 21. L'insieme delle soluzioni intere è {5 + 7h | h ∈ ℤ}, che non è un'unione di classi modulo 30: per esempio 5 è soluzione, mentre 35 ≡ 5 (mod 30) non lo è (15·35 = 525 ≡ 0 (mod 21)). Il tutor risponde «ℤ₃₀» nel senso che ogni classe modulo 30 contiene soluzioni. Calcolo: MCD(15, 21) = 3 | 12, quindi ci sono soluzioni. Dividendo per 3: 5x ≡ 4 (mod 7); 5⁻¹ ≡ 3 (mod 7), quindi x ≡ 12 ≡ 5 (mod 7). Le soluzioni intere sono x = 5 + 7h (il tutor scrive 12 + 7h, stesso insieme). Poiché MCD(7, 30) = 1, al variare di h le classi [5 + 7h]₃₀ coprono tutto ℤ₃₀: ogni classe modulo 30 contiene soluzioni, ma non tutti i suoi elementi sono soluzioni.
**Concetti usati:** algoritmo di Euclide esteso, inverso modulo n, invertibili di un prodotto di anelli (ℤ^× = {±1}, φ(20)), potenze modulo n quando la base non è coprima con n, congruenze lineari con MCD > 1.

## [TUT2324-MD30GEN-P2] argomenti: combinatoria, disposizioni, combinazioni
**Testo:** (Simulazione del tutorato 2023/24, 30 gennaio 2024)
1. Una certa sigla alfanumerica è formata da tre lettere (di un alfabeto di 21 lettere) seguite da tre cifre numeriche (cifre possibili da 0 a 9). Le cifre possono essere ripetute, le lettere no. Quante sono le possibili sigle in tutto?
2. In quanti modi posso scegliere 3 numeri naturali x, y, z tali che x + y + z = 13?
**Soluzione:**
1. Lettere: disposizioni semplici di 21 oggetti a 3 a 3: 21·20·19 = 21!/18! = 7980. Cifre: disposizioni con ripetizione: 10³. Totale 7980·10³ = 7 980 000. Attenzione: il tutor scrive 21!·10³ (21! conterebbe tutti gli ordinamenti delle 21 lettere).
2. Attenzione: il testo è ambiguo (0 è un naturale? le terne sono ordinate?). Con 0 ∈ ℕ e terne ordinate ((1, 2, 10) diversa da (10, 2, 1)): combinazioni con ripetizione C^r_{3,13} = C(13 + 3 − 1, 3 − 1) = C(15, 2) = 105 (stelle e barre: 13 stelle e 2 barre in 15 posizioni). Senza lo 0 (x, y, z ≥ 1), terne ordinate: C(12, 2) = 66. Attenzione: il tutor trova C(14, 2) = 91, che non corrisponde a nessuna delle due letture: sceglie 2 «separatori» distinti fra 14 posizioni e così esclude solo i casi con y = 0 (due separatori nello stesso punto).
**Concetti usati:** disposizioni semplici e con ripetizione, principio di moltiplicazione, combinazioni con ripetizione (stelle e barre), soluzioni intere non negative di x + y + z = n.

## [TUT2324-MD30GEN-P3] argomenti: permutazioni, cicli-tipo-periodo, parita, omomorfismi
**Testo:** (Simulazione del tutorato 2023/24, 30 gennaio 2024, esercizio extra) Si considerino i seguenti cicli in S₇: σ₁ = (2 6 1 7 5), σ₂ = (1 3 6 4).
1. Calcolare la decomposizione in cicli disgiunti della composizione τ = σ₁ ∘ σ₂.
2. Determinare tipo, parità e periodo di τ.
3. Determinare σ ∈ S₇ tale che τ⁵⁵⁵ ∘ σ ∘ (1 3 5) = id.
4. Verificare che la funzione f : ℤ₂₀ → S₇ con f([k]) = τᵏ è ben definita, è un omomorfismo di gruppi da (ℤ₂₀, +) a (S₇, ∘) e determinare esplicitamente il nucleo.
**Soluzione:** soluzione nostra (il PDF ha solo il testo).
1. Si applica prima σ₂: 1→3→3, 3→6→1: (1 3); 2→2→6, 6→4→4, 4→1→7, 7→7→5, 5→5→2: (2 6 4 7 5). Quindi τ = (1 3)(2 6 4 7 5).
2. Tipo (5, 2); parità: 4 + 1 = 5 scambi, dispari; periodo mcm(5, 2) = 10.
3. 555 = 55·10 + 5, quindi τ⁵⁵⁵ = τ⁵ = (1 3)⁵(2 6 4 7 5)⁵ = (1 3). Da (1 3) ∘ σ ∘ (1 3 5) = id: σ = (1 3)⁻¹ ∘ (1 3 5)⁻¹ = (1 3)(1 5 3). Calcolo (prima (1 5 3)): 1→5→5, 5→3→1, 3→1→3: σ = (1 5). Verifica: (1 3)(1 5)(1 3 5) = id.
4. Ben definita perché per(τ) = 10 divide 20: se k = h + 20q allora τᵏ = τʰ(τ¹⁰)^(2q) = τʰ. Omomorfismo: f([k] + [h]) = τ^(k+h) = τᵏ ∘ τʰ. Ker f = {[k] | 10 | k} = {[0], [10]}.
**Concetti usati:** composizione di cicli non disgiunti (da destra a sinistra), tipo, parità e periodo, riduzione dell'esponente modulo il periodo, equazioni in Sₙ (moltiplicare per gli inversi dal lato giusto), omomorfismo ℤₙ → Sₘ e nucleo.

## [TUT2324-MD30GEN-P4] argomenti: gruppi, generatori, sottogruppi, omomorfismi, nucleo-immagine
**Testo:** (Simulazione del tutorato 2023/24, 30 gennaio 2024, esercizio extra) Sia G un gruppo ciclico di ordine 50 con generatore g.
1. Dire se f : G → (ℤ₃₀, +), gᵏ ↦ [3k]₃₀ e h : G → (ℤ₁₂₁, +), gᵏ ↦ [4k]₁₂₁ sono omomorfismi. Nel caso affermativo calcolare immagine e kernel.
2. Indicare tutti gli elementi di H = ⟨g¹⁰⟩ sottogruppo di G.
3. Indicare tutti i generatori di un sottogruppo di G di ordine 7 e tutti i generatori di un sottogruppo di G di ordine 10.
**Soluzione:** soluzione nostra (il PDF ha solo il testo).
1. f è ben definita perché 3·50 = 150 = 5·30 ≡ 0 (mod 30) (se gᵏ = gʰ allora k − h = 50q e 3k − 3h = 150q ≡ 0); è un omomorfismo: f(gᵏgʰ) = [3k + 3h] = f(gᵏ) + f(gʰ). Im f = ⟨[3]⟩ = {[0], [3], …, [27]} (10 elementi). Ker f = {gᵏ | 30 | 3k} = {gᵏ | 10 | k} = ⟨g¹⁰⟩ (5 elementi; 50/5 = 10 = |Im f|). h non è ben definita: g⁰ = g⁵⁰ ma [0] ≠ [200]₁₂₁ = [79]₁₂₁; quindi h non è un omomorfismo (l'unico omomorfismo G → ℤ₁₂₁ è quello nullo, perché MCD(50, 121) = 1).
2. g¹⁰ ha periodo 50/10 = 5: H = {1_G, g¹⁰, g²⁰, g³⁰, g⁴⁰}.
3. Ordine 7: nessun sottogruppo, perché 7 ∤ 50 (Lagrange). Ordine 10: l'unico sottogruppo è ⟨g⁵⟩ = {g⁰, g⁵, …, g⁴⁵}; i suoi generatori sono g^(5j) con MCD(j, 10) = 1: g⁵, g¹⁵, g³⁵, g⁴⁵.
**Concetti usati:** buona definizione di un omomorfismo da un gruppo ciclico (n·immagine del generatore = 0), immagine e nucleo, periodo di gᵏ = n/MCD(k, n), sottogruppi di un gruppo ciclico (uno per ogni divisore), generatori di un ciclico (φ(d) generatori), teorema di Lagrange.

## [TUT2425-SIM2801-P1] argomenti: gruppi, omomorfismi, nucleo-immagine, Z_N-additivo
**Testo:** (Simulazione del tutorato 2024/25, 28 gennaio 2025) Sia C = ⟨g⟩ un gruppo con 24 elementi.
a) Dimostrare che la funzione f : C → ℤ₈, gᵏ ↦ [4k] è ben definita. Calcolare f(g), f(g²), f(g)², 2f(g).
b) Dimostrare che f è un omomorfismo, calcolare Ker(f) e Im(f) e dire se f è iniettiva.
c) Sia H ⊆ ℤ₈ l'immagine di f. Determinare l'ordine di H, dire se f è suriettiva e determinare le seguenti controimmagini: f⁻¹([1]), f⁻¹([4]), f⁻¹({[1], [4]}).
**Soluzione:** soluzione nostra (il PDF ha solo il testo).
a) Lo stesso elemento ha molti esponenti: gʰ = gᵏ ⟺ 24 | h − k. Allora 4h − 4k = 4(h − k) è multiplo di 96, quindi di 8, e [4h] = [4k] in ℤ₈: f è ben definita. f(g) = [4]; f(g²) = [8] = [0]; f(g)² = [4]·[4] = [16] = [0] (se si intende f(g) + f(g), di nuovo [8] = [0]); 2f(g) = [8] = [0].
b) f(gʰ·gᵏ) = f(gʰ⁺ᵏ) = [4(h + k)] = [4h] + [4k] = f(gʰ) + f(gᵏ): omomorfismo da (C, ·) a (ℤ₈, +). Ker f = {gᵏ : 8 | 4k} = {gᵏ : k pari} = ⟨g²⟩ = {1, g², g⁴, …, g²²}, con 12 elementi. Im f = {[0], [4]}. Poiché Ker f ≠ {1}, f non è iniettiva (per esempio f(1) = f(g²) = [0]).
c) H = Im f = {[0], [4]} ha ordine 2 (coerente con |C|/|Ker f| = 24/12). f non è suriettiva (H ≠ ℤ₈). f⁻¹([1]) = ∅ ([1] ∉ H). f⁻¹([4]) = {gᵏ : k dispari} = {g, g³, …, g²³} = g·Ker f (12 elementi). f⁻¹({[1], [4]}) = f⁻¹([1]) ∪ f⁻¹([4]) = {g, g³, …, g²³}.
**Concetti usati:** buona definizione su un gruppo ciclico (gʰ = gᵏ ⟺ ord(g) | h − k), omomorfismo tra gruppo moltiplicativo e additivo, nucleo e immagine, iniettività ⟺ nucleo banale, |Im f| = |C|/|Ker f|, controimmagine di un elemento = laterale del nucleo (o vuota).

## [TUT2425-SIM2801-P2] argomenti: combinatoria, disposizioni, combinazioni
**Testo:** (Simulazione del tutorato 2024/25, 28 gennaio 2025) Devo sbloccare il mio vecchio telefono e non ricordo il PIN di 5 cifre.
a) In quanti modi può essere formato?
b) In quanti modi può essere formato sapendo che a posizioni delle cifre pari corrispondono cifre pari e a posizioni delle cifre dispari corrispondono cifre dispari?
c) In quanti modi può essere formato sapendo che le cifre sono tutte diverse tra loro, e la prima è necessariamente un 5 o un 4?
d) Quanti modi ho di scegliere le 5 cifre indipendentemente dall'ordine? E se so che sono tutte diverse?
**Soluzione:** soluzione nostra (il PDF ha solo il testo).
a) Ogni posizione può essere una qualsiasi delle 10 cifre 0-9 (disposizioni con ripetizione): 10⁵ = 100000.
b) Nelle posizioni pari (2ª e 4ª) va una cifra pari (0, 2, 4, 6, 8: 5 scelte), nelle posizioni dispari (1ª, 3ª, 5ª) una cifra dispari (5 scelte): 5⁵ = 3125. (Il risultato è lo stesso anche se si numerano le posizioni da 0.)
c) Prima cifra: 2 scelte (4 o 5); le altre 4 posizioni sono una disposizione semplice delle 9 cifre rimaste: 2·9·8·7·6 = 6048.
d) Senza ordine e con ripetizione si sceglie un multinsieme di 5 cifre fra 10 tipi: combinazioni con ripetizione C^r_{10,5} = C(5 + 10 − 1, 10 − 1) = C(14, 9) = C(14, 5) = 2002. Se le cifre sono tutte diverse: combinazioni semplici C(10, 5) = 252.
**Concetti usati:** disposizioni con ripetizione (nᵏ), principio del prodotto con vincoli di posizione, disposizioni semplici, combinazioni con ripetizione (stelle e barre), combinazioni semplici.

## [TUT2425-APP1B-P1] argomenti: cicli-tipo-periodo, parita, omomorfismi, nucleo-immagine
**Testo:** (Esame 14 gennaio 2025, Problema 1 versione B, svolto nel tutorato 2024/25) Si considerino le due permutazioni in S₆: σ = (1 3)(2 5 3)(3 6 1), τ = (1 2 3 4 5 6 / 2 1 6 5 3 4) (notazione a due righe: τ(1)=2, τ(2)=1, τ(3)=6, τ(4)=5, τ(5)=3, τ(6)=4). Rispondere a ciascuna domanda, motivando adeguatamente le risposte.
a) [Punti 4] Scrivere σ e τ come prodotti di cicli disgiunti, calcolarne il tipo (le lunghezze dei cicli), il periodo (ordine) e la parità (pari o dispari).
b) [Punti 3] Determinare una permutazione ν ∈ S₆ tale che σ¹⁰²⁵³ν = τ⁻¹, e scriverla in notazione matriciale (a due righe).
c) [Punti 4] Dimostrare che la funzione f : ℤ → S₆, n ↦ σⁿ è un omomorfismo, e calcolarne nucleo e immagine.
**Soluzione:**
a) Da destra a sinistra: σ(1) = 2, σ(2) = 5, σ(3) = 6, σ(4) = 4, σ(5) = 1, σ(6) = 3, quindi σ = (1 2 5)(3 6): tipo (3, 2), periodo mcm(3,2) = 6, parità (3−1) + (2−1) = 3, dispari. τ = (1 2)(3 6 4 5): tipo (4, 2), periodo 4, parità 1 + 3 = 4, pari. Attenzione: il tutor scrive il tipo di σ come (3, 2, 1), includendo il punto fisso 4; nel Quaderno il tipo è (3, 2).
b) σ ha periodo 6 e 10253 = 6·1708 + 5, quindi σ¹⁰²⁵³ = σ⁵ = σ⁻¹. Da σ⁻¹ν = τ⁻¹ segue ν = στ⁻¹. τ⁻¹ = τ³ = (1 2)(3 5 4 6). Calcolando ν(i) = σ(τ⁻¹(i)): ν = (1 2 3 4 5 6 / 5 2 1 3 4 6) = (1 5 4 3). Verifica: σ⁵ = (1 5 2)(3 6) e σ⁵ν = τ⁻¹.
c) f(n + m) = σⁿ⁺ᵐ = σⁿ ∘ σᵐ = f(n) ∘ f(m), quindi f è un omomorfismo da (ℤ, +) a (S₆, ∘). Ker f = {n : σⁿ = id} = 6ℤ (multipli del periodo). Im f = ⟨σ⟩ = {id, σ, σ², σ³, σ⁴, σ⁵} = {id, (1 2 5)(3 6), (1 5 2), (3 6), (1 2 5), (1 5 2)(3 6)}.
Nota: la versione A dello stesso problema è fra i problemi d'esame 2024/25 ([2425-GEN-P1-A]), con permutazioni diverse.
**Concetti usati:** decomposizione in cicli disgiunti, tipo, periodo = mcm, parità, riduzione dell'esponente modulo il periodo, inversa di una permutazione, risolvere σᵃν = τ⁻¹, omomorfismo n ↦ σⁿ, nucleo = multipli del periodo, immagine = sottogruppo ciclico generato.

## [TUT2425-APP1B-P2] argomenti: combinatoria, combinazioni, disposizioni, coefficienti-binomiali
**Testo:** (Esame 14 gennaio 2025, Problema 2 versione B, svolto nel tutorato 2024/25) In un negozio di fiori sono disponibili 4 varietà di fiori: Rose (R), Tulipani (T), Margherite (M), Orchidee (O). La quantità di ogni varietà è illimitata. Rispondere a ciascuna domanda, motivando adeguatamente le risposte. Non è necessario calcolare i risultati di potenze, fattoriali e coefficienti binomiali. Coerentemente con l'uso corrente dei termini, in un mazzo l'ordine è irrilevante, mentre in una fila l'ordine deve essere considerato.
a) [Punti 4] Quanti mazzi diversi di 4 fiori si possono comporre?
b) [Punti 3] Quanti mazzi diversi di 5 fiori si possono comporre in modo che ci siano almeno 2 rose? (Nessun vincolo sugli altri tipi.)
c) [Punti 4] Quante diverse file di 6 fiori si possono disporre in una fioriera (considerando l'ordine) in modo che contengano al massimo una margherita? (Nessun vincolo su R, T, O.)
**Soluzione:**
a) Combinazioni con ripetizione di 4 fiori da 4 tipi: C^r_{4,4} = C(4 + 4 − 1, 3) = C(7, 3) = 35.
b) Si mettono da parte 2 rose; restano 3 fiori da scegliere liberamente fra i 4 tipi, senza ordine: C(3 + 4 − 1, 3) = C(6, 3) = 20.
c) Due casi. Nessuna margherita: ogni posto è R, T o O, 3⁶ file. Esattamente una margherita: 6 posizioni possibili per M e 3⁵ modi per gli altri posti, 6·3⁵ = 2·3⁶. Totale 3⁶ + 2·3⁶ = 3⁷ = 2187.
Nota: la versione A dello stesso problema è fra i problemi d'esame 2024/25 ([2425-GEN-P2-A]), con numeri diversi.
**Concetti usati:** combinazioni con ripetizione (stelle e barre), «almeno k di un tipo» prenotando k elementi, disposizioni con ripetizione, somma sui casi con scelta della posizione.

## [TUT2526-SIM0801-P1] argomenti: combinatoria, disposizioni, coefficienti-binomiali
**Testo:** (Simulazione del tutorato 2025/26, 8 gennaio 2026) In una biblioteca ci sono: 5 libri di matematica, tutti diversi; 4 libri di informatica, tutti diversi; 3 libri di fisica, tutti diversi. Si vogliono scegliere 3 libri e disporli in fila su uno scaffale.
1. In quanti modi si possono scegliere e disporre 3 libri in modo che esattamente due siano di matematica?
2. In quanti modi si possono scegliere e disporre 3 libri in modo che almeno uno sia di informatica?
3. In quanti modi si possono scegliere e disporre 3 libri in modo che non compaiano libri di fisica?
**Soluzione:**
1. Si scelgono 2 libri di matematica fra 5, C(5,2) = 10, e 1 libro non di matematica fra 4 + 3 = 7; poi si ordinano i 3 libri in 3! modi: 10·7·6 = 420.
2. Complementare: tutte le file di 3 libri fra 12 meno quelle senza informatica (3 libri fra gli 8 non di informatica): 12!/9! − 8!/5! = 1320 − 336 = 984.
3. Si usano solo i 9 libri di matematica e informatica: 9!/6! = 9·8·7 = 504.
**Concetti usati:** prima scegliere e poi ordinare (combinazioni per permutazioni), disposizioni semplici n!/(n−k)!, passaggio al complementare per «almeno uno».

## [TUT2526-SIM0801-P2] argomenti: omomorfismi, nucleo-immagine, Z_N-additivo, prodotto-cartesiano
**Testo:** (Simulazione del tutorato 2025/26, 8 gennaio 2026) Si consideri f : ℤ₄₂ → ℤ₆ × ℤ₁₄, [n]₄₂ ↦ ([n]₆, [n]₁₄).
1. Si dimostri che f è ben definita ed è un omomorfismo di gruppi.
2. Si dica se f è iniettiva, suriettiva o biettiva.
3. Si calcoli f⁻¹([1]₆, [2]₁₄) e f⁻¹([1]₆, [1]₁₄).
**Soluzione:**
1. Se [n]₄₂ = [m]₄₂ allora 42 | n − m, quindi 6 | n − m e 14 | n − m: [n]₆ = [m]₆ e [n]₁₄ = [m]₁₄, f è ben definita. f([n] + [m]) = ([n + m]₆, [n + m]₁₄) = ([n]₆, [n]₁₄) + ([m]₆, [m]₁₄) = f([n]) + f([m]): omomorfismo (nel gruppo prodotto si somma componente per componente).
2. |ℤ₄₂| = 42 < 84 = |ℤ₆ × ℤ₁₄|, quindi f non è suriettiva. Ker f: [n]₆ = [0] e [n]₁₄ = [0] ⟺ 6 | n e 14 | n ⟺ mcm(6,14) = 42 | n, quindi Ker f = {[0]₄₂} e f è iniettiva. Non è biettiva.
3. n ≡ 1 (mod 6) e n ≡ 2 (mod 14): da n = 6k + 1 segue 6k ≡ 1 (mod 14), impossibile perché MCD(6,14) = 2 ∤ 1. Quindi f⁻¹([1]₆, [2]₁₄) = ∅ (in alternativa: n sarebbe insieme dispari e pari). f([1]₄₂) = ([1]₆, [1]₁₄) e f è iniettiva, quindi f⁻¹([1]₆, [1]₁₄) = {[1]₄₂}.
**Concetti usati:** buona definizione di funzioni fra classi resto (m | n), gruppo prodotto, omomorfismo, nucleo e iniettività, confronto delle cardinalità, mcm, congruenze lineari senza soluzione.
