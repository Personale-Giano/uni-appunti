# Algebra lineare, Lezione 24: Lo Spazio Euclideo III (lavagne dalla registrazione Webex del 2024, prof. Radeschi)

Fonte: video della registrazione Webex del **4 dic 2024**, file `audio/algebra_L24_2024.mp4` (104 min 44 s, 1280×720, risoluzione più bassa delle registrazioni 2025). La registrazione del 2025 non esiste (il computer del docente si è spento a metà lezione), per questo Moodle linka quella dell'anno prima. Il video comincia con lo schermo nero (00:00); dal fotogramma di 00:20 si vedono le lavagne e il docente. Finisce a 104:44, poco dopo la formula finale della distanza punto-piano (a 104:40 il docente è chinato a raccogliere qualcosa), senza saluti visibili.
**La pausa NON è tagliata dal video** (vedi la sezione dedicata, ≈ 55:00 – 64:20): lavagne parzialmente cancellate e studenti alla lavagna, poi correzione di un conto e un lungo tratto con le lavagne di destra vuote.
**Trascrizione audio:** `trascrizioni/algebra_L24_2024.txt` **non disponibile** quando le lavagne sono state finite (10 dic 2026: non ancora in coda). Per questo nel file non ci sono note [a voce]: vanno aggiunte dopo, con la trascrizione.
Fotogrammi estratti ogni 20 s (**315**, da 00:00 a 104:40), in una cartella temporanea. La lavagna è in 4 pannelli scorrevoli (alto/basso, sinistra/destra) e i due lati si fanno scorrere in modo indipendente. **Sono stati letti tutti i 315 fotogrammi**, in 79 tavole di 4 fotogrammi consecutivi ridotti a 800×450, controllando per ogni pannello l'ultimo stato prima di cancellazioni e scorrimenti. Ritagli ingranditi dei pannelli per le scritte piccole (a 1600 px di larghezza) ai tempi: 02:00, 05:00, 09:40, 14:40, 15:00, 17:00, 18:40, 23:40, 32:00, 37:20, 44:00, 52:00, 55:00, 60:40, 67:40, 73:20, 76:00, 80:00, 85:00, 94:00, 96:00, 104:00 (sinistra e destra, alto e basso). Il video è a 1280×720, quindi i ritagli sono ingrandimenti: le cifre piccole (indici, esponenti) sono state confrontate con il contesto.

Convenzioni (come per L19 – L21):
- I tempi sono quelli dei fotogrammi (mm:ss), arrotondati a 20 s; la pausa non è tagliata, quindi dopo 55:00 i tempi includono ≈ 9 minuti di pausa e di lavagne vuote.
- **[a voce]**: nessuna in questo file (trascrizione assente, vedi sopra).
- **[verifica]** indica un controllo fatto a posteriori con SymPy, non presente in lezione.
- «( a b ; c d )» indica la matrice con righe (a b) e (c d), «( a ; b ; c )» il vettore colonna. Il prodotto scalare è scritto ⟨v, w⟩ (come in L14 – L19), la norma ‖v‖, la proiezione ortogonale sul sottospazio W è P_W(v) (P maiuscola con W in basso). Lo spazio ambiente è ℝ³ con il prodotto scalare euclideo. I sottospazi affini sono S = v₀ + W, con W = giac(S) la giacitura. Le rette sono r = v₀ + Span(v₁); per le distanze punto-retta e retta-retta il punto di base è anche chiamato P e Q.
- «giac» = giacitura; «ortog» = ortogonale (abbreviazioni della lavagna).

## Richiamo della lezione 23 sulle lavagne (00:20 – 05:20)
(pannelli di sinistra, già scritti prima dell'inizio della registrazione; il docente li indica con la mano e li commenta, non scrive niente. L'intestazione resta quella della lezione precedente.)
**LEZIONE 23 SPAZIO EUCLIDEO II**
S ⊆ ℝ³ SPAZIO AFFINE ⟷ S = v₀ + W, W = giac(S)  (la riga è in parte coperta dal proiettore; la giacitura è scritta «giac(W)» sotto, ma si intende giac(S))
**dim W = 2 ⇝ S = PIANO**
FORMA CARTESIANA: S = { ( x ; y ; z ) | ax + by + cz = d }, n = ( a ; b ; c )  (disegno: un piano con il vettore normale n)
FORMA PARAMETRICA: S = { P + t v₁ + s v₂ }  (disegno: un piano con P e i vettori v₁, v₂)
**dim W = 1 ⇝ S = RETTA**
FORMA CARTESIANA: S = { ( x ; y ; z ) | ax + by + cz = d , a′x + b′y + c′z = d′ }  (disegno: due piani che si tagliano lungo una retta, con le due normali n₁, n₂)
FORMA PARAMETRICA: S = { P + t v₁ | t ∈ ℝ }  (disegno: una retta con il punto P e il vettore v₁)

