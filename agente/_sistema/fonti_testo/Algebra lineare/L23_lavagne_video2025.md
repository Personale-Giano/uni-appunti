# Algebra lineare, Lezione 23: Lo Spazio Euclideo II (lavagne dalla registrazione Webex del 2025, prof. Radeschi)

Fonte: video della registrazione Webex del 28 nov 2025 linkata su Moodle per L23, file `audio/algebra_L23_2025.mp4` (98 min 59 s, 1920×1080). **La pausa è tagliata dal video**: nel fotogramma di 36:56 il docente (maglione scuro) è in primo piano davanti alla lavagna con la «regola della mano destra» scritta ma con un solo disegno; in quello di 36:58 l'inquadratura è larga (4 pannelli), il docente ha una maglietta verde oliva, le lavagne di sinistra sono state cancellate e a destra del disegno della mano compare già una riga ondulata con un secondo disegno. Fotogrammi ogni 2 s da 36:40 a 37:00 per localizzare il taglio. Il video comincia con lo schermo nero (00:00) e con il titolo e il «Previously» già scritti a 00:20; finisce a 98:58 con il docente che si china, subito dopo aver cerchiato t = −2 nel secondo esempio di intersezione, senza saluti visibili.
**Trascrizione audio:** `trascrizioni/algebra_L23_2025.txt` **non disponibile** quando le lavagne sono state finite (10 dic 2026: nella cartella ci sono solo L20 e L21 di Algebra 2025). Per questo nel file non ci sono note [a voce]: vanno aggiunte dopo, con la trascrizione.
Fotogrammi estratti ogni 20 s (297, da 00:00 a 98:40), in una cartella temporanea. **Sono stati letti tutti i 297 fotogrammi**, in 74 tavole di 4 fotogrammi consecutivi ridotti a 960×540 (l'ultimo, 98:40, a parte), controllando per ogni pannello l'ultimo stato prima di cancellazioni e scorrimenti. Ritagli ingranditi a piena risoluzione per le scritte piccole ai fotogrammi (mm:ss) 01:20, 02:00, 02:20, 03:00, 03:40, 04:20, 07:00, 07:20, 07:40, 11:40, 12:00, 12:20, 14:40, 15:20, 16:40, 25:20, 26:00, 26:20, 29:40, 30:00, 32:40, 33:20, 37:20, 38:00, 38:20, 43:20, 48:00, 58:40, 61:40, 63:00, 65:20, 66:20, 67:00, 67:40, 71:00, 75:20, 79:00, 84:20, 96:20 e 98:40; fotogrammi aggiuntivi a 98:45, 98:50 e 98:55 (ultimo stato della lavagna, il docente copre in parte l'ultima riga) e ogni 2 s da 36:40 a 37:00 (pausa). **Attenzione all'inquadratura**: da 01:00 a 36:40 la telecamera è zoomata e si muove (segue il docente): spesso sono tagliati il bordo sinistro o destro delle lavagne e le righe a sinistra del pannello in basso a sinistra non si vedono mai per intero; dal 37:00 in poi l'inquadratura è larga e fissa.

Convenzioni (come per L19 e L21):
- I tempi senza altra indicazione sono quelli dei fotogrammi (mm:ss).
- **[a voce]**: nessuna in questo file (trascrizione assente, vedi sopra).
- **[verifica]** indica un controllo fatto a posteriori con SymPy, non presente in lezione.
- «( a b ; c d )» indica la matrice con righe (a b) e (c d), «( a ; b )» il vettore colonna. Il prodotto scalare alla lavagna è scritto **g(v, w)** (come in L21; vicino alla riga (**) c'è anche la scritta «⟨ , ⟩»). La lavagna ha quattro pannelli (alto/basso, sinistra/destra) che scorrono in su e in giù; il docente usa i pannelli di destra, poi quelli di sinistra, e li cancella quando servono.
- Disegni descritti a parole. «≤» tra spazi = «è sottospazio di».

## Richiami: definizione e proprietà del prodotto vettoriale (00:20 – 01:20)
(pannello in alto a sinistra; il titolo e il «Previously» sono già scritti a 00:20; il proiettore copre una parte della prima riga, ma la riga è leggibile a 01:20)
**LEZIONE 23: LO SPAZIO EUCLIDEO II**
**Previously:** v = ( x ; y ; z ), w = ( x′ ; y′ ; z′ ) ∈ ℝ³ ⟶ v × w = ( d₁ ; −d₂ ; d₃ ) con
d₁ = det( y y′ ; z z′ ),  d₂ = det( x x′ ; z z′ ),  d₃ = det( x x′ ; y y′ )
(riga orizzontale di separazione)
• v × w = « det( x x′ e₁ ; y y′ e₂ ; z z′ e₃ ) » (le virgolette indicano che non è un vero determinante)
• v × w ortogonale sia a v che a w
(a destra un disegno: un piano con i vettori v e w uscenti da un punto e, uscente dallo stesso punto, la freccia v × w perpendicolare al piano)

[verifica] v × w = ( v₂w₃ − v₃w₂ ; v₃w₁ − v₁w₃ ; v₁w₂ − v₂w₁ ) = ( d₁ ; −d₂ ; d₃ ) con i d_i definiti come sopra (senza segno) ✓; v × w è ortogonale a v e a w ✓ (prodotti scalari nulli con v, w simbolici). Il «−d₂» nel vettore è scritto correttamente alla lavagna.

## Identità di Lagrange: ‖v × w‖² = ‖v‖²‖w‖² − g(v, w)² (01:20 – 07:20)
(pannello in basso a sinistra; la telecamera è zoomata e il bordo sinistro è fuori inquadratura, vedi sotto)
(da 01:20 a 02:20 il docente scrive la prima riga all'estremità sinistra del pannello; a 02:20 la parte visibile è:)
… ‖w‖² ‖v‖² − | g(v, w) |²   (**)   ⟨ , ⟩
(una freccia dal simbolo «⟨ , ⟩» verso la riga seguente)
… tra v, w:   cos θ = g(v, w) / ( ‖v‖ ‖w‖ )
(sotto, riquadrata, una riga in parte fuori inquadratura «… θ» con a destra un asterisco cerchiato ⊛; presumibilmente la formula g(v, w) = ‖v‖ ‖w‖ cos θ, usata per sostituire |g(v, w)|² nelle righe seguenti)
‖v‖² ‖w‖² − ‖v‖² ‖w‖² cos² θ
= ‖v‖² ‖w‖² (1 − cos² θ)
= ‖v‖² ‖w‖² sin² θ
(le tre righe sono scritte a 06:20 – 07:20)

**Il primo membro della prima riga non si vede mai** (è sempre a sinistra del bordo dell'inquadratura); il senso, dal seguito («⟹ ‖v × w‖ = ‖v‖‖w‖ sin θ») e dalla dispensa (Prop. 23.1), è ‖v × w‖² = ‖w‖²‖v‖² − |g(v, w)|², cioè l'uguaglianza (**).

[verifica] Con v, w simbolici in ℝ³: ‖v × w‖² − ( ‖v‖²‖w‖² − (v • w)² ) = 0 ✓. Poi 1 − cos² θ = sin² θ ✓. Il calcolo con le componenti che porta a (**) non si vede alla lavagna (fuori inquadratura o fatto a voce).

## Modulo del prodotto vettoriale e area del parallelogramma (07:20 – 09:40)
(pannello in alto a destra, fatto scorrere in basso e poi in alto a ≈ 09:40)
⟹ ‖v × w‖ = ‖v‖ ‖w‖ sin θ
(a sinistra una freccia «⟹» verso la riga; sotto un disegno: un piano con l'angolo θ tra i vettori v e w e la freccia v × w verticale)
(a ≈ 07:40 – 08:00 il docente disegna a destra un riquadro grande con dentro il parallelogramma P di lati v, w e altezza h segnata con la lettera «h», l'angolo θ tra v e w, e una freccia dal piano al riquadro con la scritta «P» sopra)
Area(P) = base · altezza
        = ‖v‖ · ‖w‖ sin θ   (sottolineato)
(a ≈ 09:20 in alto accanto alla prima riga:)
‖v × w‖ = ‖v‖ ‖w‖ sin θ = Area(P)

[verifica] sin² θ = 1 − cos² θ ⟹ ‖v × w‖² = ‖v‖²‖w‖² sin² θ ✓; l'altezza del parallelogramma è h = ‖w‖ sin θ ✓ (dal disegno).
(La conclusione ‖v × w‖ = ‖v‖‖w‖ sin θ usa θ ∈ [0, π], dove sin θ ≥ 0; non detto alla lavagna.)

## Quando v × w = 0 (09:40 – 11:00)
(pannello in basso a destra, dopo aver fatto scorrere i pannelli a ≈ 09:40; scritto a 10:00 – 11:00)
In particolare, v × w = 0 ⟺ ‖v × w‖ = 0 ⟺ θ = 0 ∨ ‖v‖ = 0 ∨ ‖w‖ = 0   (le tre condizioni sono scritte una sotto l'altra all'estrema destra, tagliate dal bordo e in parte coperte; il segno dopo «θ = 0» e dopo «‖v‖ = 0» è un «∨»)
⟺ v, w sono dipendenti (sottolineato)

[verifica] ‖v × w‖ = ‖v‖‖w‖ sin θ si annulla anche per θ = π; la scritta «θ = 0» da sola sarebbe incompleta (lettura incerta: se dopo lo 0 c'è «π», è completa). Il «⟺ v, w dipendenti» è giusto: v e w sono dipendenti se e solo se uno è nullo o θ ∈ {0, π}.

## Orientazione di uno spazio vettoriale (12:20 – 18:20)
(pannello in basso a destra, scritto a 12:20 – 15:40; a ≈ 14:20 fatto scorrere in alto; da 15:40 a 18:20 il docente parla senza scrivere, con gesti delle mani, davanti alla lavagna)
**Def.** Una ORIENTAZIONE di uno sp. vett. V su ℝ è una base ordinata (v₁, …, vₙ) di V.
• Due basi β = {v₁, …, vₙ} e {w₁, …, wₙ} = C DETERMINANO LA STESSA ORIENTAZIONE se det [I]^β_C > 0   (scritto a 14:00 – 15:40; «DETERMINANO LA STESSA ORIENTAZIONE» in stampatello)

(Nessun esempio alla lavagna: i gesti con le mani servono presumibilmente a spiegare l'idea di «stessa orientazione», da confermare con la trascrizione.)

**Imprecisione alla lavagna:** una orientazione non è «una base ordinata» ma la classe di equivalenza delle basi che determinano la stessa orientazione (due basi sono equivalenti se det [I] > 0); la riga successiva («due basi determinano la stessa orientazione se …») presuppone questa lettura.

## Basi positive di ℝⁿ (18:40 – 26:40)
(pannello in basso a destra, scritto a 18:40 – 23:00; a ≈ 21:20 e 22:20 fatto scorrere; il bordo destro è tagliato fuori inquadratura)
In ℝⁿ, una base β = {v₁, …, vₙ} è POSITIVA / POSITIVAMENTE ORIENTATA se determina la stessa orientazione della base canonica, ovvero data S = {e₁, …, eₙ}, abbiamo
0 < det [I]^β_S = det [ v₁ | … | vₙ ]
(riga orizzontale di separazione)
**Oss.** β = {v₁, …, vₙ} base di ℝⁿ, e β′ = {v₁, …, v_{n−1}, −vₙ} è base anch'essa, e una (e solo una) tra β e β′ è positiva
(la fine delle righe è tagliata dal bordo destro dell'inquadratura; il tratto «v_{n−1}, −vₙ» e «è base anch'essa» è leggibile a 23:20 – 26:40)

[verifica] Cambiare segno all'ultima colonna cambia il segno del determinante: det[v₁ | … | −vₙ] = −det[v₁ | … | vₙ] (SymPy con v simbolici in ℝ³), quindi esattamente una tra β e β′ ha determinante positivo ✓ (se det ≠ 0, cioè β base).

## Proposizione: v, w, v × w è una base positiva (29:20 – 34:00)
(pannello in basso a sinistra, scritto a 29:20 – 32:40; a sinistra il bordo è tagliato)
[riga d'inizio tagliata dall'inquadratura] … v, w ∈ ℝ³ lin. indipendenti (⟹ v × w ≠ 0)
… v, w, v × w formano una base POSITIVA
… cioè che det [ v w v × w ] > 0
Dimostrazione (scritta a 30:40 – 32:40, con le tre parentesi graffe e d₁, d₂, d₃ sopra):
det [ v w v×w ] = [sviluppo di Laplace sull'ultima colonna]
  d₁ · det ( y y′ ; z z′ )  +  d₂ · det ( x x′ ; z z′ )  +  d₃ · det ( x x′ ; y y′ )
(sopra le tre parentesi graffe: d₁, d₂, d₃)
= d₁² + d₂² + d₃² = ‖v × w‖² > 0

[verifica] Con v, w simbolici: det [ v | w | v×w ] − ( d₁² + d₂² + d₃² ) = 0 ✓. Il segno del secondo addendo è giusto perché la componente di v × w è −d₂ e il cofattore di quella posizione è −det ( x x′ ; z z′ ): il prodotto dà +d₂ det ( x x′ ; z z′ ) = +d₂². (Il passaggio «= ‖v × w‖²» usa ‖v × w‖² = d₁² + d₂² + d₃².) Poiché v, w sono indipendenti, v × w ≠ 0 e quindi la somma di quadrati è > 0 ✓.
(Corrisponde alla Prop. 23.4 delle dispense; la parte a sinistra del bordo non si vede.)

## Regola della mano destra (34:00 – 36:56 e dopo la pausa)
(pannello in basso a destra, scritto a 34:00 – 36:40; poi la pausa)
In altre parole, il verso di v × w si trova tramite la «regola della mano destra»
(disegno 35:20 – 36:56: una mano destra: il dito indicato come v × w punta verso l'alto a sinistra, quello corto in mezzo ha la scritta w e il dito più lungo a destra ha la scritta v; segmenti sottili indicano gli assi)
**Pausa: tagliata (tra 36:56 e 36:58).**
(alla ripresa, a destra del disegno c'è una riga ondulata di separazione e un secondo disegno: la mano vista da un altro lato, con v × w verso il basso a sinistra, w verso sinistra e v verso l'alto; un «?» a destra; il disegno è stato fatto, almeno in parte, durante la pausa tagliata)

## Riassunto: caratterizzazione geometrica di v × w (37:40 – 39:00)
(pannello in basso a sinistra, scritto a 37:40 – 39:00; l'inquadratura è larga e fissa da qui in poi)
Riassumendo, abbiamo
**Prop:** dati v, w ∈ ℝ³ lin. indipendenti, il prodotto v × w è l'unico vettore in ℝ³ perp. a v, w, nel verso dato dalla regola della mano destra, con
‖v × w‖ = Area Parallelogramma gen. da v, w

[verifica] Corrisponde a quanto detto sopra (ortogonalità + modulo + orientazione); non c'è dimostrazione di unicità alla lavagna (due vettori con queste proprietà possono differire solo per il segno, che è fissato dalla regola della mano destra: v, w, v × w base positiva).

## Proprietà algebriche del prodotto vettoriale (39:20 – 42:20)
(pannello in alto a sinistra, scritto sopra «Riassumendo» a 39:20 – 42:00)
**PROPRIETÀ ALGEBRICHE**
① BILINEARITÀ:
 (v + v′) × w = v × w + v′ × w
 (λv) × w = λ (v × w)
 v × (w + w′) = v × w + v × w′
 v × (λw) = λ (v × w)
② v × w = − w × v
③ e₁ × e₂ = e₃,   e₂ × e₃ = e₁,   e₃ × e₁ = e₂
(con i numeri cerchiati ①, ②, ③; le quattro uguaglianze di ① sono scritte a 39:40 – 40:40; ② a 41:00; ③ a 41:40 – 42:00)

[verifica] Bilinearità, antisimmetria v × w = −w × v e le tre uguaglianze con la base canonica ✓ con SymPy (e₁ × e₂ = (0, 0, 1) ecc.). Non ci sono dimostrazioni alla lavagna e non si dice (qui) che × non è associativo (nella dispensa: (e₁ × e₂) × e₂ = −e₁ ≠ 0 = e₁ × (e₂ × e₂); [verifica] ✓).

## Spazi affini: forma cartesiana e forma parametrica (42:40 – 52:00)
(pannello in alto a destra: il docente cancella a ≈ 42:40 i pannelli di destra, compresa la regola della mano destra, e scrive il titolo a 43:20)
**SPAZI AFFINI**
Dato Ⓐ spazio affine di ℝ³ (la lettera A è scritta sopra «affine» con una freccia; l'esponente di ℝ è 3, poco leggibile), ci sono 2 modi per descrivere i punti di A:
① FORMA CARTESIANA:  A = { punti che soddisfano una equazione }
**Es.** A = diagonale in ℝ²
A = { ( x ; y ) ∈ ℝ² | x = y }
(a destra un disegno: gli assi cartesiani con la retta diagonale e la lettera A vicino alla retta)
(pannello in basso a destra, scritto a 46:40 – 47:40; a ≈ 46:00 il pannello è scorso in alto)
**Es.** Rette di ℝ²
L = { ( x ; y ) ∈ ℝ² | ax + by = c }
(a destra un disegno: assi con una retta obliqua)
② FORMA PARAMETRICA = descrive i punti di A in funzione di parametri
**Es.** A diagonale in ℝ²
A = { ( t ; t ) | t ∈ ℝ } = Span( 1 ; 1 )
(scritto a 49:40 – 51:00; a 48:00 – 49:00 il docente indica con il braccio la riga «x = y» della forma cartesiana)

[verifica] A = {x = y} = { (t, t) } = Span( (1, 1) ) ✓: le due forme descrivono la stessa retta.

## Rette di ℝ² e piani/rette di ℝ³ (52:20 – 63:00)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 52:00 la Prop. «Riassumendo»; poi scorrimenti a ≈ 54:20 e 56:00)
**Es.** rette in ℝ²   { P + tv | t ∈ ℝ }
(accanto, con una freccia: «Retta per P, in direzione v»; un disegno con gli assi e una retta, scritto a 53:40 – 54:00)
(riga orizzontale)
Saremo interessati principalmente a **PIANI** & **RETTE** in ℝ³
**PIANI:**
 Cartesiana:   π = { ( x ; y ; z ) | ax + by + cz = d }
 (disegno: un piano π con un punto P e due vettori v, w che escono dal punto, e un vettore perpendicolare al piano con scritto accanto la colonna (a ; b ; c))
 PARAMETRICA:  π = { P + tv + sw | t, s ∈ ℝ }
        = P + Span(v, w)
(scritti a 54:00 – 57:00)

(Pannello in basso a sinistra: a 58:40 – 59:00 il docente scrive «SPAZI AFFINI IN FORM…», poi lo cancella e lo sostituisce con «RETTE».)
**RETTE:**
 Cartesiana:   r = { ( x ; y ; z ) | ax + by + cz = d ; a′x + b′y + c′z = d′ }
 (disegno, 59:40 – 61:00: due piani che si intersecano in una retta, con la scritta «r = π₁ ∩ π₂», un punto P e il vettore v lungo la retta)
 PARAMETRICA:  r = { P + tv | t ∈ ℝ } = P + Span(v)
(scritti a 59:20 – 63:00)

## Esempi sulle rette di ℝ³ (63:20 – 71:20)
(pannello in basso a sinistra, sotto la forma parametrica; a ≈ 64:00, 66:00 e 68:20 fatto scorrere)
**Es.** La retta passante per ( 1 ; 0 ; 2 ) = P in direzione v = ( 1 ; 1 ; 1 ) è
r = { P + tv | t ∈ ℝ } = { ( 1 ; 0 ; 2 ) + t ( 1 ; 1 ; 1 ) | t ∈ ℝ } = { ( 1 + t ; t ; 2 + t ) | t ∈ ℝ }
per t = 2, ( 3 ; 2 ; 4 ) ∈ r
(scritti a 63:20 – 65:40)

[verifica] P + tv = ( 1 + t, t, 2 + t ) ✓; per t = 2: ( 3, 2, 4 ) ✓.

**Es.** Sia data r in forma cartesiana, da
r = { x + y + 2z = 1 ; y + z = 0 }.   Trovare la forma parametrica.
Per farlo, dobbiamo trovare le soluzioni del sistema:
{ x + y + 2z = 1 ; y + z = 0 }  ⟿  { y = −z ; x = 1 − y − 2z = 1 − z }  ⟿  { x = 1 − t ; y = −t ; z = t }
(sotto le variabili x e y sono sottolineate: sono le incognite principali; z = t è il parametro libero)
⟹ r = { ( 1 − t ; −t ; t ) | t ∈ ℝ } = { ( 1 ; 0 ; 0 ) + t ( −1 ; −1 ; 1 ) | t ∈ ℝ } = ( 1 ; 0 ; 0 ) + Span( −1 ; −1 ; 1 )
(scritto a 67:00 – 71:20)

[verifica] Le soluzioni del sistema sono x = 1 − z, y = −z ✓ (SymPy); ( 1 − t, −t, t ) = ( 1, 0, 0 ) + t ( −1, −1, 1 ) ✓ e la direzione ( −1, −1, 1 ) soddisfa il sistema omogeneo ( −1 − 1 + 2 = 0 ✓; −1 + 1 = 0 ✓ ).

## Forme parametriche di spazi affini (71:40 – 79:00)
(pannello in basso a sinistra; il docente traccia una riga sotto l'esempio e scrive sotto)
**FORME PARAMETRICHE DI SPAZI AFFINI**
Ricordiamo uno spazio affine è un sottospazio di V sp. vett., della forma
A = P + W = P + Span( u₁, …, u_k )
(sotto, con frecce: «Punto» sotto P, «sottospazio» sotto W, «Base di W» sotto la graffa su u₁, …, u_k)
**FORMA PARAMETRICA DI A**
(disegno, 73:20 – 75:20: assi con una retta W per l'origine, una retta A = P + W parallela passante per il punto P, e le scritte V (il piano), W, «A = P + W»; a 77:20 aggiunto un secondo punto P′ su A con la scritta «P′» e una freccia da P a P′)
(scritto a 71:40 – 75:20)
**Prop.** Sia A spazio affine, con forme parametriche A = P + W, A = P′ + W′. Allora
W = W′ (con una freccia ↓),  e P − P′ ∈ W
**Def.** diremo che W è la **giacitura** di A (sottolineato), W = giac A
La **DIMENSIONE** di A è = dim W
(scritti a 75:40 – 79:00)

[verifica] Nessun calcolo da controllare. Corrisponde alla Prop. 23.5 delle dispense («x + W e x′ + W′ coincidono se e solo se W = W′ e x − x′ ∈ W»), di cui la lavagna scrive solo la direzione «⟹».

## Rette e piani: dimensione (79:20 – 80:40)
(pannello in basso a destra, dopo aver cancellato a ≈ 79:20 il pannello precedente)
Rette = spazi affini di dim 1
Piani = spazi affini di dim 2

## Intersezioni tra spazi affini: condizione di esistenza (80:40 – 85:00)
(pannello in basso a destra, sotto una riga orizzontale, scritto a 80:40 – 84:20)
**INTERSEZIONI TRA SPAZI AFFINI**
① Siano A = P + Span( u₁, …, u_k ), B = Q + Span( w₁, …, w_h ) spazi affini in V,
se giac A + giac B = V (cioè { u₁, …, u_k, w₁, …, w_h } sono generatori per V) allora A, B si intersecano
(l'espressione tra parentesi è scritta su due righe, con «generatori per» sotto e «V» sottolineato)

[verifica] Enunciato corretto: se la somma delle giaciture è V, esistono s ∈ giac A e t ∈ giac B con P − Q = t − s, quindi i due spazi hanno almeno un punto in comune. Non c'è dimostrazione alla lavagna (da controllare con la trascrizione).

## Determinazione dell'intersezione tra due piani in forma parametrica (84:40 – 93:20)
(pannello in alto/basso a destra, cancellato e riscritto a ≈ 84:40; poi fatto scorrere a più riprese)
**Determinaz.** di intersezioni tra spazi affini (abbreviato così alla lavagna)
π₁, π₂ piani in forma parametrica
π₁ = { ( a ; b ; c ) + t ( x ; y ; z ) + s ( u ; v ; w ) },   π₂ = { ( a′ ; b′ ; c′ ) + t′ ( x′ ; y′ ; z′ ) + s′ ( u′ ; v′ ; w′ ) }
Punti di π₁ ∩ π₂ soddisfano ( a ; b ; c ) + t ( x ; y ; z ) + s ( u ; v ; w ) = ( a′ ; b′ ; c′ ) + t′ ( x′ ; y′ ; z′ ) + s′ ( u′ ; v′ ; w′ )   (ciascun addendo racchiuso in un riquadro)
⟿ ( a + tx + su ; b + ty + sv ; c + tz + sw ) = ( a′ + t′x′ + s′u′ ; … ) ⟹ { a + tx + su = a′ + t′x′ + s′u′ ; … ; … }
(sotto la graffa, a 92:00 – 92:20) } sistema di 3 equazioni lineari in 4 incognite t, s, t′, s′
Risolvere sistema = eq. parametrica di π₁ ∩ π₂
(scritto a 85:40 – 91:40; ultimo stato a 92:20)

(Il sistema di tre equazioni è scritto solo per la prima riga, «a + tx + su = a′ + t′x′ + s′u′»; le altre due sono lasciate con puntini.)

[verifica] Osservazione: 3 equazioni in 4 incognite (t, s, t′, s′) ⟹ se il sistema ha soluzioni e il rango è 3, le soluzioni dipendono da 4 − 3 = 1 parametro, cioè sono una retta (caso generico di due piani in ℝ³ non paralleli); non è detto alla lavagna, solo l'enunciato «sistema di 3 equazioni in 4 incognite».

## Piano in forma cartesiana e retta in forma parametrica: esempi (93:20 – 98:59)
(pannello in alto a destra, scritto a 93:20 – 96:00; poi il pannello in basso a destra)
π₁ forma cartesiana,  r – forma parametrica   (riga orizzontale sotto)
**Es.** π₁ = { 3x + y − z = 1 },    r = { ( 1 ; 1 ; 0 ) + t ( 0 ; 1 ; 1 ) } = { ( 1 ; 1 + t ; t ) }
π₁ ∩ r = { ( 1 ; 1 + t ; t ) | 3·1 + (1 + t) − t = 1 } = ∅       4 = 1  ⟵ «Non mai soddisfatta»
(scritto a 94:40 – 96:20; la freccia verso «4 = 1» con la scritta «Non mai soddisfatta» è a 96:00)
π₂ = { x − 3y + z = 2 }
⟹ π₂ ∩ r = { ( 1 ; 1 + t ; t ) | 1 − 3(1 + t) + t = 2 }
   1 − 3 − 3t + t = 2
   −2 − 2t = 2 ⟹ 2t = −4 ⟹ **t = −2** (cerchiato)
   = { ( 1 ; −1 ; −2 ) }   (con una freccia ↑ da «t = −2» al vettore)
(scritto a 96:20 – 98:55; il docente si china a 98:59, a metà dell'ultima riga, senza altro scritto)

[verifica] π₁ ∩ r = ∅: 3x + y − z lungo r vale 3 + (1 + t) − t = 4 ≠ 1 per ogni t, quindi la retta (direzione ( 0, 1, 1 ), che soddisfa 3·0 + 1 − 1 = 0) è parallela al piano e non lo incontra ✓. π₂ ∩ r: 1 − 3(1 + t) + t = −2 − 2t = 2 ⟹ t = −2 ✓ (SymPy), punto ( 1, −1, −2 ) = r(−2) ✓ e 1 − 3(−1) + (−2) = 2 ✓ (sta in π₂).

## Errori e sviste del docente
- **Orientazione (≈ 12:40):** «Una ORIENTAZIONE di uno sp. vett. V su ℝ è una base ordinata (v₁, …, vₙ) di V»: una orientazione è la classe di equivalenza delle basi ordinate che determinano la stessa orientazione (det [I] > 0), non la singola base. La riga seguente («due basi determinano la stessa orientazione se det [I]^β_C > 0») ha il senso giusto solo con questa lettura.
- **Quando v × w = 0 (≈ 10:00):** la riga «⟺ θ = 0 ∨ ‖v‖ = 0 ∨ ‖w‖ = 0» ha solo θ = 0 (letto da un ritaglio con il segno dopo lo 0 poco chiaro): sin θ = 0 anche per θ = π. Incerto se il docente l'abbia scritto o detto a voce.
- **Prima riga dell'identità di Lagrange (01:20 – 07:20):** è fuori inquadratura (non si può dire se sia scritta bene); resta visibile solo «… ‖w‖²‖v‖² − |g(v, w)|² (**)». Le tre righe con cos²θ / sin²θ sono giuste.
- **Prop. «v, w, v × w base positiva» (≈ 29:20):** la riga d'inizio è tagliata dall'inquadratura; la dimostrazione («d₁² + d₂² + d₃² = ‖v × w‖² > 0») è giusta ma sottintende che il coefficiente di d₂ è +det ( x x′ ; z z′ ) per il segno del cofattore, non spiegato alla lavagna.
- **Proposizione sulla giacitura (≈ 76:00):** scrive solo W = W′ e P − P′ ∈ W come conseguenza di A = P + W = P′ + W′ (⟹); nella dispensa è un «se e solo se». Non è un errore, ma manca l'implicazione inversa.

Nessun errore di calcolo: tutti i conti numerici (v × w = (d₁, −d₂, d₃); Lagrange; det [v w v × w] = d₁² + d₂² + d₃²; ( 3 ; 2 ; 4 ) ∈ r; r = ( 1 ; 0 ; 0 ) + Span( −1 ; −1 ; 1 ); π₁ ∩ r = ∅; π₂ ∩ r = { ( 1 ; −1 ; −2 ) }) sono corretti.

## Confronto con le dispense (cap. 22.C e 23)
La lezione riprende la fine del cap. 22 (definizione di v × w con i d_i) e segue il cap. 23 in modo abbastanza fedele: Prop. 23.1 (identità di Lagrange), Prop. 23.2 e Cor. 23.3 (area del parallelogramma = ‖v × w‖), Prop. 23.4 (base positiva), proprietà algebriche (bilinearità, antisimmetria), forma cartesiana e parametrica (23.B), spazi affini (23.C, Prop. 23.5). La Figura 8 delle dispense (parallelogramma P in π = Span(v, w)) corrisponde al disegno a 07:40 – 08:00; la Figura 9 (regola della mano destra) al disegno a 35:20 – 36:56.
In più alla lavagna: la **definizione di orientazione e di base positiva di ℝⁿ**, la **giacitura** e la **dimensione** di uno spazio affine, la condizione di esistenza dell'intersezione di due spazi affini e il metodo con le forme parametriche dei due piani. Mancano alla lavagna (da controllare con la trascrizione): la **non associatività** del prodotto vettoriale (dispensa: (e₁ × e₂) × e₂ = −e₁ ≠ 0 = e₁ × (e₂ × e₂), [verifica] ✓), il Cor. 22.17 (v, w, v × w base di ℝ³) nella forma originale (alla lavagna è la Prop. «base positiva») e la dimostrazione di Prop. 23.1 con le componenti. Notazioni diverse: dispense ⟨v, w⟩, lavagna g(v, w).

## Punti di lettura incerta
- La **prima riga dell'identità di Lagrange** (01:20 – 07:20) e la **prima riga della Prop. «base positiva»** (29:20) hanno la parte sinistra fuori inquadratura; ricostruite con le dispense (Prop. 23.1 e 23.4) ma non lette.
- Le tre condizioni «θ = 0 ∨ ‖v‖ = 0 ∨ ‖w‖ = 0» (10:00, angolo destro della lavagna): il segno dopo «θ = 0» potrebbe essere «∨ π»; lettura al limite della risoluzione.
- L'esponente di ℝ in «Dato spazio affine di ℝ³» (44:00): sembra 3, ma gli esempi sono in ℝ² (potrebbe essere una n).
- La colonna (a ; b ; c) accanto al disegno del piano a ≈ 55:00: probabilmente la normale del piano ax + by + cz = d.
- Il punto P nell'esempio della retta, «( 1 ; 0 ; 2 ) = P» (componenti piccole): confermato dal risultato ( 1 + t ; t ; 2 + t ).
- Il primo vettore dell'esempio π₁ ∩ r, «( 1 ; 1 ; 0 )»: confermato dal risultato ( 1 ; 1 + t ; t ).
- Il simbolo vicino a ⊛ nella riga riquadrata dell'identità di Lagrange (06:20): non letto per intero.
- L'ultima riga dell'esempio π₂ ∩ r (98:40 – 98:55): il docente copre in parte la scritta «2t = −4 ⟹ t = −2»; il vettore finale ( 1 ; −1 ; −2 ) è leggibile nel ritaglio a 98:45.

## Note sulla trascrizione audio
Trascrizione non disponibile al momento della stesura (10 dic 2026): mancano tutte le note [a voce], in particolare per: la motivazione intuitiva dell'orientazione (parte lunga 13:40 – 18:00 con solo gesti), il senso del secondo disegno della regola della mano destra (probabilmente disegnato nella pausa tagliata), l'eventuale dimostrazione a voce dell'identità di Lagrange (il calcolo con le componenti, non visibile), la dimostrazione dell'enunciato sulle intersezioni (condizione sulle giaciture), la conferma dell'orario della pausa e la chiusura della lezione (il video finisce a metà dell'esempio π₂ ∩ r).
