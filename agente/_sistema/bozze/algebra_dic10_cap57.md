# 57. Esercizi svolti: geometria dello spazio

Esercizi 6-10 del quarto foglio del tutorato (9 dicembre 2026); i primi cinque sono nel capitolo 56. Il foglio dà solo i testi: queste soluzioni usano i capitoli 48-53 e non sono ufficiali. Il prodotto scalare di ℝ³ è quello euclideo, tranne nell'esercizio 8, e si scrive ⟨v, w⟩ oppure v • w. Gli strumenti sono:

- prodotto vettoriale v × w = (v₂w₃ − v₃w₂, v₃w₁ − v₁w₃, v₁w₂ − v₂w₁), perpendicolare a v e w, con norma uguale all'area del parallelogramma (capitoli 48 e 49);
- piano: ax + by + cz = d con vettore normale (a, b, c) (capitolo 50); intersezioni per sostituzione (capitolo 51);
- angoli: cos ϑ = |⟨v, w⟩| / (‖v‖‖w‖) fra rette; sin ϑ = |⟨v, n⟩| / (‖v‖‖n‖) fra retta e piano; fra piani l'angolo delle normali (capitolo 52);
- distanza punto-piano e fra rette (capitolo 53).

## Esercizio 6: un piano per tre punti e gli angoli del triangolo

Testo. Siano P₁ = (1, 0, 0), P₂ = (0, 2, 0), P₃ = (0, 0, 3). (1) Calcolare l'equazione del piano π che contiene i tre punti. (2) Calcolare gli angoli interni del triangolo con questi vertici.

**(1)** Il piano ha giacitura Span(P₂ − P₁, P₃ − P₁) con P₂ − P₁ = (−1, 2, 0) e P₃ − P₁ = (−1, 0, 3). Un vettore normale è il prodotto vettoriale:

(−1, 2, 0) × (−1, 0, 3) = (2·3 − 0·0, 0·(−1) − (−1)·3, (−1)·0 − 2·(−1)) = (6, 3, 2).

Quindi π: 6x + 3y + 2z = d, e passando per P₁: d = 6. **π: 6x + 3y + 2z = 6**, cioè x/1 + y/2 + z/3 = 1. Controllo: P₂ dà 6·0 + 3·2 + 0 = 6 e P₃ dà 2·3 = 6 ✓.

**(2)** L'angolo interno in un vertice è l'angolo fra i due vettori che escono da quel vertice (angolo fra vettori, quindi senza valore assoluto: capitolo 42).

- In P₁: u = P₂ − P₁ = (−1, 2, 0), v = P₃ − P₁ = (−1, 0, 3): ⟨u, v⟩ = 1, ‖u‖ = √5, ‖v‖ = √10, quindi cos ϑ₁ = 1/√50 = √2/10 e ϑ₁ ≈ 1,429 rad ≈ **81,87°**.
- In P₂: P₁ − P₂ = (1, −2, 0), P₃ − P₂ = (0, −2, 3): prodotto scalare 4, norme √5 e √13, quindi cos ϑ₂ = 4/√65 e ϑ₂ ≈ 1,052 rad ≈ **60,26°**.
- In P₃: P₁ − P₃ = (1, 0, −3), P₂ − P₃ = (0, 2, −3): prodotto scalare 9, norme √10 e √13, quindi cos ϑ₃ = 9/√130 e ϑ₃ ≈ 0,661 rad ≈ **37,87°**.

Controllo: 81,87° + 60,26° + 37,87° = 180°. Un secondo controllo: l'area del triangolo è ½‖(P₂ − P₁) × (P₃ − P₁)‖ = ½‖(6, 3, 2)‖ = 7/2 (perché ‖(6, 3, 2)‖ = √49 = 7).

