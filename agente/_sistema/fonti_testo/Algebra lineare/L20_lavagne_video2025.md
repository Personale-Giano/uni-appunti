# Algebra lineare, Lezione 20: Prodotti scalari II (lavagne dalla registrazione Webex del 2025, prof. Radeschi)

Fonte: video della registrazione Webex del 19 nov 2025 linkata su Moodle per L20, file `audio/algebra_L20_2025.mp4` (94 min 50 s, 1920×1080). **La pausa è tagliata dal video**: nei fotogrammi ogni 2 s, a 55:42 le lavagne sono ancora tutte piene (a sinistra «In ℝⁿ i monomi di grado 2…» e «Ricordiamo g_S…», a destra la definizione di forma quadratica con gli esempi 2 × 2 e 3 × 3), a 55:44 i due pannelli di sinistra e quello in alto a destra sono già cancellati e resta solo l'esempio 3 × 3 (S = ( 3 1 0 ; 1 1 5 ; 0 5 1 )), fatto scorrere in alto. In 2 s non si cancellano tre pannelli: è il taglio. Il video comincia con lo schermo nero (00:00); a 00:20 la lavagna in alto a sinistra ha già il titolo e la tabella dei paralleli della lezione 19, ricopiata in forma compatta. Finisce a 94:50 subito dopo la definizione di metrica, mentre il docente commenta (senza saluti visibili).
**Trascrizione audio:** `trascrizioni/algebra_L20_2025.txt` era in preparazione mentre si scriveva questo file e **non era ancora disponibile** al termine: non ci sono note [a voce] ricavate dall'audio. Quando arriva, aggiungerle (e controllare i punti segnati «[audio da controllare]»).
Fotogrammi estratti ogni 20 s (285, da 00:00 a 94:40), in una cartella temporanea. La lavagna è in 4 pannelli scorrevoli (alto/basso, sinistra/destra). **Sono stati letti tutti i 285 fotogrammi**, in 72 tavole di 4 fotogrammi consecutivi ridotti a 800×450, controllando per ogni pannello l'ultimo stato prima di cancellazioni e scorrimenti. Ritagli ingranditi a piena risoluzione per le scritte piccole a: 00:20, 04:00, 07:40, 12:00, 15:40, 19:40, 27:40, 37:40, 55:40, 56:00, 60:20, 63:40, 71:40, 75:40, 83:40 (due ritagli), 85:00, 87:20, 91:00. Fotogrammi aggiuntivi ogni 2 s da 55:40 a 56:00 (per localizzare il taglio della pausa).

Convenzioni (come per L14 – L19):
- I tempi sono quelli dei fotogrammi (mm:ss).
- **[verifica]** indica un controllo fatto a posteriori con SymPy, non presente in lezione.
- Sulla lavagna le basi sono scritte in corsivo (ℬ); qui B. «( a b ; c d )» indica la matrice con righe (a b) e (c d), «( a ; b )» il vettore colonna; nelle matrici diagonali il docente lascia vuoti gli zeri («( 1 ; 1 )» per I₂), qui sono scritti. La trasposta ha la t in alto a sinistra (ᵗM). Mⁱ = i-esima colonna di M, (ᵗM)ᵢ = i-esima riga di ᵗM. Il docente scrive v come «υ» e w come «ω».
- La matrice del cambio di base è scritta M = [I]^{B′}_{B}, base di partenza in alto (B′) e di arrivo in basso (B), come nelle lezioni 16-17: le sue colonne sono le coordinate dei vettori di B′ nella base B.

