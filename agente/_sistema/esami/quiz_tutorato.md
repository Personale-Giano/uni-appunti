# Quiz delle simulazioni del tutorato MDAG, Matematica Discreta (a.a. 2023/24-2025/26)

Nota: quiz delle simulazioni del tutorato MDAG dal 2023/24 al 2025/26 (2023/24: simulazioni MDSIM1, MDSIM2, MDSIM3 di gennaio 2024 e simulazione del 30 gennaio 2024; 2024/25: simulazione del 28 gennaio 2025 e Quiz v. 2 dell'esame del 14 gennaio 2025 svolto nel tutorato; 2025/26: simulazione dell'8 gennaio 2026). La simulazione MDAG1 del 2024/25 (riproposta nel 2025/26) è la stessa del 2023/24, quindi non è ripetuta. Della simulazione del 28 gennaio 2025 mancano i quiz 4, 5, 6, 8 e 9, uguali a quelli dell'esame del 3 luglio 2024. Opzioni rinumerate 1-5. Soluzioni verificate con Python; gli errori dei tutor sono corretti e segnalati nelle righe ATTENZIONE. Convenzione: permutazioni composte da destra a sinistra.

# Prova TUT2324-MDSIM1 - Simulazione del tutorato 2023/24, 11 gennaio 2024

## [TUT2324-MDSIM1-Q01] argomenti: disposizioni, combinatoria
Avendo a disposizione le cifre da 0 a 9, quante sono le possibili password da 8 cifre se non sono ammesse ripetizioni della stessa cifra?
1. 10!/8!
2. 10⁸
3. 5 · 9!
4. 10!
5. Nessuna delle precedenti
RISPOSTA: 3
SPIEGAZIONE: Sequenze ordinate di 8 cifre distinte su 10: disposizioni semplici D₁₀,₈ = 10!/(10 − 8)! = 10!/2 = 5·9! = 1 814 400. 10!/8! = 90 sono le disposizioni di 2 cifre; 10⁸ ammette ripetizioni.

## [TUT2324-MDSIM1-Q02] argomenti: cicli-tipo-periodo, parita
Una permutazione ha tipo (4, 3, 2). Quali sono il suo periodo e parità?
1. periodo 24, pari
2. periodo 9, pari
3. periodo 12, dispari
4. periodo 9, dispari
5. periodo 12, pari
RISPOSTA: 5
SPIEGAZIONE: Periodo = mcm(4, 3, 2) = 12 (non il prodotto né la somma). Un ciclo di lunghezza ℓ è prodotto di ℓ − 1 scambi: (4 − 1) + (3 − 1) + (2 − 1) = 6 scambi, quindi pari.

## [TUT2324-MDSIM1-Q03] argomenti: aritmetica-modulare
Se 5¹³ ≡ x mod 18 allora
1. x = 1
2. x = 7
3. x = 0
4. x = 5
5. x = 9
RISPOSTA: 4
SPIEGAZIONE: MCD(5, 18) = 1 e φ(18) = 6, quindi 5⁶ ≡ 1 (mod 18) per Eulero. 13 = 2·6 + 1, quindi 5¹³ ≡ 5 (mod 18). (In effetti il periodo di 5 modulo 18 è proprio 6.)

## [TUT2324-MDSIM1-Q04] argomenti: omomorfismi, Z_N-additivo
Sia data la funzione f : ℤ₈ → ℤ₁₆, [k]₈ ↦ [2k]₁₆. Scegliere l'alternativa corretta:
1. f è un isomorfismo di gruppi
2. f è un omomorfismo di gruppi iniettivo
3. f è ben definita ma non è un omomorfismo di gruppi
4. f non è ben definita
5. f è un omomorfismo di gruppi suriettivo
RISPOSTA: 2
SPIEGAZIONE: Ben definita: k ≡ h (mod 8) ⇒ 2k ≡ 2h (mod 16). Omomorfismo: [2(k + h)] = [2k] + [2h]. Nucleo: 2k ≡ 0 (mod 16) ⟺ k ≡ 0 (mod 8), quindi iniettiva. Im f = {[0], [2], …, [14]} ha 8 elementi su 16: non suriettiva, quindi non isomorfismo.

# Prova TUT2324-MDSIM2 - Simulazione del tutorato 2023/24, 12 gennaio 2024

