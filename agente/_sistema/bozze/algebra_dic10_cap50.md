# 50. Spazi affini, forma cartesiana e forma parametrica

## Due modi di descrivere un sottospazio

Un sottospazio vettoriale di ℝⁿ si può descrivere in due modi (capitoli 9 e 21):

- in **forma cartesiana** (o implicita): come luogo degli zeri di un sistema di equazioni lineari omogenee;
- in **forma parametrica** (o esplicita): come sottospazio generato da alcuni vettori.

**Esempio.** Il piano W = { z = 0 } di ℝ³ è in forma cartesiana. In forma parametrica è Span(e₁, e₂) = { t e₁ + s e₂ | s, t ∈ ℝ } = { (t, s, 0) | s, t ∈ ℝ }.

(In parole povere: la forma parametrica dice «come si costruiscono» i punti, cioè quanti numeri liberi (parametri) bastano; la forma cartesiana dice «quali condizioni» devono soddisfare per stare nell'insieme.)

La forma parametrica è esplicita perché mostra com'è fatto ogni punto al variare dei parametri; quella cartesiana è implicita perché descrive l'insieme come luogo di soluzioni. Ogni sottospazio si può scrivere in entrambi i modi e, a seconda del problema, conviene uno o l'altro.

## Gli spazi affini

Un sottospazio vettoriale contiene sempre l'origine. Un piano o una retta dello spazio che non passano per l'origine non sono sottospazi vettoriali, ma sono sottospazi **affini** (introdotti nel capitolo 17 come insiemi di soluzioni).

**Definizione.** Un **sottospazio affine** di ℝⁿ è un sottoinsieme della forma

S = x + W = { x + v | v ∈ W },

dove x ∈ ℝⁿ è un punto fissato e W ≤ ℝⁿ è un sottospazio vettoriale.

(In parole povere: è un sottospazio vettoriale «spostato», cioè traslato in modo da passare per x.)

Per il capitolo 17, l'insieme delle soluzioni di un sistema lineare Ax = b è vuoto oppure un sottospazio affine: se è non vuoto, S = x + S₀ con x una soluzione qualsiasi e S₀ lo spazio delle soluzioni del sistema omogeneo Ax = 0.

Lo stesso sottospazio affine ha molte scritture diverse. Quando due scritture descrivono lo stesso insieme?

**Proposizione.** Gli spazi affini x + W e x′ + W′ coincidono se e solo se W = W′ e x − x′ ∈ W.

(In parole povere: due «piani spostati» sono lo stesso piano se sono paralleli, cioè hanno lo stesso W, e un punto di uno sta nell'altro.)

~Dimostrazione.~ Se x + W = x′ + W′, allora x = x + 0 ∈ x′ + W′, cioè x − x′ ∈ W′. Se w ∈ W, anche x + w ∈ x′ + W′, quindi w = (x + w − x′) − (x − x′) ∈ W′: perciò W ⊆ W′, e per simmetria W′ ⊆ W, quindi W = W′, e allora anche x − x′ ∈ W. Viceversa, se W = W′ e x − x′ ∈ W, ogni x + w si scrive x′ + ((x − x′) + w) ∈ x′ + W′, e il viceversa è analogo. ∎

**Esempio.** Sia W = Span((1, 1)) in ℝ². Le due rette affini r₁ = (1, 0) + W = { (t + 1, t) } e r₂ = (0, −1) + W = { (u, u − 1) } sono la stessa retta, di equazione y = x − 1: hanno lo stesso W e (1, 0) − (0, −1) = (1, 1) ∈ W.

**Definizione.** Se S = x + W, lo spazio vettoriale W è determinato da S e si chiama **giacitura** di S, giac(S). Il punto x, invece, può essere un qualsiasi punto di S. La **dimensione** di S è dim W.

(In parole povere: la giacitura è la «direzione» di S, cioè l'insieme delle differenze di due punti di S; la dimensione è il numero di parametri liberi.)

**Rette** e **piani** sono gli spazi affini di dimensione 1 e 2. Gli spazi affini di ℝ³ sono i punti (dimensione 0), le rette, i piani e ℝ³ stesso.

## Forma parametrica e forma cartesiana

Un sottospazio affine S di ℝⁿ è descritto:

- in **forma parametrica** come S = x + Span(v₁, …, v_{k}) = { x + t₁v₁ + … + t_{k}v_{k} | t₁, …, t_{k} ∈ ℝ }, dove v₁, …, v_{k} è una base della giacitura; allora dim S = k;
- in **forma cartesiana** come S = { p ∈ ℝⁿ | A p = b }, con A ∈ M(m, n) e b ∈ ℝ^{m}.

Per il teorema di Rouché-Capelli (capitolo 18): S ≠ ∅ se e solo se rk A = rk(A | b), e in tal caso dim S = n − rk A. La giacitura di S è Ker A, lo spazio delle soluzioni del sistema omogeneo.

In ℝ³:

- un **piano** π ha equazione cartesiana ax + by + cz = d (con (a, b, c) ≠ 0) oppure equazione parametrica π = P₀ + Span(v₁, v₂) = { P₀ + t v₁ + s v₂ | t, s ∈ ℝ }, con v₁, v₂ indipendenti;
- una **retta** r ha forma parametrica r = P₀ + Span(v) = { P₀ + t v | t ∈ ℝ }, oppure forma cartesiana data da due equazioni indipendenti ax + by + cz = d, a′x + b′y + c′z = d′, cioè è l'intersezione di due piani.

Il vettore n = (a, b, c) dei coefficienti di un piano ax + by + cz = d è **perpendicolare** al piano: la giacitura è data da ax + by + cz = 0, cioè da n • v = 0, quindi giac(π) = Span(n)^{⊥} (capitolo 43). Per questo n si dice vettore normale al piano.

Collegamento con l'informatica: classificatori lineari. Un iperpiano affine di ℝⁿ si scrive ᵗw x + b = 0 e divide lo spazio nei due semispazi in cui ᵗw x + b è positivo o negativo. Un classificatore lineare assegna a un vettore di dati x una di due classi guardando il segno di ᵗw x + b; il vettore w è perpendicolare all'iperpiano di separazione. È la geometria del percettrone e delle macchine a vettori di supporto lineari.

## Dalla forma cartesiana alla parametrica

Si risolve il sistema (con Gauss, capitoli 16 e 17): le incognite libere diventano i parametri.

**Esempio (registrazione 2025).** Sia r = { x + y + 2z = 1, y + z = 0 }. Dalla seconda y = −z, dalla prima x = 1 − y − 2z = 1 − z. Ponendo z = t:

(x, y, z) = (1 − t, −t, t) = (1, 0, 0) + t(−1, −1, 1),

cioè r = (1, 0, 0) + Span((−1, −1, 1)). Controllo: la direzione (−1, −1, 1) risolve il sistema omogeneo (−1 − 1 + 2 = 0 e −1 + 1 = 0).

**Rette di ℝ².** Per r = { ax + by = c }, con (a, b) ≠ (0, 0), la direzione è perpendicolare a (a, b), quindi è (−b, a): r = P₀ + Span((−b, a)). Esempio: 2x + y = 3 passa per (0, 3), e (0, 3) + t(−1, 2) = (−t, 3 + 2t) soddisfa 2(−t) + 3 + 2t = 3.

## Dalla forma parametrica alla cartesiana

**Piano in ℝ³.** Sia π = P₀ + Span(v₁, v₂). Si calcola v₁ × v₂ = (a, b, c), perpendicolare alla giacitura (capitolo 48): π ha equazione ax + by + cz = d, e d si trova imponendo P₀ ∈ π, cioè d = a·x₀ + b·y₀ + c·z₀.

**Esempio.** π = (1, 2, −3) + Span((1, 0, 1), (2, −1, 0)). Si ha (1, 0, 1) × (2, −1, 0) = (1, 2, −1), quindi π: x + 2y − z = d, e passando per (1, 2, −3): d = 1 + 4 + 3 = 8. Equazione: **x + 2y − z = 8**. Controllo: P₀ + v₁ = (2, 2, −2) dà 2 + 4 + 2 = 8 ✓.

**Retta in ℝ³.** Per r = P₀ + Span(v) servono due equazioni: si cercano due vettori n₁, n₂ indipendenti e perpendicolari a v (ognuno dà un piano che contiene r) e si scrive n_{i} • x = n_{i} • P₀. Oppure si eliminano i parametri. **Esempio.** La retta per (1, 0, 2) con direzione (1, 1, 1) è r = (1 + t, t, 2 + t); per t = 2 contiene il punto (3, 2, 4) (registrazione 2025). Da x = 1 + t, y = t, z = 2 + t, eliminando t: x − y = 1 e z − y = 2. Sono due equazioni indipendenti, quindi r = { x − y = 1, z − y = 2 }; il punto (3, 2, 4) le soddisfa: 3 − 2 = 1 e 4 − 2 = 2 ✓.

Trappola d'esame: la scrittura di un sottospazio affine non è unica, né in forma parametrica (cambiano il punto base e i generatori della giacitura) né in forma cartesiana (si può moltiplicare un'equazione per uno scalare non nullo, o sostituirne una con la sua somma con un multiplo di un'altra: operazioni di Gauss, capitolo 16). Per confrontare due scritture si usa la proposizione di sopra: stessa giacitura e differenza dei punti base nella giacitura. Inoltre un piano non passa per l'origine se d ≠ 0: non è un sottospazio vettoriale, ma ha ancora la giacitura ax + by + cz = 0.

Con queste due forme si possono calcolare le intersezioni fra rette e piani: è il tema del capitolo 51.