## Titolo e tabella dei paralleli ricopiata (00:00 – 02:40)
(pannello in alto a sinistra, già scritto a 00:20)
**LEZIONE 20 PRODOTTI SCALARI, II**
Prev.: ENDOMORFISMI | PRODOTTI [SCALARI]
| T: V → V lineare | g: V × V → ℝ [simmetrica, bilineare] |
| A ∈ M(n) ⇝ L_A: 𝕂ⁿ → 𝕂ⁿ | S ∈ S(n) ⇝ g_S: ℝⁿ × ℝⁿ → ℝ |
| B ⊆ V base, T: V → V ⇝ [T]^B_B ∈ M(n) | B ⊆ V base, g: V × V → ℝ ⇝ [g]_B ∈ S(n) |
| B ⊆ V base canonica ⟹ [L_A]^B_B = A | B ⊆ V base canonica ⟹ [g_S]_B = S |
| [L_A v]_B = [L_A]^B_B [v]_B | g(v, w) = ᵗ[v]_B [g]_B [w]_B |
(la parte destra della prima riga, «simmetrica, bilineare», è coperta dal proiettore fino a 33:00, quando il pannello viene fatto scorrere in basso e si legge «g: V × V → ℝ simmetrica, bilineare»; il pannello viene cancellato a ≈ 33:40)

## Ripasso: cambio di base per gli endomorfismi (02:40 – 04:20)
(pannello in basso a sinistra, metà sinistra; resta fino a ≈ 56:00)
B, B′ ⊆ V basi, M = [I]^{B′}_{B}, T: V → V
A = [T]^B_B, A′ = [T]^{B′}_{B′} soddisfano
A′ = M⁻¹ A M
(a destra una riga verticale: la metà destra del pannello è riservata al caso dei prodotti scalari, completata a 12:20 – 13:00)

## Cambio di base per i prodotti scalari (04:20 – 13:00)
(pannello in basso a destra, poi fatto scorrere in alto a ≈ 07:20)
**CAMBIO DI BASE**
g: V × V → ℝ prod. scalare, B = {v₁, …, vₙ}, B′ = {v′₁, …, v′ₙ} basi
M = [I]^{B′}_{B} = ( [v′₁]_B | … | [v′ₙ]_B ) Mⁱ = [v′ᵢ]_B
(una freccia curva sotto la matrice collega la colonna i a «Mⁱ»)
**Q.** Date S = [g]_B e S′ = [g]_{B′}, qual è il rapporto tra S, S′?

(pannello in basso a destra, scritto a 07:20 – 11:40)
S′ᵢⱼ = g(v′ᵢ, v′ⱼ) = ᵗ[v′ᵢ]_B [g]_B [v′ⱼ]_B
= ᵗ(Mⁱ)·S·Mʲ = (ᵗM)ᵢ·S·Mʲ
= (ᵗM S M)ᵢⱼ
⟹ **S′ = ᵗM S M** (riquadrato)

(pannello in basso a sinistra, metà destra, scritto a 12:20 – 13:00, accanto al riepilogo degli endomorfismi)
B, B′ ⊆ V basi, M = [I]^{B′}_{B}
⟹ ∀ g: V × V → ℝ, S = [g]_B, S′ = [g]_{B′} soddisfano S′ = ᵗM S M

[verifica] Per S simmetrica e M qualsiasi (2 × 2 e 3 × 3 simboliche) la matrice con entrate g(Mⁱ, Mʲ) = ᵗMⁱ S Mʲ coincide con ᵗM S M ✓. È la Prop. 20.1 delle dispense, con la stessa M = [id]^{B′}_{B}.

## Matrici congruenti (13:20 – 15:00)
(pannello in alto a destra, sotto il riquadro S′ = ᵗMSM)
**Def.** S, S′ ∈ S(n) sono **congruenti** se S′ = ᵗM S M per qualche M ∈ M(n) invertibile
(«per qualche M ∈ M(n) invertibile» scritto a destra, in colonna, con una graffa)

## Esempio: [g_S]_{B′} con S = ( 1 2 ; 2 3 ) (14:40 – 19:40)
(pannello in basso a destra, poi fatto scorrere in alto a ≈ 17:40)
**Es.** S = ( 1 2 ; 2 3 ), B′ = { ( 0 ; 1 ), ( 1 ; 1 ) } calcoliamo [g_S]_{B′} = S′
B = {e₁, e₂} base canonica ⇝ [g_S]_B = S = ( 1 2 ; 2 3 )
S′ = ᵗM S M, dove M = [I]^{B′}_{B} = ( 0 1 ; 1 1 )
S′ = ( 0 1 ; 1 1 )·( 1 2 ; 2 3 )·( 0 1 ; 1 1 ) = ( 0 1 ; 1 1 )·( 2 3 ; 3 5 ) = ( 3 5 ; 5 8 )
(sotto gli ultimi due fattori una graffa: si calcola prima S·M; ᵗM = M perché M è simmetrica, quindi il primo fattore è scritto direttamente come M)