## [TUT2324-MDSIM2-Q01] argomenti: cicli-tipo-periodo, permutazioni
Si consideri τ = (1 5 3 4 6)(2 7 8) in S₈. Scegliere l'alternativa corretta:
1. τ² e τ⁵ sono cicli
2. τ³ e τ⁵ sono cicli
3. τ² e τ⁴ sono cicli
4. τ³ e τ⁴ sono cicli
5. τ⁴ e τ⁵ sono cicli
RISPOSTA: 2
SPIEGAZIONE: I cicli disgiunti commutano: τᵏ = (1 5 3 4 6)ᵏ(2 7 8)ᵏ. τᵏ è un solo ciclo quando uno dei due fattori diventa l'identità: τ³ = (1 5 3 4 6)³ = (1 4 5 6 3) e τ⁵ = (2 7 8)⁵ = (2 8 7). τ² e τ⁴ hanno ancora due cicli.

## [TUT2324-MDSIM2-Q02] argomenti: gruppi, generatori, prodotto-cartesiano
Dire quali dei seguenti è un gruppo ciclico:
1. (ℤ₂ × ℤ₃ × ℤ₆, +)
2. (ℤ₂ × ℤ₂ × ℤ₃, +)
3. (ℚ, +)
4. (ℤ₂ × ℤ₃ × ℤ₅, +)
5. (S₅, ∘)
RISPOSTA: 4
SPIEGAZIONE: ℤₙ × ℤₘ è ciclico ⟺ MCD(n, m) = 1. ℤ₂ × ℤ₃ × ℤ₅ ≅ ℤ₆ × ℤ₅ ≅ ℤ₃₀. ℤ₂ × ℤ₃ × ℤ₆ ≅ ℤ₆ × ℤ₆ (MCD 6) e ℤ₂ × ℤ₂ × ℤ₃ ≅ ℤ₂ × ℤ₆ (MCD 2) no; S₅ non è abeliano; (ℚ, +) non è ciclico (un sottogruppo ⟨p/q⟩ non contiene p/(2q)).
ATTENZIONE: il tutor scrive «MCD(6,6) = 1»: è un refuso, MCD(6, 6) = 6.

## [TUT2324-MDSIM2-Q03] argomenti: funzioni, iniettiva-suriettiva-inversa
Sia f : ℤ → ℤ, n ↦ 3n − 8. Scegliere l'alternativa corretta:
1. f è suriettiva
2. f(ℕ) ⊆ ℕ
3. f è biettiva
4. f⁻¹(1) = ∅
5. f è iniettiva
RISPOSTA: 5
SPIEGAZIONE: 3n − 8 = 3m − 8 ⇒ n = m: iniettiva. Non suriettiva: 3n − 8 = 2 dà n = 10/3 ∉ ℤ (quindi nemmeno biettiva). f(1) = −5 ∉ ℕ. f⁻¹(1) = {3} ≠ ∅.

## [TUT2324-MDSIM2-Q04] argomenti: Z_N-moltiplicativo
Quanti sono gli elementi invertibili di ℤ₄₀ rispetto al prodotto?
1. 28
2. 16
3. 22
4. 10
5. 4
RISPOSTA: 2
SPIEGAZIONE: Sono le classi coprime con 40: |ℤ₄₀^×| = φ(40) = φ(2³)·φ(5) = 4·4 = 16.

# Prova TUT2324-MDSIM3 - Simulazione del tutorato 2023/24, gennaio 2024

## [TUT2324-MDSIM3-Q01] argomenti: aritmetica-modulare
Si consideri la congruenza 10x ≡ 35 mod 45. Scegliere l'alternativa corretta:
1. è equivalente alla congruenza x ≡ 26 mod 45
2. ammette una ed una sola soluzione in ℤ₄₅
3. è equivalente alla congruenza 2x ≡ 7 mod 45
4. non ammette soluzione
5. ammette infinite soluzioni in ℤ
RISPOSTA: 5
SPIEGAZIONE: MCD(10, 45) = 5 | 35: si divide tutto per 5, modulo compreso: 2x ≡ 7 (mod 9), x ≡ 5·7 = 35 ≡ 8 (mod 9). In ℤ le soluzioni sono 8 + 9t, infinite; in ℤ₄₅ sono 5 (8, 17, 26, 35, 44). Trappole: dividere anche il modulo (mod 9, non mod 45); x ≡ 26 è solo una delle 5 classi.

