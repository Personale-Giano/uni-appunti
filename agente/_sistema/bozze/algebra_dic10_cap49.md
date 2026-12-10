# 49. Area, orientazione e proprietà del prodotto vettoriale

Il capitolo 48 ha definito v × w e mostrato che è perpendicolare a v e a w. Qui si calcola la sua lunghezza, si fissa il suo verso e si raccolgono le regole di calcolo. Siano v, w ∈ ℝ³.

## L'identità di Lagrange

**Proposizione (identità di Lagrange).** Per ogni v, w ∈ ℝ³

‖v × w‖² + (v • w)² = ‖v‖² ‖w‖².

(In parole povere: il quadrato della lunghezza del prodotto vettoriale è quello che manca al quadrato del prodotto scalare per arrivare a ‖v‖²‖w‖².)

~Dimostrazione.~ Si sviluppano i quadrati delle tre componenti di v × w. Ognuno dà due quadrati vᵢ²wⱼ² (con i ≠ j) e un doppio prodotto con segno meno:

‖v × w‖² = Σ_{i ≠ j} vᵢ²wⱼ² − 2( v₁w₁v₂w₂ + v₁w₁v₃w₃ + v₂w₂v₃w₃ ).

Dall'altra parte ‖v‖²‖w‖² = Σ_{i, j} vᵢ²wⱼ² e (v • w)² = Σ_{i} vᵢ²wᵢ² + 2( v₁w₁v₂w₂ + v₁w₁v₃w₃ + v₂w₂v₃w₃ ), quindi la differenza ‖v‖²‖w‖² − (v • w)² è la stessa espressione di sopra. ∎

**Esempio.** Per v = (1, 1, 0) e w = (2, 0, 1): ‖v‖² = 2, ‖w‖² = 5 e v • w = 2, quindi ‖v × w‖² = 10 − 4 = 6, che è la norma al quadrato di (1, −1, −2).

## Lunghezza e area del parallelogramma

Se v, w ≠ 0 e ϑ ∈ [0, π] è l'angolo fra v e w (cioè v • w = ‖v‖‖w‖ cos ϑ; se uno dei due è nullo, ‖v × w‖ = 0 e la formula seguente vale come 0 = 0), l'identità dà

‖v × w‖² = ‖v‖²‖w‖² (1 − cos² ϑ) = ‖v‖²‖w‖² sin² ϑ,

e poiché sin ϑ ≥ 0 per ϑ ∈ [0, π] (è il motivo per cui la radice è senza segno):

**Proposizione.** ‖v × w‖ = ‖v‖ ‖w‖ sin ϑ.

(In parole povere: è la formula del prodotto scalare con il seno al posto del coseno: massima quando i vettori sono perpendicolari, zero quando sono paralleli.)

Supponiamo v e w indipendenti. Sono contenuti nel piano Span(v, w) e sono i lati di un parallelogramma P. Prendendo v come base, l'altezza è h = ‖w‖ sin ϑ, quindi

Area(P) = base · altezza = ‖v‖ · ‖w‖ sin ϑ.

**Corollario.** ‖v × w‖ è l'**area del parallelogramma** P con lati v e w.

(In parole povere: la lunghezza di v × w misura quanta superficie «spazzano» v e w.)