[verifica] S·M = ( 2 3 ; 3 5 ), ᵗM S M = ( 3 5 ; 5 8 ) ✓. È la stessa matrice trovata nella lezione 19 calcolando i tre prodotti g_S(v′ᵢ, v′ⱼ) uno per uno.

## La congruenza è una relazione di equivalenza (19:00 – 22:40)
(pannello in basso a destra, poi fatto scorrere in alto a ≈ 22:40)
**Oss.** La congruenza è una rel. di equivalenza
① S cong. a S
② S cong. S′ ⟹ S′ cong. S
③ S cong. S′ & S′ cong. S″ ⟹ S cong. S″
(nessuna dimostrazione scritta)

[verifica] ① M = Iₙ; ② da S′ = ᵗMSM segue S = ᵗ(M⁻¹) S′ M⁻¹, con M⁻¹ invertibile; ③ da S′ = ᵗMSM e S″ = ᵗN S′ N segue S″ = ᵗ(MN) S (MN), con MN invertibile. Non svolto alla lavagna.

## Esempio di matrici congruenti ma non simili (23:00 – 28:00)
(pannello in basso a destra, poi fatto scorrere in alto a ≈ 26:00)
**ESEMPIO DI MATRICI CONGRUENTI MA NON SIMILI**
S = ( 1 0 ; 0 1 ) S′ = ( 4 0 ; 0 1 )
① S, S′ congruenti. M = ( 2 0 ; 0 1 ), calcoliamo
ᵗM S M = ( 2 0 ; 0 1 )( 1 0 ; 0 1 )( 2 0 ; 0 1 ) = ( 2 0 ; 0 1 )( 2 0 ; 0 1 ) = ( 4 0 ; 0 1 ) = S′ (il «S′» scritto sopra, con il segno =)
② S, S′ **non** sono simili: matrici simili hanno uguale determinante, traccia, rango, autovalori
det S = 1 ≠ det S′ = 4 (nel pannello sotto, con una riga orizzontale)

[verifica] ᵗMSM = ( 4 0 ; 0 1 ) ✓; det 1 e 4, tracce 2 e 5, autovalori {1} e {4, 1} ✓.

## Proprietà comuni alle matrici congruenti: segno del determinante (29:00 – 33:40)
(pannello in basso a destra, sotto «det S = 1 ≠ det S′ = 4»)
Quali proprietà hanno matrici congruenti in comune?
S′ = ᵗM S M ⇝ det S′ = det(ᵗM S M)
= det(ᵗM) det(S) det(M)
= det(M)² det(S) (sotto det(M)²: «> 0»)
⟹ det S, det S′ hanno lo stesso segno

[verifica] det(ᵗMSM) − det(M)² det S = 0 per M e S simboliche 2 × 2 ✓. Il «> 0» usa che M è invertibile (det M ≠ 0); in particolare det S = 0 ⟺ det S′ = 0.

## Forme quadratiche: definizione ed esempi (34:20 – 43:00)
(pannello in basso a sinistra, poi fatto scorrere in alto a ≈ 37:20)
**FORME QUADRATICHE**
**Def.** una forma quadratica in ℝⁿ è un polinomio OMOGENEO di grado 2 in x₁, …, xₙ
(in alto a destra, con una freccia verso «OMOGENEO»: «somma di monomi dello stesso grado»)
**Es.** In ℝ², x = ( x₁ ; x₂ ) ⇝ q(x) = x₁² + x₂²,
q(x) = x₁² + 3x₁x₂ + 5x₂²
q(x) = 7x₁² − 5x₁x₂ + 6x₂²

