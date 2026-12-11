# Algebra lineare e Geometria: problemi e quiz delle simulazioni del tutorato

Nota: problemi e quiz presi dalle simulazioni d'esame del tutorato MDAG (Algebra lineare e Geometria, UniTo) degli a.a. 2023/24, 2024/25 e 2025/26.
- Sigle negli ID: TUT2324-AGSIM1 = simulazione del tutorato 2023/24 del 9 gennaio 2024; TUT2324-AGSIM2 = simulazione del 15 gennaio 2024; TUT2324-AGSIM3 = simulazione del 30 gennaio 2024; TUT2324-AG2FEB = prova di Geometria del 2 febbraio 2024 (testo e soluzioni nello stesso PDF); TUT2425-MDAG2 = simulazione MDAG2 del tutorato 2024/25 (30 gennaio 2025), riusata anche nel 2025/26; TUT2425-SIMGEN = simulazione del tutorato 2024/25 del 9 gennaio 2025; TUT2526-SIMGEN = simulazione del tutorato 2025/26 dell'8-9 gennaio 2026 (il PDF non ha soluzioni: le abbiamo scritte noi).
- La simulazione MDAG2 (2024/25) riusa quasi tutta quella del 2023/24: i suoi problemi 1 e 2 sono AGSIM1-P2 e AGSIM3-P1, i suoi quiz 1, 2, 3 e 5 sono AGSIM3-Q01, AGSIM1-Q01, AGSIM2-Q02 e AGSIM1-Q04. Dei doppioni è tenuta solo la voce del 2023/24; della MDAG2 resta solo il quiz Q04, variante con numeri diversi di AGSIM2-Q03.
- Tutte le soluzioni sono state rifatte e verificate con SymPy (11 dic 2026). Dove le soluzioni dei tutor sono sbagliate, qui c'è quella corretta e l'errore è segnalato («Attenzione» nei problemi, riga ATTENZIONE nei quiz). Due testi con refusi sono stati corretti (segnalato nella voce).
- Convenzioni del Quaderno: [f]^B_C è la matrice di f dalla base B (partenza, in alto) alla base C (arrivo, in basso), con le colonne uguali alle coordinate in C delle immagini dei vettori di B (cap. 24); lo span si scrive Span(…), mentre ⟨v, w⟩ è il prodotto scalare; ℝₙ[x] è lo spazio dei polinomi di grado ≤ n. Le matrici sono scritte per righe, con le righe separate da «/» o da «;».
- Quiz: opzioni A-E e (a)-(e) dei PDF rinumerate 1-5, nello stesso ordine.

# Problemi

## [TUT2324-AGSIM1-P1] argomenti: applicazioni-lineari, nucleo-immagine, cambio-base
**Testo:** (Simulazione del tutorato, 2023/24) Sia f : ℝ³ → ℝ³ l'endomorfismo dato da f(x, y, z) = (x − y, y − z, x − z).
a) Calcolare la matrice canonicamente associata a f.
b) Trovare la dimensione e una base per il nucleo e per l'immagine di f.
c) Determinare la matrice di f rispetto alla base B = {(1, 1, 0), (0, 1, 1), (1, 0, 1)} nel dominio e nel codominio.
**Soluzione:**
a) Le colonne sono f(e₁), f(e₂), f(e₃): A = (1 −1 0 / 0 1 −1 / 1 0 −1) (righe).
b) Ker f: x − y = 0, y − z = 0, x − z = 0 ⟺ x = y = z: Ker f = Span((1, 1, 1)), dimensione 1. Per il teorema della dimensione dim Im f = 3 − 1 = 2; Im f è generata dalle colonne (1, 0, 1), (−1, 1, 0), (0, −1, −1) (la terza è meno la somma delle prime due): base {(1, 0, 1), (0, 1, 1)} (oppure {(1, 0, 1), (−1, 1, 0)}).
c) Con v₁ = (1, 1, 0), v₂ = (0, 1, 1), v₃ = (1, 0, 1): f(v₁) = (0, 1, 1) = v₂; f(v₂) = (−1, 0, −1) = −v₃; f(v₃) = (1, −1, 0) = −v₂ + v₃. In colonna le coordinate: [f]^B_B = (0 0 0 / 1 0 −1 / 0 −1 1). Stesso risultato con P⁻¹AP, dove P = (1 0 1 / 1 1 0 / 0 1 1) ha le colonne v₁, v₂, v₃, det P = 2 e P⁻¹ = (1/2)(1 1 −1 / −1 1 1 / 1 −1 1).
**Concetti usati:** matrice associata nella base canonica, nucleo come sistema omogeneo, teorema della dimensione (nullità + rango), base dell'immagine dalle colonne, matrice rispetto a una base (coordinate delle immagini), formula del cambio di base [f]^B_B = P⁻¹AP.

## [TUT2324-AGSIM1-P2] argomenti: basi, gram-schmidt, coordinate
**Testo:** (Simulazione del tutorato, 2023/24) Siano dati i vettori v₁ = (−1, 0, 1), v₂ = (1, 0, 2), v₃ = (0, 1, 0).
a) Verificare che B = {v₁, v₂, v₃} è una base di ℝ³.
b) Ortonormalizzare la base B.
c) Calcolare le coordinate, rispetto alla base ortonormale trovata, del vettore v = (2, 3, 0).
**Soluzione:**
a) det(v₁ v₂ v₃) = 3 ≠ 0 (sviluppo sulla prima riga di (−1 0 1 / 1 0 2 / 0 1 0): −1·(0 − 2) + 1·(1 − 0) = 3): tre vettori indipendenti in ℝ³, quindi base.
b) Gram-Schmidt: w₁ = v₁ = (−1, 0, 1); w₂ = v₂ − (⟨v₂, w₁⟩/‖w₁‖²)w₁ = (1, 0, 2) − (1/2)(−1, 0, 1) = (3/2, 0, 3/2); ⟨v₃, w₁⟩ = ⟨v₃, w₂⟩ = 0, quindi w₃ = v₃ = (0, 1, 0). Normalizzando (‖w₁‖ = √2, ‖w₂‖ = 3/√2, ‖w₃‖ = 1): u₁ = (−1/√2, 0, 1/√2), u₂ = (1/√2, 0, 1/√2), u₃ = (0, 1, 0).
c) In una base ortonormale le coordinate sono i prodotti scalari: ⟨v, u₁⟩ = −2/√2 = −√2, ⟨v, u₂⟩ = 2/√2 = √2, ⟨v, u₃⟩ = 3. Coordinate (−√2, √2, 3). (Si ottiene lo stesso risultato risolvendo il sistema αu₁ + βu₂ + γu₃ = v.)
**Concetti usati:** base e determinante, algoritmo di Gram-Schmidt, normalizzazione, coordinate in una base ortonormale (coefficienti di Fourier ⟨v, uᵢ⟩).

## [TUT2324-AGSIM1-P3] argomenti: autovalori, diagonalizzabilita
**Testo:** (Simulazione del tutorato, 2023/24) Dire se la matrice A = (3 0 0 / −4 −1 −8 / 0 0 3) (righe) è diagonalizzabile. Se lo è, trovare una base di autovettori e la relativa matrice diagonale.
**Soluzione:** Sviluppando sulla prima riga: det(A − λI) = (3 − λ)·[(−1 − λ)(3 − λ)] = −(λ − 3)²(λ + 1). Autovalori: 3 con m_a = 2, −1 con m_a = 1.
λ = 3: A − 3I = (0 0 0 / −4 −4 −8 / 0 0 0), rango 1, quindi m_g(3) = 3 − 1 = 2 = m_a(3). Equazione −4x − 4y − 8z = 0, cioè x = −y − 2z: V₃ = Span((−1, 1, 0), (−2, 0, 1)).
λ = −1: A + I = (4 0 0 / −4 0 −8 / 0 0 4): x = 0, z = 0, y libera: V₋₁ = Span((0, 1, 0)); m_g = 1 = m_a.
Le molteplicità coincidono: A è diagonalizzabile. Base di autovettori {(−1, 1, 0), (−2, 0, 1), (0, 1, 0)}, matrice diagonale D = diag(3, 3, −1).
Attenzione: il tutor scrive x = y + 2z e dà come autovettori di 3 i vettori (1, 1, 0) e (2, 0, 1), che non sono autovettori (A(1, 1, 0) = (3, −5, 0)). Scrive anche m_a(−1) = −1 invece di 1.
**Concetti usati:** polinomio caratteristico (sviluppo lungo una riga con zeri), molteplicità algebrica e geometrica (m_g = n − rk(A − λI)), criterio di diagonalizzabilità, autospazi come nuclei.