## [TUT2324-MDSIM3-Q02] argomenti: cicli-tipo-periodo, permutazioni, combinatoria
Quante permutazioni di tipo (5, 2, 2) ci sono in S₁₀?
1. 9!
2. 9!/4
3. C(9, 5)
4. C(9, 2)
5. Nessuna delle precedenti
RISPOSTA: 2
SPIEGAZIONE: Scelte successive: 5-ciclo C(10, 5)·4!, primo scambio C(5, 2), secondo C(3, 2), diviso 2! perché i due scambi sono intercambiabili: 252·24·10·3/2 = 90720 = 10!/(5·2·2·2!) = 9!/4.

## [TUT2324-MDSIM3-Q03] argomenti: gruppi
Dato l'insieme ℝ × ℝ si consideri la seguente operazione: (a, b) ∗ (c, d) = (ac − bd, ad + bc). Scegliere l'alternativa corretta:
1. (ℝ², ∗) non è un monoide
2. (ℝ², ∗) è un monoide non commutativo
3. (ℝ², ∗) è un monoide commutativo
4. (ℝ², ∗) è un gruppo con elemento neutro (1, 1)
5. Nessuna delle precedenti
RISPOSTA: 3
SPIEGAZIONE: È il prodotto dei numeri complessi a + bi: associativo e commutativo, con neutro (1, 0) ((a, b) ∗ (1, 0) = (a, b)). Non è un gruppo: (0, 0) ∗ (a, b) = (0, 0) per ogni (a, b), quindi (0, 0) non ha inverso. (1, 1) non è neutro: (a, b) ∗ (1, 1) = (a − b, a + b).

## [TUT2324-MDSIM3-Q04] argomenti: omomorfismi, Z_N-additivo
Sia data la funzione f : ℤ₄ → ℤ₁₂, [k]₄ ↦ [3k + 2]₁₂. Scegliere l'alternativa corretta:
1. f è un isomorfismo
2. f è ben definita ma non è un omomorfismo di gruppi
3. f è un omomorfismo di gruppi iniettivo
4. f non è ben definita
5. f è un omomorfismo di gruppi suriettivo
RISPOSTA: 2
SPIEGAZIONE: Ben definita: k ≡ h (mod 4) ⇒ 3k ≡ 3h (mod 12) ⇒ 3k + 2 ≡ 3h + 2. Non omomorfismo: f([0]₄) = [2]₁₂ ≠ [0]₁₂ (un omomorfismo manda lo zero nello zero); oppure f(k + h) = [3k + 3h + 2] mentre f(k) + f(h) = [3k + 3h + 4].

# Prova TUT2324-MD30GEN - Simulazione del tutorato 2023/24, 30 gennaio 2024

## [TUT2324-MD30GEN-Q01] argomenti: combinatoria
Quanti sono gli anagrammi della parola ASSASSINATA?
1. C(11, 4)
2. 11! − (2!)³(4!)²
3. 11!/4!
4. 11!/(4!)²
5. C(11, 2)
RISPOSTA: 4
SPIEGAZIONE: 11 lettere: A ×4, S ×4, I, N, T una volta. Permutazioni con ripetizione: 11!/(4!·4!·1!·1!·1!) = 69300.

## [TUT2324-MD30GEN-Q02] argomenti: Z_N-moltiplicativo, aritmetica-modulare
Selezionare l'inverso moltiplicativo di 5²⁵ − 2 modulo 26:
1. 3
2. 11
3. 20
4. 9
5. non esiste
RISPOSTA: 4
SPIEGAZIONE: MCD(5, 26) = 1, φ(26) = 12: per il teorema di Eulero 5¹² ≡ 1, quindi 5²⁵ = (5¹²)²·5 ≡ 5 e 5²⁵ − 2 ≡ 3 (mod 26). 3·9 = 27 ≡ 1: l'inverso è 9.
ATTENZIONE: il tutor cita il «piccolo teorema di Fermat», che vale solo per moduli primi; 26 non è primo, quindi serve il teorema di Eulero.

