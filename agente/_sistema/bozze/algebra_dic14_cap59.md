# 59. Endomorfismi autoaggiunti e sottospazi invarianti

In tutto il capitolo V è uno spazio vettoriale reale con un prodotto scalare definito positivo, oppure uno spazio complesso con un prodotto hermitiano definito positivo (capitolo 58); il prodotto si scrive ⟨ , ⟩. Si introducono gli endomorfismi autoaggiunti, quelli di cui parla il teorema spettrale (capitolo 60), e i sottospazi invarianti, che servono per dimostrarlo.

## Endomorfismi autoaggiunti

**Definizione.** Un endomorfismo T : V → V è **autoaggiunto** se

⟨T(v), w⟩ = ⟨v, T(w)⟩   per ogni v, w ∈ V.

(In parole povere: si può «spostare» T da un lato all'altro del prodotto senza cambiare il risultato.)

La definizione ricorda quella di isometria (capitolo 47), dove si chiede ⟨T(v), T(w)⟩ = ⟨v, w⟩: lì T compare su entrambi i vettori, qui su uno solo, una volta a sinistra e una a destra. Sono due condizioni diverse.

Come per le isometrie, la definizione si traduce in una condizione sulla matrice, ma solo in una base **ortonormale**.

**Proposizione.** Sia B = {v₁, …, vₙ} una base **ortonormale** di V e A = [T]^{B}_{B}. Allora T è autoaggiunto se e solo se A è hermitiana (nel caso reale: simmetrica).

(In parole povere: in una base ortonormale «autoaggiunto» si legge sulla matrice: hermitiana nel caso complesso, simmetrica nel caso reale.)

~Dimostrazione.~ Per sesquilinearità (bilinearità nel caso reale) basta controllare la condizione sui vettori della base. Poiché B è ortonormale, [g]_{B} = Iₙ e ⟨v, w⟩ = ᵗ[v]_{B} · conj([w]_{B}) (capitolo 58). La colonna j-esima di A, che si scrive A^{j}, è [T(v_{j})]_{B}, e [v_{j}]_{B} = e_{j}. Quindi

⟨T(v_{i}), v_{j}⟩ = ᵗA^{i} e_{j} = A_{ji},
⟨v_{i}, T(v_{j})⟩ = ᵗe_{i} conj(A^{j}) = Ā_{ij}.

T è autoaggiunto se e solo se A_{ji} = Ā_{ij} per ogni i, j, cioè se A è hermitiana. Nel caso reale è identico, senza coniugi. ∎

La base canonica di ℝⁿ e di ℂⁿ è ortonormale per il prodotto euclideo, quindi:

**Corollario.** Sia A una matrice n × n. L_{A} : ℂⁿ → ℂⁿ è autoaggiunto rispetto al prodotto hermitiano euclideo se e solo se A è hermitiana. Se A è reale, L_{A} : ℝⁿ → ℝⁿ è autoaggiunto rispetto al prodotto scalare euclideo se e solo se A è **simmetrica**.

(In parole povere: per le matrici, «autoaggiunta» vuol dire semplicemente simmetrica, o hermitiana se ci sono numeri complessi.)

Per esempio con A = ( 2 1 ; 1 1 ) e il prodotto euclideo: A(x, y) = (2x + y, x + y), e ⟨A(x, y), (x′, y′)⟩ = 2xx′ + yx′ + xy′ + yy′. Poiché il prodotto reale è simmetrico, ⟨(x, y), A(x′, y′)⟩ = ⟨A(x′, y′), (x, y)⟩, che è la stessa espressione con i ruoli dei due vettori scambiati: 2x′x + y′x + x′y + y′y, uguale alla precedente.

Le matrici hermitiane (o simmetriche) hanno quindi due ruoli: rappresentano un **prodotto** hermitiano (o scalare) in una base qualsiasi (capitolo 58) e un **endomorfismo autoaggiunto** in una base ortonormale.

## La base deve essere ortonormale

**Esempio (dispensa e registrazione 2025).** Su ℝ² con il prodotto euclideo, L_{A} con A = ( 2 1 ; 1 1 ) è autoaggiunto (A simmetrica nella base canonica). Si cambia base con la formula [T]^{B}_{B} = M⁻¹ A M, dove M ha per colonne i vettori della base (capitolo 26).

- Base **ortonormale** B = {(0, 1), (−1, 0)}: M = ( 0 −1 ; 1 0 ), M⁻¹ = ( 0 1 ; −1 0 ) e

( 0 1 ; −1 0 )( 2 1 ; 1 1 )( 0 −1 ; 1 0 ) = ( 1 −1 ; −1 2 ),

ancora simmetrica, come vuole la proposizione.

- Base **non ortonormale** B′ = {(−1, 1), (1, 0)} (infatti ⟨(−1, 1), (1, 0)⟩ = −1 ≠ 0): M = ( −1 1 ; 1 0 ), M⁻¹ = ( 0 1 ; 1 1 ) e

( 0 1 ; 1 1 )( 2 1 ; 1 1 )( −1 1 ; 1 0 ) = ( 0 1 ; −1 3 ),

che **non** è simmetrica, anche se l'endomorfismo è sempre lo stesso.

Trappola d'esame: per decidere se T è autoaggiunto guardando la matrice, la base deve essere ortonormale (registrazione 2025: «la condizione che B sia ortonormale è essenziale»). In una base non ortonormale la matrice non permette di decidere.

## Sottospazi invarianti

**Definizione.** Sia T : V → V un endomorfismo. Un sottospazio U ⊆ V è **T-invariante** se T(U) ⊆ U, cioè T(u) ∈ U per ogni u ∈ U.

(In parole povere: T non fa «uscire» nessun vettore da U; ristretto a U, T resta un endomorfismo di U.)

**Esempio (registrazione 2025).** T : ℝ² → ℝ², T(x, y) = (x + y, y). Il quadrato di lati e₁, e₂ diventa un parallelogramma inclinato: T(1, 0) = (1, 0), T(0, 1) = (1, 1), T(0, ½) = (½, ½).
- U = Span(e₁) è T-invariante: T(a, 0) = (a, 0) ∈ U.
- Span(e₂) non lo è: T(0, 1) = (1, 1) ∉ Span(e₂).

**Esempio (registrazione 2025).** Se v è un autovettore di T, con T(v) = λv, allora U = Span(v) è T-invariante: per ogni av ∈ U si ha T(av) = aT(v) = (aλ)v ∈ U. Vale anche il viceversa: se Span(v) è invariante, T(v) ∈ Span(v), cioè T(v) = λv per qualche λ. Quindi le rette invarianti sono esattamente quelle generate da autovettori.

**Proposizione.** Sia T : V → V **autoaggiunto** e U ⊆ V un sottospazio T-invariante. Allora anche U^{⊥} è T-invariante.

(In parole povere: per un endomorfismo autoaggiunto, se un sottospazio «resta in sé», resta in sé anche tutto ciò che gli è perpendicolare.)

~Dimostrazione.~ Sia v ∈ U^{⊥}; bisogna mostrare che T(v) ∈ U^{⊥}, cioè ⟨T(v), u⟩ = 0 per ogni u ∈ U. Per ogni u ∈ U:

⟨T(v), u⟩ = ⟨v, T(u)⟩ = 0,

dove il primo passaggio usa che T è autoaggiunto e il secondo che T(u) ∈ U (U è invariante) e v ∈ U^{⊥}. ∎

L'ipotesi «autoaggiunto» serve: nel primo esempio T ha matrice ( 1 1 ; 0 1 ), non simmetrica, e infatti U = Span(e₁) è invariante ma U^{⊥} = Span(e₂) no.

Questa proposizione, applicata a U = Span(v) con v autovettore, è il passo chiave dell'induzione nella dimostrazione del teorema spettrale (capitolo 60): si trova un autovettore, poi si ripete il ragionamento dentro U^{⊥}, che ha una dimensione in meno.