## [TUT2324-AGSIM2-P1] argomenti: sistemi-parametro, geometria-spazio
**Testo:** (Simulazione del tutorato, 2023/24) Determinare, al variare di k ∈ ℝ, le soluzioni del sistema parametrico
x + 2ky − 2z = −3
x + 2z = −4
−2y + kz = 0
a) Per k = 1, determinare le soluzioni del sistema.
b) Sia r la retta la cui rappresentazione cartesiana è data dalle prime due equazioni del sistema, e α il piano la cui rappresentazione cartesiana è data dalla terza equazione. Al variare di k, com'è la posizione reciproca tra retta e piano?
**Soluzione:**
Riduzione: R₂ → R₂ − R₁ dà (0, −2k, 4 | −1); R₂ → R₂ − kR₃ dà (0, 0, 4 − k² | −1); scambiando le righe: (1 2k −2 | −3 / 0 −2 k | 0 / 0 0 4−k² | −1). Infatti det A = −2(k − 2)(k + 2).
- k = ±2: rk A = 2, rk(A|b) = 3: nessuna soluzione.
- k ≠ ±2: rk A = rk(A|b) = 3: una sola soluzione, (x, y, z) = (2(7 − 2k²)/(k² − 4), k/(2(k² − 4)), 1/(k² − 4)).
a) k = 1: (x, y, z) = (−10/3, −1/6, −1/3) (verifica: −10/3 − 1/3 + 2/3 = −3; −10/3 − 2/3 = −4; 1/3 − 1/3 = 0).
b) Le prime due equazioni hanno sempre rango 2 (le righe (1, 2k, −2) e (1, 0, 2) non sono proporzionali): r è sempre una retta. r ∩ α sono le soluzioni del sistema.
- k ≠ ±2: r e α sono incidenti, in un solo punto (la soluzione sopra).
- k = ±2: r ∩ α = ∅; una retta e un piano dello spazio senza punti comuni sono paralleli (non contenuti). Controllo: per k = 2 la direzione di r è (−2, 1, 1) e la giacitura di α (y = z) la contiene; per k = −2 la direzione è (−2, −1, 1) e α è y = −z, che la contiene.
**Concetti usati:** riduzione di Gauss con parametro, teorema di Rouché-Capelli, determinante per i valori critici, retta come intersezione di due piani, posizione reciproca retta-piano (incidenti / paralleli / contenuta).

## [TUT2324-AGSIM2-P2] argomenti: basi, prodotto-scalare, matrice-gram, radicale
**Testo:** (Simulazione del tutorato, 2023/24) Sia dato l'insieme di vettori {v₁, v₂, v₃}, con v₁ = (1, 0, 2), v₂ = (1, 1, 0), v₃ = (0, 2, 1).
a) Verificare che B = {v₁, v₂, v₃} è una base di ℝ³.
b) Sia g il prodotto scalare euclideo su ℝ³. Calcolare la matrice associata a g rispetto alla base B.
c) Calcolare il radicale di (ℝ³, g).
**Soluzione:**
a) αv₁ + βv₂ + γv₃ = 0 dà α + β = 0, β + 2γ = 0, 2α + γ = 0, cioè β = −α, γ = −2α e −α − 4α = 0: α = β = γ = 0. Tre vettori indipendenti in ℝ³: base (det = 5).
b) [g]_B = (gᵢⱼ) con gᵢⱼ = vᵢ · vⱼ: v₁·v₁ = 5, v₁·v₂ = 1, v₁·v₃ = 2, v₂·v₂ = 2, v₂·v₃ = 2, v₃·v₃ = 5. [g]_B = (5 1 2 / 1 2 2 / 2 2 5).
c) Il radicale è {v | g(v, w) = 0 ∀w}, cioè il nucleo di [g]_B (in coordinate). det [g]_B = 25 ≠ 0 (= (det P)², con P la matrice delle colonne v₁, v₂, v₃): il nucleo è {0}. Radicale = {0}, come deve essere per un prodotto scalare definito positivo.
**Concetti usati:** indipendenza lineare, matrice di Gram di una forma bilineare in una base ([g]_B = ᵗP·I·P), radicale come nucleo della matrice associata, forma non degenere.

