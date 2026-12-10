# Algebra lineare, Lezione 22: Lo Spazio Euclideo I (lavagne dalla registrazione Webex del 2025, prof. Radeschi)

Fonte: video della registrazione Webex del 26 nov 2025 linkata su Moodle per L22, file `audio/algebra_L22_2025.mp4` (88 min 10 s, 1920×1080). **La pausa è tagliata dal video**: nel fotogramma di 48:14 (2894 s) le lavagne sono quelle di prima (a destra «Riassumendo… Def. A ∈ M(n) è detta ORTOGONALE se ᵗAA = I», a sinistra il conto di ᵗAS′A = S), in quello di 48:16 (2896 s) la lavagna in alto a sinistra è già stata riscritta con un riepilogo e tutte le altre sono cancellate. Il docente ha la stessa maglietta prima e dopo. Il video comincia con lo schermo nero (00:00); a 00:20 sono già scritti il titolo e, in basso a destra, la scritta «LEZIONE QUESTO VENERDÌ!!»; finisce a 88:10 con il docente in piedi accanto alla cattedra, senza saluti visibili sulle lavagne.
**Trascrizione audio:** `trascrizioni/algebra_L22_2025.txt` **non ancora disponibile** quando le lavagne sono state finite (10 dic 2026: in preparazione). Per questo nel file non ci sono note [a voce]: vanno aggiunte dopo, con la trascrizione.
Fotogrammi estratti ogni 20 s (265, da 00:00 a 88:00, ultimo a 5280 s = 88:00) in una cartella temporanea. La lavagna è in 4 pannelli (2 a sinistra e 2 a destra, sopra e sotto); i due pannelli di ciascun lato scorrono in verticale (quando il docente arriva in fondo, fa salire il pannello e ne trova uno pulito sotto). **Sono stati letti tutti i 265 fotogrammi**, in 67 tavole di 4 fotogrammi consecutivi ridotti a 800×450, controllando per ogni pannello l'ultimo stato prima di cancellazioni e scorrimenti. Ritagli ingranditi a piena risoluzione (1920×1080) per le scritte piccole a: 08:20, 12:00, 14:40, 17:00 (e dopo), 20:20, 21:00, 25:00, 29:20, 32:40, 34:00, 36:20, 44:40, 46:20, 48:00, 49:40, 57:20, 61:00, 65:40, 68:20, 71:40, 73:20, 75:00, 78:40, 81:40, 82:00, 87:40. Fotogrammi aggiuntivi ogni 2 s da 48:00 a 48:18 (per localizzare il taglio della pausa).

Convenzioni (come per L21):
- I tempi senza altra indicazione sono quelli dei fotogrammi (mm:ss).
- **[a voce]**: nessuna in questo file (trascrizione assente, vedi sopra).
- **[verifica]** indica un controllo fatto a posteriori con SymPy, non presente in lezione.
- «( a b ; c d )» indica la matrice con righe (a b) e (c d), «( a ; b )» il vettore colonna. Il prodotto scalare alla lavagna è scritto **g(v, w)**; g_S è il prodotto scalare associato alla matrice simmetrica S (g_S(v, w) = ᵗv S w, da L19–L21). Le colonne di una matrice A sono scritte con apice, A¹, …, Aⁿ (non sono potenze). «ᵗA» = trasposta.
- I vettori sono scritti v, v′ (con la lettera «υ» a mano); gli assi «e₁, e₂» sono i vettori della base canonica B = {e₁, e₂}.

