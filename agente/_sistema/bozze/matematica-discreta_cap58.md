# 58. Esercizi svolti dal tutorato: gruppi ciclici, periodo e omomorfismi

## Che cosa serve
Sono gli esercizi del quarto tutorato del canale B. La teoria è nei capitoli 53 (nucleo, immagine, isomorfismi), 54 (ciclici e periodo), 55 (Eulero), 56 (prodotti ciclici) e 57 (congruenze lineari). L'esercizio sul gruppo ℤ_{5}^{×} × ℤ_{5} con l'operazione (ac, ad + b) è già svolto per intero nel capitolo 42 e non si ripete: resta solo da osservare che H_{t} = ℤ_{5}^{×} × {t} è un sottogruppo se e solo se t = 0, perché per t ≠ 0 non contiene il neutro (1, 0). L'esercizio saltato è il quarto del foglio. I conti sono ricontrollati al calcolatore.

## Esercizio 1: un periodo nascosto
Testo. G ha 72 elementi e g ∈ G soddisfa g^{50} = g^{2} e g^{18} ≠ e. a) Il periodo di g divide 24. b) Quali periodi sono possibili? Un esempio per ciascuno in (ℤ_{72}, +). c) Se inoltre g^{10} = g^{−2}, quali periodi restano, e qual è il periodo di g^{3}?

a) Moltiplicando per g^{−2} si ha g^{48} = e, quindi per(g) divide 48. Per Lagrange divide anche 72, dunque divide MCD(48, 72) = 24.

b) Tra i divisori di 24 vanno scartati quelli che dividono 18 (cioè 1, 2, 3, 6), altrimenti sarebbe g^{18} = e. Restano **4, 8, 12, 24**. In ℤ_{72} la classe [72/d] ha periodo d: gli esempi sono [18], [9], [6], [3].

c) g^{10} = g^{−2} equivale a g^{12} = e: restano **4 e 12**. Per la formula del periodo di una potenza (capitolo 54), per(g^{3}) è 4/MCD(4, 3) = 4 nel primo caso e 12/MCD(12, 3) = 4 nel secondo: **in entrambi 4**.

## Esercizio 2: generatori di un gruppo ciclico
Testo. G = ⟨g⟩ ha 24 elementi. a) Elencare i generatori. b) Trovare gli elementi di periodo 8 e mostrare che generano lo stesso sottogruppo. c) Quanti generatori hanno ℤ_{50}, ℤ_{60}, ℤ_{117}?

a) g^{k} genera G se e solo se MCD(24, k) = 1: k = 1, 5, 7, 11, 13, 17, 19, 23.

b) per(g^{k}) = 24/MCD(24, k) = 8 richiede MCD(24, k) = 3: sono **g^{3}, g^{9}, g^{15}, g^{21}**. Sono potenze di g^{3}, quindi ciascuno genera un sottogruppo di ⟨g^{3}⟩; avendo 8 elementi come ⟨g^{3}⟩, è tutto ⟨g^{3}⟩.

c) Sono φ(N): φ(50) = 20, φ(60) = 16, φ(117) = φ(9) φ(13) = 6 · 12 = 72.

## Esercizio 3: periodi e ciclicità
Testo. a) Il periodo di [35] in (ℤ_{97}, +) e in (ℤ_{97}^{×}, ·). b) Quali sono ciclici tra ℤ_{3} × ℤ_{5}, ℤ_{3} × ℤ_{6}, ℤ × ℤ_{2}, ℤ_{27}^{×}? Dare un generatore, oppure dimostrare che non c'è.

a) Nel gruppo additivo è il minimo t > 0 con 97 | 35t: poiché MCD(35, 97) = 1, è **97**. Nel gruppo moltiplicativo è **3**, perché 35^{3} ≡ 1 (mod 97) (conto svolto nel capitolo 51).

b)
- ℤ_{3} × ℤ_{5}: ciclico, perché 3 e 5 sono coprimi. ([1], [1]) ha periodo mcm(3, 5) = 15 e genera tutto.
- ℤ_{3} × ℤ_{6}: non ciclico. Sei volte ogni coppia dà zero, quindi nessuna ha periodo 18.
- ℤ × ℤ_{2}: non ciclico. Un generatore (a, b) dovrebbe avere a ≠ 0 per produrre (1, 0); ma allora k(a, b) ha prima componente 0 solo per k = 0, e (0, 1) non si ottiene.
- ℤ_{27}^{×}: ciclico. Ha 27 − 9 = 18 elementi. Modulo 27 si ha 2^{6} ≡ 10 e 2^{9} ≡ −1. Ogni divisore di 18 diverso da 18 divide 6 o 9, e nessuna delle due potenze è 1: il periodo di [2] è 18, quindi **[2] è un generatore**.