## [TUT2324-AGSIM3-P1] argomenti: sistemi-parametro, sottospazi-affini, geometria-spazio
**Testo:** (Simulazione del tutorato, 2023/24) Sia dato il sistema lineare S nelle variabili x, y, z a coefficienti reali:
x + y − z = 1
−2x − 2y + δz = 10
a) Trovare l'insieme delle soluzioni di S al variare di δ ∈ ℝ.
b) Determinare per quali valori di δ ∈ ℝ il sistema rappresenta una retta (cioè un sottospazio affine di dimensione 1) e per quali rappresenta un piano (cioè un sottospazio affine di dimensione 2).
c) Posto δ = 0, sia W₀ il sottospazio affine rappresentato da S. Trovare: (1) una rappresentazione parametrica per la giacitura di W₀, (2) una retta di ℝ³ parallela e distinta da W₀, (3) un sottospazio affine di ℝ³ non parallelo a W₀, ma avente la stessa dimensione di W₀.
**Soluzione:**
a) R₂ → R₂ + 2R₁: (1 1 −1 | 1 / 0 0 δ−2 | 12).
- δ = 2: rk A = 1 ≠ rk(A|b) = 2: nessuna soluzione.
- δ ≠ 2: rk A = rk(A|b) = 2, ∞¹ soluzioni: z = 12/(δ − 2), y = t, x = 1 − t + z. Soluzioni: (x, y, z) = ((10 + δ)/(δ − 2), 0, 12/(δ − 2)) + t(−1, 1, 0), t ∈ ℝ.
b) Per δ ≠ 2 è una retta (giacitura di dimensione 3 − 2 = 1); per δ = 2 è vuoto. Non è mai un piano (servirebbe rango 1 compatibile, impossibile perché per δ = 2 il sistema è incompatibile).
c) δ = 0: W₀ = (−5, 0, −6) + Span((−1, 1, 0)).
(1) Giacitura: {t(−1, 1, 0) | t ∈ ℝ}, cioè x = −t, y = t, z = 0.
(2) Stessa giacitura e un punto fuori da W₀: ad esempio (−5, 1, 1) (ha z = 1 ≠ −6): x = −5 − t, y = 1 + t, z = 1. (Va bene anche la retta per l'origine t(−1, 1, 0).)
(3) Un'altra retta con direzione non proporzionale a (−1, 1, 0): ad esempio (0, 0, 1) + s(1, 0, 1).
**Concetti usati:** Rouché-Capelli, dimensione dello spazio delle soluzioni (n − rango), forma parametrica punto + giacitura, sottospazi affini paralleli (stessa giacitura), rette non parallele.

## [TUT2324-AG2FEB-P1] argomenti: sistemi-parametro, geometria-spazio, rette-sghembe
**Testo:** (Simulazione del tutorato, 2023/24) Si consideri il sistema a variabili x, y, z reali e parametro t ∈ ℝ:
(t − 1)x + 2tz = t + 1
ty + z = −1
(1 − t)x − ty + (2t + 1)z = −t
1. Si discutano le soluzioni del sistema al variare di t, descrivendo l'insieme delle soluzioni quando diverso dal vuoto.
2. Successivamente dare la forma parametrica e descrivere il sottospazio affine di ℝ³ per t = −1/2.
3. Che relazione intercorre tra il sottospazio affine e la retta r di equazioni 6x + y = 6, y + 4z = 1?
**Soluzione:**
1. r₃ → r₃ + r₁ dà (0, −t, 4t + 1 | 1); r₃ → r₃ + r₂ dà (0, 0, 4t + 2 | 0). Matrice ridotta (t−1 0 2t | t+1 / 0 t 1 | −1 / 0 0 4t+2 | 0); det = 2t(t − 1)(2t + 1).
- t ∉ {0, 1, −1/2}: soluzione unica z = 0, y = −1/t, x = (t + 1)/(t − 1).
- t = 0: righe (−1 0 0 | 1), (0 0 1 | −1), (0 0 2 | 0): z = −1 e 2z = 0 sono incompatibili; rk A = 2, rk(A|b) = 3, nessuna soluzione.
- t = 1: righe (0 0 2 | 2), (0 1 1 | −1), (0 0 6 | 0): z = 1 e 6z = 0 incompatibili; nessuna soluzione.
- t = −1/2: rk A = rk(A|b) = 2, ∞¹ soluzioni (vedi punto 2).
2. Per t = −1/2: −(3/2)x − z = 1/2 e −(1/2)y + z = −1, cioè 3x + 2z = −1 e y = 2z + 2. Con z parametro: (x, y, z) = (−1/3, 2, 0) + z(−2/3, 2, 1). È una retta di ℝ³ con direzione (−2, 6, 3).
Attenzione: il tutor scrive y = (2/3)z + 2/3 e quindi direzione (−2/3, 2/3, 1): è sbagliato (da −(1/2)y + z = −1 segue y = 2z + 2).
3. Intersezione: il sistema 3x + 2z = −1, y − 2z = 2, 6x + y = 6, y + 4z = 1 è incompatibile (dalle ultime due e dalla seconda: y = 2 + 2z e y = 1 − 4z danno z = −1/6, y = 5/3, poi x = (6 − y)/6 = 13/18, ma 3·13/18 + 2·(−1/6) = 13/6 − 1/3 = 11/6 ≠ −1). Direzione di r: dalle equazioni, con y parametro, x = 1 − y/6, z = 1/4 − y/4: direzione (−1/6, 1, −1/4) ∥ (2, −12, 3). (−2, 6, 3) e (2, −12, 3) non sono proporzionali. Rette non parallele e senza punti comuni: sono sghembe. (Conclusione del tutor giusta, anche se ottenuta con la direzione sbagliata.)
**Concetti usati:** riduzione di Gauss con parametro, valori critici dal determinante, Rouché-Capelli, forma parametrica di una retta, posizione reciproca di due rette nello spazio (incidenti, parallele, sghembe).

## [TUT2324-AG2FEB-P2] argomenti: numeri-complessi, radici-complesse, forma-polare
**Testo:** (Simulazione del tutorato, 2023/24) Si determinino gli elementi degli insiemi A = {z ∈ ℂ | z³ − i = 0}, B = {z ∈ ℂ | z³ + 1 = 0}.
1. Si disegnino sul piano di Gauss gli insiemi A, B, C = {z ∈ ℂ | Re(z) ≥ 0, Im(z) < 0}.
2. Siano {ξ₁} = A ∩ C e {ξ₂} = B ∩ C. Calcolare (ξ₁ + ξ₂)(ξ₁ − ξ₂) e (ξ₁ + ξ₂)/(ξ₁ − ξ₂) nella forma che più si preferisce (cartesiana, esponenziale o polare).
3. Calcolare in forma polare ξ₂³²⁵.
**Soluzione:**
1. i = e^{iπ/2}: le radici cubiche hanno modulo 1 e argomenti π/6 + 2kπ/3: A = {√3/2 + i/2, −√3/2 + i/2, −i}. −1 = e^{iπ}: argomenti π/3 + 2kπ/3: B = {1/2 + (√3/2)i, −1, 1/2 − (√3/2)i}. C è il quarto quadrante, con il semiasse immaginario negativo incluso e l'asse reale escluso (Re ≥ 0, Im < 0). Nel disegno: A e B sono triangoli equilateri inscritti nel cerchio unitario.
2. A ∩ C = {−i} e B ∩ C = {1/2 − (√3/2)i}: ξ₁ = −i = e^{−iπ/2}, ξ₂ = 1/2 − (√3/2)i = e^{−iπ/3}.
(ξ₁ + ξ₂)(ξ₁ − ξ₂) = ξ₁² − ξ₂² = −1 − (−1/2 − (√3/2)i) = −1/2 + (√3/2)i = e^{i2π/3}.
(ξ₁ + ξ₂)/(ξ₁ − ξ₂) = (1/2 − (1 + √3/2)i)/(−1/2 − (1 − √3/2)i) = (2 + √3)i = (2 + √3)e^{iπ/2}. Conto: moltiplicando prima per 2 numeratore e denominatore si ottiene (1 − (2 + √3)i)/(−1 − (2 − √3)i); poi si moltiplica per il coniugato del denominatore, −1 + (2 − √3)i: il numeratore diventa 4i, il denominatore 4(2 − √3), e 1/(2 − √3) = 2 + √3.
Attenzione: il tutor scrive ξ₂ = −1/2 − (√3/2)i (punto che non sta in C) e quindi trova risultati sbagliati (1 − λ³ e i/(−2 + √3) = −(2 + √3)i).
3. Soluzione non presente nel PDF, scritta da noi. ξ₂ = e^{−iπ/3} ha periodo 6 (ξ₂⁶ = 1); 325 = 6·54 + 1, quindi ξ₂³²⁵ = ξ₂ = cos(−π/3) + i sin(−π/3) = 1/2 − (√3/2)i (modulo 1, argomento −π/3, cioè 5π/3).
**Concetti usati:** radici n-esime in forma esponenziale (modulo radice n-esima, argomenti (θ + 2kπ)/n), rappresentazione nel piano di Gauss, differenza di quadrati, divisione con il coniugato, potenze con De Moivre e riduzione dell'esponente.

## [TUT2425-SIMGEN-P1] argomenti: applicazioni-lineari, matrice-associata, diagonalizzabilita, autovalori
**Testo:** (Simulazione del tutorato, 2024/25) Sia f : ℝ³ → ℝ³ l'applicazione lineare che verifica simultaneamente le seguenti condizioni: 1. Ker(f) = {(x₁, x₂, x₃) ∈ ℝ³ | x₁ + x₃ = x₂ + x₃ = 0}; 2. f((1, 0, 1)) = (1, 2, −3); 3. (1, −1, 0) è un autovettore di f relativo all'autovalore −1.
• Trovare la matrice di f rispetto alla base canonica di ℝ³.
• Stabilire se f è diagonalizzabile e, in caso positivo, trovare una base di ℝ³ formata da autovettori di f.
**Soluzione:**
Ker f = {(−t, −t, t)} = Span((−1, −1, 1)), quindi f(−1, −1, 1) = 0; inoltre f(1, 0, 1) = (1, 2, −3) e f(1, −1, 0) = (−1, 1, 0). I tre vettori (−1,−1,1), (1,0,1), (1,−1,0) formano una base (det ≠ 0), quindi f è determinata. Si scrivono i vettori canonici in questa base: e₁ = −(1/3)(−1,−1,1) + (1/3)(1,0,1) + (1/3)(1,−1,0); e₂ = −(1/3)(−1,−1,1) + (1/3)(1,0,1) − (2/3)(1,−1,0); e₃ = (1/3)(−1,−1,1) + (2/3)(1,0,1) − (1/3)(1,−1,0). Per linearità: f(e₁) = (0, 1, −1), f(e₂) = (1, 0, −1), f(e₃) = (1, 1, −2). Quindi
[f]^E_E = A = (0 1 1 ; 1 0 1 ; −1 −1 −2).
(Controllo: A(1,0,1) = (1,2,−3), A(−1,−1,1) = 0, A(1,−1,0) = (−1,1,0).)
p(λ) = det(A − λI) = −λ(λ + 1)²: autovalori 0 (mₐ = 1) e −1 (mₐ = 2). m_g(0) = dim Ker f = 1. A + I = (1 1 1 ; 1 1 1 ; −1 −1 −1) ha rango 1, quindi m_g(−1) = 2. Molteplicità algebriche e geometriche coincidono: f è diagonalizzabile. V₀ = Span((−1, −1, 1)), V₋₁ = {x₁ + x₂ + x₃ = 0} = Span((−1, 1, 0), (−1, 0, 1)). Base di autovettori: {(−1, −1, 1), (−1, 1, 0), (−1, 0, 1)}, in cui f ha matrice diag(0, −1, −1).
Attenzione: nella correzione il tutor scrive «si determina la combinazione lineare rispetto a B dei vettori e₁ ed e₂»: intende e₂ ed e₃.
**Concetti usati:** un'applicazione lineare è determinata dai valori su una base, nucleo come autospazio di 0, autovettore come condizione f(v) = λv, coordinate rispetto a una base, matrice associata nella base canonica, polinomio caratteristico, molteplicità algebrica e geometrica, criterio di diagonalizzabilità.

## [TUT2425-SIMGEN-P2] argomenti: determinante-parametro, diagonalizzabilita, diagonalizzazione-ortogonale, gram-schmidt
**Testo:** (Simulazione del tutorato, 2024/25) Data la matrice A = (0 −1 k ; −1 h −1 ; k −1 0) con h, k ∈ ℝ.
• Determinare per quali valori di h, k ∈ ℝ la matrice A è invertibile.
Posto h = 0, k = 1:
• dopo aver verificato che A è diagonalizzabile, determinare una matrice diagonale D e una matrice invertibile P tale che D = P⁻¹AP.
• Giustificare il fatto che la matrice A sia ortogonalmente diagonalizzabile e trovare una matrice ortogonale Q che la diagonalizzi.
**Soluzione:**
det A (Laplace sulla prima riga) = 0 − (−1)·det(−1 −1 ; k 0) + k·det(−1 h ; k −1) = k + k(1 − hk) = k(2 − hk). A è invertibile ⟺ k ≠ 0 e hk ≠ 2.
Teorema spettrale (non nel Quaderno): una matrice reale simmetrica è diagonalizzabile con una base ortonormale di autovettori.
h = 0, k = 1: A = (0 −1 1 ; −1 0 −1 ; 1 −1 0), simmetrica reale, quindi diagonalizzabile (anche ortogonalmente, per il teorema spettrale). p(λ) = −(λ + 1)²(λ − 2): autovalori 2 (semplice) e −1 (doppio). V₂ = Ker(A − 2I) = Span((1, −1, 1)); V₋₁ = Ker(A + I) = {x₁ − x₂ + x₃ = 0} = Span((1, 1, 0), (0, 1, 1)). Quindi D = diag(2, −1, −1), P = (1 1 0 ; −1 1 1 ; 1 0 1) (colonne = autovettori nell'ordine di D).
Q ortogonale: autospazi di autovalori distinti di una matrice simmetrica sono ortogonali, quindi basta ortonormalizzare dentro ogni autospazio. u₁ = (1, −1, 1)/√3. In V₋₁: w₂ = (1, 1, 0), w₃ = (0, 1, 1) − (1/2)(1, 1, 0) = (−1/2, 1/2, 1); normalizzando u₂ = (1, 1, 0)/√2, u₃ = (−1, 1, 2)/√6. Q = (1/√3 1/√2 −1/√6 ; −1/√3 1/√2 1/√6 ; 1/√3 0 2/√6) e QᵀAQ = Q⁻¹AQ = diag(2, −1, −1) (verificato).
Attenzione: il tutor usa nel Gram-Schmidt v₁ = (1, −1, 0) invece dell'autovettore (1, −1, 1) (che pure aveva messo in P), e trova Q con prima colonna (√2/2, −√2/2, 0): con quella Q, QᵀAQ non è diagonale. Scrive anche «le colonne di P sono gli autovettori di D» invece che di A.
**Concetti usati:** determinante con parametri (Laplace), invertibilità ⟺ det ≠ 0, polinomio caratteristico, autospazi, P⁻¹AP = D, teorema spettrale (matrici simmetriche reali), ortogonalità di autospazi relativi ad autovalori distinti, Gram-Schmidt, matrice ortogonale Q⁻¹ = Qᵀ.

## [TUT2425-SIMGEN-P3] argomenti: geometria-spazio, intersezioni, angoli
**Testo:** (Simulazione del tutorato, 2024/25) Siano π₁ = {x − y + z = 0}, π₂ = {4x − 5y + 2z = −2}, π₃ = {2x + 3y − 2z = 3} tre piani in ℝ³.
• Determinare, se esiste, l'intersezione dei tre piani.
• Calcolare l'equazione parametrica delle rette r₁ = π₁ ∩ π₂ e r₂ = π₂ ∩ π₃.
• Calcolare l'angolo tra r₁ e r₂.
**Soluzione:**
Gauss sulla matrice completa: (1 −1 1 | 0 ; 4 −5 2 | −2 ; 2 3 −2 | 3) → (1 −1 1 | 0 ; 0 −1 −2 | −2 ; 0 0 −14 | −7). Quindi z = 1/2, y = 2 − 2z = 1, x = y − z = 1/2: π₁ ∩ π₂ ∩ π₃ = {(1/2, 1, 1/2)}.
r₁: da x = y − z e 4(y − z) − 5y + 2z = −2 si ha y = 2 − 2z, x = 2 − 3z; con z = t: r₁ = (2, 2, 0) + t(−3, −2, 1).
r₂: sommando le equazioni di π₂ e π₃, 6x − 2y = 1, cioè y = 3x − 1/2; poi z = (11/2)x − 9/4; con x = t: r₂ = (0, −1/2, −9/4) + t(1, 3, 11/2), direzione (2, 6, 11).
Angolo: cos θ = |⟨(−3, −2, 1), (2, 6, 11)⟩|/(√14·√161) = |−7|/(7√46) = 1/√46. L'angolo fra le rette (acuto) è arccos(1/√46) = arccos(√46/46) ≈ 81,5°. (Il tutor trova cos θ = −√46/46 con i vettori orientati e conclude che l'angolo fra le rette è π − θ, cioè lo stesso valore.)
Osservazione: le due rette si incontrano nel punto (1/2, 1, 1/2), che sta in tutti e tre i piani.
**Concetti usati:** intersezione di piani con Gauss, equazioni parametriche di una retta come intersezione di due piani, vettore direttore, angolo fra rette (si prende il valore assoluto del coseno).

## [TUT2526-SIMGEN-P1] argomenti: applicazioni-lineari, matrice-associata, nucleo-immagine, polinomi
**Testo:** (Simulazione del tutorato, 2025/26) Si consideri l'applicazione D : ℝ₃[x] → ℝ₂[x] definita da D(p(x)) = p′(x), dove la derivata di un polinomio p(x) = aₙxⁿ + ··· + a₀ è il polinomio p′(x) = naₙxⁿ⁻¹ + ··· + a₁.
a) Dimostrare che è lineare, e scrivere la matrice di D dalla base 1, x, x², x³ alla base 1, x, x².
b) Determinare la dimensione dello spazio di soluzioni del sistema lineare omogeneo associato a D.
**Soluzione:** (soluzione non presente nel PDF, scritta da noi)
a) Con p = a₀ + a₁x + a₂x² + a₃x³ e q = b₀ + b₁x + b₂x² + b₃x³: D(p + q) = (a₁ + b₁) + 2(a₂ + b₂)x + 3(a₃ + b₃)x² = D(p) + D(q) e D(λp) = λa₁ + 2λa₂x + 3λa₃x² = λD(p). Quindi D è lineare. Immagini dei vettori della base: D(1) = 0, D(x) = 1, D(x²) = 2x, D(x³) = 3x². Le loro coordinate nella base 1, x, x² sono le colonne:
[D] = (0 1 0 0 ; 0 0 2 0 ; 0 0 0 3) (matrice 3×4).
b) Il sistema omogeneo associato è [D]·(a₀, a₁, a₂, a₃)ᵀ = 0, cioè a₁ = 0, 2a₂ = 0, 3a₃ = 0. Il rango di [D] è 3, quindi lo spazio delle soluzioni ha dimensione 4 − 3 = 1: sono i vettori (a₀, 0, 0, 0), cioè Ker D = polinomi costanti. (Coerente con il teorema della dimensione: dim Ker D = 4 − dim Im D = 4 − 3 = 1; D è suriettiva.)
**Concetti usati:** linearità della derivata, matrice associata (colonne = coordinate delle immagini dei vettori della base di partenza), rango, teorema della dimensione, nucleo = soluzioni del sistema omogeneo.