(pannello in basso a sinistra, scritto a 37:40 – 41:00, poi fatto scorrere in alto)
In ℝⁿ i monomi di grado 2 sono x₁², x₁x₂, …, x₁xₙ, x₂x₁, x₂², …
⇝ Multipli di xᵢxⱼ
⇝ Una forma quadratica in ℝⁿ è della forma
q(x) = Σ_{i=1}^{n} Σ_{j=1}^{n} aᵢⱼ xᵢ xⱼ
(una freccia dal q(x) verso la riga sotto)
Ricordiamo g_S(( x₁ ; ⋮ ; xₙ ), ( y₁ ; ⋮ ; yₙ )) = Σ_{i=1}^{n} Σ_{j=1}^{n} Sᵢⱼ xᵢ yⱼ

## Forma quadratica associata a una matrice simmetrica (43:00 – 51:20)
(pannello in basso a destra, poi fatto scorrere in alto a ≈ 45:00)
**Def.** Data S ∈ S(n), la FORMA QUADRATICA ASSOCIATA a S è
q_S(x) = g_S(x, x) dove x = ( x₁ ; ⋮ ; xₙ ) (q_S f.q. su ℝⁿ)
(a ≈ 53:40 «S(n)» e «f.q. su ℝⁿ» vengono sottolineati)
**Es.** S = ( 3 2 ; 2 5 ) ∈ S(2). Calcoliamo q_S
q_S( x₁ ; x₂ ) = g_S(( x₁ ; x₂ ), ( x₁ ; x₂ )) = (x₁ x₂)·( 3 2 ; 2 5 )·( x₁ ; x₂ )
(a ≈ 46:40 le entrate 3, 2, 2, 5 vengono cerchiate)

(pannello in basso a destra, scritto a 47:20 – 49:20)
= (x₁ x₂)·( 3x₁ + 2x₂ ; 2x₁ + 5x₂ ) = x₁(3x₁ + 2x₂) + x₂(2x₁ + 5x₂)
= 3x₁² + 4x₁x₂ + 5x₂²
(a 50:00 – 51:00 il docente indica il 3 con l'entrata (1, 1), il 4 con le due entrate 2 fuori diagonale, il 5 con l'entrata (2, 2))

[verifica] S·x = (3x₁ + 2x₂, 2x₁ + 5x₂); q_S = 3x₁² + 4x₁x₂ + 5x₂² ✓.

## Esempio 3 × 3 (51:20 – 55:42, poi taglio della pausa)
(stesso pannello, sotto)
**Es.** S = ( 3 1 0 ; 1 1 5 ; 0 5 1 ) ⇝ q_S( x₁ ; x₂ ; x₃ ) = 3x₁² + 2x₁x₂ + x₂² + x₃² + 10x₂x₃
(scritto per gradi: prima 3x₁² cerchiando il 3, poi «+ 2x₁x₂» cerchiando i due 1 fuori diagonale, poi x₂² e x₃² cerchiando gli 1 sulla diagonale, infine «+ 10x₂x₃» cerchiando i due 5; i coefficienti 3, 2, 1, 1 sono sottolineati)

[verifica] ᵗx S x = 3x₁² + 2x₁x₂ + x₂² + 10x₂x₃ + x₃² ✓.