Trappola d'esame: la stessa classe ha periodi diversi nel gruppo additivo e in quello moltiplicativo. Prima si guarda l'operazione.

## Esercizio 4: quando una formula è un omomorfismo
Testo. a) Per quali a, b ∈ ℤ la formula f([x]_{24}) = [ax + b]_{60} definisce una funzione ℤ_{24} → ℤ_{60}, e quando è un omomorfismo additivo? b) h: ℤ → ℤ_{11}, h(n) = [n^{2}] è un omomorfismo? c) C = ⟨g⟩ ha 32 elementi e ψ(g^{k}) = [5k]_{10}: verificare che è un omomorfismo C → ℤ_{10} e trovare nucleo, immagine e controimmagine di {[1], [5]}.

a) x e x + 24t devono dare lo stesso risultato: la differenza è 24at, multipla di 60 per ogni t se e solo se 60 | 24a, cioè **5 | a** (b è libero). Per essere un omomorfismo serve f([0]) = [0], cioè **60 | b**; con queste condizioni f([x]) = [ax], che è additiva.

b) No: h(1 + 1) = [4], mentre h(1) + h(1) = [2]. Il fatto che h(0) = 0 non basta.

c) Cambiando k con k + 32t, il valore 5k cambia di 160t, multiplo di 10: ψ è ben definita. È un omomorfismo perché ψ(g^{r}g^{s}) = [5r + 5s]. Vale [0] sugli esponenti pari e [5] su quelli dispari. Quindi Ker ψ = {e, g^{2}, g^{4}, …, g^{30}}, Im ψ = {[0], [5]} e ψ^{−1}({[1], [5]}) = {g, g^{3}, …, g^{31}}, perché [1] non viene mai assunto.

## Esercizio 5: le potenze di 2
Testo. a) [2] genera ℤ_{11}^{×}; trovare tutti i generatori. b) f: ℤ_{20} → ℤ_{11}^{×} e q: ℤ_{30} → ℤ_{7}^{×}, entrambe [n] ↦ [2]^{n}: verificare che sono omomorfismi e trovare nuclei e immagini. c) Calcolare q({2, 3, 5}) e q^{−1}({2, 3}). Le classi sono scritte con la sola cifra.

a) 2^{2} = 4 e 2^{5} ≡ −1: il periodo divide 10 e non è 1, 2 o 5, quindi è 10. I generatori sono 2^{k} con MCD(10, k) = 1, cioè k = 1, 3, 7, 9: **2, 8, 7, 6**.

b) [2] ha periodo 10 modulo 11 e periodo 3 modulo 7. Poiché 10 | 20 e 3 | 30, le formule non dipendono dal rappresentante; sono omomorfismi perché 2^{m+n} = 2^{m} · 2^{n}. Ker f = {0, 10} e Im f = ℤ_{11}^{×}; Ker q = {0, 3, 6, …, 27} e Im q = {1, 2, 4}.

c) q(2) = 4, q(3) = 1, q(5) = 4, quindi q({2, 3, 5}) = {1, 4}. Il valore 3 non è nell'immagine e q(n) = 2 quando n ≡ 1 (mod 3): q^{−1}({2, 3}) = {1, 4, 7, …, 28}.

## Esercizio 6: omomorfismi con due componenti
Testo. f: ℤ → ℤ_{9} × ℤ_{15}, f(n) = ([6n]_{9}, [2n]_{15}) e g: ℤ_{9} × ℤ_{15} → ℤ_{3}, g([x], [y]) = [x + y]_{3}. a) Nucleo e immagine di f, controimmagini di (3, 10) e (2, 10). b) g è un omomorfismo ben definito; nucleo e immagine. c) Con h = g ∘ f, calcolare h(7), Ker h, Im h e confrontare Ker f con Ker h.

a) f è un omomorfismo, componente per componente. f(n) = 0 richiede 9 | 6n, cioè 3 | n, e 15 | 2n, cioè 15 | n: **Ker f = 15ℤ**. L'immagine è il sottogruppo generato da f(1) = (6, 2) e ha 15 elementi, ([6r], [2r]) con 0 ≤ r < 15. Per (3, 10): 2n ≡ 10 (mod 15) dà n ≡ 5, e 6 · 5 = 30 ≡ 3 (mod 9): la controimmagine è **5 + 15ℤ**. Per (2, 10): 6n ≡ 2 (mod 9) è impossibile (capitolo 57), quindi è **vuota**.