Trappola d'esame: qui serve l'angolo fra vettori (cos può essere negativo e l'angolo ottuso è un angolo interno possibile), non l'angolo fra rette con il valore assoluto.

## Esercizio 7: un vettore ortogonale e l'area

Testo. Dati v = (1, 1, −1) e w = (1, −1, −1), calcolare (1) un vettore ortogonale a Span(v, w) e (2) l'area del parallelogramma generato da v e w.

**(1)** Il prodotto vettoriale è ortogonale a v e w, quindi a tutto Span(v, w) (capitolo 48):

v × w = (1·(−1) − (−1)·(−1), (−1)·1 − 1·(−1), 1·(−1) − 1·1) = (−2, 0, −2).

Controllo: (−2, 0, −2) • v = −2 + 0 + 2 = 0 e (−2, 0, −2) • w = −2 + 0 + 2 = 0 ✓. Ogni multiplo non nullo va bene, per esempio (1, 0, 1).

**(2)** L'area è ‖v × w‖ = √(4 + 0 + 4) = √8 = **2√2** (capitolo 49). Controllo con l'identità di Lagrange: ‖v‖² = ‖w‖² = 3 e v • w = 1 − 1 + 1 = 1, quindi ‖v × w‖² = 9 − 1 = 8 ✓.

## Esercizio 8: angolo, Gram-Schmidt e proiezione con un prodotto non euclideo

Testo. Sia g_{S} il prodotto scalare su ℝ³ con S = ( 2 1 0 ; 1 1 −1 ; 0 −1 3 ). (1) Calcolare l'angolo fra e₁ ed e₂. (2) Applicare Gram-Schmidt a v₁ = e₁ + e₂ e v₂ = e₁ − 2e₃ per ottenere w₁, w₂ ortogonali con lo stesso Span. (3) Calcolare la proiezione ortogonale di v = (1, 2, 3) su Span(v₁, v₂), rispetto a g_{S}.

**È definito positivo?** Per parlare di angoli serve che g_{S} lo sia (capitolo 42); il criterio con la forma quadratica è nel capitolo 40. Per q(x, y, z) = 2x² + y² + 3z² + 2xy − 2yz si completano i quadrati:

q = (x + y − z)² + (x + z)² + z²

(sviluppando: x² + y² + z² + 2xy − 2xz − 2yz + x² + 2xz + z² + z² = 2x² + y² + 3z² + 2xy − 2yz). È una somma di quadrati, nulla solo se z = 0, poi x = 0, poi y = 0: definito positivo. Il foglio non lo dice, ma l'esercizio lo presuppone.

**(1)** g(e₁, e₂) = S₁₂ = 1, ‖e₁‖ = √S₁₁ = √2, ‖e₂‖ = √S₂₂ = 1. Quindi cos ϑ = 1/√2 e **ϑ = π/4**. (Con il prodotto euclideo e₁ ed e₂ sarebbero perpendicolari.)

**(2)** Si usano i prodotti g(a, b) = ᵗa S b. Per v₁ = (1, 1, 0) si ha S v₁ = (3, 2, −1), quindi g(v₁, v₁) = 3 + 2 = 5.

- w₁ = v₁ = (1, 1, 0).
- g(v₂, w₁) = ᵗv₂ (S v₁) = (1, 0, −2) • (3, 2, −1) = 3 + 2 = 5, quindi w₂ = v₂ − (5/5) w₁ = (1, 0, −2) − (1, 1, 0) = (0, −1, −2).

Controllo: S w₂ = (−1, 1, −5), quindi g(w₂, w₂) = (0, −1, −2) • (−1, 1, −5) = −1 + 10 = 9 e g(w₁, w₂) = (1, 1, 0) • (−1, 1, −5) = 0 ✓.

**(3)** Con la base ortogonale {w₁, w₂} di U = Span(v₁, v₂) (capitolo 44). Con v = (1, 2, 3): g(v, w₁) = v • (S w₁) = (1, 2, 3) • (3, 2, −1) = 3 + 4 − 3 = 4; g(v, w₂) = v • (S w₂) = (1, 2, 3) • (−1, 1, −5) = −1 + 2 − 15 = −14. Allora

pr_{U}(v) = (4/5) w₁ + (−14/9) w₂ = (4/5, 4/5 + 14/9, 28/9) = (4/5, 106/45, 28/9).

Controllo: v − pr_{U}(v) = (1/5, −16/45, −1/9) deve essere g-ortogonale a v₁ e v₂. Con S v₁ = (3, 2, −1): 3/5 − 32/45 + 1/9 = 27/45 − 32/45 + 5/45 = 0 ✓. Con S v₂ = S(1, 0, −2) = (2, 3, −6): 2/5 − 16/15 + 2/3 = 6/15 − 16/15 + 10/15 = 0 ✓.

## Esercizio 9: tre coppie di spazi affini

Testo. Date le seguenti coppie di spazi affini, determinare se l'intersezione è vuota oppure no. Nel primo caso, calcolare la distanza tra i sottospazi. Nel secondo caso, descrivere l'intersezione in forma parametrica o cartesiana, e calcolare l'angolo di intersezione. (1) V = { e₁ + te₂ | t ∈ ℝ }, W = { s(e₁ + e₃) + ue₂ | s, u ∈ ℝ }. (2) V = (0, 1, 3) + s(1, 3, 0) + t(3, 0, 1), W = { x + 3y − z = 2 }. (3) V = { x − y − 3z = 2 }, W = (0, 0, 1) + t(0, 1, 0).

**(1) Retta e piano.** V = (1, 0, 0) + Span(e₂) è una retta; W = Span(e₁ + e₃, e₂) è un piano per l'origine, di equazione x − z = 0 (normale (e₁ + e₃) × e₂ = (−1, 0, 1)). Sostituendo il punto generico (1, t, 0) di V: x − z = 1 ≠ 0 per ogni t, quindi V ∩ W = ∅. La retta è parallela al piano (la sua direzione e₂ sta nella giacitura di W, capitolo 51). La distanza è quella di un punto qualsiasi di V dal piano (capitolo 53):

dist(V, W) = |1 − 0| / √(1 + 0 + 1) = **1/√2 = √2/2**.

**(2) Piano e piano.** V ha giacitura generata da (1, 3, 0) e (3, 0, 1), con normale (1, 3, 0) × (3, 0, 1) = (3·1 − 0·0, 0·3 − 1·1, 1·0 − 3·3) = (3, −1, −9). Il punto generico di V è (s + 3t, 1 + 3s, 3 + t). Sostituendo in x + 3y − z = 2:

(s + 3t) + 3(1 + 3s) − (3 + t) = 10s + 2t = 2,

cioè t = 1 − 5s. L'intersezione è

V ∩ W = { (3 − 14s, 1 + 3s, 4 − 5s) } = (3, 1, 4) + s(−14, 3, −5),

una retta (i due piani non sono paralleli). Controllo: (−14, 3, −5) • (3, −1, −9) = −42 − 3 + 45 = 0 e (−14, 3, −5) • (1, 3, −1) = −14 + 9 + 5 = 0: la direzione è perpendicolare a entrambe le normali. Angolo fra i due piani, dalle normali n_{V} = (3, −1, −9) e n_{W} = (1, 3, −1): ⟨n_{V}, n_{W}⟩ = 3 − 3 + 9 = 9, ‖n_{V}‖ = √91, ‖n_{W}‖ = √11. Quindi

cos ϑ = 9/√1001 ≈ 0,2845,   ϑ ≈ 1,282 rad ≈ **73,5°**.

**(3) Piano e retta.** W = (0, 0, 1) + t(0, 1, 0) = (0, t, 1). Sostituendo in x − y − 3z = 2: −t − 3 = 2, quindi t = −5. L'intersezione è il solo punto **(0, −5, 1)**. Angolo fra la retta (direzione v = (0, 1, 0)) e il piano (normale n = (1, −1, −3)):

sin ϑ = |⟨v, n⟩| / (‖v‖‖n‖) = 1/√11,   ϑ = arcsin(1/√11) ≈ 0,306 rad ≈ **17,5°**.

Trappola d'esame: nel punto 3 l'angolo retta-piano si ottiene dal seno, o equivalentemente come π/2 − φ con φ angolo con la normale; usare il coseno di v e n darebbe l'angolo con la normale (circa 72,5°), non quello con il piano.

## Esercizio 10: rette di intersezione, piano ortogonale e angolo diedrale

Testo. Siano π₁ = { x + 2y − z = 1 } e π₂ = { 2x − y + z = 3 }. (1) Trovare la retta r = π₁ ∩ π₂. (2) Trovare il piano π₃ ortogonale a r che contiene l'origine. (3) Trovare le rette s₁ = π₁ ∩ π₃ e s₂ = π₂ ∩ π₃ e verificare che sono ortogonali a r. (4) Calcolare l'angolo fra s₁ e s₂, cioè l'angolo diedrale fra π₁ e π₂. (5) Trovare due vettori ortogonali a π₁ e π₂ e calcolare l'angolo fra loro; confrontare con il punto 4.

**(1)** Sommando le due equazioni: 3x + y = 4, quindi y = 4 − 3x; dalla prima z = x + 2y − 1 = 7 − 5x. Con x = t:

r = (t, 4 − 3t, 7 − 5t) = (0, 4, 7) + t(1, −3, −5).

Controllo: (0, 4, 7) dà 8 − 7 = 1 e −4 + 7 = 3 ✓. La direzione è anche il prodotto vettoriale delle normali: n₁ × n₂ = (1, 2, −1) × (2, −1, 1) = (2·1 − (−1)(−1), (−1)·2 − 1·1, 1·(−1) − 2·2) = (1, −3, −5) ✓.

**(2)** Un piano ortogonale a r ha come vettore normale la direzione di r. Per l'origine: **π₃: x − 3y − 5z = 0**.

**(3)** s₁: x + 2y − z = 1 e x − 3y − 5z = 0. La direzione è n₁ × n₃ = (1, 2, −1) × (1, −3, −5) = (−13, 4, −5). Un punto: con x = 0 il sistema 2y − z = 1, −3y − 5z = 0 dà y = 5/13, z = −3/13. Quindi

s₁ = (0, 5/13, −3/13) + t(−13, 4, −5).

s₂: 2x − y + z = 3 e x − 3y − 5z = 0. Direzione n₂ × n₃ = (2, −1, 1) × (1, −3, −5) = (8, 11, −5); con x = 0: −y + z = 3, −3y − 5z = 0 dà y = −15/8, z = 9/8. Quindi

s₂ = (0, −15/8, 9/8) + u(8, 11, −5).

Ortogonalità a r (direzione (1, −3, −5)): (−13, 4, −5) • (1, −3, −5) = −13 − 12 + 25 = 0 e (8, 11, −5) • (1, −3, −5) = 8 − 33 + 25 = 0 ✓. Come previsto, s₁ e s₂ stanno in π₃, che è ortogonale a r.

**(4)** Angolo fra s₁ e s₂ (l'angolo diedrale, capitolo 52): ⟨(−13, 4, −5), (8, 11, −5)⟩ = −104 + 44 + 25 = −35 e ‖(−13, 4, −5)‖ = ‖(8, 11, −5)‖ = √210. Quindi

cos ϑ = |−35| / 210 = 1/6,   ϑ = arccos(1/6) ≈ 1,403 rad ≈ **80,4°**.

(Senza il valore assoluto il coseno è −1/6, l'angolo ottuso supplementare, circa 99,6°: l'angolo fra le rette è il minore dei due.)

**(5)** Due vettori ortogonali a π₁ e a π₂ sono le normali n₁ = (1, 2, −1) e n₂ = (2, −1, 1). Si ha ⟨n₁, n₂⟩ = 2 − 2 − 1 = −1 e ‖n₁‖ = ‖n₂‖ = √6, quindi |cos| = 1/6: **lo stesso angolo** del punto 4, arccos(1/6). Anche il segno coincide (⟨n₁, n₂⟩ = −1 e ⟨(−13, 4, −5), (8, 11, −5)⟩ = −35 sono entrambi negativi). Conferma la proposizione del capitolo 52: l'angolo diedrale si legge sulle normali, senza cercare le rette s₁ e s₂.
