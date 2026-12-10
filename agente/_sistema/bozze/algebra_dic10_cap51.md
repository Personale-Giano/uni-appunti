# 51. Intersezioni di spazi affini

Due sottospazi vettoriali si incontrano sempre almeno nell'origine. Due sottospazi affini possono invece non avere nessun punto in comune: due piani paralleli, due rette «sghembe». Qui si decide quando si intersecano e come si calcola l'intersezione.

## Spazi incidenti

**Definizione.** Due sottospazi affini S, S′ ⊆ ℝⁿ sono **incidenti** se S ∩ S′ ≠ ∅.

(In parole povere: due spazi sono incidenti se hanno almeno un punto in comune.)

Se sono incidenti, si prende un punto x ∈ S ∩ S′ e si scrive S = x + W e S′ = x + W′, dove W = giac(S) e W′ = giac(S′) (capitolo 50, il punto base può essere scelto liberamente). Allora

S ∩ S′ = x + (W ∩ W′).

(In parole povere: se due spazi si incontrano in un punto, l'intersezione è lo spazio che passa per quel punto ed è fatto dalle direzioni comuni.)

In particolare l'intersezione, se non è vuota, è un sottospazio affine, con giacitura W ∩ W′.

Per decidere se due spazi si incontrano c'è una condizione sufficiente che riguarda solo le giaciture.

**Proposizione.** Siano S = P + W e S′ = Q + W′. Se W + W′ = ℝⁿ, allora S e S′ sono incidenti.

(In parole povere: se le direzioni dei due spazi, messe insieme, riempiono tutto lo spazio, i due spazi non possono evitarsi.)

~Dimostrazione.~ Poiché W + W′ = ℝⁿ, il vettore Q − P si scrive Q − P = w − w′ con w ∈ W e w′ ∈ W′ (W′ è chiuso per opposto). Il punto P + w = Q + w′ appartiene a S e a S′. ∎

Quando W = Span(v₁, v₂) e W′ = Span(w₁, w₂), la condizione W + W′ = ℝ³ equivale a dire che v₁, v₂, w₁, w₂ **generano** ℝ³ (registrazioni 2024 e 2025).

Trappola d'esame: la condizione è solo sufficiente. Due rette incidenti e distinte di ℝ³ hanno W + W′ di dimensione 2, non ℝ³, e si incontrano lo stesso; due piani paralleli distinti, con W + W′ = W ≠ ℝ³, non si incontrano. Se W + W′ ≠ ℝⁿ, può accadere sia che S ∩ S′ = ∅ sia che S ∩ S′ ≠ ∅: bisogna calcolare.

## Come si calcola l'intersezione

Dipende dalla forma in cui sono dati i due spazi.

**1. Entrambi in forma cartesiana.** Si mettono insieme le equazioni.

Esempio: S = { x + y = 1 } e S′ = { x − y + z = 3 } sono due piani di ℝ³. S ∩ S′ è l'insieme delle soluzioni di x + y = 1, x − y + z = 3. Si ottiene y = 1 − x e z = 3 − x + y = 4 − 2x, cioè (x, 1 − x, 4 − 2x) = (0, 1, 4) + x(1, −1, −2): una retta, in forma parametrica. La direzione è anche il prodotto vettoriale delle normali: (1, 1, 0) × (1, −1, 1) = (1, −1, −2), perché giac(S ∩ S′) è perpendicolare a entrambe le normali, che sono indipendenti quando i due piani non sono paralleli (capitolo 48).

**2. Uno cartesiano e uno parametrico.** Si sostituisce il punto generico dell'insieme parametrico nelle equazioni dell'altro e si cercano i parametri che le soddisfano.

Esempio: S = { x + y − z = 2 } e la retta S′ = (1, −1, 1) + t(1, 2, −3) = (1 + t, −1 + 2t, 1 − 3t). Sostituendo: (1 + t) + (−1 + 2t) − (1 − 3t) = 2, cioè 6t − 1 = 2, t = 1/2. L'intersezione è il solo punto (3/2, 0, −1/2). Controllo: 3/2 + 0 + 1/2 = 2 ✓.

**3. Entrambi in forma parametrica.** Si uguagliano i due punti generici e si risolve il sistema nei parametri; può essere il metodo più lungo.

Esempio (numeri nostri): π₁ = (1, 0, 0) + t(1, 1, 0) + s(0, 1, 1) e π₂ = (0, 1, 1) + t′(1, 0, 0) + s′(0, 0, 1). Imponendo l'uguaglianza si ha un sistema di 3 equazioni (una per coordinata) in 4 incognite t, s, t′, s′ (registrazione 2025): 1 + t = t′, t + s = 1, s = 1 + s′.

Dalla seconda t = 1 − s = −s′, dalla terza s = 1 + s′; la prima dà t′ = 1 + t = 1 − s′. Le soluzioni dipendono da un parametro, s′: la soluzione generale è (t, s, t′, s′) = (−s′, 1 + s′, 1 − s′, s′). Sostituendo in π₂ (o in π₁):

π₁ ∩ π₂ = { (1 − s′, 1, 1 + s′) } = (1, 1, 1) + s′(−1, 0, 1),

una retta. Il sistema ha 4 incognite e 3 equazioni, perciò, se ha soluzioni e rango 3, ne ha un parametro libero: due piani non paralleli si incontrano lungo una retta. Controllo in forma cartesiana: π₁ ha equazione x − y + z = 1 e π₂ ha equazione y = 1 (capitolo 50), e (1 − s′) − 1 + (1 + s′) = 1 ✓.

La soluzione di un sistema con soluzioni si scrive in forma parametrica; se il sistema non ha soluzioni (rango di A diverso da rango di (A | b), capitolo 18), l'intersezione è vuota.

## Esempi con la retta e il piano (registrazione 2025)

Sia r = (1, 1, 0) + t(0, 1, 1) = (1, 1 + t, t).

- **Piano parallelo alla retta.** π₁ = { 3x + y − z = 1 }. Sostituendo, 3·1 + (1 + t) − t = 1 diventa 4 = 1, mai soddisfatta: π₁ ∩ r = ∅. Infatti la direzione (0, 1, 1) soddisfa l'equazione omogenea 3·0 + 1 − 1 = 0, cioè sta nella giacitura di π₁: la retta è parallela al piano e non lo incontra.
- **Piano incidente.** π₂ = { x − 3y + z = 2 }. Sostituendo, 1 − 3(1 + t) + t = 2, cioè −2 − 2t = 2 e t = −2. L'intersezione è il punto (1, −1, −2). Controllo: 1 + 3 − 2 = 2 ✓.

Il segnale è il coefficiente di t nell'equazione ottenuta per sostituzione: se si annulla (come in π₁) si ha 0 = «costante», nessuna soluzione se la costante non è zero e tutte le t se lo è (la retta è contenuta nel piano); se non si annulla si trova un solo valore di t.

## Le posizioni reciproche in ℝ³

Con le giaciture si riconoscono tutte le possibilità:

- **due rette**: se hanno giaciture diverse sono incidenti (in un punto) oppure **sghembe** (disgiunte e non parallele); se hanno la stessa giacitura sono parallele, coincidenti oppure disgiunte;
- **retta e piano**: se la giacitura della retta sta in quella del piano sono parallele (la retta è nel piano oppure non lo incontra); altrimenti W + W′ = ℝ³ e si incontrano in un punto;
- **due piani**: se hanno la stessa giacitura sono paralleli (coincidenti o disgiunti); altrimenti W + W′ = ℝ³ e si incontrano in una retta.

Esempio di rette sghembe (registrazione 2024): r = (0, 1, 0) + t(1, 0, 1) e r′ = (0, 1, 1) + u(1, 1, 0). Uguagliando (t, 1, t) = (u, 1 + u, 1) si ottiene t = u, 1 = 1 + u e t = 1, cioè u = 0 e t = 1 con t = u: impossibile. Le due rette sono disgiunte e non parallele (le direzioni non sono multiple), quindi sghembe. Se due spazi sono incidenti si può calcolare l'angolo di intersezione (capitolo 52); se sono disgiunti si calcola la distanza (capitolo 53).