## [TUT2324-MD30GEN-Q03] argomenti: funzioni, iniettiva-suriettiva-inversa
Sia f : ℤ → ℤ la funzione f(n) = n² + n. Allora
1. f è iniettiva
2. f è suriettiva
3. per ogni m pari f⁻¹(m) = ∅
4. per ogni m dispari f⁻¹(m) = ∅
5. f(ℕ) ⊄ ℕ
RISPOSTA: 4
SPIEGAZIONE: n² + n = n(n + 1) è prodotto di due interi consecutivi, quindi sempre pari: nessun dispari ha controimmagine. Non iniettiva (f(0) = f(−1) = 0); non suriettiva (n(n + 1) ≥ 0, i negativi non sono immagini); f⁻¹(0) = {0, −1} ≠ ∅; f(ℕ) ⊆ ℕ.

## [TUT2324-MD30GEN-Q04] argomenti: gruppi, generatori, prodotto-cartesiano
Individuare l'unico gruppo ciclico tra quelli proposti
1. (ℤ₄ × ℤ₆, +)
2. (ℤ₂ × ℤ₃, +)
3. (ℝ, +)
4. (ℚ, +)
5. (S₁₀, ∘)
RISPOSTA: 2
SPIEGAZIONE: ℤₙ × ℤₘ è ciclico ⟺ MCD(n, m) = 1: ℤ₂ × ℤ₃ ≅ ℤ₆ (generato da ([1], [1])). ℤ₄ × ℤ₆ no (MCD 2); ℝ non è numerabile, ℚ non è ciclico; S₁₀ non è abeliano.

## [TUT2324-MD30GEN-Q05] argomenti: generatori, Z_N-moltiplicativo
Quanti sono i generatori di (ℤ₂₀^×, ·)?
1. 1
2. 5
3. 2
4. 0
5. 6
RISPOSTA: 4
SPIEGAZIONE: ℤ₂₀^× = {1, 3, 7, 9, 11, 13, 17, 19} ha 8 elementi, ma ogni elemento ha periodo 1, 2 o 4: ⟨3⟩ = {3, 9, 7, 1}, ⟨11⟩ = {11, 1}, ⟨13⟩ = {13, 9, 17, 1}, ⟨19⟩ = {19, 1}, … Nessuno ha periodo 8: il gruppo non è ciclico e non ha generatori.

## [TUT2324-MD30GEN-Q06] argomenti: composizione, funzioni
Siano f : ℤ → ℤ, f(x) = x² se x ≡ 0 mod 3, 0 se x ≡ 1 mod 3, 1 se x ≡ 2 mod 3, e g : ℤ → ℤ, g(x) = x + 1 se x ≡ 0 mod 2, 2x − 1 se x ≡ 1 mod 2. Indicare la risposta corretta della composizione g ∘ f
1. g ∘ f(x) = x² + 1 se x = 3k e k è pari; 2x² − 1 se x = 3k e k è dispari; 1 altrimenti
2. g ∘ f(x) = 2x² − 1 se x = 3k e k è pari; x² + 1 se x = 3k e k è dispari; 1 altrimenti
3. g ∘ f(x) = (x + 1)² se x = 3k e k è pari; (2x − 1)² se x = 3k e k è dispari; 0 se x ≡ 1 mod 3; 1 se x ≡ 2 mod 3
4. g ∘ f(x) = (2x − 1)² se x = 3k e k è pari; (x + 1)² se x = 3k e k è dispari; 0 se x ≡ 1 mod 3; 1 se x ≡ 2 mod 3
5. Non è possibile fare tale composizione
RISPOSTA: 1
SPIEGAZIONE: Si applica prima f. Se x = 3k, f(x) = 9k², che ha la parità di k: k pari ⇒ g(x²) = x² + 1; k dispari ⇒ g(x²) = 2x² − 1. Se x ≡ 1 (mod 3), f(x) = 0 (pari) e g(0) = 1; se x ≡ 2, f(x) = 1 (dispari) e g(1) = 2 − 1 = 1. Quindi «1 altrimenti».

# Prova TUT2425-SIM2801 - Simulazione del tutorato 2024/25, 28 gennaio 2025