![Il vettore v × w = (1, −1, −2) è perpendicolare al piano di v = (1, 1, 0) e w = (2, 0, 1) e ha lunghezza √6, l'area del parallelogramma P.](figure/alg/prodotto_vettoriale.png|9)

Per l'esempio, Area(P) = √6. Se v e w sono dipendenti, il parallelogramma è schiacciato su una retta e l'area è 0 come v × w. In particolare

v × w = 0  ⟺  ϑ = 0, oppure ϑ = π, oppure uno dei due vettori è nullo  ⟺  v, w sono dipendenti

(registrazione 2025, con l'angolo π in più: sin π = 0).

L'**area di un triangolo** di lati v e w è la metà: ½‖v × w‖.

## Il verso: orientazione e regola della mano destra

Resta da fissare il verso di v × w: perpendicolare al piano ce ne sono due, opposti. Per scegliere serve il concetto di orientazione (registrazione 2025).

**Definizione.** Due basi ordinate B e C di uno spazio vettoriale V reale **determinano la stessa orientazione** se det [I_{V}]^{B}_{C} > 0. Una **orientazione** di V è una classe di basi ordinate che determinano la stessa orientazione.

(In parole povere: due basi hanno lo stesso «senso di rotazione» se il cambio di base fra loro non rovescia lo spazio, cioè ha determinante positivo.)

Una orientazione non è una singola base (la lavagna scrive «una orientazione è una base ordinata»), ma la classe di tutte le basi che si «equivalgono» (precisazione). Questa è davvero una relazione di equivalenza: è riflessiva ([I_{V}]^{B}_{B} = I, con determinante 1), simmetrica (det [I_{V}]^{C}_{B} = 1 / det [I_{V}]^{B}_{C}, capitolo 24) e transitiva ([I_{V}]^{B}_{D} = [I_{V}]^{C}_{D} [I_{V}]^{B}_{C} e Binet). Le classi sono due: fissata una base, ogni altra ha determinante di cambio base positivo o negativo.

In ℝⁿ si confronta con la base canonica E. Poiché [I]^{B}_{E} ha per colonne i vettori di B (capitolo 24):

**Definizione.** Una base B = {v₁, …, vₙ} di ℝⁿ è **positiva** (positivamente orientata) se determina la stessa orientazione della base canonica, cioè

det ( v₁ | v₂ | … | vₙ ) > 0.

(In parole povere: una base è «positiva» se ha lo stesso senso di rotazione degli assi canonici, come (e₁, e₂, e₃).)

Se B = {v₁, …, vₙ} è una base, anche B′ = {v₁, …, v_{n−1}, −vₙ} lo è e il determinante cambia segno: delle due, **una e una sola è positiva**. Per esempio (e₁, e₂, e₃) è positiva, (e₂, e₁, e₃) no (det = −1).

**Proposizione.** Se v e w sono indipendenti, la terna (v, w, v × w) è una base positiva di ℝ³: det ( v | w | v × w ) > 0.

(In parole povere: il vettore v × w punta dalla parte «giusta», quella che mantiene l'orientazione della base canonica.)

~Dimostrazione.~ Si sviluppa il determinante secondo la terza colonna, formata da (d₁, −d₂, d₃), con i dᵢ del capitolo 48. I cofattori di quella colonna sono d₁, −d₂, d₃ (i minori 2 × 2 di prima, con il segno a scacchiera):

det ( v | w | v × w ) = d₁ · d₁ + (−d₂) · (−d₂) + d₃ · d₃ = d₁² + d₂² + d₃² = ‖v × w‖².

Poiché v, w sono indipendenti, v × w ≠ 0 e il determinante è > 0. ∎

Per l'esempio il determinante vale 6 = ‖v × w‖² (capitolo 48).

**Regola della mano destra** (formulazione usuale; la dispensa rimanda a una figura). Con la mano destra, se l'indice punta lungo v e il medio lungo w, il pollice indica il verso di v × w. È la stessa orientazione di e₁ × e₂ = e₃ (indice sull'asse x, medio sull'asse y, pollice sull'asse z).

**Proposizione (definizione geometrica).** Se v, w ∈ ℝ³ sono indipendenti, v × w è l'**unico vettore** perpendicolare a v e w, con ‖v × w‖ = area del parallelogramma di lati v e w e verso dato dalla regola della mano destra (cioè (v, w, v × w) base positiva).

(In parole povere: la lunghezza, la direzione e il verso di v × w sono fissati senza ambiguità.)

Perché unico: i vettori perpendicolari a v e w formano la retta Span(v, w)^{⊥}, di dimensione 3 − 2 = 1 (capitolo 43), generata da v × w ≠ 0. Un vettore u = λ(v × w) con la stessa lunghezza ha λ = ±1, e det ( v | w | u ) = λ‖v × w‖² è positivo solo per λ = 1.

## Le regole di calcolo

**Proposizione.** Per ogni v, v′, w, w′ ∈ ℝ³ e λ ∈ ℝ:

- **bilinearità**: (v + v′) × w = v × w + v′ × w, (λv) × w = λ(v × w), v × (w + w′) = v × w + v × w′, v × (λw) = λ(v × w);
- **antisimmetria**: v × w = −w × v (in particolare v × v = 0);
- sui vettori della base canonica: e₁ × e₂ = e₃, e₂ × e₃ = e₁, e₃ × e₁ = e₂.

(In parole povere: si può «distribuire» e portare fuori i numeri come per i numeri, ma l'ordine dei fattori conta e cambia il segno.)

Si verificano dalla formula: le componenti sono polinomi di grado 1 in v e in w separatamente e scambiare v e w cambia segno a ognuna.

Il prodotto vettoriale **non è associativo**: per esempio (e₁ × e₂) × e₂ = e₃ × e₂ = −e₁, mentre e₁ × (e₂ × e₂) = e₁ × 0 = 0. Quindi (u × v) × w e u × (v × w) in generale sono diversi, e le parentesi non si possono togliere.

Trappola d'esame: v × w = −w × v e non v × w = w × v; inoltre il modulo del prodotto vettoriale ha il seno, ‖v × w‖ = ‖v‖‖w‖ sin ϑ, mentre il prodotto scalare ha il coseno.

**Esercizio tipo.** Area del triangolo di vertici A = (0, 0, 0), B = (1, 1, 0), C = (2, 0, 1): i lati sono v = B − A = (1, 1, 0) e w = C − A = (2, 0, 1), quindi l'area è ½‖(1, −1, −2)‖ = √6/2.

Con il prodotto vettoriale si scrive in un passo l'equazione di un piano: è il tema del capitolo 50.