## Dopo la pausa: dalla forma quadratica alla matrice (55:44 – 61:00)
(tutte le lavagne cancellate tranne l'esempio 3 × 3, fatto scorrere in alto a destra; pannello in basso a destra)
**Es.** Data q( x₁ ; x₂ ; x₃ ) = −x₁² + 2x₁x₂ + 4x₁x₃ − x₃²
calcolare S t.c. q = q_S
S = ( −1 1 2 ; 1 0 0 ; 2 0 −1 )
(scritta un'entrata alla volta a 58:20 – 60:00: prima −1 in alto a sinistra, poi 1 e 1 in posizione (1, 2) e (2, 1), poi 2 e 2 in posizione (1, 3) e (3, 1), infine gli zeri e il −1 in basso a destra; nella formula sono sottolineati i coefficienti −1, 2, 4, −1)

[verifica] ᵗx S x = −x₁² + 2x₁x₂ + 4x₁x₃ − x₃² ✓. Regola: il coefficiente di xᵢ² va sulla diagonale, quello di xᵢxⱼ (i ≠ j) si divide a metà fra le posizioni (i, j) e (j, i) (Prop. 20.4 delle dispense, non enunciata alla lavagna).

## Norme e distanze: definizione di norma (61:20 – 66:00)
(pannello in basso a sinistra, poi fatto scorrere in alto a ≈ 63:20)
**NORME E DISTANZE**
V sp. vett. su ℝ, g prod. scalare def. positivo (sottolineato)
(cioè ∀ v ∈ V v ≠ 0, g(v, v) = q(v) > 0)
**Def.** v ∈ V, la NORMA di v è ‖v‖ = √g(v, v)
**Es.** ℝⁿ = V, g = prodotto scalare Euclideo

(pannello in basso a sinistra, scritto a 64:40 – 66:00)
⟹ ‖( x₁ ; ⋮ ; xₙ )‖ = √g(( x₁ ; ⋮ ; xₙ ), ( x₁ ; ⋮ ; xₙ )) = √(x₁² + x₂² + … + xₙ²)

## La norma euclidea è la lunghezza: Pitagora in ℝ² e ℝ³ (66:00 – 71:00)
(stesso pannello, sotto; poi fatto scorrere in alto a ≈ 68:40)
In ℝ²: disegno di v = ( x₁ ; x₂ ) come freccia dall'origine, con il triangolo rettangolo di cateti x₁ (orizzontale) e x₂ (verticale)
‖v‖ = √(x₁² + x₂²) = lunghezza di v
In ℝ³: v = ( x₁ ; x₂ ; x₃ ), disegno degli assi x₁, x₂, x₃, del punto P (punta di v), della sua proiezione Q sul piano x₁x₂ e del punto R sull'asse x₁; angoli retti in R e in Q
ORQ ⇝ |OQ|² = x₁² + x₂²
OPQ ⇝ |OP|² = x₃² + x₁² + x₂²
|OP| = √(x₁² + x₂² + x₃²) = ‖v‖ (il «= ‖v‖» scritto sotto, con il segno = in verticale)

[verifica] Teorema di Pitagora applicato due volte (triangoli ORQ e OPQ rettangoli in R e in Q) ✓.

## Proprietà della norma (71:00 – 75:40)
(pannello in basso a destra, poi fatto scorrere in alto a ≈ 73:00)
**In generale.**
**Prop.** V sp. vett., g prod. scalare con norma ‖ ‖. Allora
1) ‖λv‖ = |λ|·‖v‖ ∀ v ∈ V, λ ∈ ℝ
2) ∀ v ≠ 0, ‖v‖ > 0
3) Disuguaglianza triangolare ‖v + w‖ ≤ ‖v‖ + ‖w‖ (a destra un piccolo disegno: triangolo con lati v, w e v + w)
4) Disuguaglianza di Cauchy-Schwarz |g(v, w)| ≤ ‖v‖‖w‖
(«g prod. scalare con norma» sottintende definito positivo, come nel pannello «Norme e distanze»)

## Dimostrazione delle proprietà della norma (77:40 – 87:20)
(pannello in basso a destra, poi fatto scorrere in alto a ≈ 83:20)
**Dim.**
1) ‖λv‖ = √g(λv, λv) = √(λ² g(v, v)) = √λ²·√g(v, v) = |λ|·‖v‖
2) ‖v‖ = √g(v, v) > 0 (v ≠ 0) (freccia da g(v, v) a «def. pos.»)
4) 0 ≤ ‖av + bw‖ = √g(av + bw, av + bw) = √(a² g(v, v) + 2ab g(v, w) + b² g(w, w))
(sotto g(av + bw, av + bw) piccoli archi che collegano i termini da moltiplicare)
Usando a = ‖w‖² e b = −g(v, w)
⇝ 0 ≤ ‖v‖²‖w‖² − g(v, w)² ⇝ g(v, w)² ≤ ‖v‖²‖w‖²
⇝ |g(v, w)| ≤ ‖v‖‖w‖
(la lettera dopo «a =» è scritta piccola e si legge male: sembra ‖w‖², che è la scelta giusta; vedi le note sugli errori)

