# Algebra lineare, Lezione 25: Il Teorema Spettrale I (lavagne dalla registrazione Webex del 2025, prof. Radeschi)

Fonte: video della registrazione Webex del 3 dic 2025 linkata su Moodle per L25, file `audio/algebra_L25_2025.mp4` (96 min 47 s, 1920×1080). Il video comincia con lo schermo nero (00:00); a 00:20 il titolo e il «Prev» sono già scritti nel pannello in alto a sinistra. Finisce a 96:47 subito dopo il quadratino di fine dimostrazione della Prop. «U T-invariante ⟹ U⊥ T-invariante», senza saluti visibili (a 96:45 il docente è davanti alla lavagna).
**La pausa è tagliata dal video**: nel fotogramma di 51:42 il docente ha il maglione scuro e in alto a destra c'è ancora il pannello «D'altra parte, dato g …»; in quello di 51:44 ha una maglietta blu e i due pannelli di destra sono vuoti. Fotogrammi ogni 2 s da 51:40 a 52:00 per localizzare il taglio.
**Trascrizione audio:** `trascrizioni/algebra_L25_2025.txt`, non disponibile quando le lavagne sono state lette (14 dic 2026); le note [a voce] sono state aggiunte il 20 dic 2026, raccolte in fondo al file.
Fotogrammi estratti ogni 20 s (**291**, da 00:00 a 96:40), in una cartella temporanea. **Sono stati letti tutti i 291 fotogrammi**, in 73 tavole di 4 fotogrammi consecutivi ridotti a 960×540 (l'ultima, 96:00 – 96:40, con 3), controllando per ogni pannello l'ultimo stato prima di cancellazioni e scorrimenti. Ritagli ingranditi a piena risoluzione per le scritte piccole ai fotogrammi (mm:ss) 02:20, 06:20 (due), 10:20, 18:20, 25:00, 30:40, 37:00, 40:40 (due), 45:00, 48:00, 49:00, 55:20, 58:00, 60:00, 61:00, 69:40, 70:00, 75:00, 76:00, 82:00, 90:20 e 96:40; fotogrammi aggiuntivi ogni 2 s da 51:40 a 52:00 (pausa) e a 96:45 (ultimo stato). **Inquadratura** larga e fissa per tutta la lezione (4 pannelli interi); il proiettore appeso copre sempre l'angolo in alto a destra del pannello in alto a sinistra (lì cadono la fine del titolo e la colonna «PRODOTTI SCALARI» del Prev, lette quando il pannello è stato fatto scorrere in basso).

Convenzioni (come per L19 – L24):
- I tempi senza altra indicazione sono quelli dei fotogrammi (mm:ss).
- **[a voce]**: detto e non scritto; sono nella sezione in fondo.
- **[verifica]** indica un controllo fatto a posteriori con SymPy, non presente in lezione.
- «( a b ; c d )» indica la matrice con righe (a b) e (c d), «( a ; b )» il vettore colonna. Il coniugato è scritto con la sopralineatura alla lavagna: qui z̄ per i singoli simboli e conj(…) per le espressioni lunghe. ᵗv è il trasposto.
- Il prodotto hermitiano alla lavagna è **g(v, w)** (come i prodotti scalari in L21 – L23); il prodotto hermitiano euclideo è scritto **⟨u, v⟩**. Le basi ortonormali sono abbreviate «ON» o «B on».
- La lavagna ha quattro pannelli (alto/basso, sinistra/destra) che scorrono in su e in giù; il pannello del «Prev» (tabella delle corrispondenze) viene aggiornato più volte durante la lezione.
- Disegni descritti a parole.

## Titolo e «Prev»: tabella delle corrispondenze (00:20 – 03:40; aggiornata a 46:00, 50:00, 68:40, 72:40)
(pannello in alto a sinistra, già scritto a 00:20; da 01:00 a 01:40 il docente lo commenta indicandolo, a ≈ 03:20 – 03:40 aggiunge la colonna «PRODOTTI SCALARI» a destra)
**LEZIONE −1: TEOREMA SPETTRALE, I**   (così alla lavagna: «−1» al posto del numero, leggibile in tutti i ritagli; la fine «, I» si vede solo quando il pannello è in basso, es. 06:20)
**Prev: CORRISPONDENZE**
[ENDOMORFISMI] ⟷ [MATRICI QUADRATE]  |  [MATRICI SIMMETRICHE] ⟷ [PRODOTTI SCALARI]
(T: V → V) ⟶ [T]^B_B  |  S ∈ S(n) ⟶ (g_S: ℝⁿ × ℝⁿ → ℝ)
(L_A: 𝕂ⁿ → 𝕂ⁿ) ⟵ A ∈ M(n, 𝕂)  |  [g]_B ⟵ (g: V × V → ℝ)
(una linea verticale separa le due metà; i quattro titoli sono riquadrati)

Aggiunte successive, nella parte bassa dello stesso pannello (stato finale a 96:45):
[ENDOMORFISMI AUTOAGGIUNTI] ⟷ [MATRICI HERMITIANE]  ⟷  [PRODOTTI HERMITIANI]
T ——(B on.)——⟶ [T]^B_B  |  H ∈ M(n, ℂ) ⟶ g_H: ℂⁿ × ℂⁿ → ℂ
L_H: ℂⁿ → ℂⁿ ⟵ H  |  [g]_B ⟵ g
(46:00 – 46:40: riquadro MATRICI HERMITIANE, H ⟶ g_H e riquadro PRODOTTI HERMITIANI; 50:00 – 50:20: [g]_B ⟵ g; 68:40 – 69:40: riquadro ENDOMORFISMI AUTOAGGIUNTI con la freccia doppia e T —B on.→ [T]^B_B; 72:40 – 73:00: L_H: ℂⁿ → ℂⁿ ⟵ H)

## Prodotti hermitiani: definizione (02:00 – 06:20)
(pannello in basso a sinistra, poi fatto scorrere in alto a ≈ 03:40; scritto a 02:00 – 05:00)
**PRODOTTI HERMITIANI**
𝕂 = ℝ, ℂ,  V sp. vettoriale su 𝕂
**Def.** un prodotto Hermitiano su V è g: V × V → 𝕂, (v, w) ↦ g(v, w), t.c.
① g(v₁ + v₂, w) = g(v₁, w) + g(v₂, w)   ∀ v₁, v₂, w ∈ V
② g(λv, w) = λ g(v, w)   ∀ v, w ∈ V, λ ∈ 𝕂
③ g(w, v) = conj( g(v, w) )
(i numeri sono cerchiati; a 05:00 – 06:00 il docente indica la sopralineatura della ③)

[verifica] Coincide con la Def. 25.1 della dispensa (lineare a sinistra, coniugio in ③), con la stessa convenzione «lineare nella prima variabile».

## Osservazioni: sesquilinearità e g(v, v) reale (06:20 – 17:40)
(pannello in basso a destra, poi in alto a ≈ 09:20; scritto a 06:20 – 12:00)
**Oss.** ① Se 𝕂 = ℝ   prodotto Hermitiano = prodotto scalare
② PROPRIETÀ 1 & 3 ⟹ g(v, w₁ + w₂) = g(v, w₁) + g(v, w₂)
③ PROPRIETÀ 2 & 3 ⟹
 g(v, λw) =⁽³⁾ conj( g(λw, v) ) =⁽²⁾ conj( λ · g(w, v) ) = λ̄ conj( g(w, v) )
       = λ̄ · g(v, w)
(gli indici ③ e ② sopra i segni di uguale; «g(v, λw)» e «= λ̄ · g(v, w)» sono riquadrati; scritto a 08:20 – 10:20)
Il prodotto Hermitiano è **SESQUILINEARE** (sottolineato; sotto, piccolo: «1 e ½»; scritto a 11:40 – 12:00)

(pannello in basso a destra, scritto a 13:20 – 17:40; a ≈ 16:00 fatto scorrere in alto)
④ ∀ v ∈ V
 g(v, v) = conj( g(v, v) ) ⟹ g(v, v) **REALE** (sottolineato)
**Def.** PROD HERMITIANO g è **DEFINITO POSITIVO** se g(v, v) > 0 ∀ v ∈ V, v ≠ 0.
↳ In questo caso possiamo definire • la NORMA di v come ‖v‖ = √g(v, v)
                 • la distanza tra v, w come d(v, w) = ‖v − w‖
(a 17:40 – 18:00 il pannello della definizione di prodotto hermitiano, in alto a sinistra, viene cancellato e al suo posto torna il «Prev»)

[verifica] Con x, y ∈ ℂ² simbolici e λ ∈ ℂ: g(x, λy) − λ̄ g(x, y) = 0 ✓ e g(y, x) − conj(g(x, y)) = 0 ✓ per il prodotto euclideo; la ④ segue da ③ con w = v ✓.

## Esempio: il prodotto hermitiano euclideo su ℂⁿ (18:00 – 40:00)
(pannello in basso a sinistra, poi fatto scorrere in alto a ≈ 20:00; scritto a 18:00 – 22:40)
**Es.** su ℂⁿ definiamo il PRODOTTO HERMITIANO EUCLIDEO come
u = [ z₁ ; ⋮ ; zₙ ],  v = [ w₁ ; ⋮ ; wₙ ]  ⟿  ⟨u, v⟩ = ᵗu · v̄,  dove v̄ = [ w̄₁ ; ⋮ ; w̄ₙ ]
⟨u, v⟩ = z₁w̄₁ + z₂w̄₂ + … + zₙw̄ₙ
**Es:** u = ( 3+i ; i ; 1−i ),  v = ( 1 ; i ; 1+i )  ⟹  ⟨u, v⟩ = (3+i)·1 + i·(−i) + (1−i)·(1−i)
(il risultato non è mai scritto: la riga resta così fino alla cancellazione del pannello, a 40:00 – 40:20)

[verifica] ⟨u, v⟩ = (3+i) + 1 + (1−i)² = (3+i) + 1 − 2i = **4 − i** ✓ (SymPy: ᵗu v̄ = 4 − i; e ⟨v, u⟩ = 4 + i = conj⟨u, v⟩, come vuole ③). I tre addendi scritti alla lavagna sono giusti: w̄₂ = −i e w̄₃ = 1 − i.

(sotto l'esempio, a 24:40 – 25:20, poi riquadrato)
g(λv, w) ≠ λ g(v, w)  ⟵(freccia ondulata)  g(v, w) = ᵗv̄ w
(cioè: se si mettesse il coniugio sul primo vettore, la proprietà ② non varrebbe)

[verifica] Con g(v, w) = ᵗv̄ w si ha g(λv, w) = λ̄ g(v, w): è lineare nella seconda variabile e antilineare nella prima, l'opposto della convenzione scelta ✓.

(pannello in basso a destra, scritto a 23:40 – 30:00; a ≈ 30:20 fatto scorrere in alto)
**Oss.** Il prod Herm Euclideo è un prodotto Hermitiano.
Inoltre, è anche definito positivo. Preso v = [ z₁ ; ⋮ ; zₙ ] ≠ 0 (con una freccia: «z_k ≠ 0 per qualche k»)
g(v, v) = z₁ · z̄₁ + z₂ z̄₂ + … + zₙ z̄ₙ = |z₁|² + |z₂|² + … + |zₙ|² > 0
(sotto ciascun |z_i|²: «≥ 0»; una freccia verso l'alto con «|z_k|² > 0»; sotto, una riga orizzontale)

[verifica] Con z₁ = a + ib, z₂ = c + id: g(v, v) = a² + b² + c² + d² ✓ (reale, > 0 se v ≠ 0).

## Matrici hermitiane (30:40 – 51:20)
(pannello in basso a destra, poi in alto; scritto a 30:40 – 37:40)
**MATRICI HERMITIANE**
**Def.** H ∈ M(n, ℂ) è Hermitiana se ᵗH = H̄
**Oss.** ① H hermitiana ⟺ H_ji = H̄_ij
② Se H ha coefficienti reali ⟹ Hermitiana = Simmetrica
③ H Hermitiana ⟹ H_ii ∈ ℝ   (scritta a 37:20 – 37:40, dopo l'esempio)

(pannello in basso a destra, scritto a 34:40 – 37:20; poi fatto scorrere in alto)
**Es.** H ∈ M(3, ℂ) Hermitiana
H = ( r₁₁ z₁₂ z₁₃ ; z̄₁₂ r₂₂ z₂₃ ; z̄₁₃ z̄₂₃ r₃₃ ),   r₁₁, r₂₂, r₃₃ ∈ ℝ
(z₂₃ e z̄₂₃ in gesso rosso)
**CORRISPONDENZA** (scritta a 38:20 – 40:40)
H hermitiana (∈ M(n, ℂ)) ⟿ g_H: ℂⁿ × ℂⁿ → ℂ, prodotto definito da
 g_H(v, w) = ᵗv H w̄

[verifica] Con r_ii reali e z_ij qualsiasi, H^H − H = 0 ✓ (SymPy): la forma generale è giusta.

(pannello in basso a sinistra, scritto a 40:40 – 45:40; poi fatto scorrere in alto)
**Oss.** ① Per qualunque matrice H ∈ M(n, ℂ), g_H soddisfa propr. 1, 2 di un prodotto Hermitiano.
Tuttavia, g_H soddisfa propr 3 ( g_H(w, v) = conj( g_H(v, w) ) ) ⟺
 g_H(e_j, e_i) = conj( g_H(e_i, e_j) ) ⟺ ᵗe_j H e_i = conj( ᵗe_i H e_j ) ⟺ H è Hermitiana
(sotto, con segni «∥»: g_H(e_j, e_i) = ᵗe_j H e_i;  g_H(e_i, e_j) = ᵗe_i H e_j;  ᵗe_j H e_i = H_ji;  conj( ᵗe_i H e_j ) = H̄_ij)

[verifica] g_H(e_j, e_i) = ᵗe_j H ē_i = H_ji ✓ (SymPy con H 2×2 generica); quindi ③ sui vettori della base ⟺ H_ji = H̄_ij ⟺ H hermitiana ✓. Che basti controllare ③ sui vettori della base (per sesquilinearità) non è scritto.

(pannello in basso a destra, scritto a 47:20 – 50:20, dopo aver cancellato l'esempio 3×3 e la «Corrispondenza»)
D'altra parte, dato g: V × V → ℂ Hermitiano e B = {v₁, …, vₙ} ⊂ V base
⟿ [g]_B = H ∈ M(n, ℂ) definita da H_ij = g(v_i, v_j)
**Oss.** H_ji = g(v_j, v_i) = conj( g(v_i, v_j) ) = H̄_ij ⟹ H = [g]_B è Hermitiana
(a 50:40 cancellato il pannello in basso a sinistra, a 51:20 quello delle matrici hermitiane)

**Pausa: tagliata (tra 51:42 e 51:44).**

## Fatti: g in coordinate (52:20 – 60:00)
(pannello in basso a sinistra, poi fatto scorrere in alto a ≈ 55:20; scritto a 52:20 – 55:40)
**FATTI:**
① B base canonica in ℂⁿ ⟹ ∀ H ∈ M(n, ℂ) hermitiana  [g_H]_B = H
② g: V × V → ℂ Hermitiano, B ⊆ V base ⟹ g(v, w) = ᵗ[v]_B · [g]_B · conj( [w]_B )
(riga orizzontale sotto)
**Es.** H = ( 2 1+i ; 1−i 3 ) ⟿ g_H(v, w), con v = ( z₁ ; z₂ ), w = ( w₁ ; w₂ ):
g_H(v, w) = (z₁ z₂) · ( 2 1+i ; 1−i 3 ) · ( w̄₁ ; w̄₂ )
 = (z₁, z₂) ( 2w̄₁ + (1+i)w̄₂ ; (1−i)w̄₁ + 3w̄₂ )
 = 2 z₁w̄₁ + (1+i) z₁w̄₂ + (1−i) z₂w̄₁ + 3 z₂w̄₂
(scritto a 55:40 – 59:40; i coefficienti 2, 1+i, 1−i, 3 sono evidenziati in rosso o sottolineati, sia nella matrice sia nel risultato)

[verifica] ᵗZ H W̄ = 2z₁w̄₁ + (1+i)z₁w̄₂ + (1−i)z₂w̄₁ + 3z₂w̄₂ ✓ (SymPy), H hermitiana ✓. Il coefficiente di z_i w̄_j è H_ij ✓. (H ha autovalori 1 e 4, quindi g_H è anche definito positivo; non detto alla lavagna.)

(pannello in basso a destra, scritto a 60:20 – 62:20)
Analogamente,
g( ( z₁ ; z₂ ), ( w₁ ; w₂ ) ) = z₁w̄₁ − 5i z₁w̄₂ + 5i z₂w̄₁ + 6 z₂w̄₂
⟹ g = g_H, dove H = ( 1 −5i ; 5i 6 )   (il 5i in rosso)

[verifica] ᵗZ H W̄ con H = ( 1 −5i ; 5i 6 ) dà esattamente l'espressione scritta ✓ e H è hermitiana (H^H = H) ✓. Attenzione: H ha autovalori 7/2 ± 5√5/2 ≈ 9,09 e −2,09, quindi questo g è hermitiano ma **non** definito positivo (es. g(v, v) < 0 per v autovettore di −2,09). Alla lavagna non si dice che lo sia, quindi non è un errore; va solo tenuto presente.

## Endomorfismi autoaggiunti (63:00 – 83:00)
(pannello in basso a destra, poi fatto scorrere in alto a ≈ 64:20; scritto a 63:00 – 69:00)
**ENDOMORFISMI AUTOAGGIUNTI**
V sp vett su 𝕂 = ℝ, ℂ,  g prodotto Hermitiano definito posit.
**Def.** T: V → V è AUTOAGGIUNTO se
 g(Tv, w) = g(v, Tw)
**Prop.** T: V → V endomorfismo, B = {v₁, …, vₙ} ⊆ V base ORTONORMALE (con una freccia: g(v_i, v_j) = 0 ∀ i ≠ j, g(v_i, v_i) = 1 ∀ i)
Allora T è autoaggiunto ⟺ [T]^B_B è Hermitiana
(nessuna dimostrazione alla lavagna)

[verifica] Con A = ( 2 1+i ; 1−i 3 ) hermitiana e x, y ∈ ℂ² simbolici: g(Ax, y) − g(x, Ay) = 0 ✓ per il prodotto euclideo (base canonica ON).

(pannello in basso a destra, scritto a 70:00 – 75:00; poi fatto scorrere in alto)
**Oss.** ℂⁿ con prodotto Hermitiano Euclideo ⟹ B = {e₁, …, eₙ} è ORTONORMALE
⇓ Prop sopra ⟹ L_A: ℂⁿ → ℂⁿ è autoaggiunto rispetto a ⟨ , ⟩ ⟺ A = [L_A]^B_B è Hermitiana
(riga orizzontale)
Nel caso reale:
 T: V → V autoagg ⟺ [T]^B_B è SIMMETRICA   (sotto la freccia: «B on»)
 L_A: ℝⁿ → ℝⁿ autoagg risp a ⟨ , ⟩ ⟺ A è SIMMETRICA

(pannello in basso a sinistra, dopo aver cancellato i «Fatti» a 75:20; scritto a 75:40 – 81:40)
**⚠ La condizione che B sia ON è essenziale.**
**Es.** A = ( 2 1 ; 1 1 ) Hermitiana ⟹ L_A: ℂ² → ℂ² è autoagg risp al ⟨ , ⟩
B′ = { ( −1 ; 1 ), ( 1 ; 0 ) }  ⟵ NON è ORTONORMALE
[L_A]^{B′}_{B′} = [I]^C_{B′} [L_A]^C_C [I]^{B′}_C = ( 0 1 ; 1 1 )( 2 1 ; 1 1 )( −1 1 ; 1 0 )
 = ( 0 1 ; −1 3 )   NON è SIMMETRICA
(sotto [I]^C_{B′}: «( [I]^{B′}_C )⁻¹»; sotto [L_A]^C_C: «Canonica»; nel risultato l'1 e il −1 sono cerchiati e collegati da una freccia)

[verifica] [I]^{B′}_C = ( −1 1 ; 1 0 ) (colonne = vettori di B′), inversa ( 0 1 ; 1 1 ) ✓; ( 0 1 ; 1 1 )( 2 1 ; 1 1 )( −1 1 ; 1 0 ) = ( 0 1 ; −1 3 ) ✓ (SymPy), non simmetrica ✓. B′ non è ON: ⟨b₁, b₂⟩ = −1 ≠ 0 e ‖b₁‖² = 2 ✓. È lo stesso esempio della dispensa (Es. 25.8, seconda parte).

## Sottospazi invarianti (83:20 – 96:47)
(pannello in basso a sinistra, poi fatto scorrere in alto; scritto a 83:20 – 86:00)
**SOTTOSPAZI INVARIANTI**
V sp vett su 𝕂 = ℝ, ℂ, g prodotto Hermitiano def pos
T: V → V endomorfismo
**Def.** Un sottospazio U ⊆ V è T-INVARIANTE se T(U) ⊆ U, cioè se ∀ u ∈ U, Tu ∈ U

(pannello in basso a destra, dopo aver cancellato a ≈ 86:00 il pannello degli endomorfismi autoaggiunti; scritto a 86:20 – 90:20; a ≈ 93:20 scorre in basso, a ≈ 94:00 cancellato)
**Es 1.** T: ℝ² → ℝ², T( x ; y ) = ( x + y ; y )
(disegni: a sinistra un quadrato con il lato inferiore sull'asse x trasformato in un parallelogramma inclinato a destra, tratteggiato con righe orizzontali, e una freccia ondulata «⟵»; a destra gli assi con ( 0 ; 1 ) in rosso e ( 0 ; ½ ) in giallo sull'asse y, ( 1 ; 0 ) in rosso sull'asse x con scritto «T( 1 ; 0 )», la freccia obliqua T( 0 ; 1 ) e il punto ( ½ ; ½ ) = T( 0 ; ½ ))
U = Span( 1 ; 0 ) è T-invariante

[verifica] T( 0 ; 1 ) = ( 1 ; 1 ), T( 0 ; ½ ) = ( ½ ; ½ ), T( 1 ; 0 ) = ( 1 ; 0 ) ✓; T(a, 0) = (a, 0) ∈ U ✓. Osservazione utile per la Prop. che segue: T non è simmetrica (matrice ( 1 1 ; 0 1 )) e infatti U⊥ = Span( 0 ; 1 ) **non** è T-invariante (T( 0 ; 1 ) = ( 1 ; 1 ) ∉ U⊥); non detto alla lavagna.

(pannello in basso a destra, scritto a 90:40 – 93:00; poi in alto)
**Es 2.** T: V → V, v autovett di T.
Tv = λv ⟹ U = Span(v) è T-invariante
av ∈ Span(v) ⟹ T(av) = a Tv = aλv = (aλ)v ∈ Span(v)
(riga orizzontale)
**Prop.** T: V → V autoaggiunto, U ⊆ V T-invariante ⟹ U⊥ è T-invariante
(scritta a 93:00 – 94:00)

[verifica] Corretto (è la Prop. 25.10 della dispensa).

(pannello in basso a destra, scritto a 94:00 – 96:40)
**Dim.** v ∈ U⊥ ⟺ g(v, u) = 0 ∀ u ∈ U
Tv ∈ U⊥ ?  ⟺(freccia verticale)  g(Tv, u) = 0 ∀ u ∈ U ?
g(Tv, u) = g(v, Tu) = 0   ▨
(sotto il primo «=»: «T autoagg»; sopra Tu: «∈ U»; sotto il secondo «=»: «v ∈ U⊥»; il quadratino tratteggiato chiude la dimostrazione a ≈ 96:40)

[verifica] Dimostrazione completa e uguale a quella della dispensa ✓.

## Errori e sviste del docente
- **Nessun errore di calcolo** nei conti scritti: (3+i)·1 + i·(−i) + (1−i)(1−i) (addendi giusti), g_H con H = ( 2 1+i ; 1−i 3 ), H = ( 1 −5i ; 5i 6 ), [L_A]^{B′}_{B′} = ( 0 1 ; −1 3 ), T( 0 ; ½ ) = ( ½ ; ½ ) sono tutti corretti.
- **Esempio ⟨u, v⟩ (21:00 – 40:00):** non è concluso alla lavagna; il valore è ⟨u, v⟩ = 4 − i (lo si deve completare da soli).
- **Def. di endomorfismo autoaggiunto (≈ 64:40):** «g(Tv, w) = g(v, Tw)» senza «∀ v, w ∈ V» (sottinteso; nella dispensa c'è).
- **Titolo:** «LEZIONE −1» invece del numero 25 (scritto così, probabilmente per «penultima lezione»; da confermare con l'audio).
- **«Analogamente» (60:20 – 62:20):** g con H = ( 1 −5i ; 5i 6 ) è hermitiano ma non definito positivo (autovalore 7/2 − 5√5/2 < 0). Non è un errore perché alla lavagna non si dice il contrario, ma non è un esempio di prodotto «buono» per norme e distanze.

## Confronto con la dispensa §25
- **Alla lavagna e non nella dispensa:** la tabella «Prev: corrispondenze» (endomorfismi ↔ matrici quadrate, matrici simmetriche ↔ prodotti scalari, poi matrici hermitiane ↔ prodotti hermitiani ↔ endomorfismi autoaggiunti, L_H ⟵ H); l'esempio numerico ⟨u, v⟩ con u = (3+i, i, 1−i), v = (1, i, 1+i) (non concluso: 4 − i); l'osservazione che con g(v, w) = ᵗv̄ w si perderebbe g(λv, w) = λ g(v, w); la distanza d(v, w) = ‖v − w‖; la forma generale di una hermitiana 3×3; gli esempi g_H con H = ( 2 1+i ; 1−i 3 ) (scritto per esteso) e, al contrario, dal polinomio alla matrice H = ( 1 −5i ; 5i 6 ); il «caso reale» (autoaggiunto ⟺ simmetrica in base ON); l'Es. 1 della trasformazione T(x, y) = (x + y, y) con il disegno e U = Span(e₁) invariante; l'Es. 2 (Span di un autovettore è invariante).
- **Ordine diverso:** la lavagna fa matrici hermitiane, g_H e [g]_B insieme (dispensa 25.B e 25.C) e chiama «Fatti» il legame [g_H]_B = H e g(v, w) = ᵗ[v]_B [g]_B conj([w]_B); la dispensa mette il prodotto euclideo (Es. 25.3) prima delle matrici hermitiane, come alla lavagna.
- **Della dispensa non fatto a lezione (o non scritto):** la proprietà (6) ⟨0, w⟩ = ⟨v, 0⟩ = 0; il nome «lineare a sinistra e antilineare a destra»; la dimostrazione della Prop. 25.6 (autoaggiunto ⟺ matrice hermitiana in base ON) e il Cor. 25.7 come enunciato a sé (alla lavagna è l'«Oss.» su L_A); nell'Es. 25.8 la prima parte, con la base ON {(0, 1), (−1, 0)} che dà ( 1 −1 ; −1 2 ) [verifica ✓]; la verifica che g_H soddisfa gli assiomi (1) e (2) (alla lavagna solo enunciata); l'osservazione sul doppio ruolo delle matrici hermitiane è resa con la tabella del «Prev». L'esempio di matrice hermitiana della dispensa ( 2 1+i ; 1−i 1 ) differisce da quello della lavagna ( 2 1+i ; 1−i 3 ).
- **Errori della lavagna:** nessun errore di calcolo; solo il ∀ mancante nella definizione di autoaggiunto e l'esempio ⟨u, v⟩ lasciato a metà (vedi sopra).

## Punti di lettura incerta
- Il «−1» del titolo (sempre leggibile così, ma il significato va confermato con l'audio).
- Gli indici di «H_ji = H̄_ij» nell'Oss. ① delle matrici hermitiane (scritti piccoli; confermati dal passaggio con g_H(e_j, e_i) a 45:00).
- Il secondo elemento di u nell'esempio ⟨u, v⟩: «i», confermato dall'addendo «i·(−i)».
- Le scritte piccole nei disegni dell'Es. 1 (( ½ ; ½ ) = T( 0 ; ½ )), lette nel ritaglio a 90:20.
- In basso nel pannello dell'Es. 1 restano tracce di una scritta vecchia mal cancellata (≈ «10 giugn…»), estranea alla lezione.

## Note dalla trascrizione audio (aggiunte il 20 dic 2026)
Da `trascrizioni/algebra_L25_2025.txt` (Whisper; i tempi sono quelli dell'audio, pausa tagliata).
- **[a voce] 00:00** La lezione prepara il «grande finale del corso», il teorema spettrale: il «−1» del titolo indica la penultima lezione.
- **[a voce] 11:48 – 14:15** Motivazione della proprietà ③: i prodotti scalari definiti positivi, su cui si basa la geometria, hanno senso perché ℝ è un campo ordinato; ℂ non lo è, quindi si vuole almeno g(v, v) reale.
- **[a voce] 15:54** Con un prodotto hermitiano definito positivo restano valide (quasi) tutte le proprietà di norma e distanza del caso reale.
- **[a voce] 11:13** Sesquilineare: «una volta e mezza».
- **[a voce] 21:00 – 22:47** Il risultato di ⟨u, v⟩ non viene detto neppure a voce.
- **[a voce] 52:23** Le due corrispondenze matrice hermitiana ⟷ prodotto sono una l'inversa dell'altra (solo enunciato).
- **[a voce] 01:05:10** Gli endomorfismi autoaggiunti compaiono in fisica, chimica e compressione dati; «saranno il cuore» del teorema spettrale.
- **[a voce] 01:08:46** «Autoaggiunto ⟺ hermitiana in base ON» non viene dimostrata.
- **[a voce] 01:15:26** La base ortonormale è «essenziale».
- **[a voce] 01:28:19 – 01:30:04** T(x, y) = (x + y, y) inclina il piano come una risma di carta; «si può verificare» che l'asse x è l'unico sottospazio invariante (si intende: l'unica retta).
- **[a voce] 01:30:04** Altro esempio generale di sottospazi invarianti: gli autospazi.
- **[a voce] 01:35:53** La Prop. «U⊥ è T-invariante» serve per dimostrare il teorema spettrale la volta dopo.