## [TUT2526-SIMGEN-P2] argomenti: autovalori, diagonalizzabilita, autovalori-parametro
**Testo:** (Simulazione del tutorato, 2025/26) Si consideri la matrice A = (1 0 0 0 ; −k k 2−k 0 ; −1 0 2 0 ; 1−k 0 0 −k) in funzione del parametro k ∈ ℝ.
a) Calcolarne gli autovalori al variare di k, e dire per quali valori di k è diagonalizzabile.
b) Trovare una base in cui A sia diagonale.
**Soluzione:** (soluzione non presente nel PDF, scritta da noi)
a) Sviluppando det(A − λI) lungo la quarta colonna (unico elemento non nullo −k − λ) e poi lungo la seconda colonna (unico elemento k − λ) resta una matrice 2×2 triangolare: p(λ) = (−k − λ)(k − λ)(1 − λ)(2 − λ). Autovalori: 1, 2, k, −k.
Se 1, 2, k, −k sono distinti, cioè k ∉ {0, 1, −1, 2, −2}, A ha 4 autovalori distinti ed è diagonalizzabile. Casi particolari (si controlla la molteplicità geometrica dell'autovalore doppio):
• k = 0: autovalore 0 doppio; A = (1 0 0 0 ; 0 0 2 0 ; −1 0 2 0 ; 1 0 0 0) ha rango 2, quindi m_g(0) = 2: diagonalizzabile.
• k = 1: autovalore 1 doppio; rk(A − I) = 2, m_g(1) = 2 (autovettori (0,1,0,0), (1,0,1,0)): diagonalizzabile.
• k = −1: autovalore 1 doppio (−k = 1); rk(A − I) = 3, m_g(1) = 1 < 2: **non** diagonalizzabile.
• k = 2: autovalore 2 doppio; m_g(2) = 2 (autovettori (0,1,1,0), (0,1,0,0)): diagonalizzabile.
• k = −2: autovalore 2 doppio (−k = 2); m_g(2) = 2 (autovettori (0,1,1,0), (0,0,0,1)): diagonalizzabile.
Conclusione: A è diagonalizzabile per ogni k ≠ −1.
b) Autovettori (risolvendo (A − λI)v = 0): λ = 1: v₁ = (k + 1, 2(k + 1), k + 1, 1 − k); λ = 2: v₂ = (0, 1, 1, 0); λ = k: v₃ = (0, 1, 0, 0); λ = −k: v₄ = (0, 0, 0, 1). det(v₁ v₂ v₃ v₄) = −(k + 1), quindi per ogni k ≠ −1 la base {v₁, v₂, v₃, v₄} è una base di ℝ⁴ di autovettori, in cui A diventa diag(1, 2, k, −k). (Verificato con SymPy anche nei casi k = 0, 1, 2, −2; per k = −1, v₁ = (0, 0, 0, 2) diventa proporzionale a v₄ e la base non esiste.)
**Concetti usati:** polinomio caratteristico con sviluppo di Laplace su colonne quasi nulle, autovalori al variare di un parametro, autovalori distinti ⇒ diagonalizzabile, controllo della molteplicità geometrica nei casi di autovalori coincidenti, base di autovettori e matrice diagonale.