(pannello in basso a sinistra, scritto a 85:00 – 87:00)
3) ‖v + w‖² = g(v + w, v + w) = g(v, v) + 2g(v, w) + g(w, w)
≤ ‖v‖² + 2‖v‖·‖w‖ + ‖w‖²
= (‖v‖ + ‖w‖)²

[verifica] Con A = g(v, v), C = g(v, w), D = g(w, w): a²A + 2abC + b²D con a = D, b = −C dà D(AD − C²) ✓ (con a = ‖v‖² = A non si ottiene niente di utile: A³ − 2AC² + C²D). Il passaggio da 0 ≤ D(AD − C²) a 0 ≤ AD − C² richiede D = ‖w‖² > 0, cioè w ≠ 0; il caso w = 0 è banale (entrambi i membri sono 0). Nella 3) la disuguaglianza usa g(v, w) ≤ |g(v, w)| ≤ ‖v‖‖w‖, cioè Cauchy-Schwarz: per questo la 4) è dimostrata prima della 3).

## Distanza (87:20 – 91:00)
(pannello in basso a sinistra, sotto la dimostrazione della 3); poi fatto scorrere in alto a ≈ 88:20)
**Def.** V sp. vett. con prodotto scalare g, P, Q ∈ V. Definiamo
d(P, Q) = ‖Q − P‖ d: V × V → ℝ
(a destra un disegno: assi, i punti P e Q, la freccia da P a Q e «PQ⃗ = Q − P»)

## Proprietà della distanza e definizione di metrica (90:40 – 94:50, fine del video)
(pannello in basso a sinistra, poi fatto scorrere in alto a ≈ 92:40)
**Prop.** d ha le seguenti proprietà:
1) d(P, P) = 0 e d(P, Q) > 0 se P ≠ Q
2) d(P, Q) = d(Q, P)
3) d(P, Q) ≤ d(P, R) + d(R, Q)
(a destra, sbiadito, un piccolo triangolo)
**Def.** una funzione d: V × V → ℝ che soddisfa (1), (2), (3) è detta METRICA, o DISTANZA
(nessuna dimostrazione scritta delle tre proprietà)

[verifica] 1) e 2) dalle proprietà 1), 2) della norma (‖P − Q‖ = ‖(−1)(Q − P)‖ = ‖Q − P‖); 3) dalla triangolare con Q − P = (R − P) + (Q − R). È la Prop. 20.11 delle dispense, che scrive la 3) come d(P, R) ≤ d(P, Q) + d(Q, R) (stessa cosa con i nomi scambiati).

