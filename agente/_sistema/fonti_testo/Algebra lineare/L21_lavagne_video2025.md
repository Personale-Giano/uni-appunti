# Algebra lineare, Lezione 21: Prodotti scalari III (lavagne dalla registrazione Webex del 2025, prof. Radeschi)

Fonte: video della registrazione Webex del 24 nov 2025 linkata su Moodle per L21, file `audio/algebra_L21_2025.mp4` (95 min 08 s, 1920×1080). **La pausa è tagliata dal video**: nel fotogramma di 51:30 le lavagne sono ancora tutte piene (Def. di somma diretta, Prop. V = U ⊕ U⊥ con il disegno della proiezione ortogonale, calcolo di U₁⊥), in quello di 51:32 sono già tutte cancellate e nel pannello in basso a sinistra c'è già scritto il riepilogo «Dato U ≤ V sottospazio allora V = U ⊕ U⊥ …» con il disegno di u₁, u₂. Il docente ha lo stesso maglione prima e dopo. Il video comincia con lo schermo nero (00:00) e con il titolo e la riga «Prev.» già scritti a 00:20; finisce a 95:08 subito dopo il risultato finale dell'esempio (pr_U(v) = (2/3 ; 4/3 ; 2/3)), senza saluti visibili.
**Trascrizione audio:** `trascrizioni/algebra_L21_2025.txt` **non ancora disponibile** quando le lavagne sono state finite (2 dic 2026: in coda dopo altre trascrizioni). Per questo nel file non ci sono note [a voce]: vanno aggiunte dopo, con la trascrizione.
Fotogrammi estratti ogni 20 s (286, da 00:00 a 95:00), in una cartella temporanea. La lavagna è in 4 pannelli scorrevoli (alto/basso, sinistra/destra). **Sono stati letti tutti i 286 fotogrammi**, in 72 tavole di 4 fotogrammi consecutivi ridotti a 800×450, controllando per ogni pannello l'ultimo stato prima di cancellazioni e scorrimenti. Ritagli ingranditi a piena risoluzione per le scritte piccole a: 03:00, 06:40, 11:40, 18:40, 26:20, 28:00, 36:40, 39:40, 46:20, 51:00, 56:00, 56:20, 62:40, 69:00, 72:20, 78:40, 85:20, 86:40, 95:00. Fotogrammi aggiuntivi ogni 2 s da 51:20 a 51:38 (per localizzare il taglio della pausa) e l'ultimo fotogramma a 95:07.

Convenzioni (come per L19):
- I tempi senza altra indicazione sono quelli dei fotogrammi (mm:ss).
- **[a voce]**: nessuna in questo file (trascrizione assente, vedi sopra).
- **[verifica]** indica un controllo fatto a posteriori con SymPy, non presente in lezione.
- «( a b ; c d )» indica la matrice con righe (a b) e (c d), «( a ; b )» il vettore colonna. Il prodotto scalare alla lavagna è scritto **g(v, w)** (non ⟨v, w⟩ come in L19); g_S è il prodotto scalare associato alla matrice simmetrica S (g_S(v, w) = ᵗv S w, da L19). «≤» tra spazi = «è sottospazio di». La proiezione è scritta pr_U(v), e pr_u(v) quando U = Span(u).

## Titolo e richiami: norma e distanza (00:00 – 02:40)
(pannello in basso a sinistra; a ≈ 07:00 fatto scorrere in basso sotto il pannello di Cauchy–Schwarz)
**LEZIONE 21. PRODOTTI SCALARI III**
**Prev.** V sp. vett. su ℝ, g: V × V ⟶ ℝ prodotto scalare
g è DEFINITO POSITIVO se ∀ v ∈ V, v ≠ 0, g(v, v) > 0
(scritto a 01:20 – 02:00:)
⇝ v ∈ V ⟹ NORMA ‖v‖ = √g(v, v)
P, Q ∈ V ⟹ DISTANZA d(P, Q) = ‖P − Q‖

(La fine della prima riga «prodotto scalare» è leggibile a 00:20 – 01:20, poi è coperta dal proiettore.)