# Quiz

## [TUT2324-AGSIM1-Q01] argomenti: nucleo-immagine, applicazioni-lineari
Sia T : ℝ³ → ℝ³ l'applicazione lineare T(x₁, x₂, x₃) = (2x₁ − 3x₂ + 5x₃, x₂ − x₃, 2x₁ − 2x₂ + 4x₃). Quale delle seguenti è una base del ker di T?
1. {(−1, 1, 1), (2, 0, 1)}
2. {(2, 0, 1)}
3. {(−1, 1, 1)}
4. {(2, 0, 1), (0, 0, 0)}
5. {(2, −3, 5), (0, 1, −1), (2, −2, 4)}
RISPOSTA: 3
SPIEGAZIONE: Riducendo, R₃ − R₁ = (0, 1, −1) = R₂: rango 2, nucleo di dimensione 1. y = z e 2x − 3y + 5z = 0 danno x = −z: Ker T = Span((−1, 1, 1)). (2, 0, 1) non sta nel nucleo (T(2, 0, 1) = (9, −1, 8)); un insieme con il vettore nullo non è mai una base; l'opzione 5 sono le righe della matrice.

## [TUT2324-AGSIM1-Q02] argomenti: numeri-complessi, radici-complesse
Quale dei seguenti valori è radice dell'equazione z⁴ + 2z² + 4 = 0?
1. z = (√2/2)(1 + i√3)
2. z = (√2/2)(1 − i√3)
3. z = (√2/2)(−1 + i√3)
4. z = (√2/2)(−1 − i√3)
5. tutte le opzioni sono corrette
RISPOSTA: 5
SPIEGAZIONE: Con t = z²: t² + 2t + 4 = 0, t = −1 ± i√3 = 2e^{±i2π/3}. Le radici quadrate hanno modulo √2 e argomenti ±π/3, ±2π/3: z = √2(±1/2 ± i√3/2) = (√2/2)(±1 ± i√3), cioè tutte e quattro le opzioni. Controllo: z = (√2/2)(1 + i√3) dà z² = −1 + i√3, z⁴ = −2 − 2i√3, e −2 − 2i√3 + 2(−1 + i√3) + 4 = 0. Le opzioni 1-4 sono tutte radici, quindi la risposta coerente è «tutte le opzioni sono corrette» (opzione 5).

## [TUT2324-AGSIM1-Q03] argomenti: coordinate, basi
I polinomi p₁(x) = −x + x², p₂(x) = x, p₃(x) = 1 + x + 2x² formano una base di ℝ₂[x]. Il vettore delle coordinate di p(x) = 6 + x² rispetto a tale base è
1. (−11, −17, 6)
2. (3, −4, 2)
3. (6, 0, 1)
4. (6p₁(x), 0, p₃(x))
5. (−6, 0, −1)
RISPOSTA: 1
SPIEGAZIONE: αp₁ + βp₂ + γp₃ = 6 + x²: termine noto γ = 6; x²: α + 2γ = 1, quindi α = −11; x: −α + β + γ = 0, quindi β = −17. Verifica: −11(x² − x) − 17x + 6(1 + x + 2x²) = 6 + x². (6, 0, 1) sono le coordinate nella base canonica {1, x, x²}.

## [TUT2324-AGSIM1-Q04] argomenti: geometria-spazio, rette
Si considerino la retta r: x = 3 + t, y = 1 + 3t, z = 2t (t ∈ ℝ) e la retta s: x = 1 − t, y = 1, z = t (t ∈ ℝ). Le rette r e s sono
1. parallele
2. sghembe
3. incidenti e si intersecano nel punto (3, 1, 0)
4. incidenti e si intersecano nel punto (1, 3, 0)
5. complanari
RISPOSTA: 2
SPIEGAZIONE: Direzioni (1, 3, 2) e (−1, 0, 1) non proporzionali: non parallele. Intersezione con parametri diversi t, t′: 1 + 3t = 1 dà t = 0, 2t = t′ dà t′ = 0, ma allora 3 = 1: impossibile. Non parallele e non incidenti: sghembe (quindi non complanari). (3, 1, 0) sta su r ma non su s.

## [TUT2324-AGSIM2-Q01] argomenti: matrici-hermitiane, numeri-complessi
Quali delle seguenti matrici sono matrici hermitiane? a = (2 0 3+i / 0 3 −2i / 3−i 2i 0), b = (1 0 −2 / 0 3 5 / −2 5 5), c = (1+i −i √3+i / −i 10−i 2 / √3+i 2 6) (righe).
1. Solo la a
2. La a e la b
3. La b e la c
4. Tutte e tre
5. Nessuna delle tre
RISPOSTA: 2
SPIEGAZIONE: A è hermitiana se Āᵀ = A: diagonale reale e aⱼᵢ = coniugato di aᵢⱼ. a: diagonale reale, a₃₁ = 3 − i = conj(3 + i), a₃₂ = 2i = conj(−2i): hermitiana. b è reale simmetrica: hermitiana. c ha 1 + i e 10 − i sulla diagonale: no. Testo corretto: nel PDF a₂₂ = 3 + i, che renderebbe a non hermitiana e nessuna opzione giusta («solo la b»); la tutor segna comunque «la a e la b», quindi si è assunto a₂₂ = 3.

## [TUT2324-AGSIM2-Q02] argomenti: numeri-complessi, coniugato-modulo
Sia z il numero complesso z = 5/(2 − i). Quale delle seguenti è corretta?
1. z = (2 + i)/5
2. |z| = 5/3
3. |z| = √(5/3)
4. z = 2 + i
5. z = 5(cos π/2 − i sin π/2)
RISPOSTA: 4
SPIEGAZIONE: Si moltiplica per il coniugato: 5(2 + i)/((2 − i)(2 + i)) = 5(2 + i)/5 = 2 + i. Quindi |z| = √5 (le opzioni 2 e 3 sono false) e l'opzione 5 vale −5i.

## [TUT2324-AGSIM2-Q03] argomenti: determinante, prodotto-matrici
Siano A = (1 2 −1 / 0 3 1) e B = (0 1 / 1 1 / −2 1) (righe). Il determinante di A · B vale
1. 0
2. −2
3. 14
4. non è ben definito
5. detA · detB
RISPOSTA: 3
SPIEGAZIONE: A è 2×3 e B è 3×2, quindi AB è 2×2: AB = (0 + 2 + 2, 1 + 2 − 1 / 0 + 3 − 2, 0 + 3 + 1) = (4 2 / 1 4), det = 16 − 2 = 14. det A e det B non esistono (matrici non quadrate), quindi l'opzione 5 non ha senso. Testo corretto: nel PDF a₁₃ = −i (con −i il determinante sarebbe 5 + 9i); la tutor nello svolgimento lo corregge a mano in −1.

## [TUT2324-AGSIM2-Q04] argomenti: dipendenza-lineare, generatori, basi
L'insieme di vettori {(1, 2, 0); (0, −1, 1); (1, 2, 3); (1, 0, 0)} costituisce:
1. una base di ℝ³
2. un insieme di generatori di ℝ³
3. un insieme di vettori linearmente indipendenti di ℝ³
4. Un insieme di generatori linearmente indipendenti di ℝ³
5. Un insieme di vettori linearmente dipendenti di ℝ³ che non generano tutto ℝ³
RISPOSTA: 2
SPIEGAZIONE: 4 vettori in ℝ³ sono sempre dipendenti (quindi niente base, niente opzioni 3 e 4). La matrice dei 4 vettori ha rango 3 (ad esempio (1, 2, 0), (0, −1, 1), (1, 0, 0) hanno det ≠ 0), quindi generano ℝ³.

