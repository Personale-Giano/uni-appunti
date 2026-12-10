# 47. Isometrie e matrici ortogonali

## Che cos'è un'isometria

**Definizione.** Siano V e W due spazi vettoriali reali, ciascuno con un prodotto scalare (g su V e g′ su W). Un'**isometria** è un isomorfismo T : V → W che preserva il prodotto scalare:

g′(T(v), T(w)) = g(v, w)   per ogni v, w ∈ V.

(In parole povere: è una trasformazione che si può invertire e che, se i prodotti scalari sono definiti positivi, non cambia né le lunghezze né gli angoli: sposta i vettori «rigidamente», come una rotazione o uno specchio.)

(Precisazione.) La dispensa chiede che T sia un isomorfismo; alla lavagna (registrazione 2025) si diceva solo «mappa lineare» con la stessa uguaglianza. Con g definito positivo su V una mappa così è comunque iniettiva (da T(v) = 0 segue g(v, v) = g′(0, 0) = 0, quindi v = 0), ma può non essere suriettiva se dim W > dim V: per l'esame si usa la definizione con l'isomorfismo.

Non serve controllare la condizione per tutti i vettori: basta una base.

**Proposizione.** Sia T : V → W un isomorfismo e B = {v₁, …, vₙ} una base di V. Allora T è un'isometria se e solo se

g′(T(vᵢ), T(vⱼ)) = g(vᵢ, vⱼ)   per ogni i, j.

(In parole povere: per sapere se una trasformazione è rigida basta guardare dove manda i vettori di una base e controllare i loro prodotti scalari a coppie.)

~Dimostrazione.~ «Solo se» è la definizione. Viceversa, due vettori sono v = Σ aᵢvᵢ e w = Σ bⱼvⱼ. Per la linearità di T e la bilinearità di g′ e g, g′(T(v), T(w)) = Σ aᵢbⱼ g′(T(vᵢ), T(vⱼ)) = Σ aᵢbⱼ g(vᵢ, vⱼ) = g(v, w). ∎

Quando i prodotti sono definiti positivi, essere isometria è equivalente a conservare le lunghezze, o le distanze.

**Proposizione.** Sia T : V → W un isomorfismo fra spazi con prodotto scalare definito positivo. Sono equivalenti:

- T è un'isometria;
- T preserva la norma: ‖T(v)‖ = ‖v‖ per ogni v;
- T preserva la distanza: d(T(v), T(w)) = d(v, w) per ogni v, w.

(In parole povere: «non cambia il prodotto scalare», «non cambia le lunghezze» e «non cambia le distanze» sono tre modi di dire la stessa cosa.)

~Dimostrazione~ (la dispensa non la dà). (1) ⟹ (2): ‖T(v)‖² = g′(T(v), T(v)) = g(v, v) = ‖v‖². (2) ⟹ (1): vale ‖v + w‖² = ‖v‖² + 2g(v, w) + ‖w‖², quindi g(v, w) = ( ‖v + w‖² − ‖v‖² − ‖w‖² ) / 2, e la stessa formula vale in W per T(v), T(w); poiché T(v + w) = T(v) + T(w) e T conserva le norme, i due membri coincidono. (2) ⟺ (3): d(T(v), T(w)) = ‖T(v) − T(w)‖ = ‖T(v − w)‖, che è ‖v − w‖ = d(v, w) se e solo se T conserva le norme. ∎

## La condizione sulle matrici

Siano g e g′ prodotti scalari su V e V′, con basi B e B′, T : V → V′ un isomorfismo e

S = [g]_{B},  S′ = [g′]_{B′},  A = [T]^{B}_{B′}.

**Proposizione.** T è un'isometria se e solo se

ᵗA S′ A = S.

(In parole povere: il prodotto scalare di arrivo, «letto» attraverso A, deve ridare quello di partenza.)

~Dimostrazione.~ Per la proposizione sulla base basta controllare i vettori della base B. La colonna i di A è Aⁱ = [T(vᵢ)]_{B′}, quindi

(ᵗA S′ A)_{ij} = ᵗ(Aⁱ) S′ Aʲ = g′(T(vᵢ), T(vⱼ)),