(Alle 05:00 il pannello in alto a sinistra viene fatto scorrere in basso e si legge «LEZIONE 23 SPAZIO EUCLIDEO II / S ⊆ ℝ³ SPAZIO AFFINE ⟷ S = v₀ + W / giac(W)». A 05:20 il docente cancella il pannello di destra in basso per cominciare.)

## Scaletta della lezione (05:20 – 08:40)
(pannello in basso a destra, scritto a 05:40 – 08:20; a ≈ 08:40 fatto scorrere in alto)
**OGGI** S, S′ ⊆ ℝ³ affini
⟹ S ∩ S′ ≠ ∅ ⇝ **Angolo di intersezione**   (la parte «Angolo di intersezione» è aggiunta a ≈ 08:00 – 08:20)
S ∩ S′ = ∅ ⇝ **distanza** tra S e S′ = min { dist(P, Q) | P ∈ S, Q ∈ S′ }
(due disegni, a 07:00 – 07:40 e 08:40: due rette parallele r, r′ con la freccia d tra loro, per la distanza; due rette incidenti r, r′ con l'angolo θ e il nome r′ vicino al punto d'incontro, per l'angolo)

## Angolo tra due rette: θ e θ′ (08:40 – 13:00)
(pannello in basso a destra, dopo aver fatto scorrere in alto la scaletta; scritto a 09:00 – 12:20)
**⚠** (triangolo con il punto esclamativo, scritto a 08:40)
(disegno: le rette r e r′ che si incontrano, con l'angolo θ sul lato di r e l'angolo θ′ dall'altro lato)
⇝ θ + θ′ = π   (cos θ′ = − cos θ)   (la parentesi è aggiunta a ≈ 12:00 – 12:20)
⇝ o θ, o θ′ è ≤ π/2
⟹ **L'ANGOLO tra r, r′ è l'angolo tra θ e θ′ ≤ π/2**   («≤ π/2» sottolineato due volte)
⟷ angolo tra θ e θ′ con [ cos θ ≥ 0 ]   (riquadrato)
(a 12:20 una riga orizzontale separa questa parte dalla successiva)

## Prop.: se W + W′ = ℝ³ allora S ∩ S′ ≠ ∅ (13:20 – 15:20)
(stesso pannello, sotto la riga; a ≈ 13:20 fatto scorrere in alto)
**PROP.** supp. che S = v₀ + W (W = giac(S)), S′ = w₀ + W′ (W′ = giac(S′)).
Se W + W′ = ℝ³ (cioè ∀ v ∈ ℝ³, v = v₁ + v₂, con v₁ ∈ W, v₂ ∈ W′)
(poi, nel pannello a sinistra, a 15:20:)
⟹ S ∩ S′ ≠ ∅

(Nessuna dimostrazione alla lavagna; la prova richiederebbe di scrivere v₀ − w₀ come somma di un elemento di W e uno di W′.)

## Oss.: W + W′ = ℝ³ e generatori (16:40 – 18:40)
(pannello in basso a sinistra; a ≈ 17:20 fatto scorrere in alto)
**Oss.** Se W = Span(v₁, v₂), W′ = Span(w₁, w₂)
allora W + W′ = ℝ³ ⟷ v₁, v₂, w₁, w₂ sono generatori.
(la parola «generatori» è su due righe; una riga orizzontale chiude il paragrafo a 18:20)

## Angolo tra rette (19:00 – 32:40)
(pannello in basso a sinistra, dopo aver scritto «**Angoli:**» a 19:00 sotto la riga; a ≈ 23:20 fatto scorrere in alto il testo di «Angolo tra rette» e si parte con l'esempio sotto)
**ANGOLO TRA RETTE.**
r = v₀ + Span(v₁),  r′ = w₀ + Span(w₁)
r ∩ r′ = P
**Angolo r, r′ è il θ che soddisfa**
[ cos θ = | ⟨v₁, w₁⟩ / (‖v₁‖ ‖w₁‖) | ]   (dentro un'ellisse)
(disegno, 21:00 – 22:20: due rette r (con v₀ e v₁) e r′ (con w₀ e w₁) che si incontrano in P, con l'angolo segnato; a ≈ 21:20 il docente è accanto al disegno)

### Esempio (23:40 – 32:40)
(pannello in alto a sinistra dopo lo scorrimento; la parte «①» è a 24:40 – 29:00, la parte «②» è nel pannello sotto a 29:40 – 32:40)
**Es.** r = ( 1 ; 0 ; 0 ) + Span( 0 ; 1 ; 2 ),   r′ = ( 1 ; 2 ; 4 ) + Span( 1 ; −1 ; 0 )
Verificare r ∩ r′ ≠ ∅ e calcolare θ
① r = { ( 1 ; 0 ; 0 ) + t( 0 ; 1 ; 2 ) } = { ( 1 ; t ; 2t ) | t ∈ ℝ }
r′ = { ( 1 ; 2 ; 4 ) + s( 1 ; −1 ; 0 ) } = { ( 1+s ; 2−s ; 4 ) | s ∈ ℝ }
r ∩ r′ = { ( 1+s ; 2−s ; 4 ) = ( 1 ; t ; 2t ) } ⟷ sistema { 1 + s = 1 ; 2 − s = t ; 4 = 2t }
(con le frecce: 1 + s = 1 ⇒ s = 0, poi 2 − 0 = 2 ✓ ; 4 = 2t ⇒ t = 2)
(a 29:00, in cima al pannello sotto: r ∩ r′ = { ( 1 ; 2 ; 4 ) }, il punto d'incontro)
② Angolo: cos θ = | ⟨( 0 ; 1 ; 2 ), ( 1 ; −1 ; 0 )⟩ / ( ‖( 0 ; 1 ; 2 )‖ · ‖( 1 ; −1 ; 0 )‖ ) | = | −1 / (√5 · √2) |
(scritto a 30:00 – 31:00)
= 1/√10   (31:20)
θ = arccos( 1/√10 )   (32:00)

[verifica] Con r(t) = (1, t, 2t) e r′(s) = (1+s, 2−s, 4): il sistema ha l'unica soluzione s = 0, t = 2, cioè il punto (1, 2, 4) ✓. ⟨(0,1,2), (1,−1,0)⟩ = −1, ‖(0,1,2)‖ = √5, ‖(1,−1,0)‖ = √2, quindi cos θ = 1/√10 ✓ e θ = arccos(1/√10) ≈ 1,249 rad ≈ 71,57°.

## Angolo retta-piano (33:00 – 37:20)
(pannello in basso a destra, scritto a 33:00 – 37:00; a ≈ 36:40 fatto scorrere in alto)
**Angolo retta-piano**
r = retta = v₀ + Span(v₁),  π = w₀ + W   (la parte «π = w₀ + W» è aggiunta a 36:00)
π = piano,  π ∩ r ≠ ∅
**Angolo tra r e π è** l'angolo tra v e P_W(v)   (a 37:00 l'ultima riga è scritta «tra v e P_W(v)»: nel disegno il vettore è v₁)
(disegno, 34:20 – 36:40: un piano π visto in prospettiva; la retta r che lo attraversa con il vettore v₁; la proiezione ortogonale P_W(v₁) di v₁ sul piano, con l'angolo θ segnato tra v₁ e P_W(v₁))

### Esempio: angolo tra una retta e un piano, con proiezione (37:40 – 55:00)
(pannello in basso a sinistra; scritto a 37:40 – 43:40; a ≈ 38:40 e 44:20 fatto scorrere)
**Es.** r = ( 1 ; 0 ; 1 ) + Span( 1 ; 2 ; 2 )   ← v₁
π = ( 1 ; 0 ; 1 ) + Span( ( 1 ; 0 ; 0 ), ( 0 ; 1 ; 2 ) )   (con le frecce: w₁ e w₂; sotto una graffa con «W»)
P_W(v₁) = ⟨v₁, w₁⟩/‖w₁‖² · w₁ + ⟨v₁, w₂⟩/‖w₂‖² · w₂ = 1/1 · w₁ + **4/5** · w₂ = ( 1 ; 4/5 ; 8/5 )   [w₁, w₂ base ortogonale]
(scritto a 40:00 – 42:20; la nota «w₁, w₂ base ortogonale» con una freccia al segno di P_W)
⇝ Angolo θ tra π e r = ang. tra v₁ e P_W(v₁)
cos θ = | ⟨( 1 ; 2 ; 2 ), ( 1 ; 4/5 ; 8/5 )⟩ / ( ‖( 1 ; 2 ; 2 )‖ · ‖( 1 ; 4/5 ; 8/5 )‖ ) | = ∼ 1 …   (scritto a 42:40 – 44:00, a 44:00 interrotto dopo «= ∼ 1», mai concluso)
(dal 44:20 al 47:40 il docente indica a lungo W, w₁, w₂ e la formula di P_W; a 44:40 sottolinea la v nella riga «l'angolo tra v e P_W(v)» del pannello di destra; nessuna nuova scrittura)
**Correzione, 54:40**: nel fotogramma di 54:40 uno studente (maglione bianco) è alla lavagna con il docente, e nella riga della proiezione il coefficiente di w₂ è ora **6/5**: «… w₁ + 6/5 · w₂». Il vettore finale a destra (1 ; 4/5 ; 8/5) resta però quello vecchio, non corretto. Il conto di cos θ non è mai ripreso.

[verifica] ⟨v₁, w₁⟩ = 1, ‖w₁‖² = 1; ⟨v₁, w₂⟩ = 2 + 4 = **6**, ‖w₂‖² = 5, coefficiente 6/5. P_W(v₁) = ( 1 ; 6/5 ; 12/5 ) (non (1 ; 4/5 ; 8/5)). Il valore giusto di cos θ = |⟨v₁, P⟩| / (‖v₁‖‖P‖) = √205 / 15 ≈ 0,9545, θ ≈ 0,3027 rad ≈ 17,35°. Controllo con la normale n = w₁ × w₂ = (0, −2, 1): cos φ = 2/(3√5), π/2 − arccos(2/(3√5)) ≈ 0,3027 ✓. Con i valori sbagliati 4/5 e 8/5 sarebbe uscito θ ≈ 0,338 rad.
**Errore del docente:** il coefficiente di w₂ è 6/5, non 4/5 (⟨(1,2,2), (0,1,2)⟩ = 6). Se ne accorge più tardi (vedi la correzione a 60:40 – 61:40).

### Versione alternativa con la normale (48:40 – 54:40)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 48:20 il conto di cos θ; scritto a 48:40 – 51:40)
**VERSIONE ALTERNATIVA:**
r retta, π piano, n = vettore ortog. a π; r = v₀ + Span(v₁)
⟹ l'angolo φ tra n e v₁ soddisfa φ + θ = π/2
⟹ θ = π/2 − φ, dove cos φ = | ⟨v₁, n⟩ / (‖v₁‖ ‖n‖) |
(pannello in basso a destra, riscritto a 52:20 – 54:40 dopo aver cancellato e riscritto il titolo, con una freccia n nel disegno e l'angolo φ tra n e v₁:)
**Angolo retta-piano**: r = v₀ + Span(v₁), π = w₀ + W; r ∩ π ≠ ∅
⟹ **Angolo tra π e r** = · angolo tra v₁ e P_W(v₁)
· π/2 − φ, con cos φ = | ⟨v₁, n⟩ / (‖v₁‖ ‖n‖) |
(disegno: lo stesso piano con la retta r, P_W(v₁), l'angolo θ e ora la normale n con l'angolo φ tra n e v₁)

## Pausa (≈ 55:00 – 64:20, non tagliata)
- 55:20 – 59:40: il docente è alla lavagna di sinistra con due studenti (uno in nero con un tablet), parlano, uno scrive un segno; a ≈ 55:40 – 56:00 la lavagna sinistra in basso è quasi vuota (cancellato l'esempio), a 57:40 il docente e uno studente conversano, poi il docente si allontana.
- 60:00 – 61:40: il docente riscrive a sinistra, in basso, il solo coefficiente: ⟨( 0 ; 1 ; 2 ), ( 1 ; 2 ; 2 )⟩ / ‖( 0 ; 1 ; 2 )‖² = **4**/5, e a 61:40 il 4 è barrato e sopra c'è scritto **6** (⇒ 6/5). A 61:00 cancella anche il pannello di destra in basso.
- 62:00 – 64:20: lavagne di destra vuote, il docente cammina e gesticola davanti, senza scrivere.
- La ripresa è a 64:40 con un nuovo esempio. L'orario preciso di inizio e fine pausa va confermato con la trascrizione: dai fotogrammi, il rientro in aula si legge solo dalla ripresa a scrivere (60:00 per la correzione, 64:40 per il nuovo esempio).

## Esempio: angolo retta-piano con piano cartesiano (64:40 – 68:00)
(pannello in basso a destra, scritto a 64:40 – 67:40; il pannello è fatto scorrere in alto per far spazio)
**Es.** π = { x + 2y + z = 1 }   calcolare θ tra r e π
r = ( 0 ; 1 ; 1 ) + Span( 1 ; 0 ; 2 )   ← v₁
n = ( 1 ; 2 ; 1 ) ⇝ cos φ = | ⟨( 1 ; 2 ; 1 ), ( 1 ; 0 ; 2 )⟩ / ( ‖( 1 ; 2 ; 1 )‖ · ‖( 1 ; 0 ; 2 )‖ ) | = 3 / (√6 √5) = 3/√30
⟹ θ = π/2 − φ = π/2 − arccos( 3/√30 )

[verifica] ⟨(1,2,1), (1,0,2)⟩ = 3, ‖n‖ = √6, ‖v₁‖ = √5, cos φ = 3/√30 = √30/10 ✓, θ = π/2 − arccos(3/√30) = arcsin(3/√30) ≈ 0,5796 rad ≈ 33,21°. La normale (1, 2, 1) viene letta direttamente dall'equazione del piano (alla lavagna non è detto a parole se non con la freccia dal cartesiano).

## Angolo tra piani (68:20 – 76:00)
(pannello in basso a sinistra, scritto a 68:40 – 72:40; a ≈ 72:40 fatto scorrere in alto)
**Angolo tra piani:**
π₁, π₂ piani, π₁ ∩ π₂ ≠ ∅   (la barra del simbolo dell'insieme vuoto è poco leggibile: sembra «≠ 0»)
r = π₁ ∩ π₂ = v₀ + Span(v₁)
Siano w₁ ∈ giac(π₁) ortog. a v₁, w₂ ∈ giac(π₂) ortog. a v₁
⟹ **ANGOLO π₁, π₂ è l'angolo tra w₁ e w₂**
(disegno, 68:40 – 72:20: due piani π₁ e π₂ che si tagliano lungo la retta r, con v₀ su r, v₁ lungo r, w₁ in π₁ e w₂ in π₂, tutti ortogonali a r; a 73:40 – 74:40 si aggiungono le normali n₁ e n₂ e si segna l'angolo tra loro)
(pannello in basso a sinistra, scritto a 73:40 – 75:20)
**Oss.** Se n₁ (risp. n₂) è vettore ortogonale di π₁ (risp. π₂)
⟹ l'angolo π₁, π₂ = angolo tra n₁ e n₂
(una riga orizzontale chiude il paragrafo a 75:20)

(Nessun esempio numerico sul calcolo dell'angolo tra piani. Il docente non dice alla lavagna che si prende l'angolo acuto, cioè |cos|, come nel caso delle rette; la dispensa lo dice.)

## Distanze (76:20 – 104:40)
### Distanza punto-punto e punto-retta (76:40 – 81:40)
(pannello in alto a destra, scritto a 76:40 – 80:40; a ≈ 81:00 fatto scorrere in alto)
**DISTANZE:**
**Distanza punto-punto.** P, Q ∈ ℝ³
d(P, Q) = ‖P − Q‖
**Distanza punto-retta.** r = v₀ + Span(v₁) (con v₀ chiamato Q), P
(disegno: la retta r con il vettore v₁, il punto Q = v₀ su r, il punto P fuori dalla retta; il parallelogramma di lati P − Q e v₁, con l'altezza h da P a r)
Area = h ‖v₁‖
(pannello in basso a destra, a 80:20 – 81:20:)
⟹ d(P, r) = h = Area / ‖v₁‖ = ‖(P − Q) × v₁‖ / ‖v₁‖   (sotto «r»: Q + Span(v₁))

### Distanza retta-retta, caso parallelo (81:40 – 84:20)
(pannello in basso a destra, scritto a 81:40 – 84:20)
**Distanza retta-retta**
r = P + Span(v), r′ = Q + Span(v′)
{ v, v′ **paralleli** ⟹ d(r, r′) = d(P, r′) ✓
{ v, v′ **non paralleli** (r, r′ sono SGHEMBE)
(disegno: due rette parallele r e r′ con il punto P su r, il punto Q su r′, e il segmento perpendicolare da P a r′; la parentesi graffa grande a sinistra raccoglie i due casi; il segno ✓ indica che il caso parallelo si riduce alla distanza punto-retta appena fatta)

### Distanza retta-retta, caso sghembo (85:00 – 93:00)
(pannello in basso a destra, dopo aver cancellato a ≈ 84:40 la distanza punto-retta; disegno a 85:00 – 89:00, scritte a 87:00 – 92:20)
(disegno: due rette sghembe r e r′ su due piani paralleli, con i punti P, Q su r e r′ (nel disegno anche P′, Q′ come piedi della perpendicolare comune), i vettori v e v′; il parallelepipedo con spigoli v, v′ e P − Q; sotto, a parte, il parallelogramma di base (v, v′) con l'altezza h e, in basso, la vista dall'alto con r e r′ che si incrociano in un rettangolo)
d(r, r′) = d(P′, Q′) = h   (P′, Q′ sono le intersezioni delle rette con la perpendicolare comune)
⇝ Vol = Area(base) · h
d(r, r′) = h = Vol / Area(base) = | det( v | v′ | P − Q ) | / ‖ v × v′ ‖

(La giustificazione: il volume del parallelepipedo generato da v, v′, P − Q è |det(v | v′ | P − Q)| e l'area della base è ‖v × v′‖, quindi h è il rapporto. Nessun passaggio ulteriore alla lavagna.)

### Esempio: distanza tra due rette sghembe (93:00 – 96:40)
(pannello in basso a sinistra, dopo il cambio dei pannelli a 92:40; scritto a 93:00 – 96:20)
**Es.** dist. tra r = ( 0 ; 1 ; 0 ) + Span( 1 ; 0 ; 1 ) e r′ = ( 0 ; 1 ; 1 ) + Span( 1 ; 1 ; 0 )
(sotto con le graffe: P = ( 0 ; 1 ; 0 ), v = ( 1 ; 0 ; 1 ); Q = ( 0 ; 1 ; 1 ), v′ = ( 1 ; 1 ; 0 ))
① P − Q = ( 0 ; 0 ; −1 ) ⟹ det( v | v′ | P−Q ) = det( 1 1 0 ; 0 1 0 ; 1 0 −1 ) = −1 · 1 = −1
v × v′ = det( e₁ e₂ e₃ ; 1 0 1 ; 1 1 0 ) = ( −1 ; +1 ; 1 ) ⟹ d = | det | / ‖ v × v′ ‖ = **1/√3**

[verifica] det( v | v′ | P − Q ) = −1 ✓; v × v′ = (−1, 1, 1), ‖v × v′‖ = √3, d = 1/√3 ✓. Controllo con la minimizzazione di ‖P + s v − Q − t v′‖²: minimo per s = 2/3, t = 1/3, distanza √3/3 = 1/√3 ✓. (Nella matrice dell'esempio v è scritto come colonna ( 1 ; 0 ; 1 ), v′ come ( 1 ; 1 ; 0 ).)

### Distanza punto-piano (97:20 – 104:40)
(pannello in basso a sinistra, scritto a 97:20 – 104:20; a ≈ 101:00 e 102:40 fatto scorrere)
**Distanza punto-piano**
π = piano = { ax + by + cz = d }
P = punto,  Q ∈ π
n = ( a ; b ; c ) normale a π   (freccia dall'equazione di π)
(disegno, 97:20 – 101:00: un piano π con un punto Q ∈ π, il vettore n (con la freccia) uscente da π, il punto P sopra il piano, il segmento P − Q e l'angolo φ tra P − Q e n; l'altezza h indicata tratteggiata da P a π)
d(P, π) = h = | ‖P − Q‖ cos φ · ‖n‖/‖n‖ |   (l'espressione ‖P−Q‖ cos φ ‖n‖ in un'ellisse) = | ⟨(P − Q), n⟩ | / ‖n‖
(pannello sotto, 103:20 – 104:20:)
= | a x₁ + b y₁ + c z₁ − d | / √(a² + b² + c²) , dove P = ( x₁ ; y₁ ; z₁ )   (riquadrato, con «d(P, π) =» scritto davanti)

(Nessun esempio numerico sulla distanza punto-piano. Il passaggio ⟨P − Q, n⟩ = a x₁ + b y₁ + c z₁ − d, che usa Q ∈ π cioè ⟨Q, n⟩ = d, non è scritto alla lavagna.)

[verifica] ⟨P − Q, n⟩ = ⟨P, n⟩ − ⟨Q, n⟩ = a x₁ + b y₁ + c z₁ − d perché Q ∈ π ⇒ ⟨Q, n⟩ = d ✓; ‖n‖ = √(a² + b² + c²) ✓. Il modulo copre il caso in cui P stia dalla parte opposta a n (cos φ < 0).

## Errori e sviste del docente
- **Esempio retta-piano (≈ 41:20 – 42:20):** ⟨v₁, w₂⟩ = ⟨(1, 2, 2), (0, 1, 2)⟩ = 6, non 4; il coefficiente di w₂ è quindi 6/5 e non 4/5. Il docente lo corregge più tardi (barrando il 4 e scrivendo 6 a 60:40 – 61:40, e uno studente aggiorna il «6/5» nella riga di P_W a 54:40), ma il vettore finale (1 ; 4/5 ; 8/5) alla lavagna non viene mai corretto in (1 ; 6/5 ; 12/5) e il conto di cos θ resta interrotto (cos θ giusto: √205 / 15, θ ≈ 17,35°).
- **Notazione (≈ 37:00):** «l'angolo tra v e P_W(v)» senza indice, mentre nel disegno e nell'esempio il vettore è v₁.
- **Notazione (≈ 11:00):** «l'angolo tra r, r′ è l'angolo tra θ e θ′ ≤ π/2» è un modo impreciso per dire «il minore tra θ e θ′»: l'angolo è il più piccolo dei due supplementari.
- **Intestazione:** la lavagna in alto ha ancora «LEZIONE 23 SPAZIO EUCLIDEO II», perché è la lavagna lasciata dalla lezione precedente; la lezione 24 non ha titolo scritto.
- **Angolo tra piani (≈ 69:20):** la scritta «π₁ ∩ π₂ ≠ 0» sembra uno zero invece di ∅ (il segno è poco leggibile nei fotogrammi: potrebbe essere un ∅ scritto in fretta).
- **Angolo tra piani, Oss. (≈ 74:40 – 75:20):** si scrive «l'angolo π₁, π₂ = angolo tra n₁ e n₂» senza dire che va preso l'angolo acuto (cos ≥ 0), come invece era stato fatto per le rette; la definizione con w₁, w₂ ha lo stesso problema.
- **Distanza punto-piano:** manca il passaggio ⟨Q, n⟩ = d (vedi sopra); non è un errore, ma è la parte che spiega perché compare −d.
- Le proposizioni sono tutte dimostrate in modo informale o solo enunciate: Prop. «W + W′ = ℝ³ ⟹ S ∩ S′ ≠ ∅» (nessuna dimostrazione), Oss. sui generatori (nessuna), formula dell'angolo tra due piani con le normali (nessuna), distanza retta-retta (solo disegno e formula del volume), distanza punto-piano (solo disegno e cos φ). Da controllare con la trascrizione se il docente le giustifica a voce.

Nessun altro errore di calcolo: gli esempi di intersezione e angolo tra rette (cos θ = 1/√10), angolo retta-piano con normale (3/√30) e distanza tra rette sghembe (1/√3) sono corretti.

## Confronto con le dispense (cap. 24, «Lo Spazio Euclideo III»)
L'ordine è lo stesso della dispensa 2026: angoli (rette, retta-piano, piani) e poi distanze (punto-punto, punto-retta, retta-retta, punto-piano). Differenze:
- **Introduzione:** alla lavagna c'è in più la scaletta «OGGI» con la definizione generale di distanza come minimo di dist(P, Q) fra S e S′ (la dispensa dice solo che per sottospazi incidenti la distanza è zero), il richiamo della lezione 23 (forme cartesiana e parametrica) e la **Prop. W + W′ = ℝ³ ⟹ S ∩ S′ ≠ ∅** con l'Oss. sui generatori: non compaiono nel cap. 24 (probabilmente in Lezione 23 o nelle note del docente).
- **Angolo tra rette:** la lezione fa la discussione di θ + θ′ = π, cos θ′ = − cos θ e prende l'angolo con cos ≥ 0; la dispensa (24.1) dice «ϑ e π − ϑ, scegliamo l'acuto» e usa cos ϑ = ⟨v, v′⟩/(‖v‖‖v′‖) senza modulo. Entrambi equivalenti. Alla lavagna c'è un esempio con r ∩ r′ calcolata (esito 1/√10); la dispensa non ha esempio per le rette.
- **Angolo retta-piano:** stessa definizione (angolo tra v e la sua proiezione ortogonale P_W(v)) e stessa «versione alternativa» con la normale e φ + θ = π/2 (dispensa: Prop. 24.4 e Esempio 24.5). La lezione fa due esempi (proiezione con base ortogonale, poi normale da piano cartesiano) con numeri diversi dalla dispensa (Esempio 24.3: π = {x + y − z = 0}, e₃, 35,3°). La lezione non calcola la matrice di P_π come in 24.3.
- **Angolo tra piani:** la lezione dà prima la definizione diedrale con w₁, w₂ ⟂ v₁ e poi l'Oss. con le normali (dispensa: 24.6 con rette s₁, s₂ ortogonali a r, poi Prop. 24.7 sulle normali). Alla lavagna manca l'esempio (dispensa: Esempio 24.8, arccos(1/3) ≈ 70,5°).
- **Distanze:** nella dispensa punto-retta si prova con il prodotto vettoriale (24.11) e retta-retta con la definizione tramite la perpendicolare comune (24.13) e il volume (24.14): la lezione segue la stessa strada ma con il parallelogramma e il parallelepipedo disegnati, e tratta prima il caso parallelo (che si riduce al punto-retta). La distanza punto-piano alla lavagna è derivata con cos φ e la normale, mentre la dispensa dà direttamente la formula (24.17). Mancano alla lavagna gli Esempi 24.12 (punto-retta), 24.15 (rette sghembe con altri numeri) e 24.18 (punto-piano); in compenso c'è l'esempio sulle rette sghembe con numeri diversi (1/√3).
- **Notazioni:** dispensa p_π(v), v₀, v₁ come P₀ e v₁; lavagna P_W(v), v₀ + Span(v₁) e, per le distanze, P e Q come punti; la dispensa usa ⟨·,·⟩ come la lavagna.

## Punti di lettura incerta
- La scritta «giac(W)» sulla lavagna di sinistra in alto (richiamo di L23) è sotto il proiettore; si legge «giac(W)» ma si intende giac(S).
- L'ultima riga del titolo a sinistra, in alto («S ⊆ ℝ³ SPAZIO AFFINE ⟷ S = v₀ + W») è coperta dal proiettore dopo «⟷ S».
- La parte «≠ 0 / ≠ ∅» in «π₁ ∩ π₂ ≠ ∅» (≈ 69:20) è poco leggibile; il significato è chiaro.
- Gli indici e i pedici piccoli (v₁, w₁, w₂ nel disegno dei piani; P′, Q′ nel disegno del parallelepipedo) sono stati letti dal contesto: il video è a 1280×720.
- La posizione esatta della pausa (≈ 55:00 – 60:00 con gli studenti, 60:00 – 64:20 con le lavagne vuote) va confermata con la trascrizione.
- Il «= ∼ 1» a 44:00 nel calcolo di cos θ (esempio retta-piano) è un tratto interrotto, non un risultato.
- Il parallelepipedo e la vista dall'alto del caso sghembo (85:20 – 89:00) sono disegni complessi; i punti P′, Q′ sono letti come i piedi della perpendicolare comune.

## Note sulla trascrizione audio
Trascrizione non disponibile al momento della stesura (10 dic 2026): mancano tutte le note [a voce], in particolare per la motivazione della Prop. W + W′ = ℝ³ ⟹ S ∩ S′ ≠ ∅ e dell'Oss. sui generatori, il motivo per cui nel 2024 la lezione comincia con il richiamo di L23, il contenuto della pausa (domande degli studenti, la correzione del 6/5), la spiegazione a voce della distanza retta-retta e del passaggio ⟨Q, n⟩ = d, e l'eventuale annuncio degli argomenti successivi (ultimi minuti: fine a 104:44 senza saluti).
