# 70. La Norma e le sue Proprietà
## L'ipotesi di partenza
In tutto il capitolo V è uno spazio vettoriale reale e g è un prodotto scalare **definito positivo** su V, cioè g(v, v) = q(v) > 0 per ogni v ≠ 0 (cap. 64 e cap. 69). Alla lavagna (registrazione 2025) il paragrafo si intitola «Norme e distanze» e l'ipotesi è sottolineata: serve perché la definizione che segue usa la radice quadrata di g(v, v), che deve essere positiva per ogni v ≠ 0 (spiegazione aggiunta).

## La norma di un vettore
**Definizione (Def. 20.6).** Sia g un prodotto scalare definito positivo su V. La **norma** di v ∈ V è

‖v‖ = √g(v, v).

(In parole povere: la norma è la lunghezza del vettore misurata con il prodotto scalare g. Si fa il prodotto scalare del vettore con se stesso, che è un numero ≥ 0, e se ne prende la radice.)

Per v = 0 si ha g(0, 0) = 0, quindi ‖0‖ = 0; per v ≠ 0 la radice è di un numero positivo, quindi ‖v‖ > 0.

## La norma euclidea è la lunghezza
**Esempio dalla lavagna (Esempio 20.8 delle dispense).** Sia V = ℝⁿ con il prodotto scalare euclideo g(x, y) = x_{1}y_{1} + … + x_{n}y_{n} (cap. 65). Allora

‖(x_{1}, …, x_{n})‖ = √(x_{1}^{2} + x_{2}^{2} + … + x_{n}^{2}).

Il docente fa vedere con un disegno che è davvero la lunghezza della freccia (registrazione 2025):
- **in ℝ²**, il vettore v = (x_{1}, x_{2}) è l'ipotenusa di un triangolo rettangolo con cateti x_{1} e x_{2}; per il teorema di Pitagora la sua lunghezza è √(x_{1}^{2} + x_{2}^{2}) = ‖v‖. Per esempio (aggiunto) ‖(3, 4)‖ = √(9 + 16) = 5;
- **in ℝ³**, sia P la punta di v = (x_{1}, x_{2}, x_{3}), Q la sua proiezione sul piano x_{1}x_{2} e R il punto (x_{1}, 0, 0) sull'asse x_{1}. Il triangolo ORQ è rettangolo in R, quindi |OQ|^{2} = x_{1}^{2} + x_{2}^{2}; il triangolo OPQ è rettangolo in Q, quindi |OP|^{2} = |OQ|^{2} + x_{3}^{2} = x_{1}^{2} + x_{2}^{2} + x_{3}^{2}. Pitagora applicato due volte dà |OP| = √(x_{1}^{2} + x_{2}^{2} + x_{3}^{2}) = ‖v‖.

![La norma euclidea come lunghezza: a sinistra Pitagora in ℝ² per v = (3, 4); a destra in ℝ³, con i triangoli rettangoli ORQ (in R) e OPQ (in Q).](figure/alg/norma_pitagora.png|15)

## Con un altro prodotto scalare le lunghezze cambiano
**Esempio (Esempio 20.9 delle dispense).** Sia g_{S} il prodotto scalare su ℝ² dato da S = ( 2 1 ; 1 1 ). La forma quadratica è q_{S}(x) = 2x_{1}^{2} + 2x_{1}x_{2} + x_{2}^{2} (regola del cap. 69), quindi

‖x‖ = √(2x_{1}^{2} + 2x_{1}x_{2} + x_{2}^{2}).

Qualche valore (aggiunto, controllato):
- ‖e_{1}‖ = √2, mentre con il prodotto euclideo e_{1} ha lunghezza 1;
- ‖(1, −1)‖ = √(2 − 2 + 1) = 1, mentre con il prodotto euclideo ‖(1, −1)‖ = √2.

Lo stesso vettore ha lunghezze diverse con prodotti scalari diversi: la norma dipende da g, non solo dal vettore.

## Le proprietà della norma
**Proposizione (Prop. 20.7).** Sia g un prodotto scalare definito positivo su V con norma ‖ ‖. Per ogni v, w ∈ V e λ ∈ ℝ:
1. **omogeneità**: ‖λv‖ = |λ| · ‖v‖;
2. **positività**: ‖v‖ > 0 se v ≠ 0, e ‖0‖ = 0;
3. **disuguaglianza triangolare**: ‖v + w‖ ≤ ‖v‖ + ‖w‖;
4. **disuguaglianza di Cauchy-Schwarz**: |g(v, w)| ≤ ‖v‖ · ‖w‖.

(In parole povere: moltiplicare un vettore per λ moltiplica la lunghezza per |λ|; solo il vettore nullo ha lunghezza zero; un lato di un triangolo non è mai più lungo della somma degli altri due; il prodotto scalare di due vettori, in valore assoluto, non supera il prodotto delle loro lunghezze.)