## Titolo e premessa (00:20 – 02:40)
(pannello in basso a sinistra; a destra, nel pannello in basso, la scritta «LEZIONE QUESTO VENERDÌ!!» che resta fino a ≈ 14:30 e poi viene cancellata)
**LEZIONE 22. LO SPAZIO EUCLIDEO, I**
(scritto a 01:00 – 01:40:) In queste lezioni, ℝⁿ ha il prodotto scalare Euclideo
(«Euclideo» è scritto a destra, un po' più in basso, sotto «scalare»)

## Isometrie del piano: 1) rotazioni (02:40 – 10:40)
(pannello in basso a sinistra; a ≈ 05:30 fatto scorrere in alto, a ≈ 09:10 il docente prosegue nel pannello sotto)
**ISOMETRIE DEL PIANO** (sottolineato)
**① ROTAZIONI**  Rot_θ = L_A : ℝ² ⟶ ℝ²
(disegno, 03:00 – 04:00, a destra: gli assi cartesiani, un vettore v, il suo ruotato di un angolo θ intorno all'origine, con un arco di cerchio tratteggiato tra i due e la scritta «Rot_θ v»)
B = {e₁, e₂} base canonica  (scritto a 04:20)
A = [Rot_θ]^B_B = [ Rot_θ e₁ | Rot_θ e₂ ]  (scritto a 04:40 – 05:20)
(disegno completato a 05:40 – 07:40, sopra l'asse e₁: i vettori e₁ ed e₂, i loro ruotati Rot_θ e₁ e Rot_θ e₂, con gli angoli θ segnati tra e₁ e Rot_θ e₁, tra e₂ e Rot_θ e₂ e tra Rot_θ e₁ e Rot_θ e₂; a 07:00 – 08:20 vengono scritte le componenti:)
Rot_θ e₁ = ( cos θ ; sin θ )   Rot_θ e₂ = ( −sin θ ; cos θ )
(da 09:20, nel pannello sotto, dopo lo scorrimento)
A = [Rot_θ]^B_B = ( cos θ  −sin θ ; sin θ  cos θ )  (a sinistra di «A =» una piccola freccia verso il basso, che rimanda alla riga «A = [Rot_θ e₁ | Rot_θ e₂]»)
( Oss. det A = cos²θ + sin²θ = 1 )  (scritto a 10:00 – 10:20)

[verifica] Rot_θ ha determinante 1 e ᵗRot_θ Rot_θ = I (SymPy) ✓.

## Isometrie del piano: 2) riflessioni (10:40 – 14:20)
(pannello in basso a sinistra, sotto una riga orizzontale di separazione; a ≈ 12:20 il pannello viene fatto scorrere in alto)
**② RIFLESSIONI**  Rif_θ = L_A : ℝ² ⟶ ℝ²
(disegno, 11:20 – 12:00: gli assi, una retta r che forma un angolo θ/2 con l'asse x, un vettore v e il suo riflesso, un tratto più spesso tra v e il riflesso a indicare la perpendicolare a r, con la scritta «Rif_θ v»)
Rif_θ riflette punti rispetto alla retta r ad un angolo θ/2 dall'asse x  (scritto a 12:40 – 13:20)
A = [Rif_θ]^B_B = ?  (13:40)

## Ricerca della matrice della riflessione: schema con le rotazioni (14:40 – 20:20)
(pannelli di destra, in alto e in basso; a ≈ 15:20 la lavagna in basso viene fatta salire e nasce un secondo disegno sotto)
Quattro disegni con gli assi, uno per riquadro:
- in alto a sinistra: assi, la retta r a θ/2 dall'asse x, un punto P;
- in alto a destra: assi, la retta r′ coincidente con l'asse x, un punto P′;
- in basso a destra: assi, r′ = asse x, e il punto P″ (specchiato di P′ rispetto all'asse x);
- in basso a sinistra: assi, r a θ/2, il punto P‴ = Rif_θ(P).
Frecce tra i disegni:
- da «P» a «P′»: freccia ondulata con la scritta Rot_{−θ/2}  (si ruota il piano di −θ/2, così r va sull'asse x);
- da «P′» a «P″»: freccia con la scritta Rif₀  (la riflessione rispetto all'asse x);
- da «P″» a «P‴»: freccia ondulata con la scritta Rot_{θ/2}  (si ruota di nuovo di θ/2, riportando r al suo posto).
(Scritto da 14:40 a 19:00; il significato delle frecce è ricostruito dalle scritte e dall'ordine dei disegni, va confermato con la trascrizione.)

## Rif_θ = Rot_{θ/2} ∘ Rif₀ ∘ Rot_{−θ/2} e la sua matrice (20:00 – 26:00)
(pannello in basso a destra, a sinistra scritto a 19:40 – 21:00; a ≈ 23:50 il pannello viene fatto salire; a ≈ 25:10 i disegni sopra sono scorsi)
Rif_θ = Rot_{θ/2} ∘ Rif₀ ∘ Rot_{−θ/2}
[Rif_θ]^B_B = [Rot_{θ/2}]^B_B · [Rif₀]^B_B · [Rot_{−θ/2}]^B_B  (una piccola «⟨» sopra il primo segno di uguale, rimando alla riga sopra)
Osserviamo: Rif₀ ( x ; y ) = ( x ; −y ) ⇝ Rif₀ e₁ = e₁, Rif₀ e₂ = −e₂
⇝ [Rif₀]^B_B = [ Rif₀ e₁ | Rif₀ e₂ ] = ( 1 0 ; 0 −1 )
⇒ [Rif_θ] = ( cos θ/2  −sin θ/2 ; sin θ/2  cos θ/2 ) ( 1 0 ; 0 −1 ) ( cos(−θ/2)  −sin(−θ/2) ; sin(−θ/2)  cos(−θ/2) ) = ( cos θ  sin θ ; sin θ  −cos θ )
(il prodotto è scritto fino a 24:40; il risultato finale (cos θ sin θ ; sin θ −cos θ) compare in fondo al pannello a 25:00 – 25:40, ma la lavagna è tagliata dal bordo destro del video; la matrice si legge per intero nel riepilogo seguente)

[verifica] Con SymPy: Rot_{θ/2} · diag(1, −1) · Rot_{−θ/2} = ( cos θ  sin θ ; sin θ  −cos θ ) ✓; il determinante è −1 e la matrice è ortogonale; fissa il vettore (cos θ/2, sin θ/2) cioè la retta r ✓.

## Riepilogo sulle riflessioni (26:00 – 27:00)
(pannello in basso a destra, dopo aver cancellato a ≈ 25:40 il pannello dei disegni)
Riassumendo:
Rif_θ = L_A, con A = ( cos θ  sin θ ; sin θ  −cos θ )

## Def.: isometria tra spazi con prodotto scalare (27:00 – 29:00)
(stesso pannello, sotto una riga orizzontale, scritto a 27:00 – 29:00)
**Def.** V, V′ sp. vettoriali su ℝ, con prodotti scalari g, g′ def. positivi (la fine «positivi» è tagliata dal bordo destro)
Una mappa lineare T : V → V′ è una ISOMETRIA se ∀ v₁, v₂ ∈ V
g′(Tv₁, Tv₂) = g(v₁, v₂)

(Differenza rispetto alla dispensa, Def. 22.5: là un'isometria è un **isomorfismo** T che preserva il prodotto scalare; alla lavagna si dice solo «mappa lineare», senza chiedere che T sia invertibile. Per g definito positivo T è comunque iniettiva; se dim V′ > dim V non sarebbe suriettiva. Il docente non lo dice.)

## Prop.: caratterizzazioni delle isometrie (29:20 – 36:20)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 29:00 il pannello «Rif₀, Rot…» e aver fatto scorrere in alto a ≈ 34:00; scritto a 30:00 – 34:20)
**Prop.** V, V′ sp. vett. su ℝ, g, g′ prodotti scalari def. pos. Allora
① T : V → V′ lineare e B = {v₁, …, vₙ} ⊆ V base
⟹ T isometria ⟺ g′(Tvᵢ, Tvⱼ) = g(vᵢ, vⱼ)
② T : V → V′ lineare, allora sono equivalenti:
 ⓐ T isometria
 ⓑ T preserva le norme ∀ v ∈ V, ‖Tv‖ = ‖v‖
 ⓒ T preserva le distanze ∀ v₁, v₂ ∈ V, d(v₁, v₂) = d(Tv₁, Tv₂)
(Solo enunciata, senza dimostrazione alla lavagna. Il «⟹» all'inizio della riga ① è da leggere come «allora». Corrisponde alle Prop. 22.6 e 22.7 delle dispense.)

## Quali condizioni impone l'essere isometria sulla matrice? (36:20 – 48:14)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 36:20 il pannello della Prop.; a ≈ 38:20 il pannello è fatto scorrere in alto; il docente scrive a 36:40 – 38:40 e 38:20 – 44:40)
**QUALI CONDIZIONI IMPONE L'ESSERE UNA ISOMETRIA SULLA MATRICE ASSOCIATA?**
L_A : ℝⁿ_{g_S} ⟶ ℝⁿ_{g_S′}  (sotto le due ℝⁿ, scritti g_S e g_S′)  ⟹ Se L_A è una isometria, cosa ci dice questo su A?
L_A isometria ⟺ g_S′(L_A eᵢ, L_A eⱼ) = g_S(eᵢ, eⱼ) = ᵗeᵢ S eⱼ = Sᵢⱼ
B = {e₁, …, eₙ} base canonica
g_S′(A eᵢ, A eⱼ) = ᵗ(A eᵢ) S′ (A eⱼ) = ᵗeᵢ (ᵗA S′ A) eⱼ = (ᵗA S′ A)ᵢⱼ
⟺ **ᵗA S′ A = S**  (riquadrato; scritto a 43:40 – 44:40)
(Il «⟺» è usato due volte: dall'uguaglianza su tutti gli indici i, j segue l'uguaglianza fra matrici. Si usa la Prop. ① per ridursi alla base canonica.)

[verifica] Con SymPy: per ogni A generica e S′ = ( 2 1 ; 1 2 ), g_S′(Av, Aw) = ᵗv (ᵗA S′ A) w ✓, e (ᵗA S′ A)ᵢⱼ = g_S′(A eᵢ, A eⱼ) ✓.

## Riassumendo: caso euclideo e matrici ortogonali (44:40 – 48:14)
(pannello a destra, scritto a 44:40 – 48:14)
Riassumendo:
**Prop.** L_A : ℝⁿ_{g_S} ⟶ ℝⁿ_{g_S′} è isometria ⟺ ᵗA S′ A = S
In particolare, se g_S = g_S′ sono il prodotto Euclideo (S = S′ = Iₙ) ⟹ L_A è isometria ⟺ **ᵗA A = Iₙ**  (riquadrato)
**Def.** A ∈ M(n) è detta ORTOGONALE se ᵗA A = I  (scritto a 48:00 – 48:14; il «Def. A∈M(n)» è scritto un po' più in basso del resto, sotto la riga «In particolare»)

**Pausa: tagliata (tra 48:14 e 48:16).**

## Ripresa: riepilogo riscritto (48:16 – 49:20)
(pannello in alto a sinistra, scritto durante la pausa; il proiettore copre il bordo destro. Letto a 48:16 – 49:00, con il docente ancora all'altra lavagna)
Rot_θ = L_A con A = ( cos θ  −sin θ ; sin θ  cos θ ),  Rif_θ = L_A con A = ( cos θ  sin θ ; sin θ  −cos θ )  (la matrice della riflessione è in parte coperta dal proiettore)
T : V → V′ è isometria ⟺ g′(Tv₁, Tv₂) = g(v₁, v₂)  ∀ v₁, v₂ ∈ V
 ⟺ ‖Tv‖ = ‖v‖  ∀ v ∈ V
 ⟺ d(v, v′) = d(Tv, Tv′)  ∀ v, v′ ∈ V
T = L_A : ℝⁿ_{g_S} → ℝⁿ_{g_S′} è isometria ⟺ ᵗA S′ A = S
T = L_A : ℝⁿ_{eucl} → ℝⁿ_{eucl} è isometria ⟺ ᵗA A = I ⟺ A è ORTOGONALE  (sotto le due ℝⁿ, scritto «g_eucl»)
(In mezzo, a destra, restano visibili le tracce cancellate del disegno della rotazione.)

## Osservazione e Prop. sulle matrici ortogonali (49:20 – 57:20)
(pannello in basso a sinistra; a ≈ 52:20 fatto salire un po' (il pannello si sposta per fare spazio); scritto a 49:20 – 57:00)
**Oss.** A ortogonale ⟺ A⁻¹ = ᵗA  (scritto a 49:20 – 50:40)
**Prop.** A = ( A¹ … Aⁿ ) è ortogonale ⟺ A¹, …, Aⁿ ∈ ℝⁿ sono una base ORTONORMALE  (la base ortonormale è quella di ℝⁿ rispetto al prodotto euclideo; scritto a 51:00 – 52:20)
**Dim.** A ortogonale ⟺ ᵗA A = Iₙ  (52:20 – 52:40)
A = ( A¹ … Aⁿ ) ⇝ ᵗA = ( ᵗA¹ ; … ; ᵗAⁿ ) (le righe ᵗA¹, …, ᵗAⁿ, raccolte da una graffa a destra)  (53:00 – 53:40)
( 1 0 ; 0 1 ) = Iₙ = ᵗA A = ( ᵗA¹ ; … ; ᵗAⁿ ) · ( A¹ | … | Aⁿ ) = ( g(A¹, A¹)  g(A¹, A²)  … ; … ; g(Aⁿ, Aⁿ) )  (54:00 – 56:00; la matrice dei prodotti scalari è scritta solo con il primo elemento, il secondo della prima riga e l'ultimo, con puntini al posto degli altri; a sinistra del primo «Iₙ» una piccola matrice identità 2 × 2)
(pannello a destra, scritto a 56:20 – 57:00 e a 56:40 sul bordo sinistro del pannello:)
⟹ g(Aⁱ, Aⁱ) = 1 ⇝ ‖Aⁱ‖ = 1
 g(Aⁱ, Aʲ) = 0  j ≠ i ⇝ Aⁱ ⊥ Aʲ
(Questi sono i prodotti degli elementi della matrice identità: 1 sulla diagonale, 0 fuori. Si legge quindi «le colonne sono unitarie e a due a due ortogonali», cioè una base ortonormale. La freccia a sinistra «⟹» a inizio riga ricollega alla matrice a sinistra.)

[verifica] Con SymPy, per una A generica 3 × 3: (ᵗA A)ᵢⱼ = Aⁱ · Aʲ per ogni i, j ✓.

## Prop.: le isometrie di ℝ² sono rotazioni e riflessioni (57:40 – 66:20)
(pannello in basso a destra, sotto una riga orizzontale; il pannello è fatto scorrere in alto a ≈ 61:00 e di nuovo a ≈ 62:20; scritto a 57:40 – 65:40; il docente a 61:00 cancella il pannello sotto e scrive a 61:40 – 65:00)
**Prop.** Isometrie di ℝ² sono ROTAZIONI & RIFLESSIONI
**Dim.** L_A : ℝ² → ℝ² isometria ⟹ A è ortogonale, A = ( A¹ | A² )
⇝ A¹, A² base ortonormale di ℝ²
⇝ ① ‖A¹‖ = 1
⇝ ② A¹ ortog. a A² ⇝
(disegno: gli assi con la circonferenza unitaria, il vettore A¹ = ( cos θ ; sin θ ) sulla circonferenza, con l'angolo θ dall'asse x; la retta perpendicolare per l'origine con le due direzioni (A¹)^⊥, e a sinistra la scritta «Span ( −sin θ ; cos θ )» per (A¹)^⊥; due frecce sulla retta perpendicolare)
⇝ A² = λ ( −sin θ ; cos θ )  (scritto a 62:20 – 62:40)
③ ‖A²‖ = 1 = ‖ λ ( −sin θ ; cos θ ) ‖ = |λ| · 1 ⟹ λ = ±1  (scritto a 63:00 – 64:00)
⇝ Se λ = 1 ⇝ A = ( A¹ | A² ) = ( cos θ  −sin θ ; sin θ  cos θ ) ⇝ L_A = Rot_θ
⇝ Se λ = −1 ⇝ A = ( cos θ  sin θ ; sin θ  −cos θ ) ⇝ L_A = Rif_θ  (scritto a 64:20 – 65:40)

[verifica] ( cos θ ; sin θ ) · ( −sin θ ; cos θ ) = 0, e le due matrici finali sono ortogonali con determinante +1 e −1 ✓ (SymPy). La dimostrazione scrive solo «isometria ⟹ rotazione o riflessione»; l'implicazione inversa (Rot_θ e Rif_θ sono isometrie) è già nelle matrici ortogonali (colonne ortonormali).

## Isometrie di ℝ³ (66:20 – 68:00)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 65:40 il pannello «Oss. A ortogonale…»; scritto a 66:20 – 68:00; a ≈ 68:00 fatto scorrere in alto)
**FATTO:** T : ℝ³ → ℝ³ isometria è:
① Rotazione  (disegno a destra, in alto: un piano a forma di parallelogramma attraversato da una retta r, con una freccia curva intorno alla retta che indica la rotazione)
② Riflessione  (disegno: un piano a forma di parallelogramma, un vettore v che esce dal piano e la sua riflessione, con una freccia tratteggiata che va dal piano verso il basso)
(Il «Fatto» è scritto senza dimostrazione. La dispensa (Teor. 22.13) dice che ogni isometria di ℝ³ è una **rotazione o un'antirotazione**, cioè una rotazione composta con una riflessione rispetto al piano perpendicolare all'asse; alla lavagna c'è solo «rotazione» e «riflessione», quindi l'elenco è incompleto (per esempio −I non è né l'una né l'altra) a meno che il docente non completi a voce: **da controllare con la trascrizione**.)

## Prodotto vettoriale in ℝ³: definizione (68:40 – 72:20)
(pannello in basso a sinistra, scritto a 68:40 – 71:40; i pannelli sopra mostrano ancora il «Fatto»)
**PRODOTTO VETTORIALE IN ℝ³**
Dati v = ( x ; y ; z ) e v′ = ( x′ ; y′ ; z′ ) definiamo il PRODOTTO VETTORIALE di v e v′ come
v × v′ = ( yz′ − zy′ ; zx′ − xz′ ; xy′ − yx′ ) ∈ ℝ³

[verifica] Coincide con il prodotto vettoriale di SymPy (`Matrix.cross`) ✓.

## Oss.: il prodotto vettoriale e i determinanti (72:00 – 73:00)
(pannello in alto a sinistra, dopo aver fatto scorrere i pannelli a ≈ 71:50; scritto a 72:00 – 72:40)
**Oss.** v × v′ = ( d₁ ; d₂ ; d₃ ) con d₁ = det ( y y′ ; z z′ ), d₂ = −det ( x x′ ; z z′ ), d₃ = det ( x x′ ; y y′ )

[verifica] d₁, d₂, d₃ così definiti danno proprio le componenti della formula sopra ✓.

## Regola «mnemonica» (via Laplace) e esempio (73:00 – 78:40)
(pannello in basso a sinistra, poi fatto salire a ≈ 76:20; scritto a 73:00 – 76:00 e a 76:20 – 77:40)
**Regola «mnemonica»** (una freccia verso il basso con «Laplace» scritto a destra, che punta alla colonna ( e₁ ; e₂ ; e₃ ))
v × v′ = det ( x x′ e₁ ; y y′ e₂ ; z z′ e₃ ) = det ( y y′ ; z z′ ) e₁ − det ( x x′ ; z z′ ) e₂ + det ( x x′ ; y y′ ) e₃  (lo sviluppo di Laplace rispetto all'ultima colonna; i tre determinanti 2 × 2 sono cerchiati/sottolineati)
**Es.** calcolare ( 1 ; 1 ; 0 ) × ( 2 ; 0 ; 1 ) = det ( 1 2 e₁ ; 1 0 e₂ ; 0 1 e₃ ) = 1·e₁ − 1·e₂ + (−2)·e₃ = ( 1 ; −1 ; −2 )

[verifica] SymPy: (1, 1, 0) × (2, 0, 1) = (1, −1, −2) ✓; lo sviluppo del determinante «misto» con e₁, e₂, e₃ dà esattamente la formula della definizione ✓.

## Prop.: v × v′ è ortogonale a v e a v′ (79:00 – 83:40)
(pannello in basso a destra, dopo aver cancellato a ≈ 77:20 il pannello delle isometrie del piano; scritto a 79:00 – 82:20; a ≈ 82:20 fatto salire)
**Prop.** v × v′ è ORTOGONALE sia a v, che a v′
**Dim.** g(v × v′, v) = x · det ( y y′ ; z z′ ) − y det ( x x′ ; z z′ ) + z det ( x x′ ; y y′ )
 = det ( x x′ x ; y y′ y ; z z′ z ) (una freccia verso il basso sopra la terza colonna, a ricordare lo sviluppo di Laplace sulla terza colonna) = 0
(la dimostrazione è scritta solo per v; per v′ si ripete lo stesso, e per questo è scritto, in fondo al pannello, un segno «}» con una riga corta a lato)
**Cor.** v × v′ è ORTOGONALE a Span(v, v′)  (scritto a 83:20 – 83:40)
(disegno, 82:20 – 83:00: un parallelogramma tracciato come un piano Span(v, v′) con i vettori v e v′ uscenti da un vertice e la freccia v × v′ perpendicolare al piano; accanto alla freccia la scritta «v × v′» e a destra «Span(v, v′)»)

[verifica] SymPy: ( v × v′ ) · v = 0 e ( v × v′ ) · v′ = 0 identicamente; lo sviluppo x·d₁ − y·( … ) + z·d₃ è il determinante con due colonne uguali, che vale 0 ✓.

## Prop.: v × v′ = 0 ⟺ v, v′ lin. dip. (83:20 – 86:00)
(pannello in basso a destra, dopo aver cancellato a ≈ 83:20 il pannello delle isometrie del piano; scritto a 83:40 – 86:00)
**Prop.** v × v′ = 0 ⟺ v, v′ sono lin. dip.
 (cioè multipli l'uno dell'altro)  (scritto a 85:00 – 86:00)
(Solo enunciata, senza dimostrazione alla lavagna. «Multipli l'uno dell'altro» è impreciso se uno dei due vettori è nullo: per esempio v = 0, v′ ≠ 0 sono dipendenti, ma v′ non è un multiplo di v (lo è solo v di v′); è corretto dire «uno dei due è multiplo dell'altro».)

## Corollario: base di ℝ³ (86:00 – 88:10)
(pannello in basso a destra, scritto a 86:00 – 87:40)
↓ (una freccia verso il basso dalla Prop. sopra)
**Cor.** v, v′ lin. indip. ⟹ v, v′, v × v′ formano una base di ℝ³  (sotto v, v′ è scritto «ind», sotto v × v′ è scritto «≠ 0»)
(Il video finisce a 88:10 con il docente accanto alla cattedra.)

[verifica] Con SymPy: ‖v × v′‖² = ‖v‖²‖v′‖² − (v · v′)², che è nullo se e solo se v, v′ sono dipendenti ✓; quindi v × v′ ≠ 0 e, essendo ortogonale a Span(v, v′), non sta in quel piano: v, v′, v × v′ sono indipendenti ✓.

## Errori e sviste del docente
- **Def. di isometria (≈ 27:00 – 29:00):** si dice «mappa lineare T» con g′(Tv₁, Tv₂) = g(v₁, v₂); la dispensa chiede un **isomorfismo** (Def. 22.5). Con g def. positivo T è iniettiva, ma non è detto che sia suriettiva se dim V′ > dim V. Non è un errore di calcolo, ma una differenza da ricordare per l'esame.
- **Il «Fatto» sulle isometrie di ℝ³ (≈ 66:20 – 68:00):** alla lavagna c'è solo «① Rotazione, ② Riflessione». La dispensa (Teor. 22.13) dice «rotazione o antirotazione» (rotazione composta con la riflessione rispetto al piano perpendicolare all'asse). L'elenco della lavagna è incompleto (manca l'antirotazione, per esempio −I). Da verificare se il docente lo completa a voce.
- **«Multipli l'uno dell'altro» (≈ 85:00):** per v × v′ = 0 ⟺ v, v′ dipendenti, l'espressione è imprecisa se uno dei due vettori è nullo.
- **Dim. di v × v′ ⊥ v (≈ 81:00 – 82:20):** si dimostra solo l'ortogonalità a v; per v′ si dice «analogamente» (nella dispensa si scrive allo stesso modo).
- **Dim. «isometrie di ℝ² sono rotazioni e riflessioni» (≈ 61:40 – 65:40):** si dimostra solo isometria ⟹ rotazione o riflessione, scegliendo θ con A¹ = (cos θ ; sin θ). L'implicazione inversa non è scritta.
- **«Prop.» con «A¹, Aⁿ ∈ ℝⁿ sono una base ortonormale» (≈ 51:00):** non si dice che la base è per il prodotto euclideo, che è quello fissato nella premessa («In queste lezioni, ℝⁿ ha il prodotto scalare Euclideo»).
- **Quali condizioni…, passaggio ᵗA S′ A = S (≈ 43:00 – 44:40):** il «⟺» tra g_S′(A eᵢ, A eⱼ) = Sᵢⱼ per ogni i, j e l'uguaglianza fra matrici è usato senza commento; è corretto.
- Nessun errore di calcolo: tutti i conti (Rif_θ = Rot_{θ/2} Rif₀ Rot_{−θ/2} = ( cos θ sin θ ; sin θ −cos θ ), il prodotto vettoriale (1 ; −1 ; −2), l'identità con Laplace, λ = ±1) sono corretti.

## Confronto con le dispense (cap. 22 «Lo Spazio Euclideo I»)
La lezione segue l'ordine delle dispense solo in parte. Alla lavagna: rotazioni (22.1–22.2) con disegno e matrice, riflessioni (22.3–22.4) con la scomposizione Rif_θ = Rot_{θ/2} Rif₀ Rot_{−θ/2} (nelle dispense c'è solo l'Osservazione sulla base B = {v₁, v₂} con la matrice diag(1, −1)); Def. 22.5, Prop. 22.6, 22.7, 22.8 (con la dimostrazione col conto di ᵗA S′ A), Cor. 22.9, Def. 22.10, Prop. 22.11 (con la stessa dimostrazione: la prima colonna è un vettore unitario (cos θ ; sin θ), la seconda è ± il suo ortogonale), Cor. 22.12, il «Fatto» di 22.13, poi il prodotto vettoriale (22.14, con la regola mnemonica), 22.15, 22.16 e 22.17. Notazioni diverse: dispense ⟨v, w⟩ e «An», lavagna g(v, w) e A¹, …, Aⁿ; il termine «antirotazione» non compare alla lavagna. La Prop. 22.16 nelle dispense è dimostrata (d₁ = d₂ = d₃ = 0 ⟺ rk A ≤ 1); alla lavagna è solo enunciata.

## Punti di lettura incerta
- La fine della riga della Def. di isometria («def. positivi») e della Prop. ① («… base») è tagliata dal bordo destro del video o coperta dal proiettore.
- Il risultato finale del prodotto di tre matrici ( = ( cos θ sin θ ; sin θ −cos θ ) ) è tagliato a destra in 25:00 – 25:40; si legge per intero nel riepilogo «Riassumendo» (26:00).
- I due disegni a destra di 14:40 – 19:00 hanno scritte piccole e ritagliate: Rot_{−θ/2}, Rif₀, Rot_{θ/2}, P, P′, P″, P‴ = Rif_θ(P); l'ordine e il significato delle frecce è ricostruito.
- Il disegno dei due piani del «Fatto» è poco chiaro (parallelogramma, retta r, freccia curva; parallelogramma, vettore, freccia tratteggiata) e il suo scopo va confermato con la trascrizione.
- Dopo la pausa la riga «Rif_θ = L_A con A = …» in alto a sinistra è coperta in parte dal proiettore.
- A 56:20 – 57:00, il «⟹» e il segno «)» a sinistra dei prodotti scalari g(Aⁱ, Aⁱ) = 1 sono scritti in modo schematico.

## Note sulla trascrizione audio
Trascrizione non disponibile al momento della stesura (10 dic 2026: in preparazione): mancano tutte le note [a voce], in particolare: il significato preciso dei disegni di 14:40 – 19:00, l'eventuale completamento del «Fatto» sulle isometrie di ℝ³ (antirotazioni), l'orario e il motivo della pausa, il senso della scritta «LEZIONE QUESTO VENERDÌ!!» e se il docente dimostra a voce la Prop. 22.16 (v × v′ = 0 ⟺ dipendenti) e le implicazioni lasciate sottintese.