## [TUT2425-SIM2801-Q01] argomenti: operazioni-insiemi, appartenenza-inclusione
Siano R = {a, c, d, h, p, r} e S = {c, d, e, h, m, p, q, t}. Allora
1. h ∉ R ∩ S
2. {c, d, p} = R ∩ S
3. {d, h} ⊂ R ∩ S
4. {a, q} ∈ R ∪ S
5. {d, h, r, s} ⊂ R ∪ S
RISPOSTA: 3
SPIEGAZIONE: R ∩ S = {c, d, h, p}, quindi {d, h} ⊂ R ∩ S. h ∈ R ∩ S; {c, d, p} non contiene h; {a, q} è un insieme, non un elemento di R ∪ S; s ∉ R ∪ S.

## [TUT2425-SIM2801-Q02] argomenti: prodotto-cartesiano
Siano A = {α, β, σ, τ} e B = {α, δ, γ, τ}. Allora la quadrupla (α, γ, τ, σ) può appartenere solo a:
1. A × B × A × B
2. A × A × A × B
3. B × B × B × A
4. A × B × B × B
5. B × A × A × A
RISPOSTA: 3
SPIEGAZIONE: α e τ stanno in A e in B; γ sta solo in B (seconda componente: B); σ sta solo in A (quarta componente: A). Fra le opzioni solo B × B × B × A rispetta questi vincoli.

## [TUT2425-SIM2801-Q03] argomenti: funzioni, iniettiva-suriettiva-inversa
Sia f : ℤ → ℤ la funzione f(n) = 2n se n è dispari, f(n) = 4 se n è pari. Allora
1. f è suriettiva
2. f(n/2) = 2 per ogni n pari
3. f(2n) = 4n per ogni n dispari
4. f⁻¹(p) = ∅ per ogni p primo
5. f NON è iniettiva
RISPOSTA: 5
SPIEGAZIONE: f(0) = f(2) = 4, quindi f non è iniettiva. Non è suriettiva (i dispari non sono immagini); f(n/2) = n se n/2 è dispari (per esempio f(3) = 6); f(2n) = 4 per ogni n, non 4n; f⁻¹(2) = {1} ≠ ∅.

## [TUT2425-SIM2801-Q07] argomenti: generatori, Z_N-additivo
Il numero di generatori di ℤ₇₂ è
1. 36
2. 6
3. 18
4. 16
5. 24
RISPOSTA: 5
SPIEGAZIONE: I generatori di (ℤ₇₂, +) sono le classi [a] con (a, 72) = 1: φ(72) = φ(8)·φ(9) = 4·6 = 24.

## [TUT2425-SIM2801-Q10] argomenti: gruppi, sottogruppi
Sia G un gruppo e g un suo elemento tale che g⁷ = g⁻⁵. Solo uno dei seguenti valori è accettabile per |⟨g⟩|:
1. 3
2. 15
3. 7
4. 18
5. 24
RISPOSTA: 1
SPIEGAZIONE: g⁷ = g⁻⁵ equivale a g¹² = e, quindi il periodo di g (= |⟨g⟩|) divide 12. Tra le opzioni solo 3 divide 12.

# Prova TUT2425-APP1B - Esame 14 gennaio 2025, Quiz v. 2 (svolto nel tutorato 2024/25)

## [TUT2425-APP1B-Q01] argomenti: operazioni-insiemi, appartenenza-inclusione
Siano X = {b, f, k, s, z} e Y = {f, h, s, t}. Allora
1. ∅ ∈ X ∩ Y
2. {f, s} ∈ X ∩ Y
3. {k, s} ⊂ X ∩ Y
4. b ∉ X ∩ Y
5. s ⊂ X ∩ Y
RISPOSTA: 4
SPIEGAZIONE: X ∩ Y = {f, s}. b ∈ X ma b ∉ Y, quindi b ∉ X ∩ Y. ∅ e {f, s} sono sottoinsiemi, non elementi; k ∉ Y; s è un elemento, non un insieme.

## [TUT2425-APP1B-Q02] argomenti: prodotto-cartesiano
Siano A = {2, 3, 8, 9} e B = {1, 5, 6, 9}. Allora la terna (1, 9, 3) è un elemento in
1. B × A × A
2. A × B × B
3. A × A × A
4. B × A × B
5. A × A × B
RISPOSTA: 1
SPIEGAZIONE: 1 ∈ B (non in A), 9 sta in entrambi, 3 ∈ A (non in B): la terna sta in B × A × A (e in B × B × A, che non è fra le opzioni).