mentre S_{ij} = g(vᵢ, vⱼ). Le due matrici hanno le stesse entrate se e solo se vale la condizione di isometria sulla base. ∎

(Registrazione 2025: nel caso di ℝⁿ con le sue basi canoniche e i prodotti g_{S}, g_{S′}, si arriva allo stesso conto: g_{S′}(Ae_{i}, Ae_{j}) = ᵗe_{i} (ᵗA S′ A) e_{j} = (ᵗA S′ A)_{ij}, da confrontare con S_{ij}.)

Questo mostra anche perché la formula è quella del cambio di base dei prodotti scalari (capitolo 39): un'isometria è un cambio di base che porta una matrice S nell'altra.

**Esempio.** Su ℝ² sia S = ( 2 1 ; 1 2 ), con g_{S} definito positivo: q(x₁, x₂) = 2x₁² + 2x₁x₂ + 2x₂² = x₁² + x₂² + (x₁ + x₂)² > 0 per x ≠ 0 (capitolo 40). La matrice A = ( √2  1/√2 ; 0  √6/2 ) soddisfa ᵗA A = S: le colonne (√2, 0) e (1/√2, √6/2) hanno prodotti scalari 2, 1 e 1/2 + 3/2 = 2. Quindi L_{A} è un'isometria da (ℝ², g_{S}) a ℝ² con il prodotto euclideo (S′ = I₂): vista con gli occhi di g_{S} la base canonica non è ortonormale (g_{S}(e₁, e₂) = 1). L_{A} porta e₁, e₂ in due vettori con gli stessi prodotti euclidei (2, 1, 2) che e₁, e₂ hanno per g_{S}; è invece A^{−1} a portare la base canonica in una base ortonormale per g_{S}.

## Matrici ortogonali

Il caso che interessa è ℝⁿ con il prodotto euclideo da entrambe le parti: S = S′ = Iₙ. Per A ∈ M(n), L_{A} : ℝⁿ → ℝⁿ è un'isometria se e solo se ᵗA A = Iₙ.

**Definizione.** Una matrice A ∈ M(n) a coefficienti reali è **ortogonale** se ᵗA A = Iₙ.

(In parole povere: una matrice ortogonale è una matrice la cui trasposta fa da inversa.)

Quindi **L_{A} è un'isometria di ℝⁿ se e solo se A è ortogonale**. Ricordando che per matrici quadrate una sola delle due uguaglianze basta (capitolo 15), A è ortogonale se e solo se A^{−1} = ᵗA. Inoltre (det A)² = det(ᵗA A) = 1, quindi det A = ±1 (Binet, capitolo 15): è il motivo per cui rotazioni e riflessioni del capitolo 46 hanno determinante +1 e −1.

**Proposizione.** Sia A ∈ M(n) con colonne A¹, …, Aⁿ. A è ortogonale se e solo se A¹, …, Aⁿ sono una **base ortonormale** di ℝⁿ (rispetto al prodotto euclideo).

(In parole povere: le colonne devono essere lunghe 1 e a due a due perpendicolari.)

~Dimostrazione.~ La riga i di ᵗA è ᵗ(Aⁱ), quindi l'entrata (i, j) di ᵗA A è il prodotto scalare Aⁱ • Aʲ. Allora

ᵗA A = Iₙ   ⟺   Aⁱ • Aⁱ = 1 per ogni i (colonne unitarie)  e  Aⁱ • Aʲ = 0 per i ≠ j (colonne ortogonali). ∎

**Esempi.**
- A = ( 3/5  −4/5 ; 4/5  3/5 ) è ortogonale: le colonne (3/5, 4/5) e (−4/5, 3/5) hanno lunghezza 1 e prodotto scalare −12/25 + 12/25 = 0. Ha determinante 1 ed è Rot_{ϑ} con cos ϑ = 3/5, sin ϑ = 4/5.
- A = ( 1 1 ; 0 1 ) non lo è: la seconda colonna (1, 1) ha lunghezza √2 e non è perpendicolare alla prima ((1, 0) • (1, 1) = 1).
- Le matrici con colonne ortogonali ma non unitarie, come ( 1 1 ; 1 −1 ), non sono ortogonali: si dovrebbero dividere le colonne per √2.

