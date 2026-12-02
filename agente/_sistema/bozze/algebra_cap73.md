# 73. Il Complemento Ortogonale
## Tutti i vettori perpendicolari a un sottospazio
Nel cap. 72 si è visto quando due sottospazi sono ortogonali. Ora si fissa un sottospazio e si raccolgono **tutti** i vettori perpendicolari a esso. Come prima, V è uno spazio vettoriale reale con un prodotto scalare g.

Il docente parte da due casi in ℝ³, disegnati alla lavagna (registrazione 2025): dato un piano, si vorrebbe la retta perpendicolare a esso; data una retta, il piano perpendicolare. La risposta, suggerita in aula, è definire U_{2} come l'insieme di **tutti** i vettori perpendicolari a tutti i vettori di U_{1}: è il complemento ortogonale di U_{1}, che si indica con U_{1}^{⊥}.

**Definizione (Def. 21.3).** Sia U ≤ V un sottospazio. Il **complemento ortogonale** di U è

U^{⊥} = { v ∈ V | g(v, u) = 0 per ogni u ∈ U }.

(In parole povere: U^{⊥} è l'insieme di tutti i vettori che sono perpendicolari a ogni vettore di U. Se U è il pavimento, U^{⊥} è la retta verticale; se U è una retta nel piano, U^{⊥} è la retta perpendicolare che passa per l'origine.)

Si legge "U ortogonale" o "U perp". Alla lavagna (registrazione 2025) il sottospazio si chiama U_{1}; le dispense lo chiamano W.

## U^{⊥} è un sottospazio
**Proposizione (Prop. 21.4).** U^{⊥} è un sottospazio vettoriale di V.

(In parole povere: sommando due vettori perpendicolari a U, o allungandone uno, si resta perpendicolari a U.)

(Nelle dispense, non alla lavagna.) **Dimostrazione.** Si controllano le tre condizioni dei sottospazi (cap. 20), usando la bilinearità di g.
1. 0 ∈ U^{⊥}, perché g(0, u) = 0 per ogni u.
2. Se v, v′ ∈ U^{⊥}, per ogni u ∈ U si ha g(v + v′, u) = g(v, u) + g(v′, u) = 0 + 0 = 0, quindi v + v′ ∈ U^{⊥}.
3. Se v ∈ U^{⊥} e λ ∈ ℝ, per ogni u ∈ U si ha g(λv, u) = λ g(v, u) = 0, quindi λv ∈ U^{⊥}. ∎

Questa proposizione non usa che g sia definito positivo. Serve invece per il fatto seguente, che tornerà utile nel cap. 74.

**Osservazione (dalle dispense, Teorema 21.8).** Se g è definito positivo, allora U ∩ U^{⊥} = {0}. Infatti un vettore v che sta in entrambi è ortogonale a se stesso: g(v, v) = 0, e per un prodotto scalare definito positivo questo succede solo per v = 0.

## Il complemento di una retta nel piano
**Esempio (alla lavagna, registrazione 2025; Esempio 21.1 delle dispense).** Siano V = ℝ² con il prodotto euclideo e U = Span( (a, b) ), con (a, b) ≠ (0, 0). Si vuole U^{⊥}.

I vettori di U sono i multipli λ(a, b). Quindi (x, y) ∈ U^{⊥} se e solo se, per ogni λ ∈ ℝ,

0 = g( (x, y), λ(a, b) ) = λax + λby = λ(ax + by).

Prendendo λ = 1 si ottiene ax + by = 0; viceversa, se ax + by = 0, allora λ(ax + by) = 0 per ogni λ. Dunque

(x, y) ∈ U^{⊥}   ⟺   ax + by = 0.

Basta quindi controllare l'ortogonalità con il **solo generatore** (a, b), non con tutti i suoi multipli. Ora si risolve l'equazione.
- **Se a ≠ 0** (come alla lavagna): x = −(b/a) y, quindi U^{⊥} = { (−(b/a) y, y) | y ∈ ℝ }. Con il cambio di parametro y = at (lecito perché a ≠ 0, e t percorre tutto ℝ quando y lo fa) si ottiene (−bt, at), cioè U^{⊥} = { (−bt, at) | t ∈ ℝ } = Span( (−b, a) ).
- **Se a = 0**: allora b ≠ 0, l'equazione è by = 0, cioè y = 0, e U^{⊥} è l'asse x, che è di nuovo Span( (−b, a) ) = Span( (−b, 0) ).

In ogni caso

U^{⊥} = Span( (−b, a) ).

**Correzione alla lavagna.** Alla lavagna si divide per a (x = −(b/a) y) senza scrivere l'ipotesi a ≠ 0. Il risultato finale Span( (−b, a) ) è giusto per ogni (a, b) ≠ (0, 0), ma il caso a = 0 (quando U è l'asse y) va trattato a parte, come sopra.

Alla lavagna (registrazione 2025) c'è anche il disegno: la retta U con il vettore (a, b) e la retta U^{⊥} con il vettore (−b, a). I due triangoli rettangoli di cateti a, b e b, a sono uguali e ruotati di un angolo retto: (−b, a) è (a, b) ruotato di 90° in senso antiorario. Il docente ripete, rispondendo a una domanda in aula, che il vettore (−b, a) genera proprio la retta perpendicolare (registrazione 2025; l'audio di questo scambio è poco chiaro).

**Esempio (aggiunto, controllato).** Per U = Span( (2, 1) ), U^{⊥} = { (x, y) | 2x + y = 0 } = Span( (−1, 2) ). Controllo: (2, 1) • (−1, 2) = −2 + 2 = 0.

![U = Span(2, 1) e il suo complemento ortogonale U^{⊥} = Span(−1, 2) in ℝ² con il prodotto euclideo.](figure/alg/complemento_r2.png|9)

## Come si calcola in generale
**Metodo (aggiunto; l'esempio è controllato).** L'esempio precedente mostra il trucco che funziona sempre: se U = Span(u_{1}, …, u_{k}), per la bilinearità

v ∈ U^{⊥}   ⟺   g(v, u_{1}) = 0, …, g(v, u_{k}) = 0.

Con il prodotto euclideo di ℝⁿ sono k equazioni lineari omogenee nelle coordinate di v: si mettono i generatori u_{1}, …, u_{k} come **righe** di una matrice e si risolve il sistema omogeneo (cap. 41). Per esempio, in ℝ³ con U = Span( (1, 1, 0), (0, 1, 1) ):

x + y = 0,   y + z = 0   ⟹   y = −x,  z = x   ⟹   U^{⊥} = Span( (1, −1, 1) ).

Controllo: (1, −1, 1) • (1, 1, 0) = 0 e (1, −1, 1) • (0, 1, 1) = 0. Qui U è un piano e U^{⊥} una retta: dim U + dim U^{⊥} = 2 + 1 = 3 = dim ℝ³. Non è un caso: lo dice il teorema di decomposizione ortogonale del cap. 74. Lo stesso piano U torna nell'esempio finale del cap. 75.

**Trabocchetto d'esame (aggiunto).** U^{⊥} non è "il resto" di V, cioè non è il complementare insiemistico V ∖ U: è un sottospazio, quindi contiene sempre 0, e in ℝ² il complemento di una retta è un'altra retta, non tutto il piano meno la retta.