## [TUT2324-AGSIM2-Q05] argomenti: autovalori, applicazioni-lineari
Sia data l'applicazione lineare f : ℝ² → ℝ² definita come f(x, y) = (x + y, 3x − y). Quale delle seguenti affermazioni è vera?
1. f non è invertibile
2. (1, −1) ∈ ker f
3. (1, 1) è autovettore per f
4. 2 non è autovalore per f
5. Nessuna delle precedenti è corretta
RISPOSTA: 3
SPIEGAZIONE: f(1, 1) = (2, 2) = 2·(1, 1): autovettore con autovalore 2 (quindi la 4 è falsa). La matrice (1 1 / 3 −1) ha det −4 ≠ 0: f è invertibile e il nucleo è {0}; infatti f(1, −1) = (0, 4). Autovalori: λ² − 4 = 0, λ = ±2.

## [TUT2324-AGSIM3-Q01] argomenti: autovalori, diagonalizzabilita
La matrice A = (−2 6 / −2 5) (righe)
1. è diagonalizzabile e la rispettiva matrice diagonale è (−2 0 / 0 5)
2. è diagonalizzabile e la rispettiva matrice diagonale è (1 0 / 0 2)
3. è diagonalizzabile e la rispettiva matrice diagonale è (1 0 / 0 1)
4. è diagonalizzabile ma nessuna delle precedenti è la relativa matrice diagonale
5. non è diagonalizzabile
RISPOSTA: 2
SPIEGAZIONE: det(A − λI) = (−2 − λ)(5 − λ) + 12 = λ² − 3λ + 2 = (λ − 1)(λ − 2). Due autovalori distinti in dimensione 2: diagonalizzabile, D = diag(1, 2). Trappola: gli elementi diagonali di A (−2 e 5) non sono gli autovalori (traccia 3 = 1 + 2, det 2 = 1·2).

## [TUT2324-AGSIM3-Q02] argomenti: matrice-associata, polinomi
Si consideri l'endomorfismo T : ℝ₂[x] → ℝ₂[x] così definito: T(p(x)) = p(x + 2) + p(−x). La matrice associata a T rispetto alle basi S = {1, x, x²} nel dominio e Q = {1 + x², x, x² + x} nel codominio è:
1. (1 1 1 / 0 2 1 / −1 −1 −1)
2. (2 2 4 / 2 2 6 / −2 −2 −2)
3. (1 0 0 / 0 1 1 / 1 0 1)
4. (3 1 1 / 0 3 −1 / −1 0 0)
5. nessuna delle precedenti
RISPOSTA: 2
SPIEGAZIONE: T(1) = 2, T(x) = (x + 2) + (−x) = 2, T(x²) = (x + 2)² + x² = 2x² + 4x + 4. Coordinate rispetto a Q (a(1 + x²) + bx + c(x² + x)): 2 = 2(1 + x²) + 2x − 2(x² + x), quindi (2, 2, −2); 2x² + 4x + 4 = 4(1 + x²) + 6x − 2(x² + x), quindi (4, 6, −2). Colonne: (2 2 4 / 2 2 6 / −2 −2 −2).

## [TUT2324-AGSIM3-Q03] argomenti: numeri-complessi, radici-complesse
Le radici cubiche del numero complesso z = i sono:
1. 1, i, −i
2. i, i², i³
3. √3/2 + (1/2)i, −√3/2 + (1/2)i, −i
4. √3/2 − (1/2)i, −√3/2 + (1/2)i, −i
5. Nessuno dei precedenti
RISPOSTA: 3
SPIEGAZIONE: i = e^{iπ/2}: radici di modulo 1 e argomenti (π/2 + 2kπ)/3 = π/6, 5π/6, 3π/2, cioè √3/2 + i/2, −√3/2 + i/2, −i. Controllo: (−i)³ = i, mentre 1³ = 1 e i³ = −i.

## [TUT2324-AGSIM3-Q04] argomenti: sottospazi-dimensione, matrici-simmetriche
Sia U il sottospazio dello spazio vettoriale delle matrici simmetriche 4×4 definito come l'insieme delle matrici tali che gli elementi sulla prima riga siano tutti uguali tra loro. La dimensione di U è:
1. 4
2. 5
3. 6
4. 7
5. 8
RISPOSTA: 4
SPIEGAZIONE: Le simmetriche 4×4 hanno dimensione 4·5/2 = 10. Le condizioni a₁₂ = a₁₃ = a₁₄ = a₁₁ sono 3 equazioni indipendenti: 10 − 3 = 7. Forma parametrica: (a a a a / a b c d / a c e f / a d f g), 7 parametri.

## [TUT2324-AGSIM3-Q05] argomenti: nucleo-immagine, matrice-associata
Si consideri l'applicazione lineare f : ℝ³ → ℝ³ definita da f(e₁) = e₁ − 2e₂ + 2e₃, f(e₂) = 2e₁ + 4e₃, f(e₃) = e₂ rispetto alla base canonica (e₁, e₂, e₃) di ℝ³. Quale delle seguenti è una base di ker(f)?
1. {(−2, 1, −4)}
2. {(3, 0, −1)}
3. {(3, 0, 1), (−2, 1, −4)}
4. {(0, 1, 1), (1, 0, 0)}
5. Nessuna delle precedenti è corretta
RISPOSTA: 1
SPIEGAZIONE: Le immagini dei vettori della base vanno in colonna: A = (1 2 0 / −2 0 1 / 2 4 0). Ax = 0: x + 2y = 0, −2x + z = 0 (la terza è il doppio della prima): x = −2y, z = 2x = −4y, quindi ker f = Span((−2, 1, −4)). Trappola: mettere le immagini in riga invece che in colonna.

## [TUT2324-AG2FEB-Q01] argomenti: applicazioni-lineari, nucleo-immagine
Sia f : ℝ⁴ → ℝ² un'applicazione lineare, allora
1. f è iniettiva
2. ker(f) è un sottospazio di dimensione 1
3. f è biettiva
4. f non può essere iniettiva
5. tutte le altre alternative sono false
RISPOSTA: 4
SPIEGAZIONE: Teorema della dimensione: dim ker f = 4 − dim Im f ≥ 4 − 2 = 2. Quindi il nucleo non è mai {0} (né di dimensione 1) e f non è mai iniettiva, né biettiva.

## [TUT2324-AG2FEB-Q02] argomenti: matrici, determinante
Siano A, B ∈ ℝ^{3,3}, allora
1. se AB = A allora B = I₃
2. se A + B = A − B allora A = B = 0
3. se AB = A allora B è invertibile
4. se |A| = |B| allora A e B sono invertibili
5. tutte le altre opzioni sono false
RISPOSTA: 5
SPIEGAZIONE: Controesempi: A = 0 e B qualsiasi non invertibile dà AB = A con B ≠ I₃ e B non invertibile (1 e 3 false); A + B = A − B implica solo B = 0, ad esempio A = I₃ (2 falsa); A = B = 0 hanno |A| = |B| = 0 ma non sono invertibili (4 falsa).

## [TUT2324-AG2FEB-Q03] argomenti: autovalori, diagonalizzabilita
Sia f : ℝⁿ → ℝⁿ un'applicazione lineare e sia V l'unione delle basi degli autospazi di tale applicazione. Allora
1. V è una base di ℝⁿ
2. V è una base di Im(f) qualsiasi sia f
3. V è una base del ker(f)
4. V è una base di ℝⁿ se e solo se f è diagonalizzabile
5. V è una base ortonormale di Im(f)
RISPOSTA: 4
SPIEGAZIONE: Autovettori di autovalori distinti sono indipendenti, quindi V è sempre un insieme libero, con Σ m_g(λ) elementi. È una base di ℝⁿ ⟺ Σ m_g(λ) = n ⟺ f è diagonalizzabile (esiste una base di autovettori).

## [TUT2324-AG2FEB-Q04] argomenti: forme-quadratiche
Sia q(x) una forma quadratica in ℝ². Sia E la base canonica di ℝ², allora q(x) è definita positiva se
1. q(e) > 0 per ogni e ∈ E
2. q(x) > 0 per ogni x ∈ ℝ²
3. q(x) > 0 per ogni x ∈ ℝ² \ {(0, 0)}
4. q(x) ≥ 0 per ogni x ∈ ℝ² \ {(0, 0)}
5. le altre alternative sono false
RISPOSTA: 3
SPIEGAZIONE: Definizione: q definita positiva ⟺ q(x) > 0 per ogni x ≠ 0. L'opzione 2 è impossibile (q(0) = 0); la 4 definisce «semidefinita positiva»; la 1 non basta (q(x, y) = x² + y² − 3xy è positiva su e₁, e₂ ma q(1, 1) = −1). Testo corretto: nel PDF c'è «forma quadrica in ℝ³» con base canonica di ℝ², refuso corretto in ℝ².