Non sono svolti alla lavagna: la dimostrazione che la congruenza è una relazione di equivalenza; la Prop. 20.4 (unicità della matrice simmetrica di una forma quadratica, con la regola del ½) in forma generale, anche se l'esempio dopo la pausa la applica; gli esempi 20.5 e 20.9 delle dispense; l'osservazione «g_S definito positivo ⟺ q_S(x) > 0 per ogni x ≠ 0» come enunciato separato (c'è solo il «cioè» nel pannello sulle norme); ‖0‖ = 0; le dimostrazioni delle proprietà della distanza; **gli angoli** (§20.E: cos ϑ = ⟨v, w⟩/(‖v‖‖w‖), similarità coseno) e l'Esercizio 20.13: il video finisce con la definizione di metrica.

## Confronto con le dispense (sezione 20)
Solo alla lavagna (non nelle dispense):
- la tabella dei paralleli ricopiata e il ripasso A′ = M⁻¹AM per gli endomorfismi, messo accanto a S′ = ᵗMSM;
- la dimostrazione di S′ = ᵗMSM entrata per entrata (le dispense danno solo S′ᵢⱼ = ᵗMⁱ S Mʲ e l'enunciato);
- l'esempio S = ( 1 2 ; 2 3 ), B′ = {(0, 1), (1, 1)} ⟹ [g_S]_{B′} = ( 3 5 ; 5 8 ), cioè lo stesso esempio della lezione 19 rifatto con la formula;
- la definizione di **matrici congruenti**, l'osservazione che la congruenza è una relazione di equivalenza, l'esempio I₂ e diag(4, 1) congruenti ma non simili, e l'osservazione che det S e det S′ hanno lo stesso segno (le dispense non usano la parola «congruenti»);
- la spiegazione «i monomi di grado 2 sono multipli di xᵢxⱼ ⟹ q(x) = ΣΣ aᵢⱼxᵢxⱼ» e gli esempi q = x₁² + x₂², x₁² + 3x₁x₂ + 5x₂², 7x₁² − 5x₁x₂ + 6x₂²;
- gli esempi S = ( 3 2 ; 2 5 ) ⟹ q_S = 3x₁² + 4x₁x₂ + 5x₂², S = ( 3 1 0 ; 1 1 5 ; 0 5 1 ) ⟹ 3x₁² + 2x₁x₂ + x₂² + x₃² + 10x₂x₃, e il viceversa q = −x₁² + 2x₁x₂ + 4x₁x₃ − x₃² ⟹ S = ( −1 1 2 ; 1 0 0 ; 2 0 −1 );
- il disegno con Pitagora in ℝ² e ℝ³ per far vedere che la norma euclidea è la lunghezza;
- la dimostrazione di Cauchy-Schwarz con la scelta a = ‖w‖², b = −g(v, w) (le dispense usano v − (⟨v, w⟩/⟨w, w⟩)w, che è lo stesso vettore diviso per ‖w‖²) e quella della triangolare scritta per esteso;
- la definizione di **metrica** (o distanza) come funzione che soddisfa le tre proprietà.

Solo nelle dispense (non alla lavagna):
- l'Esempio 20.2 (euclideo nella base {(1, 0), (1, 1)}: ᵗM I₂ M = ( 1 1 ; 1 2 ));
- la definizione di polinomio omogeneo con gli esempi di grado 1, 2, 3; la Prop. 20.4 con la dimostrazione (Sᵢᵢ = aᵢᵢ, Sᵢⱼ = Sⱼᵢ = ½aᵢⱼ) e l'Esempio 20.5;
- la frase «per il resto della lezione assumiamo sempre che il prodotto scalare sia definito positivo»;
- ‖0‖ = 0 nella proprietà (1) della norma; l'Esempio 20.9 (norma di g_S con S = ( 2 1 ; 1 1 ));
- la scrittura PQ⃗ = Q − P c'è in entrambe; le dimostrazioni delle proprietà della distanza solo nelle dispense (Spiegazione della Prop. 20.11);
- §20.E angoli e similarità coseno, §20.F Esercizio 20.13.

Differenze di notazione e di convenzione:
- dispense: M = [id]^{B′}_{B}; lavagna: M = [I]^{B′}_{B} (stessa matrice: colonne = coordinate dei vettori di B′ in B).
- lavagna: base canonica chiamata B e base nuova B′ nell'esempio; dispense: C per la canonica.
- nelle dispense le proprietà della norma sono (1) positività, (2) omogeneità, (3) Cauchy-Schwarz, (4) triangolare; alla lavagna (1) omogeneità, (2) positività, (3) triangolare, (4) Cauchy-Schwarz, e la 4) è dimostrata prima della 3).
- lavagna: «g prod. scalare con norma ‖ ‖» per «definito positivo»; il pannello «Norme e distanze» lo dice esplicitamente.