## [TUT2425-APP1B-Q03] argomenti: funzioni, iniettiva-suriettiva-inversa
Sia f : ℤ → ℕ la funzione f(n) = n² + 2 se n è pari, f(n) = n² se n è dispari. Allora
1. s ∈ im(f) ⇒ s + 1 ∉ im(f)
2. f⁻¹(p) = ∅ se p è primo
3. f(2n) = 4n² + 4 per ogni n
4. f non è iniettiva
5. f è suriettiva
RISPOSTA: 4
SPIEGAZIONE: f(n) = f(−n) per ogni n (per esempio f(1) = f(−1) = 1): non iniettiva. Falsi: f(1) = 1 e f(0) = 2 sono entrambi immagini; f⁻¹(2) = {0}; f(2n) = 4n² + 2; 3 non è immagine (f⁻¹(3) = ∅).

## [TUT2425-APP1B-Q04] argomenti: combinatoria, disposizioni
Quanti modi ci sono per far sedere 4 persone in una fila di 12 sedie?
1. 12!/8!
2. 12⁴
3. 12!/4!
4. 12!
5. 4¹²
RISPOSTA: 1
SPIEGAZIONE: Disposizioni semplici: la prima persona ha 12 sedie, la seconda 11, la terza 10, la quarta 9: 12·11·10·9 = 12!/8! = 11880. (Il tutor lo vede come anagrammi di ABCD seguito da 8 S uguali.)

## [TUT2425-APP1B-Q05] argomenti: cicli-tipo-periodo, parita
Una permutazione π ha tipo (6, 3, 2). Allora π
1. è pari ed ha periodo 12
2. è dispari ed ha periodo 6
3. è pari ed ha periodo 6
4. è pari ed ha periodo 18
5. è dispari ed ha periodo 12
RISPOSTA: 3
SPIEGAZIONE: Parità: (6−1) + (3−1) + (2−1) = 8, pari. Periodo mcm(6, 3, 2) = 6.

## [TUT2425-APP1B-Q06] argomenti: cicli-tipo-periodo, permutazioni
Una permutazione σ soddisfa σ⁸ = σ⁻⁴. Allora il tipo di σ NON può essere
1. (9, 4)
2. (4, 2, 2)
3. (6, 4, 2)
4. (6, 6, 2)
5. (12, 4)
RISPOSTA: 1
SPIEGAZIONE: σ⁸ = σ⁻⁴ equivale a σ¹² = id, quindi il periodo divide 12. I periodi sono mcm: 36, 4, 12, 6, 12. Solo 36 non divide 12.
ATTENZIONE: nella tabella il tutor scrive (4, 4, 2) al posto di (4, 2, 2); il periodo è 4 in entrambi i casi.

## [TUT2425-APP1B-Q07] argomenti: generatori, Z_N-additivo
Il numero dei generatori del gruppo additivo ℤ₉₆ è
1. 40
2. 16
3. 24
4. 32
5. 2
RISPOSTA: 4
SPIEGAZIONE: Sono le classi coprime con 96 = 2⁵·3: φ(96) = 96·(1/2)·(2/3) = 32.

## [TUT2425-APP1B-Q08] argomenti: Z_N-moltiplicativo, MCD-euclide
In ℤ₈₆ l'inverso moltiplicativo di [17] è
1. [11]
2. [81]
3. [24]
4. non esiste
5. [29]
RISPOSTA: 2
SPIEGAZIONE: 86 = 5·17 + 1, quindi 1 = 86 − 5·17 e l'inverso è [−5] = [81] (17·81 = 1377 = 16·86 + 1).