## Disuguaglianza di Cauchy–Schwarz e angolo (02:40 – 07:00)
(pannello in basso a sinistra, scritto a 02:40 – 06:40; a ≈ 04:40 fatto scorrere in alto)
**DISUGUAGLIANZA DI CAUCHY-SCHWARZ**
∀ v, w ∈ V   |g(v, w)| ≤ ‖v‖ ‖w‖   ⊛
Se v, w ≠ 0, posso riscrivere ⊛ come
| g(v, w) / (‖v‖ ‖w‖) | ≤ 1 ⟹ g(v, w) / (‖v‖ ‖w‖) = cos θ, per un unico θ ∈ [0, π]
**Def.** Dati v, w ∈ V, l'ANGOLO TRA v & w è l'unico θ ∈ [0, π] t.c. cos θ = g(v, w) / (‖v‖ ‖w‖)

(La disuguaglianza è solo enunciata, senza dimostrazione alla lavagna. Sotto la frazione della seconda riga c'è un piccolo segno di sottolineatura.)

[verifica] Nulla da calcolare; si noti che la definizione di angolo usa la norma, quindi presuppone g definito positivo (riga «Prev.») e v, w ≠ 0 (detto nella riga precedente, non ripetuto nella Def.).

## Oss.: il prodotto euclideo e l'angolo classico (07:00 – 11:20)
(pannello in basso a destra, poi fatto scorrere in alto a ≈ 10:20)
**Oss.** Il prod. Euclideo può anche essere definito come v • w = ‖v‖ ‖w‖ cos θ
⇕
v • w / (‖v‖ ‖w‖) = cos θ
(a sinistra un disegno: due frecce v e w uscenti da un punto, con l'angolo θ tra loro)
⇕
L'ANGOLO definito sopra, nel caso di V = ℝ³ e g = prod. Euclideo, coincide con il concetto classico di angolo

## Esempio: angolo tra e₁ ed e₂ rispetto a g_S (11:20 – 19:00)
(pannello in basso a destra, scritto a 11:20 – 16:00; a ≈ 14:20 fatto scorrere in alto; a ≈ 16:20 il pannello «Oss.» viene cancellato e il conto prosegue sotto)
**Es.** S = ( 2 1 ; 1 2 ) ⇝ g_S prodotto scalare in ℝ²
Calcolare l'angolo θ tra ( 1 ; 0 ), ( 0 ; 1 ) rispetto a g_S
⇝ cos θ = g_S((1 ; 0), (0 ; 1)) / (‖(1 ; 0)‖ ‖(0 ; 1)‖) = (1 0)( 2 1 ; 1 2 )( 0 ; 1 ) / (‖(1 ; 0)‖ · ‖(0 ; 1)‖)
(nella matrice è cerchiato l'elemento in posizione (1, 2), cioè 1)
g_S(e₁, e₂) = S₁₂ = 1
‖e₁‖ = √g_S(e₁, e₁) = √S₁₁ = √2,   ‖(0 ; 1)‖ = √g_S(e₂, e₂) = √S₂₂ = √2 (sopra (0 ; 1) è scritto «e₂»)
(a destra un disegno: gli assi con e₁ orizzontale ed e₂ verticale, con l'angolo retto «euclideo» segnato)
(pannello sotto, 16:40 – 17:40:)
cos θ = 1 / (√2 √2) = 1/2 ⇝ θ = π/3
(a destra una circonferenza goniometrica con l'angolo π/3 segnato; sotto la riga una linea orizzontale di separazione)

[verifica] g_S(e₁, e₂) = 1, g_S(e₁, e₁) = g_S(e₂, e₂) = 2, cos θ = 1/2, θ = arccos(1/2) = π/3 ✓. S ha autovalori 1 e 3, quindi g_S è definito positivo e l'angolo ha senso (alla lavagna non è detto). Morale implicita: e₁, e₂ sono perpendicolari per il prodotto euclideo ma formano un angolo di π/3 per g_S.

## Vettori e sottospazi ortogonali (19:00 – 24:20)
(stesso pannello, sotto la riga, scritto a 19:00 – 24:00)
**Def.** v, w ∈ V si dicono ORTOGONALI / PERPENDICOLARI (le due parole una sopra l'altra) se hanno angolo θ = π/2 ⟺ g(v, w) = 0
(disegno, 21:40 – 22:20: un piano U₁ attraversato da una retta U₂ perpendicolare, con il segno dell'angolo retto, e la scritta «V = ℝ³»)
**Def.** Due sottospazi U₁, U₂ ≤ V si dicono ORTOGONALI, se ∀ u₁ ∈ U₁, ∀ u₂ ∈ U₂, g(u₁, u₂) = 0

## Complemento ortogonale (24:20 – 28:20)
(pannello in basso a destra, dopo aver cancellato a ≈ 24:20 il conto dell'esempio con S; a ≈ 28:00 fatto scorrere in alto)
(disegni, 24:40 – 25:40: a sinistra un piano tratteggiato U₁ con una retta U₂ obliqua che lo attraversa; a destra un piano orizzontale U₂ con una retta verticale U₁ che lo attraversa e alcune rette tracciate nel piano)
**Def.** Dato un sottospazio U₁ ≤ V, il COMPLEMENTO ORTOGONALE DI U₁ è
U₁⊥ = { v ∈ V | g(v, u) = 0 ∀ u ∈ U₁ }

(Il significato preciso dei due disegni, presumibilmente un esempio di sottospazi non ortogonali e uno di sottospazi ortogonali, va controllato con la trascrizione.)

## Esempio: U₁⊥ per una retta di ℝ² (28:20 – 40:20)
(stesso pannello, sotto la Def.)
**Es.** V = ℝ², g = prodotto Euclideo, U₁ = Span{( a ; b )}. Calcolare U₁⊥
(a destra un piccolo disegno: la retta U₁ con il vettore (a ; b))
(pannello in basso a destra, scritto a 30:00 – 36:20; a ≈ 32:40 fatto scorrere in alto)
( x ; y ) ∈ U₁⊥ ⟺ 0 = g(( x ; y ), λ( a ; b )) = g(( x ; y ), ( λa ; λb )) = λax + λby   ∀ λ ∈ ℝ
(sotto, aggiunto a ≈ 34:00: «λ(ax + by)»)
⟹ ( x ; y ) ∈ U₁⊥ ⟺ λax + λby = 0 ∀ λ ∈ ℝ
⟺ ax + by = 0 ⟹ ax = −by ⟹ x = −(b/a) y
⟹ ( x ; y ) = ( −(b/a) y ; y ) ⟹ U₁⊥ = { ( −(b/a) y ; y ) | y ∈ ℝ } = { ( −by ; ay ) | y ∈ ℝ } = Span( −b ; a )
(sotto il penultimo uguale: «y ⟼ ay», cioè il cambio di parametro; prima dell'ultima riga, a sinistra, un «⇒» con sotto un «⇐»)

(disegni nel pannello in basso a sinistra, 36:40 – 39:40, dopo aver cancellato il titolo e la riga «Prev.»:)
- a sinistra: assi cartesiani, la retta U₁ con il vettore (a ; b) (componenti a e b segnate), la retta U₁⊥ con il vettore (−b ; a) (componenti −b e a segnate), l'angolo retto tra le due rette e i due triangoli rettangoli uguali ruotati;
- a destra (39:00 – 39:40): lo stesso disegno con U₁ quasi orizzontale e U₁⊥ quasi verticale; a ≈ 46:00 vi vengono aggiunti U₂, un vettore v e le sue componenti u₁ (su U₁) e u₂ (su U₂), per illustrare la somma diretta.

[verifica] (−b ; a) • (a ; b) = −ab + ab = 0 ✓; ax + by = 0 ha come soluzioni proprio Span(−b ; a) ✓ (per (a, b) ≠ (0, 0)).
**Svista alla lavagna:** il passaggio x = −(b/a) y (e il cambio di parametro y ⟼ ay) richiede a ≠ 0, ma il caso a = 0 non è trattato. Il risultato finale Span(−b ; a) vale comunque per ogni (a, b) ≠ (0, 0) (se a = 0, U₁ è l'asse y e U₁⊥ = Span(−b ; 0) è l'asse x).

## Somma diretta (40:20 – 46:40)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 40:20 il pannello di Cauchy–Schwarz e dell'angolo; a ≈ 45:20 fatto scorrere in alto)
**Def.** Dato V e sottospazi U₁, U₂ diremo che V è SOMMA DIRETTA di U₁, U₂, e lo scriveremo V = U₁ ⊕ U₂, se ∀ v ∈ V ∃ u₁ ∈ U₁, u₂ ∈ U₂ unici, tali che v = u₁ + u₂
**Oss.** La definizione sopra si può generalizzare a sottospazi U₁, …, U_k, tuttavia nel caso di due sottospazi,
V = U₁ ⊕ U₂ ⟺ · ∀ v ∈ V v = u₁ + u₂ per u₁ ∈ U₁, u₂ ∈ U₂
              · U₁ ∩ U₂ = {0}
(le due condizioni una sotto l'altra, raccolte da una graffa)

(L'Oss. è solo enunciata. Il disegno illustrativo è quello di destra nel pannello sotto, vedi sezione precedente.)

## Prop.: V = U ⊕ U⊥ (46:40 – 51:30)
(pannello in basso a destra, dopo aver cancellato a ≈ 46:40 la Def. del complemento ortogonale e l'Es.; a ≈ 50:40 fatto scorrere in alto)
**Prop.** U ≤ V sottospazio, g: V × V ⟶ ℝ prodotto scalare DEFINITO POSITIVO
⟹ V = U ⊕ U⊥. In altre parole, per ogni v ∈ V ∃ unici vettori u₁ ∈ U, u₂ ∈ U⊥ tali che v = u₁ + u₂
(disegno: le rette U e U⊥, il vettore v e le sue componenti u₁ su U e u₂ su U⊥, con le proiezioni tratteggiate)
u₁ = (proiezione ORTOGONALE DI v su U)

(Nessuna dimostrazione alla lavagna. Alle 51:00 – 51:24 il docente indica di nuovo l'Oss. sulla somma diretta.)

**Pausa: tagliata (tra 51:30 e 51:32).**

## Ripresa: definizione di proiezione ortogonale (51:32 – 54:20)
(pannello in basso a sinistra; a ≈ 54:20 fatto scorrere in alto)
Dato U ≤ V sottospazio allora V = U ⊕ U⊥. In altre parole, ∀ v ∈ V ∃ unici u₁ ∈ U, u₂ ∈ U⊥ tali che v = u₁ + u₂
(disegno: assi U (orizzontale) e U⊥ (verticale), il vettore v come diagonale del rettangolo di lati u₁ e u₂; a ≈ 56:00 sotto u₁ viene aggiunto «= pr_U(v)»)
**Def.** Data la situazione sopra chiamiamo u₁ = PROIEZIONE ORTOGONALE di v su U = pr_U(v)

(Nel riepilogo dopo la pausa manca l'ipotesi «g definito positivo», presente nell'enunciato prima della pausa.)

## Prop.: la proiezione minimizza la distanza (54:20 – 61:00)
(pannello in basso a sinistra, sotto il precedente dopo lo scorrimento)
Vale la seguente proprietà:
**Prop.** Dato U ≤ V e dato v ∈ V ⟹ pr_U(v) minimizza la distanza da v su U
(pannello in basso a destra, 56:20 – 60:20:)
V ⊇ U
(disegno: tre assi (V), una retta U, il punto v cerchiato fuori da U, il piede pr_U(v) su U e il segmento da v a pr_U(v) indicato come «errore»; alcuni puntini segnano altri punti di U, più lontani da v)

(Solo enunciato e disegno, nessuna dimostrazione. Il nome «errore» anticipa l'uso per l'approssimazione, da controllare con la trascrizione.)

## Calcolo della proiezione su una retta (61:00 – 66:40)
(pannello in basso a sinistra, sotto la Prop.)
**Come calcoliamo proiezioni ortogonali?**
**Caso base**  U = Span(u)
(pannello in basso a destra, dopo che a ≈ 62:00 il disegno «V ⊇ U» è fatto scorrere in alto; poi fatto scorrere in alto a ≈ 65:40)
(disegno: assi, il vettore u, la retta U, il vettore v, l'angolo θ tra v e u, il piede pr_u(v) con l'angolo retto)
U = Span(u). Dato v ∈ V
( ‖pr_u(v)‖ = ‖v‖ cos θ = ‖v‖ · g(u, v) / (‖u‖ ‖v‖) = g(u, v) / ‖u‖   (‖v‖ cancellato sopra e sotto; tutto il conto tra una parentesi aperta, come calcolo a parte)
pr_u(v) = (g(u, v) / ‖u‖) · (u / ‖u‖) = **g(u, v) / ‖u‖² · u**   (riquadrato)

[verifica] Con u, v simbolici in ℝ³ e prodotto euclideo: (v − (v•u / u•u) u) • u = 0 ✓, quindi la formula dà davvero la componente su U = Span(u).
**Imprecisione alla lavagna:** ‖pr_u(v)‖ = ‖v‖ cos θ vale solo se θ ≤ π/2; se θ > π/2 il coseno è negativo e la lunghezza è ‖v‖ |cos θ|. La formula finale pr_u(v) = g(u, v)/‖u‖² · u è comunque giusta per ogni θ: il segno di g(u, v) dà il verso.

## Basi ortogonali e ortonormali (66:40 – 73:00)
(pannello in basso a destra, dopo aver cancellato a ≈ 66:40 il disegno «V ⊇ U»; a ≈ 70:20 fatto scorrere in alto)
**Def.** · Dato U ≤ V sottospazio, una base ortogonale di U (sottolineato) è una base B = {w₁, …, w_k} di U t.c. g(wᵢ, wⱼ) = 0 ∀ i ≠ j
· B è una base ORTONORMALE se, inoltre, ‖wᵢ‖ = 1 ∀ i ⟺ g(wᵢ, wᵢ) = 1
(pannello sotto, 71:00 – 72:20; poi fatto scorrere in alto)
**Esempio** ℝⁿ, g = prodotto euclideo
⟹ B = {e₁, …, eₙ} è base ORTONORMALE per ℝⁿ
(disegno: tre assi con e₁, e₂, e₃ e i segni degli angoli retti)

(Le lettere della base sembrano w; nella Prop. successiva sulla proiezione sono le stesse.)

## Coordinate in una base ortogonale e proiezione su un sottospazio (73:00 – 78:40)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 72:40 «Vale la seguente proprietà … Caso base»; a ≈ 76:20 fatto scorrere in alto)
**Prop.** Se B = {v₁, …, vₙ} ⊆ V base ORTOGONALE
⟹ ∀ v ∈ V, v = a₁v₁ + … + aₙvₙ con aᵢ = g(v, vᵢ) / g(vᵢ, vᵢ)
(sotto una riga orizzontale, scritto a 75:20 – 77:20:)
**Prop.** U ≤ V sottospazio, B = {w₁, …, w_k} ⊆ U base ORTOGONALE
⟹ ∀ v ∈ V, pr_U(v) = pr_{w₁}(v) + … + pr_{w_k}(v) = g(v, w₁)/g(w₁, w₁) · w₁ + … + g(v, w_k)/g(w_k, w_k) · w_k

(Entrambe solo enunciate.)

[verifica] Base ortogonale di prova {(1, 1, 0), (−1, 1, 1), (1, −1, 2)} di ℝ³ (prodotti a due a due nulli) e v = (3, −2, 5): Σ g(v, vᵢ)/g(vᵢ, vᵢ) · vᵢ = v ✓.

## Ortogonalizzazione di Gram–Schmidt (78:40 – 84:20)
(pannello in basso a destra, dopo aver cancellato a ≈ 78:40 l'esempio della base canonica; a ≈ 80:20 fatto scorrere in alto)
**ORTOGONALIZZAZIONE DI GRAM-SCHMIDT** (alla lavagna «GRAM-SMIDTH»)
Algoritmo   input: base di V {v₁, …, vₙ}, output: base ortogonale {u₁, …, uₙ}
· u₁ = v₁
· u₂ = v₂ − pr_{u₁}(v₂) = v₂ − g(v₂, u₁)/‖u₁‖² · u₁
· u₃ = v₃ − pr_{u₁}(v₃) − pr_{u₂}(v₃) = v₃ − g(v₃, u₁)/‖u₁‖² · u₁ − g(v₃, u₂)/‖u₂‖² · u₂
⋮
· u_k = vₙ − pr_{u₁}(vₙ) − pr_{u₂}(vₙ) − … − pr_{u_{n−1}}(vₙ)
(a destra un disegno: v₁ = u₁ orizzontale, v₂ obliquo, u₂ perpendicolare a u₁ ottenuto togliendo a v₂ la sua proiezione su u₁)

**Svista alla lavagna:** nell'ultima riga il primo membro è u_k, ma con vₙ e pr_{u_{n−1}} dovrebbe essere uₙ.

## Basi ortonormali da Gram–Schmidt (84:20 – 86:40)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 84:20 il riepilogo «Dato U ≤ V … pr_U(v)»; a ≈ 86:40 fatto scorrere in alto)
Se volessimo trovare una base ortoNORMALE basterebbe prendere la base ortogonale {u₁, …, uₙ} da GS e porre uᵢ′ = uᵢ / ‖uᵢ‖
⟹ {u₁′, …, uₙ′} è base ortonormale

## Esempio: proiezione su un piano di ℝ³ (86:40 – 95:08)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 86:40 le due Prop.; a ≈ 89:20 fatto scorrere in alto)
**Es.** U ≤ ℝ³, U = span{( 1 ; 1 ; 0 ), ( 0 ; 1 ; 1 )} (sotto i due vettori: v₁, v₂), calcolare proiezione ortogonale di ( 1 ; 1 ; 1 ) = v in U
① Calcolare base ORTOGONALE DI U (GS)
u₁ = v₁ = ( 1 ; 1 ; 0 ) (sottolineato);   u₂ = v₂ − g(v₂, u₁)/‖u₁‖² · u₁ = ( 0 ; 1 ; 1 ) − (1/2)·( 1 ; 1 ; 0 ) = ( −1/2 ; 1/2 ; 1 ) (sottolineato)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 91:00 «Se volessimo trovare …»; a ≈ 93:40 fatto scorrere in alto)
② Usiamo la formula
pr_U(v) = pr_{u₁}(v) + pr_{u₂}(v) = g(v, u₁)/‖u₁‖² · u₁ + g(v, u₂)/‖u₂‖² · u₂
= (2/2)·u₁ + 1/(1/4 + 1/4 + 1) · u₂ =   (i due 2 di 2/2 sbarrati)
= ( 1 ; 1 ; 0 ) + (2/3)·( −1/2 ; 1/2 ; 2/2 ) = ( 1 ; 1 ; 0 ) + ( −1/3 ; 1/3 ; 2/3 ) = ( 2/3 ; 4/3 ; 2/3 )
(l'1 di u₂ è riscritto 2/2 per fare il prodotto per 2/3)

[verifica] u₂ = (−1/2, 1/2, 1), u₁ • u₂ = 0 ✓; g(v, u₁)/‖u₁‖² = 2/2 = 1, g(v, u₂) = 1, ‖u₂‖² = 3/2, coefficiente 2/3 ✓; pr_U(v) = (2/3, 4/3, 2/3) ✓. Controlli: v − pr_U(v) = (1/3, −1/3, 1/3) è ortogonale a v₁ e v₂ ✓; con le equazioni normali ᵗA A x = ᵗA v (A = (v₁ v₂)) si ottiene lo stesso punto A x = (2/3, 4/3, 2/3) ✓; la distanza di v da U è ‖v − pr_U(v)‖ = 1/√3. I primi due vettori e u₂ coincidono con l'Esempio 21.7 delle dispense (dove si ortogonalizza anche v₃ = (1, 0, 1)).

## Errori e sviste del docente
- **U₁⊥ per U₁ = Span(a ; b) (≈ 32:40 – 36:20):** si divide per a (x = −(b/a) y) senza supporre a ≠ 0; il risultato Span(−b ; a) è giusto in ogni caso, ma il caso a = 0 andrebbe detto.
- **Proiezione su una retta (≈ 63:40 – 65:00):** ‖pr_u(v)‖ = ‖v‖ cos θ è vero solo per θ ≤ π/2; la formula finale g(u, v)/‖u‖² · u è giusta per ogni θ.
- **Gram–Schmidt (≈ 83:40):** ultima riga «u_k = vₙ − … − pr_{u_{n−1}}(vₙ)»: l'indice a sinistra dovrebbe essere n. Nel titolo «GRAM-SMIDTH» invece di Schmidt.
- **Riepilogo dopo la pausa (51:32):** «Dato U ≤ V sottospazio allora V = U ⊕ U⊥» senza l'ipotesi «g definito positivo», che prima della pausa c'era. In nessuno dei due enunciati si dice che V ha dimensione finita (le dispense, Teorema 21.8, lo suppongono).
- **Def. di angolo (≈ 06:20):** «Dati v, w ∈ V» senza «v, w ≠ 0» (detto solo nella riga prima) e senza ripetere che g deve essere definito positivo.
- **Def. di ortogonali (≈ 19:20):** «se hanno angolo θ = π/2 ⟺ g(v, w) = 0»: l'angolo ha senso solo per v, w ≠ 0; la condizione g(v, w) = 0 vale anche con il vettore nullo, che è ortogonale a tutto.
- **Esempio con S = ( 2 1 ; 1 2 ):** si calcola un angolo senza dire che g_S è definito positivo; lo è (autovalori 1 e 3), quindi il conto è legittimo.
- Cauchy–Schwarz, l'Oss. sulla somma diretta, V = U ⊕ U⊥, la proprietà di minimo della proiezione e le due Prop. sulle basi ortogonali sono solo enunciate, senza dimostrazione alla lavagna (da controllare con la trascrizione se il docente le dimostra a voce o le rimanda).

Nessun errore di calcolo: tutti i conti numerici (θ = π/3, U₁⊥ = Span(−b ; a), u₂ = (−1/2 ; 1/2 ; 1), pr_U(v) = (2/3 ; 4/3 ; 2/3)) sono corretti.

## Confronto con le dispense (cap. «Prodotti Scalari III»)
La lezione segue l'ordine delle dispense solo in parte: alla lavagna c'è in più, all'inizio, la parte su norma, distanza, Cauchy–Schwarz e angolo (con l'esempio dell'angolo π/3 per g_S) e la definizione generale di somma diretta; mancano invece, in questa lezione, i **minimi quadrati** (Def. 21.10, equazioni normali, Esempio 21.12 della retta di regressione) e l'Esercizio 21.13: presumibilmente nella lezione successiva. Notazioni diverse: dispense ⟨v, w⟩ e p_w(v), lavagna g(v, w) e pr_u(v) / pr_U(v); nelle dispense il «coefficiente di Fourier» ⟨v, w⟩/⟨w, w⟩ ha un nome, alla lavagna no.

## Punti di lettura incerta
- La fine della riga «Prev. … prodotto scalare» e del titolo «III» sono coperte dal proiettore dopo 01:20 (lette a 00:20 – 01:00).
- Nella seconda Prop. sulla proiezione (≈ 77:20) l'ultimo denominatore è scritto piccolo vicino al bordo: si legge come g(w_k, w_k), ma la prima lettera potrebbe essere una v.
- Nella Def. di base ortogonale le lettere della base sembrano w (w₁, …, w_k), con una «B» piccola sopra la graffa.
- Nella frazione del calcolo di ‖pr_u(v)‖ i ‖v‖ cancellati sono scritti molto piccoli; la lettura è sicura per il risultato g(u, v)/‖u‖.
- I due disegni di 24:40 – 25:40 (piano e retta obliqua; piano e retta verticale) non hanno scritte oltre ai nomi U₁, U₂: il loro scopo va confermato con la trascrizione.

## Note sulla trascrizione audio
Trascrizione non disponibile al momento della stesura (2 dic 2026): mancano tutte le note [a voce], in particolare per la motivazione di Cauchy–Schwarz e dell'angolo, il senso dei disegni di 24:40 – 25:40, l'eventuale dimostrazione a voce di V = U ⊕ U⊥ e della proprietà di minimo, la conferma dell'orario della pausa e l'eventuale annuncio dei minimi quadrati per la lezione successiva.