Trappola d'esame: «matrice ortogonale» richiede colonne **ortonormali**, non solo ortogonali; e il prodotto scalare è quello euclideo. Con un altro prodotto la condizione è ᵗA S′ A = S.

## Le isometrie del piano

Con la classificazione delle matrici 2 × 2 ortogonali si trovano tutte le isometrie di ℝ².

**Proposizione.** Le matrici ortogonali 2 × 2 sono esattamente Rot_{ϑ} = ( cos ϑ  −sin ϑ ; sin ϑ  cos ϑ ) e Rif_{ϑ} = ( cos ϑ  sin ϑ ; sin ϑ  −cos ϑ ), al variare di ϑ ∈ [0, 2π).

(In parole povere: nel piano le matrici con colonne ortonormali sono solo di due tipi, e sono quelle del capitolo 46.)

~Dimostrazione.~ Se A = ( A¹ | A² ) è ortogonale, A¹ e A² sono una base ortonormale. Il vettore A¹ è unitario, quindi sta sulla circonferenza unitaria e si scrive A¹ = (cos ϑ, sin ϑ) per un ϑ. Il vettore A² deve essere ortogonale ad A¹, cioè nella retta (A¹)^{⊥} = Span( (−sin ϑ, cos ϑ) ) (capitolo 43): A² = λ(−sin ϑ, cos ϑ). Poiché ‖A²‖ = |λ| · 1 = 1, si ha λ = 1 oppure λ = −1.

- Se λ = 1: A = ( cos ϑ  −sin ϑ ; sin ϑ  cos ϑ ) = Rot_{ϑ}.
- Se λ = −1: A = ( cos ϑ  sin ϑ ; sin ϑ  −cos ϑ ) = Rif_{ϑ}.

Viceversa Rot_{ϑ} e Rif_{ϑ} hanno colonne ortonormali, quindi sono ortogonali. ∎

**Corollario.** Le isometrie di ℝ² sono le rotazioni e le riflessioni.

(In parole povere: nel piano, un movimento rigido che fissa l'origine è una rotazione intorno all'origine oppure uno specchio rispetto a una retta per l'origine.)

Si distinguono dal determinante: +1 rotazione, −1 riflessione. Esempio: ( 3/5 4/5 ; 4/5 −3/5 ) ha determinante −9/25 − 16/25 = −1 ed è la riflessione Rif_{ϑ} con cos ϑ = 3/5, sin ϑ = 4/5 (rispetto alla retta a ϑ/2 dall'asse x).

## Le isometrie di ℝ³

In dimensione 3 vale un risultato analogo, che la dispensa enuncia senza dimostrazione.

**Teorema.** Ogni isometria di ℝ³ è una **rotazione** o una **antirotazione**. Una antirotazione T è la composizione di una rotazione intorno a un asse r e della riflessione rispetto al piano U = r^{⊥}.

(In parole povere: o si gira lo spazio attorno a una retta, oppure si gira e poi si specchia rispetto al piano perpendicolare all'asse.)

Se l'asse è l'asse z e l'angolo è ϑ, la rotazione ha matrice ( Rot_{ϑ}  0 ; 0  1 ) (blocco 2 × 2 e un 1 in fondo), la riflessione rispetto al piano z = 0 è diag(1, 1, −1) e la antirotazione ha la matrice a blocchi ( Rot_{ϑ}  0 ; 0  −1 ). Per ϑ = 0 la antirotazione è la sola riflessione rispetto a un piano; per ϑ = π è −I₃: (x, y, z) ↦ (−x, −y, −z) (rotazione di π intorno all'asse z, diag(−1, −1, 1), seguita dalla riflessione diag(1, 1, −1)).

(Precisazione, registrazione 2025.) Alla lavagna l'elenco delle isometrie di ℝ³ è dato come «rotazioni» e «riflessioni»: è incompleto, perché −I₃ non è né una rotazione (non fissa nessun vettore non nullo) né una riflessione rispetto a un piano. L'elenco giusto è quello della dispensa, con le antirotazioni.