## [TUT2324-AG2FEB-Q05] argomenti: sottospazi-dimensione, basi, polinomi
Nello spazio vettoriale ℝ₂[x] si considerino i sottospazi U = {p ∈ ℝ₂[x] | p(1) = 2·p(0)} e W = Span(x − 1, x²). Indicare l'alternativa corretta tra le scelte di possibili basi B_U di U e B_W di W
1. B_U = {x, x²} e B_W = {x − 1, x²}
2. B_U = {1} e B_W = {x²}
3. B_U = {x − x², 1 + x²} e B_W = {x − 1, x²}
4. B_U = {1 + x, 3 + 3x} e B_W = {x − 1, x²}
5. le altre alternative sono false
RISPOSTA: 3
SPIEGAZIONE: Con p = ax² + bx + c: p(1) = a + b + c, p(0) = c, la condizione è a + b = c (una equazione, dim U = 2). x − x²: p(1) = 0 = 2·0 ✓; 1 + x²: p(1) = 2 = 2·1 ✓; sono indipendenti. Nelle altre: x non sta in U (p(1) = 1 ≠ 0), {1} ha un solo elemento e 1 ∉ U, 3 + 3x = 3(1 + x) dipendente da 1 + x. {x − 1, x²} è base di W (indipendenti).

## [TUT2324-AG2FEB-Q06] argomenti: forme-quadratiche, cambio-base, matrice-gram
Considerare la matrice simmetrica S = (2 1 −3 / 1 −1 −3 / −3 −3 −3) e la base B = {(2, 1, 0), (0, 1, 1), (0, 0, 1)}; indicare la forma quadratica di [g_S]_B
1. 11x₁² − 10x₂² − 3x₃² − 16x₁x₂ − 18x₁x₃ − 12x₂x₃ = 0
2. 2x₁² − x₂² − 3x₃² + x₁x₂ − 3x₁x₃ − 3x₂x₃ = 0
3. −11x₁² + 10x₂² + 3x₃² + 16x₁x₂ + 18x₁x₃ + 12x₂x₃ = 0
4. −2x₁² + x₂² + 3x₃² − x₁x₂ + 3x₁x₃ − 3x₂x₃ = 0
5. 2x₁² − x₂² − 3x₃² + x₁x₂ − 3x₁x₃ − 3x₂x₃ = 25
RISPOSTA: 1
SPIEGAZIONE: Con P = (2 0 0 / 1 1 0 / 0 1 1) (colonne = vettori di B): [g_S]_B = ᵗP S P = (11 −8 −9 / −8 −10 −6 / −9 −6 −3). La forma è Σ gᵢᵢxᵢ² + 2Σ_{i<j} gᵢⱼxᵢxⱼ = 11x₁² − 10x₂² − 3x₃² − 16x₁x₂ − 18x₁x₃ − 12x₂x₃. Ad esempio g₁₁ = ᵗv₁ S v₁ = (2, 1, 0)·(5, 1, −9) = 11. Trappola: i coefficienti misti sono il doppio degli elementi fuori diagonale.

## [TUT2324-AG2FEB-Q07] argomenti: sottospazi-dimensione, grassmann
Consideriamo lo spazio vettoriale ℝ³ e i due sottospazi U = Span((1, 1, 0), (1, 0, −1)) e W = Span((1, 0, 1), (0, 1, −1)). Allora U + W
1. non è un sottospazio vettoriale di ℝ³ perché U ∩ W ≠ ∅
2. è un sottospazio vettoriale di dimensione 2 ed è una somma diretta di U e W
3. è un sottospazio vettoriale di dimensione 2 e non è una somma diretta di U e W
4. è un sottospazio vettoriale di dimensione 3 ed è una somma diretta di U e W
5. è un sottospazio vettoriale di dimensione 3 e non è una somma diretta di U e W
RISPOSTA: 5
SPIEGAZIONE: I 4 generatori hanno rango 3: dim(U + W) = 3. Grassmann: dim(U ∩ W) = 2 + 2 − 3 = 1, quindi la somma non è diretta. Infatti (1, 0, 1) + (0, 1, −1) = (1, 1, 0) ∈ U: U ∩ W = Span((1, 1, 0)). La 1 è falsa: U + W è sempre un sottospazio, e U ∩ W contiene sempre 0.
ATTENZIONE: il tutor trova U ∩ W = Span((0, 1, −1)): è sbagliato, perché (0, 1, −1) ∉ U; la risposta resta la 5.

## [TUT2324-AG2FEB-Q08] argomenti: prodotto-scalare, ortogonalita
Individuare l'unica coppia di vettori ortogonali tra quelli dati rispetto al prodotto scalare standard di ℝ³:
1. {(5, 1, 6), (0, 0, 1)}
2. {(1, 0, 3), (−3, 2, 2)}
3. {(1, 1, −1), (2, 0, 2)}
4. {(1, 1, 1), (2, −2, 1)}
5. {(4, 2, 1), (−1, 2, 2)}
RISPOSTA: 3
SPIEGAZIONE: Prodotti scalari: 6; −3 + 0 + 6 = 3; 2 + 0 − 2 = 0; 2 − 2 + 1 = 1; −4 + 4 + 2 = 2. Ortogonali ⟺ prodotto scalare 0: solo la coppia 3.

## [TUT2425-MDAG2-Q04] argomenti: prodotto-matrici, determinante
Siano A = (5 2 −3 ; −1 7 4) e B = (0 0 ; 2 1 ; 4 5). Selezionare l'alternativa corretta:
1. A · B non è ben definita
2. A · B è una matrice diagonale
3. det(A · B) = 0
4. det(A · B) = 174
5. nessuna delle precedenti
RISPOSTA: 4
SPIEGAZIONE: A è 2×3 e B è 3×2, quindi AB è 2×2: AB = (−8 −13 ; 30 27), det = −216 + 390 = 174. Variante di TUT2324-AGSIM2-Q03, con numeri diversi.

## [TUT2425-SIMGEN-Q01] argomenti: numeri-complessi, forma-polare
Dato z = 1 − i√3, allora z¹⁸ è uguale a:
1. i2¹⁸
2. −i2¹⁸
3. 2¹⁸
4. −2¹⁸
5. nessuna delle precedenti
RISPOSTA: 3
SPIEGAZIONE: |z| = 2 e arg z = −π/3, quindi z = 2e^(−iπ/3) e z¹⁸ = 2¹⁸e^(−6πi) = 2¹⁸.
ATTENZIONE: il tutor scrive z = 2(cos(2π/3) + i sin(2π/3)): è sbagliato (quello è −1 + i√3); l'argomento è −π/3. Il risultato non cambia perché 18·(2π/3) = 12π è anch'esso multiplo di 2π.

## [TUT2425-SIMGEN-Q02] argomenti: determinante
Data la matrice A = (1 2 4 5 ; 3 5 6 1 ; 2 1 3 2 ; 6 8 13 8), il determinante di A è:
1. 0
2. 1
3. −1
4. 3
5. 7
RISPOSTA: 1
SPIEGAZIONE: La quarta riga è la somma delle prime tre (1+3+2 = 6, 2+5+1 = 8, 4+6+3 = 13, 5+1+2 = 8): righe dipendenti, det A = 0.

## [TUT2425-SIMGEN-Q03] argomenti: basi, coordinate, polinomi
I polinomi p₁(x) = x² + x − 1, p₂(x) = x² − 1, p₃(x) = x + 2 formano una base di ℝ₂[x]. Il vettore delle coordinate del polinomio q(x) = 2x(x + 1) in questa base è:
1. (4, 4, 1)
2. (4p₁, 4p₂, p₃)
3. (1, 1, 1)
4. (p₁, p₂, p₃)
5. nessuna delle precedenti
RISPOSTA: 3
SPIEGAZIONE: p₁ + p₂ + p₃ = 2x² + 2x = q. Le coordinate sono numeri (non polinomi): (1, 1, 1).

## [TUT2425-SIMGEN-Q04] argomenti: sistemi-lineari, rouche-capelli
Il sistema lineare con matrice completa (1 3 5 | 3 ; 2 9 7 | 4 ; 1 0 8 | 5)
1. ha un'unica soluzione
2. ha infinite soluzioni dipendenti da un parametro
3. non ha soluzioni
4. ha infinite soluzioni dipendenti da due parametri
5. ha un numero finito di soluzioni
RISPOSTA: 2
SPIEGAZIONE: Gauss: (1 3 5 | 3 ; 0 3 −3 | −2 ; 0 0 0 | 0). Rango della matrice incompleta = rango della completa = 2 < 3 incognite: infinite soluzioni con 3 − 2 = 1 parametro.

