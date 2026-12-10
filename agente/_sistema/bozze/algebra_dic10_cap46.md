# 46. Rotazioni e riflessioni del piano

Da qui in poi ℝⁿ ha sempre il prodotto scalare euclideo. Si studiano solo trasformazioni lineari del piano, che fissano l'origine (le isometrie lineari, definite nel capitolo 47). Il piano ℝ² ha la base canonica {e₁, e₂}.

## Le rotazioni

**Definizione.** La **rotazione di angolo ϑ** è la trasformazione Rot_{ϑ} = L_{A} : ℝ² → ℝ² che ruota ogni vettore di ϑ in senso antiorario intorno all'origine; la sua matrice è

A = Rot_{ϑ} = ( cos ϑ  −sin ϑ ; sin ϑ  cos ϑ ).

(In parole povere: ruotare tutto il piano di un angolo ϑ attorno all'origine, e la matrice dice dove vanno a finire i due vettori della base.)

Perché la matrice è questa. La matrice di una trasformazione lineare nella base canonica ha per colonne le immagini di e₁ ed e₂ (capitolo 22). Ruotando di ϑ, e₁ = (1, 0) va in (cos ϑ, sin ϑ) (è un punto della circonferenza unitaria a distanza angolare ϑ) ed e₂, che è e₁ ruotato di 90°, va nel vettore a distanza angolare ϑ + 90°, cioè (−sin ϑ, cos ϑ). Quindi

Rot_{ϑ} = ( Rot_{ϑ} e₁ | Rot_{ϑ} e₂ ) = ( cos ϑ  −sin ϑ ; sin ϑ  cos ϑ ).

![La rotazione Rot_{ϑ} manda e₁ in (cos ϑ, sin ϑ) ed e₂ in (−sin ϑ, cos ϑ); a destra la riflessione di un vettore v rispetto a una retta r che forma l'angolo ϑ/2 con l'asse x.](figure/alg/rotazione_riflessione.png|15)

Osservazione: det Rot_{ϑ} = cos² ϑ + sin² ϑ = 1, per ogni ϑ.

**Esempio.** Per ϑ = π/2 la matrice è ( 0 −1 ; 1 0 ) e manda (1, 2) in (−2, 1): ruota di un angolo retto. Per ϑ = π/3 è ( 1/2  −√3/2 ; √3/2  1/2 ).

## Le riflessioni

Si fissa un angolo ϑ e la retta vettoriale r che forma l'angolo ϑ/2 con l'asse x.

**Definizione.** La **riflessione (ortogonale)** rispetto alla retta r è la trasformazione Rif_{ϑ} = L_{A} : ℝ² → ℝ² che manda ogni vettore nel suo simmetrico rispetto a r; la sua matrice è

A = Rif_{ϑ} = ( cos ϑ  sin ϑ ; sin ϑ  −cos ϑ ).

(In parole povere: è lo «specchio» disposto lungo la retta r: i punti di r restano dove sono, gli altri finiscono dalla parte opposta alla stessa distanza.)

Attenzione all'angolo: la retta r forma l'angolo ϑ/2, non ϑ, con l'asse x; il ϑ che compare nella matrice è il doppio.

## Da dove viene la matrice della riflessione

Registrazione 2025. Si riconduce il caso generale al caso più facile, quello in cui lo specchio è l'asse x.

1. Si ruota il piano di −ϑ/2: la retta r va sull'asse x.
2. Si riflette rispetto all'asse x: Rif₀(x, y) = (x, −y), quindi Rif₀ e₁ = e₁, Rif₀ e₂ = −e₂ e la matrice è ( 1 0 ; 0 −1 ).
3. Si ruota di ϑ/2, riportando r al suo posto.

In formula Rif_{ϑ} = Rot_{ϑ/2} ∘ Rif₀ ∘ Rot_{−ϑ/2}, e le matrici si moltiplicano nello stesso ordine (capitolo 25). Con α = ϑ/2:

- Rot_{α} · ( 1 0 ; 0 −1 ) = ( cos α  sin α ; sin α  −cos α );
- moltiplicando per Rot_{−α} = ( cos α  sin α ; −sin α  cos α ) si ottiene ( cos² α − sin² α   2 sin α cos α ; 2 sin α cos α   sin² α − cos² α ) = ( cos ϑ  sin ϑ ; sin ϑ  −cos ϑ ),

con le formule di duplicazione cos 2α = cos² α − sin² α e sin 2α = 2 sin α cos α.

**Proposizione.** La matrice Rif_{ϑ} ha determinante −cos² ϑ − sin² ϑ = −1 e fissa tutti i vettori di r, mentre cambia segno ai vettori della retta s ortogonale a r.

(In parole povere: lo specchio lascia fermi i punti della retta r e rovescia quelli della perpendicolare.)

Si può leggere anche così: sia v₁ ∈ r e v₂ ∈ s. Rispetto alla base B = {v₁, v₂} si ha Rif_{ϑ}(v₁) = v₁ e Rif_{ϑ}(v₂) = −v₂, quindi la matrice della riflessione nella base B è ( 1 0 ; 0 −1 ): è la stessa riflessione, scritta nella base «giusta» (capitolo 26). Per esempio v₁ = (cos(ϑ/2), sin(ϑ/2)) e v₂ = (−sin(ϑ/2), cos(ϑ/2)).

**Esempio.** Per ϑ = π/2 la retta r forma 45° con l'asse x (è la retta y = x) e Rif_{π/2} = ( 0 1 ; 1 0 ): scambia le due coordinate, (x, y) ↦ (y, x). Per ϑ = π/3 la retta r è a 30° e Rif_{π/3} = ( 1/2  √3/2 ; √3/2  −1/2 ): manda e₁ in (1/2, √3/2), il vettore a 60°, che è proprio il simmetrico dell'asse x rispetto alla retta a 30°.

## Rotazioni e riflessioni a confronto

- Entrambe hanno matrici con le colonne di lunghezza 1 e perpendicolari fra loro: lo si verifica subito per Rot_{ϑ} e per Rif_{ϑ}, e si vedrà nel capitolo 47 che questo significa conservare lunghezze e prodotti scalari.
- Il determinante le distingue: +1 per le rotazioni, −1 per le riflessioni.
- Una riflessione è uguale alla sua trasposta e fatta due volte non cambia niente: Rif_{ϑ}² = I₂ (specchiarsi due volte riporta al punto di partenza). Una rotazione in generale non è uguale alla sua trasposta: ᵗRot_{ϑ} = Rot_{−ϑ}.

Trappola d'esame: Rot_{ϑ} e Rif_{ϑ} hanno matrici quasi uguali (cambiano solo due segni nella seconda colonna) ma sono trasformazioni diverse: la prima (se ϑ ≠ 0) fissa solo l'origine, la seconda fissa un'intera retta. Si riconoscono dal determinante, +1 e −1.