b) Cambiando rappresentanti, x + y cambia di 9r + 15s, multiplo di 3: g è ben definita. È additiva, perché (x + x') + (y + y') = (x + y) + (x' + y'). Ker g è fatto dalle coppie con y ≡ −x (mod 3): per ognuna delle 9 scelte di x ci sono 5 scelte di y, **45 elementi**. Im g = ℤ_{3}, perché g(1, 0) = 1.

c) h(n) = [8n]_{3} = [2n]_{3}, quindi h(7) = [2]. Ker h = 3ℤ e Im h = ℤ_{3}. Ker f ⊆ Ker h, ma non sono uguali: 3 sta solo in Ker h.

## Esercizio 7: omomorfismi da un gruppo ciclico
Testo. a) C = ⟨a⟩ ha 7 elementi: u(a^{k}) = [12k]_{28} è un omomorfismo C → ℤ_{28}? Nucleo, immagine, iniettività, suriettività. b) In ℤ_{13}^{×} trovare H = ⟨[3]⟩ e un isomorfismo ℤ_{n} → H.

a) Esponenti dello stesso elemento differiscono di 7t, e le immagini di 84t = 3 · 28t: u è ben definita, ed è additiva nell'esponente. u(a^{k}) = [0] ⟺ 28 | 12k ⟺ 7 | 3k ⟺ 7 | k, quindi Ker u = {e} e u è **iniettiva**. L'immagine è fatta dai 7 multipli di 4, {[0], [4], [8], …, [24]}: u **non è suriettiva**.

b) Le potenze di 3 modulo 13 sono 1, 3, 9 e poi di nuovo 1: H = {[1], [3], [9]}. Si sceglie n = 3 e v([k]_{3}) = [3]^{k}: è ben definita perché 3 è il periodo di [3], è un omomorfismo e manda le tre classi in tre elementi distinti, quindi è un isomorfismo.

## Esercizio 8: le potenze di una permutazione
Testo. σ = (1 3)(2 4 3)(3 5 1) ∈ S_{6}, composizione da destra a sinistra. a) Cicli disgiunti e periodo. b) p: ℤ → S_{6}, p(n) = σ^{n} è un omomorfismo: nucleo e immagine. c) Risolvere p(n) = (3 5) e p(n) = (1 6).

a) Seguendo gli elementi da destra: 1 → 2 → 4 → 1, 3 → 5 → 3, e 6 resta fisso. Quindi **σ = (1 2 4)(3 5)**, di periodo mcm(3, 2) = 6.

b) p(m + n) = σ^{m}σ^{n}. Ker p = 6ℤ e Im p = ⟨σ⟩ = {id, σ, σ^{2}, …, σ^{5}}.

c) σ^{3} = (3 5), perché il 3-ciclo alla terza è l'identità. Le soluzioni sono 3 + Ker p, cioè **n = 3 + 6t** (capitolo 53). p(n) = (1 6) non ha soluzioni: ogni potenza di σ fissa 6, quindi (1 6) non sta nell'immagine.

## Esercizio 9: un omomorfismo su un gruppo di permutazioni
Testo. σ = (1 4 6 8)(2 3 9 5 7) ∈ S_{9}. a) Per quali k ≥ 0 si ha σ^{k}(6) = 6 e σ^{k}(9) = 2? b) f: ⟨σ⟩ → ℤ_{12}, f(σ^{t}) = [3t] è un omomorfismo ben definito: immagine e nucleo.

a) 6 sta nel 4-ciclo: serve k ≡ 0 (mod 4). Nel 5-ciclo 9 → 5 → 7 → 2 in tre passi: serve k ≡ 3 (mod 5). La soluzione comune è **k ≡ 8 (mod 20)**, cioè k = 8, 28, 48, …

b) σ ha periodo mcm(4, 5) = 20. Se σ^{t} = σ^{u} allora t − u = 20m, e 3t − 3u = 60m è multiplo di 12: f è ben definita. È un omomorfismo perché [3(t + u)] = [3t] + [3u]. Im f = {[0], [3], [6], [9]}; il nucleo richiede 12 | 3t, cioè 4 | t: Ker f = {id, σ^{4}, σ^{8}, σ^{12}, σ^{16}}.

Trappola d'esame: per la buona definizione si controlla l'esponente modulo il periodo di σ (qui 20), non modulo 12.