## [TUT2425-APP1B-Q09] argomenti: aritmetica-modulare
Quale delle seguenti congruenze ha esattamente 3 soluzioni modulo 30?
1. 13X ≡ 4 mod 30
2. 12X ≡ 10 mod 30
3. 8X ≡ 14 mod 30
4. 14X ≡ 22 mod 60
5. 21X ≡ 27 mod 30
RISPOSTA: 5
SPIEGAZIONE: MCD(21, 30) = 3 divide 27: si riduce a 7X ≡ 9 (mod 10), una soluzione X ≡ 7 (mod 10), cioè 3 soluzioni mod 30 (7, 17, 27). Le altre: 1 ha una sola soluzione; 2 nessuna (6 ∤ 10); 3 due soluzioni (13, 28); 4 si riduce a 7X ≡ 11 (mod 30), una sola soluzione mod 30.
ATTENZIONE: nel testo d'esame l'opzione 4 è stampata «14X ≡ mod22 mod 60» (refuso). Per l'opzione 2 il tutor scrive «6, 10 coprimi»: è sbagliato (MCD(6,10) = 2); il motivo giusto è che 6 non divide 10.

## [TUT2425-APP1B-Q10] argomenti: gruppi, sottogruppi
Sia G un gruppo e g ∈ G un elemento tale che g¹⁴ = g⁻⁴. Solo uno dei seguenti valori è possibile per |⟨g⟩|. Dire quale.
1. 36
2. 4
3. 8
4. 10
5. 9
RISPOSTA: 5
SPIEGAZIONE: g¹⁴ = g⁻⁴ equivale a g¹⁸ = e: il periodo di g divide 18. Tra le opzioni solo 9 divide 18.

# Prova TUT2526-SIM0801 - Simulazione del tutorato 2025/26, 8 gennaio 2026

## [TUT2526-SIM0801-Q01] argomenti: operazioni-insiemi, appartenenza-inclusione
Siano A = {a, c, e, g} e B = {b, c, f, g}. Quale delle seguenti affermazioni è vera?
1. a ∈ A ∩ B
2. {c, g} = A ∩ B
3. {a, e} ⊆ A ∩ B
4. B ⊆ A
5. {b, f, h} ⊆ A ∪ B
RISPOSTA: 2
SPIEGAZIONE: A ∩ B = {c, g}, quindi la 2 è vera. Sono false la 1 (a ∉ B), la 3 (a ∉ B), la 4 (b ∉ A) e la 5 (h non sta né in A né in B).
ATTENZIONE: nella simulazione originale l'opzione 5 era {b, f} ⊆ A ∪ B, anch'essa vera (il tutor indica come corrette sia b sia e); qui è stata cambiata perché ci sia una sola risposta giusta.

## [TUT2526-SIM0801-Q02] argomenti: partizioni, insiemi
Sia X = {1, 2, 3, 4, 5, 6, 7, 8}. Quale delle seguenti famiglie di sottoinsiemi è un ricoprimento di X ma non una partizione?
1. {{1, 2, 3}, {4, 5, 6}, {7, 8}}
2. {{1, 2, 3, 4}, {5, 6, 7, 8}}
3. {{1, 2, 3}, {3, 4, 5}, {6, 7, 8}}
4. {{1, 2}, {3, 4}, {5, 6}}
5. {{1, 2, 3, 4, 5, 6, 7, 8}}
RISPOSTA: 3
SPIEGAZIONE: Ricoprimento: l'unione è X. Partizione: in più i blocchi sono disgiunti. La 3 copre X ma 3 sta in due blocchi. 1, 2 e 5 sono partizioni; la 4 non copre 7 e 8.
ATTENZIONE: nel PDF le famiglie sono scritte come unioni di insiemi («{1,2,3} ∪ {4,5,6} ∪ {7,8}»); qui sono riscritte come insiemi di blocchi.

## [TUT2526-SIM0801-Q03] argomenti: composizione, funzioni
Siano f(x) = 2x − 3 e g(x) = ax + b. Sapendo che (g ∘ f)(x) = 6x − 5, determinare g(x).
1. g(x) = 3x + 4
2. g(x) = 3x + 1
3. g(x) = 2x + 1
4. g(x) = 3x − 1
5. g(x) = 6x − 5
RISPOSTA: 1
SPIEGAZIONE: g(f(x)) = a(2x − 3) + b = 2ax − 3a + b = 6x − 5 dà a = 3 e −9 + b = −5, cioè b = 4.

