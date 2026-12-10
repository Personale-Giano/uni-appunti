# 52. Angoli fra rette e piani

Due sottospazi affini incidenti di ℝ³ formano degli angoli. Qui si definiscono l'angolo fra due rette, fra una retta e un piano, fra due piani, e si calcolano con il prodotto scalare. Il prodotto è quello euclideo; il coseno di un angolo fra vettori è cos ϑ = ⟨v, w⟩ / (‖v‖ ‖w‖) (capitolo 42).

## Angolo fra due rette

Siano r = P + Span(v) e r′ = P + Span(v′) due rette che si incontrano in un punto P. I generatori v e v′ si possono scegliere in due versi ciascuno, quindi gli angoli possibili fra i vettori sono due, ϑ e ϑ′ = π − ϑ (se si cambia il verso di un vettore, il coseno cambia segno: cos ϑ′ = −cos ϑ). Uno dei due è sempre ≤ π/2.

**Definizione.** L'**angolo fra due rette** incidenti r e r′ è l'angolo ϑ ∈ [0, π/2] tale che

cos ϑ = | ⟨v, v′⟩ | / (‖v‖ ‖v′‖).

(In parole povere: due rette incidenti formano due angoli, uno acuto (o retto) e uno ottuso supplementare; l'angolo fra le rette è il minore dei due.)

Le due rette sono perpendicolari se e solo se ⟨v, v′⟩ = 0, e coincidono se ϑ = 0 (due rette incidenti con la stessa direzione sono la stessa retta).

**Esempio (registrazione 2024).** Siano r = (1, 0, 0) + t(0, 1, 2) e r′ = (1, 2, 4) + s(1, −1, 0). Si verifica che si incontrano: r = (1, t, 2t) e r′ = (1 + s, 2 − s, 4). Uguagliando: 1 + s = 1 dà s = 0, poi 2 − 0 = t e 4 = 2t: t = 2 in entrambi i modi. Il punto d'incontro è (1, 2, 4). L'angolo: v = (0, 1, 2), v′ = (1, −1, 0), ⟨v, v′⟩ = −1, ‖v‖ = √5, ‖v′‖ = √2, quindi

cos ϑ = |−1| / (√5 · √2) = 1/√10,   ϑ = arccos(1/√10) ≈ 1,249 rad ≈ 71,6°.

Trappola d'esame: senza il valore assoluto si otterrebbe cos = −1/√10, cioè l'angolo ottuso (π − ϑ, circa 108,4°), che non è l'angolo fra le rette. Il segno di ⟨v, v′⟩ dipende dai versi scelti per i generatori, non dalle rette.

## Angolo fra retta e piano

Siano r una retta e π un piano che si incontrano in un punto P. Si trasla l'origine in P, così che π sia un sottospazio vettoriale W ≤ ℝ³ e r = Span(v).

**Definizione.** L'**angolo fra r e π** è l'angolo fra v e la sua proiezione ortogonale pr_{W}(v) sul piano; se pr_{W}(v) = 0 (la retta è perpendicolare al piano) l'angolo è π/2.

(In parole povere: è l'angolo con cui la retta «sale» dal piano; si trova guardando l'ombra della retta sul piano, cioè l'angolo fra la retta e la sua ombra.)

Se W ha una base ortogonale w₁, w₂ (si trova con Gram-Schmidt, capitolo 44), la proiezione è

pr_{W}(v) = ( ⟨v, w₁⟩ / ⟨w₁, w₁⟩ ) w₁ + ( ⟨v, w₂⟩ / ⟨w₂, w₂⟩ ) w₂.

**Esempio (dispensa).** π = { x + y − z = 0 } e v = e₃. Una base ortogonale di π: w₁ = (1, 1, 2) e w₂ = (1, −1, 0) (stanno in π e ⟨w₁, w₂⟩ = 0). La proiezione di un generico (x, y, z) è

pr_{π}(x, y, z) = ((x + y + 2z)/6) (1, 1, 2) + ((x − y)/2) (1, −1, 0) = (1/3)(2x − y + z,  −x + 2y + z,  x + y + 2z),

con matrice associata (1/3) ( 2 −1 1 ; −1 2 1 ; 1 1 2 ). Per e₃: pr_{π}(e₃) = (1/3)(1, 1, 2). L'angolo ϑ fra e₃ e pr_{π}(e₃) vale

cos ϑ = ⟨(1, 1, 2), (0, 0, 1)⟩ / (‖(1, 1, 2)‖ · 1) = 2/√6 = √6/3,   ϑ ≈ 0,615 rad ≈ 35,3°.

Esiste un secondo modo, comodo quando il piano è in forma cartesiana: usare il vettore normale n.

![Sezione verticale: il piano π, la retta con direzione v, la sua ombra pr_{W}(v) e la normale n. L'angolo ϑ fra la retta e il piano e l'angolo φ fra la retta e la normale sommano π/2.](figure/alg/angolo_retta_piano.png|9)

**Proposizione.** Sia n un vettore non nullo perpendicolare a π e φ l'angolo fra v e la retta Span(n) (cioè cos φ = |⟨v, n⟩| / (‖v‖‖n‖), con φ ∈ [0, π/2]). L'angolo ϑ fra r e π soddisfa ϑ + φ = π/2, cioè

ϑ = π/2 − φ,   sin ϑ = |⟨v, n⟩| / (‖v‖ ‖n‖).

(In parole povere: l'angolo fra la retta e il piano è il complementare dell'angolo fra la retta e la perpendicolare al piano.)

~Dimostrazione.~ Si scrive v = p + q con p = pr_{W}(v) ∈ W e q ∈ W^{⊥} = Span(n) (capitolo 43), p ⊥ q. Allora ⟨v, p⟩ = ⟨p + q, p⟩ = ‖p‖², quindi cos ϑ = ‖p‖ / ‖v‖. Inoltre |⟨v, n⟩| = |⟨q, n⟩| = ‖q‖ ‖n‖, perché q è multiplo di n, e dunque cos φ = ‖q‖ / ‖v‖. Per Pitagora ‖p‖² + ‖q‖² = ‖v‖², cioè cos² ϑ + cos² φ = 1. Poiché ϑ e φ stanno in [0, π/2], cos ϑ = sin φ e ϑ = π/2 − φ. ∎

**Esempio (dispensa).** Nello stesso caso, n = (−1, −1, 1) è perpendicolare a π: cos φ = |⟨e₃, n⟩| / (‖e₃‖ ‖n‖) = 1/√3, φ = arccos(1/√3) ≈ 0,955 e ϑ = π/2 − 0,955 ≈ 0,615: lo stesso risultato.

**Esempio (registrazione 2024).** Retta r = (1, 0, 1) + Span(v₁), v₁ = (1, 2, 2), e piano π = (1, 0, 1) + Span(w₁, w₂), con w₁ = (1, 0, 0), w₂ = (0, 1, 2); i due si incontrano in (1, 0, 1). Poiché ⟨w₁, w₂⟩ = 0, {w₁, w₂} è già una base ortogonale di W. Si ha ⟨v₁, w₁⟩ = 1, ⟨w₁, w₁⟩ = 1, ⟨v₁, w₂⟩ = 2 + 4 = 6, ⟨w₂, w₂⟩ = 5, quindi

pr_{W}(v₁) = 1 · w₁ + (6/5) w₂ = (1, 6/5, 12/5).

(Precisazione.) Alla lavagna del 2024 il coefficiente di w₂ era stato scritto 4/5 (con vettore finale (1, 4/5, 8/5)) e il docente lo ha corretto in 6/5, senza ricalcolare l'angolo: con i numeri giusti ⟨v₁, pr_{W}(v₁)⟩ = 1 + 12/5 + 24/5 = 41/5 e ‖pr_{W}(v₁)‖ = √(1 + 36/25 + 144/25) = √205/5, quindi

cos ϑ = (41/5) / (3 · √205/5) = 41 / (3√205) = √205 / 15,   ϑ ≈ 0,3027 rad ≈ 17,35°.

Con la normale: n = w₁ × w₂ = (0, −2, 1), ‖n‖ = √5, ⟨v₁, n⟩ = −4 + 2 = −2, quindi sin ϑ = 2 / (3√5) = 2√5/15, lo stesso angolo (cos² ϑ + sin² ϑ = 205/225 + 20/225 = 1).

**Esempio (registrazione 2024).** Piano π = { x + 2y + z = 1 } e retta r = (0, 1, 1) + Span(v₁), v₁ = (1, 0, 2). La normale si legge dall'equazione: n = (1, 2, 1). Poiché ⟨n, v₁⟩ = 3 ≠ 0 la retta incontra il piano (in t = −2/3, nel punto (−2/3, 1, −1/3)). Allora cos φ = |⟨n, v₁⟩| / (‖n‖ ‖v₁‖) = 3 / (√6 · √5) = 3/√30 e

ϑ = π/2 − arccos(3/√30) = arcsin(3/√30) ≈ 0,580 rad ≈ 33,2°.

## Angolo fra due piani

Siano π₁ e π₂ due piani che si incontrano in una retta r = π₁ ∩ π₂ (cioè non paralleli).

**Definizione.** L'**angolo diedrale** fra π₁ e π₂ è l'angolo fra due rette s₁ ⊂ π₁ e s₂ ⊂ π₂ incidenti ed entrambe perpendicolari a r.

(In parole povere: si taglia con un piano perpendicolare alla retta comune e si misura l'angolo con cui le due «tavole» si incontrano, come l'apertura di un libro.)

Si ottengono due angoli, ϑ e π − ϑ, come per le rette: si prende quello ≤ π/2.

**Proposizione.** Se n₁ e n₂ sono vettori non nulli perpendicolari a π₁ e π₂, l'angolo fra i due piani è l'angolo fra le rette Span(n₁) e Span(n₂):

cos ϑ = |⟨n₁, n₂⟩| / (‖n₁‖ ‖n₂‖).

(In parole povere: l'angolo fra due piani si legge sulle loro normali, senza cercare la retta di intersezione.)

~Idea della dimostrazione.~ Le normali n₁ e n₂ sono perpendicolari a r (r sta in tutti e due i piani), quindi giacciono nel piano perpendicolare a r in cui vivono anche s₁ ed s₂. Lì n₁ è perpendicolare a s₁ e n₂ a s₂: l'angolo fra due rette del piano non cambia se si ruotano entrambe di 90°, quindi l'angolo fra s₁ e s₂ è quello fra le rette generate da n₁ e n₂.

Con piani in forma cartesiana, n₁ e n₂ sono i vettori dei coefficienti.

**Esempio (dispensa).** π₁ = { x + y − z = 3 } e π₂ = { x − y − z = 9 }: n₁ = (1, 1, −1), n₂ = (1, −1, −1), ⟨n₁, n₂⟩ = 1 − 1 + 1 = 1, ‖n₁‖ = ‖n₂‖ = √3, quindi

cos ϑ = 1/(√3 √3) = 1/3,   ϑ = arccos(1/3) ≈ 1,231 rad ≈ 70,5°.

Due piani sono perpendicolari se ⟨n₁, n₂⟩ = 0, paralleli se n₁ e n₂ sono multipli. Si ricorda ancora che serve il valore assoluto: il segno di ⟨n₁, n₂⟩ dipende dal verso delle normali (alla lavagna 2024 il valore assoluto non è scritto per i piani; la dispensa precisa che si sceglie l'angolo acuto o retto).