## [TUT2425-SIMGEN-Q05] argomenti: geometria-spazio, angoli, prodotto-vettoriale
L'angolo di intersezione tra i piani π₁ = {(1, 0, 0) + s(1, 3, −1) + t(−1, −1, 1)} e π₂ = {x − y = 1} è:
1. 2π/3
2. π/6
3. 5π/6
4. π/3
5. impossibile da calcolare perché i due piani sono paralleli
RISPOSTA: 4
SPIEGAZIONE: Normale a π₁: (1, 3, −1) × (−1, −1, 1) = (2, 0, 2); normale a π₂: (1, −1, 0). cos θ = |⟨(2, 0, 2), (1, −1, 0)⟩|/(√8·√2) = 2/4 = 1/2, θ = π/3. L'angolo fra due piani si prende ≤ π/2 (cap. 52), quindi π/3 è l'unica giusta: 2π/3 è l'angolo supplementare, che non si usa.

## [TUT2526-SIMGEN-Q01] argomenti: cambio-base, matrice-associata
La matrice associata all'applicazione identità id : ℝ² → ℝ² rispetto alle basi B = {(4, 6), (3, 3)} e C = {(2, 0), (0, 3)} è:
1. [id]^B_C = (1 0 ; 0 1)
2. [id]^B_C = (2 1 ; 3 1)
3. [id]^B_C = (2 3/2 ; 2 1)
4. [id]^B_C = (4 3 ; 6 3)
5. [id]^B_C = (2 0 ; 0 3)
RISPOSTA: 3
SPIEGAZIONE: Le colonne di [id]^B_C sono le coordinate in C dei vettori di B (Quaderno, cap. 24). (4, 6) = 2·(2, 0) + 2·(0, 3), coordinate (2, 2): prima colonna; (3, 3) = (3/2)·(2, 0) + 1·(0, 3), coordinate (3/2, 1): seconda colonna. Quindi [id]^B_C = (2 3/2 ; 2 1).
ATTENZIONE: nel PDF l'opzione 3 era (2 2 ; 3/2 1), cioè la trasposta (coordinate scritte per righe invece che per colonne). Qui è sostituita con la matrice giusta secondo la convenzione del Quaderno; all'esame scrivere sempre le coordinate in colonna.

## [TUT2526-SIMGEN-Q02] argomenti: sottospazi, polinomi
Sia V = ℝ₃[x] lo spazio vettoriale dei polinomi a coefficienti in ℝ di grado al più 3. Il sottoinsieme S = {p ∈ V | p(0) = 1} ha dimensione:
1. 1
2. 2
3. 3
4. 4
5. Non ha dimensione perché non è un sottospazio vettoriale
RISPOSTA: 5
SPIEGAZIONE: Il polinomio nullo ha p(0) = 0 ≠ 1, quindi 0 ∉ S e S non è un sottospazio (non è chiuso neppure rispetto alla somma: (p + q)(0) = 2). È un sottospazio affine, ma la domanda chiede la dimensione come spazio vettoriale. Testo corretto: nel PDF c'è «di grado 3»; si intende al più 3.

## [TUT2526-SIMGEN-Q03] argomenti: prodotto-matrici
Siano A = (2 −1 0 ; 1 0 0 ; 0 0 1) e B = (1 1 1 ; 1 1 1 ; 2 3 4). Quale identità vale?
1. AB = BA
2. BA = B
3. AB = B
4. BA = A
5. AB = A
RISPOSTA: 3
SPIEGAZIONE: Righe di AB: 2·(1,1,1) − (1,1,1) = (1,1,1); 1·(1,1,1) = (1,1,1); (2,3,4). Quindi AB = B. Invece BA = (3 −1 1 ; 3 −1 1 ; 7 −2 4), diversa da A, da B e da AB.

## [TUT2526-SIMGEN-Q04] argomenti: prodotti-scalari
La matrice (0 1 0 ; 1 0 −1 ; 0 −1 0) rappresenta:
1. Un prodotto definito positivo
2. Un prodotto scalare degenere
3. non rappresenta un prodotto scalare
4. Un prodotto scalare degenere e definito positivo
5. Un prodotto scalare non degenere e non definito positivo
RISPOSTA: 2
SPIEGAZIONE: È simmetrica, quindi definisce un prodotto scalare (forma bilineare simmetrica). Il determinante è 0, quindi è degenere: per esempio v = (1, 0, 1) ≠ 0 ha ⟨v, w⟩ = 0 per ogni w. Non è definito positivo (⟨e₁, e₁⟩ = 0; autovalori √2, −√2, 0). L'opzione 4 è impossibile: un prodotto definito positivo non è mai degenere (Quaderno cap. 37).

## [TUT2526-SIMGEN-Q05] argomenti: teorema-dimensione, applicazioni-lineari
Sia T : ℝ⁵ → ℝ₄[x] una mappa lineare. Se T è suriettiva, allora il nucleo ha dimensione:
1. 0
2. 1
3. 2
4. 3
5. 4
RISPOSTA: 1
SPIEGAZIONE: ℝ₄[x] (polinomi di grado ≤ 4) ha dimensione 5. Suriettiva: dim Im T = 5, quindi dim Ker T = 5 − 5 = 0 (T è un isomorfismo). Trappola: ℝ₄[x] ha dimensione 5, non 4.

## [TUT2526-SIMGEN-Q06] argomenti: sistemi-lineari, rouche-capelli
Il sistema lineare con matrice completa (1 2 1 | 4 ; 0 1 −1 | 2 ; 1 3 0 | 5) ha numero di soluzioni:
1. 0
2. 1
3. Un numero finito maggiore di 1
4. Infinite che dipendono da un parametro
5. Infinite che dipendono da due parametri
RISPOSTA: 1
SPIEGAZIONE: R₃ − R₁ = (0 1 −1 | 1), poi meno R₂: (0 0 0 | −1), cioè 0 = −1. Rango incompleta 2, rango completa 3: nessuna soluzione.

## [TUT2526-SIMGEN-Q07] argomenti: determinante, binet
Data la matrice A = (0 1 0 ; 2 3 4 ; 0 0 1), il determinante di A⁴ è:
1. 8
2. 16
3. −16
4. −8
5. 2
RISPOSTA: 2
SPIEGAZIONE: Sviluppo lungo la prima riga: det A = −1·det(2 4 ; 0 1) = −2. Per Binet det(A⁴) = (det A)⁴ = (−2)⁴ = 16.

## [TUT2526-SIMGEN-Q08] argomenti: matrici-hermitiane, numeri-complessi
Quale delle seguenti matrici è hermitiana?
1. (i 0 ; 0 −i)
2. (1 −1 ; 1 1)
3. (0 0 ; 0 √2)
4. (1 1+3i ; 3i−1 1)
5. (1 0 0 ; 0 1 0 ; 0 0 i)
RISPOSTA: 3
SPIEGAZIONE: Hermitiana significa A = Āᵀ (trasposta coniugata): la diagonale deve essere reale e aᵢⱼ = conj(aⱼᵢ). La 3 è reale simmetrica, quindi hermitiana. La 1 e la 5 hanno elementi non reali sulla diagonale; la 2 non è simmetrica; nella 4 il coniugato di 1 + 3i è 1 − 3i, non 3i − 1.

## [TUT2526-SIMGEN-Q09] argomenti: numeri-complessi, forma-polare
Sia z = 3/2 − (3/2)i. Allora z⁴ è:
1. −81/4
2. 81/4
3. 81/16
4. −81/16
5. 27/4
RISPOSTA: 1
SPIEGAZIONE: z = (3/2)(1 − i); (1 − i)² = −2i, (1 − i)⁴ = (−2i)² = −4. Quindi z⁴ = (81/16)·(−4) = −81/4. (In forma polare: |z| = 3/√2, arg z = −π/4, z⁴ = (9/2)²·e^(−iπ) = −81/4.)

## [TUT2526-SIMGEN-Q10] argomenti: autovalori, autospazi
Data la matrice A = (3 1 ; 0 3), quale dei seguenti spazi è l'autospazio associato all'autovalore λ = 3?
1. Span((1, 0), (0, 1))
2. Span((1, 0))
3. Span((1, 1))
4. Span((0, 1))
5. Span((1, 1), (0, 1))
RISPOSTA: 2
SPIEGAZIONE: A − 3I = (0 1 ; 0 0): l'equazione è y = 0, quindi V₃ = Span((1, 0)), di dimensione 1 (molteplicità algebrica 2, geometrica 1: A non è diagonalizzabile).