## [TUT2526-SIM0801-Q04] argomenti: combinazioni, coefficienti-binomiali
Quanti sono i modi di scegliere quattro numeri divisibili per 4 e tre numeri non divisibili per 4 compresi tra 1 e 20 inclusi?
1. C(5, 4)·C(15, 3)
2. C(20, 7)
3. C(10, 4)·C(10, 3)
4. C(4, 4)·C(16, 3)
5. C(20, 4)·C(20, 3)
RISPOSTA: 1
SPIEGAZIONE: Fra 1 e 20 i multipli di 4 sono 5 (4, 8, 12, 16, 20) e gli altri sono 15: C(5,4)·C(15,3) = 5·455 = 2275.

## [TUT2526-SIM0801-Q05] argomenti: permutazioni, cicli-tipo-periodo
Sia π = (1 2 3 4 5) ∈ S₅. Quanto vale π²⁹(2)?
1. 1
2. 2
3. 3
4. 4
5. 5
RISPOSTA: 1
SPIEGAZIONE: π ha periodo 5 e 29 ≡ 4 (mod 5), quindi π²⁹ = π⁴ = π⁻¹ e π⁻¹(2) = 1.

## [TUT2526-SIM0801-Q06] argomenti: permutazioni, cicli-tipo-periodo
La decomposizione della permutazione (1 7 3)(2 6)(3 5 4)(1 5) ∈ S₇ in cicli disgiunti è:
1. (1 4 5 7 3)(2 6)
2. (1 7)(2 6)(3 4 5)
3. (1 5 4 7)(2 6)(3)
4. (1 3 7 4 5)(2 6)
5. (1 4)(2 6)(3 5 7)
RISPOSTA: 5
SPIEGAZIONE: Da destra a sinistra: 1 → 5 (da (1 5)) → 4 (da (3 5 4)), quindi 1 ↦ 4; 4 → 3 → 1, quindi 4 ↦ 1: ciclo (1 4). 3 → 5 (da (3 5 4)), quindi 3 ↦ 5; 5 → 1 (da (1 5)) → 7 (da (1 7 3)), quindi 5 ↦ 7; 7 → 3 (da (1 7 3)): ciclo (3 5 7). Infine (2 6). Risultato (1 4)(2 6)(3 5 7).

## [TUT2526-SIM0801-Q07] argomenti: generatori, gruppi
Sia G = ⟨g⟩ un gruppo ciclico di ordine 12. Qual è l'ordine dell'elemento g⁸?
1. 1
2. 2
3. 3
4. 4
5. 6
RISPOSTA: 3
SPIEGAZIONE: ord(gᵏ) = 12/MCD(12, k) = 12/4 = 3 (infatti (g⁸)³ = g²⁴ = e).

## [TUT2526-SIM0801-Q08] argomenti: aritmetica-modulare
Quale delle seguenti congruenze ha nessuna soluzione modulo 18?
1. 6x ≡ 12 (mod 18)
2. 9x ≡ 3 (mod 18)
3. 4x ≡ 2 (mod 18)
4. 3x ≡ 6 (mod 18)
5. 12x ≡ 6 (mod 18)
RISPOSTA: 2
SPIEGAZIONE: ax ≡ b (mod n) ha soluzioni sse MCD(a, n) | b. MCD(9, 18) = 9 non divide 3. Nelle altre: 6 | 12, 2 | 2, 3 | 6, 6 | 6.

## [TUT2526-SIM0801-Q09] argomenti: base-2, altro
Il numero 2131₍₄₎ rappresentato in base 10 è:
1. 145
2. 151
3. 157
4. 159
5. 165
RISPOSTA: 3
SPIEGAZIONE: 2·4³ + 1·4² + 3·4 + 1 = 128 + 16 + 12 + 1 = 157.

## [TUT2526-SIM0801-Q10] argomenti: cicli-tipo-periodo, parita
Il tipo di una permutazione π ∈ S₁₃ è (5, 3, 3, 2). Quale affermazione è vera?
1. π è dispari e ha periodo 13
2. π è pari e ha periodo 13
3. π è pari e ha periodo 30
4. π è dispari e ha periodo 30
5. π è dispari e ha periodo 90
RISPOSTA: 4
SPIEGAZIONE: Periodo mcm(5, 3, 3, 2) = 30; parità 4 + 2 + 2 + 1 = 9, dispari.
ATTENZIONE: nel PDF le opzioni sono solo 4; la 5 («dispari e periodo 90», cioè il prodotto 5·3·3·2 invece del mcm) è aggiunta da noi per avere 5 opzioni.