## Controllo dei conti con SymPy
Script in cartella temporanea (`verifica_l20.py`). Risultati:
- S′ = ᵗMSM per S simmetrica e M qualsiasi, 2 × 2 e 3 × 3 simboliche ✓.
- S = ( 1 2 ; 2 3 ), M = ( 0 1 ; 1 1 ): SM = ( 2 3 ; 3 5 ), ᵗMSM = ( 3 5 ; 5 8 ) ✓.
- I₂ e diag(4, 1) con M = diag(2, 1): ᵗMSM = diag(4, 1) ✓; det 1 ≠ 4, traccia 2 ≠ 5 ✓.
- det(ᵗMSM) = det(M)² det S ✓.
- q_S per ( 3 2 ; 2 5 ), per la 3 × 3 della lavagna e matrice di q = −x₁² + 2x₁x₂ + 4x₁x₃ − x₃² ✓; Esempi 20.2, 20.5, 20.9 delle dispense ✓.
- Cauchy-Schwarz con a = ‖w‖², b = −g(v, w): a²A + 2abC + b²D = D(AD − C²) ✓.
- aggiunte per i capitoli (non in lezione): ‖(3, 4)‖ = 5; d((1, 2), (4, 6)) = 5; con S = ( 2 1 ; 1 1 ) ‖(1, −1)‖ = 1 e ‖e₁‖ = √2; v = (1, 2), w = (3, −1): |⟨v, w⟩| = 1 ≤ √5·√10 ≈ 7,07 e ‖v + w‖ = √17 ≈ 4,12 ≤ √5 + √10 ≈ 5,40; ( 3 2 ; 2 5 ) ha autovalori 4 ± √5 > 0 e q_S = 3(x₁ + ⅔x₂)² + (11/3)x₂², quindi è definita positiva; Esercizio 20.13: q = 2x₁² + 2x₁x₂ + 2x₂², norme di e₁, e₂ = √2, cos ϑ = 1/2, ϑ = π/3, matrice nella base {(1, 1), (1, −1)} = ( 6 0 ; 0 2 ).

Errori e sviste del docente:
- **dimostrazione di Cauchy-Schwarz (≈ 83:00 – 84:40)**: dalla scelta a = ‖w‖², b = −g(v, w) si ottiene 0 ≤ ‖w‖²(‖v‖²‖w‖² − g(v, w)²); alla lavagna si scrive subito 0 ≤ ‖v‖²‖w‖² − g(v, w)², cioè si divide per ‖w‖² senza dire che serve w ≠ 0 (il caso w = 0 è banale: 0 ≤ 0). La lettera nella scelta di a si legge male (‖w‖² o ‖v‖²): solo a = ‖w‖² funziona. [audio da controllare]
- nella Prop. sulla norma manca ‖0‖ = 0 (le dispense lo scrivono); non è un errore, la 2) parla solo di v ≠ 0.
- la proprietà 3) della distanza è scritta d(P, Q) ≤ d(P, R) + d(R, Q): corretta (è la triangolare con R intermedio); le dispense la scrivono con i nomi scambiati.
- nessun errore nei conti numerici.

## Punti di lettura incerta
- la scelta di a nella dimostrazione di Cauchy-Schwarz (vedi sopra): scritta piccola, letta come ‖w‖².
- la prima riga della tabella ricopiata (colonna destra) è coperta dal proiettore fino a 33:00.
- nel disegno di ℝ³ le etichette x₁, x₂, x₃ dei segmenti OR, RQ, QP sono piccole; il senso (due volte Pitagora) è chiaro dalle due righe ORQ e OPQ.
- l'ultima riga della 3) (≈ 87:00): a 87:20 il simbolo davanti a (‖v‖ + ‖w‖)² sembra un ≤, a 91:00 si legge chiaramente =.

## Note sulla trascrizione audio
Non disponibile al momento della stesura (trascrizione Whisper in corso in background). Da controllare quando arriva: quanto dura la pausa tagliata, cosa dice il docente sulla congruenza (relazione di equivalenza, invarianti: probabilmente anticipa la segnatura), sulla scelta di a in Cauchy-Schwarz e sulle proprietà della distanza, e se annuncia gli angoli per la lezione successiva.