L'ordine è quello della lavagna (registrazione 2025). Le dispense mettono prima la positività, poi l'omogeneità, poi Cauchy-Schwarz (3) e la triangolare (4); la parte ‖0‖ = 0 c'è solo nelle dispense. Alla lavagna, accanto alla triangolare, c'è un piccolo triangolo con lati v, w e v + w (la figura del cap. 71 lo riprende).

## Le dimostrazioni
Il docente le fa in quest'ordine: 1, 2, 4, 3. Cauchy-Schwarz viene prima della triangolare perché serve per dimostrarla.

**1. Omogeneità (alla lavagna).** Per la bilinearità g(λv, λv) = λ^{2} g(v, v), quindi

‖λv‖ = √g(λv, λv) = √(λ^{2} g(v, v)) = √(λ^{2}) · √g(v, v) = |λ| · ‖v‖.

Si usa √(λ^{2}) = |λ|, non λ: per esempio ‖−v‖ = |−1| · ‖v‖ = ‖v‖.

**2. Positività (alla lavagna).** Se v ≠ 0, g(v, v) > 0 perché g è definito positivo, quindi ‖v‖ = √g(v, v) > 0. Se v = 0, g(0, 0) = 0 e ‖0‖ = 0 (dispense).

**4. Cauchy-Schwarz (alla lavagna).** L'idea è usare che una norma non è mai negativa e scegliere bene il vettore. Per ogni a, b ∈ ℝ, sviluppando con la bilinearità e la simmetria di g:

0 ≤ ‖av + bw‖^{2} = g(av + bw, av + bw) = a^{2} g(v, v) + 2ab g(v, w) + b^{2} g(w, w).

Il docente sceglie a = ‖w‖^{2} e b = −g(v, w). Sostituendo (con g(v, v) = ‖v‖^{2} e g(w, w) = ‖w‖^{2}):

a^{2}‖v‖^{2} + 2ab g(v, w) + b^{2}‖w‖^{2} = ‖w‖^{4}‖v‖^{2} − 2‖w‖^{2} g(v, w)^{2} + g(v, w)^{2}‖w‖^{2} = ‖w‖^{2} (‖v‖^{2}‖w‖^{2} − g(v, w)^{2}).

Quindi 0 ≤ ‖w‖^{2} (‖v‖^{2}‖w‖^{2} − g(v, w)^{2}). Se w ≠ 0, si ha ‖w‖^{2} > 0 e si può dividere:

0 ≤ ‖v‖^{2}‖w‖^{2} − g(v, w)^{2},   cioè   g(v, w)^{2} ≤ ‖v‖^{2}‖w‖^{2}.

Prendendo la radice di entrambi i membri (sono ≥ 0) si ottiene |g(v, w)| ≤ ‖v‖ · ‖w‖. Se invece w = 0, entrambi i membri valgono 0 e non c'è niente da dimostrare. ∎

Alla lavagna la divisione per ‖w‖^{2} è fatta senza dire che serve w ≠ 0 (le dispense invece trattano a parte il caso w = 0). Le dispense usano il vettore v − (g(v, w)/g(w, w)) w: è lo stesso vettore della lavagna diviso per ‖w‖^{2}, quindi il conto è lo stesso.

**3. Disuguaglianza triangolare (alla lavagna).** Si sviluppa il quadrato:

‖v + w‖^{2} = g(v + w, v + w) = g(v, v) + 2g(v, w) + g(w, w) ≤ ‖v‖^{2} + 2‖v‖ · ‖w‖ + ‖w‖^{2} = (‖v‖ + ‖w‖)^{2}.

Il ≤ è Cauchy-Schwarz: g(v, w) ≤ |g(v, w)| ≤ ‖v‖ · ‖w‖. Poiché ‖v + w‖ e ‖v‖ + ‖w‖ sono entrambi ≥ 0, dalla disuguaglianza fra i quadrati segue ‖v + w‖ ≤ ‖v‖ + ‖w‖. ∎

## Un controllo con i numeri
**Esempio (aggiunto, controllato).** In ℝ² con il prodotto euclideo, siano v = (1, 2) e w = (3, −1).
- g(v, w) = 1 · 3 + 2 · (−1) = 1; ‖v‖ = √5, ‖w‖ = √10.
- Cauchy-Schwarz: |g(v, w)| = 1 ≤ √5 · √10 = √50 ≈ 7,07.
- Triangolare: v + w = (4, 1), ‖v + w‖ = √17 ≈ 4,12 ≤ √5 + √10 ≈ 5,40.

**Trabocchetto d'esame.** In generale ‖v + w‖ ≠ ‖v‖ + ‖w‖: la norma **non** è lineare (qui 4,12 contro 5,40). Vale l'uguaglianza per esempio quando w è un multiplo positivo di v, come per v e 2v. E ‖λv‖ = |λ| ‖v‖, non λ‖v‖: una lunghezza non è mai negativa.
