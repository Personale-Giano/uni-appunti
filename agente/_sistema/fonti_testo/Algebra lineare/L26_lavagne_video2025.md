# Algebra lineare, Lezione 26: Il Teorema Spettrale II (lavagne dalla registrazione Webex del 2025, prof. Radeschi)

Fonte: video della registrazione Webex del 10 dic 2025 linkata su Moodle per L26, file `audio/algebra_L26_2025.mp4` (101 min 35 s, 1920×1080). Il video comincia con lo schermo nero (00:00); a 00:20 il titolo e il «Prev.» sono già scritti nel pannello in alto a sinistra. Finisce a 101:20 – 101:35 subito dopo «⟹ base on = {u₁, u₂, u₃}» dell'esempio finale, con il docente che parla davanti alla lavagna, senza saluti visibili.
**La pausa è tagliata dal video, tra 51:50 e 51:52** (fotogrammi ogni 2 s da 51:40 a 52:00): a 51:50 ci sono ancora alla lavagna la dimostrazione estesa di ① e ② e la «Compressione dati»; a 51:52 i due pannelli di destra e il pannello in basso a sinistra sono già cancellati e sotto l'enunciato del teorema c'è il riassunto «DIM ① … ②». Il docente ha la stessa maglietta prima e dopo.
**Trascrizione audio:** `trascrizioni/algebra_L26_2025.txt`, non disponibile quando le lavagne sono state lette (14 dic 2026); le note [a voce] sono state aggiunte il 20 dic 2026, raccolte in fondo al file.
Fotogrammi estratti ogni 20 s (**305**, da 00:00 a 101:20), in una cartella temporanea. **Sono stati letti tutti i 305 fotogrammi**, in 77 tavole di 4 fotogrammi consecutivi ridotti a 960×540 (l'ultima, 101:20, da sola), controllando per ogni pannello l'ultimo stato prima di cancellazioni e scorrimenti. Ritagli ingranditi a piena risoluzione ai fotogrammi (mm:ss) 00:20, 06:20 (tre ritagli: titolo, «Prev.», enunciato), 24:40 (due pannelli di destra), 25:20 (riga intera del «Prev.»), 33:00, 37:40, 40:40, 49:00, 51:40, 52:00, 56:20, 64:20 (due ritagli), 72:00, 74:20, 79:20, 84:00, 89:00, 93:40 (B₀), 97:00 (due ritagli), 101:20; fotogrammi aggiuntivi ogni 2 s da 51:40 a 52:00 (pausa). **Inquadratura**: larga e fissa per tutta la lezione (4 pannelli interi); il proiettore appeso copre la fine della prima riga del pannello in alto a sinistra (titolo, «Prev.», poi la fine della riga ① dell'esempio finale).

Convenzioni (come per L23 e L24):
- I tempi senza altra indicazione sono quelli dei fotogrammi (mm:ss).
- **[a voce]**: detto e non scritto; sono nella sezione in fondo.
- **[verifica]** indica un controllo fatto a posteriori con SymPy, non presente in lezione.
- «( a b ; c d )» indica la matrice con righe (a b) e (c d), «( a ; b ; c )» il vettore colonna. Prodotto scalare/hermitiano ⟨ , ⟩ (lineare nel primo argomento: ⟨λv, w⟩ = λ⟨v, w⟩, ⟨v, λw⟩ = λ̄⟨v, w⟩, come nella dispensa); «ON» / «on» = ortonormale; ᵗA = trasposta. La lavagna ha quattro pannelli (alto/basso, sinistra/destra) che scorrono in su e in giù; i due lati scorrono in modo indipendente.
- Disegni descritti a parole.

## Titolo e richiami della lezione precedente (00:20 – 02:20)
(pannello in alto a sinistra, già scritto a 00:20; il proiettore copre la fine delle prime due righe, la riga del «Prev.» si legge per intero a 25:20, quando il pannello è stato fatto scorrere in basso)
**LEZIONE ◯ : TEOREMA SPETTRALE II** (al posto del numero c'è un cerchio vuoto; «ALE II» è dietro il proiettore)
**Prev.** V sp. vett. su K = ℝ/ℂ, ⟨ , ⟩ prodotto scal/Hermitiano def. pos.
 → T è AUTOAGGIUNTO se ⟨Tv₁, v₂⟩ = ⟨v₁, Tv₂⟩
T: V → V autoaggiunto & B ⊆ V base ON ⟹ [T]^B_B Hermitiana
A ∈ M(n, K) Hermitiana (ᵗA = Ā) ⟹ L_A: Kⁿ → Kⁿ autoaggiunto

## Enunciato del Teorema Spettrale (02:40 – 05:40)
(pannello in basso a sinistra, scritto a 02:40 – 05:00)
**TEOREMA SPETTRALE** (sottolineato) V spazio vett. su K = ℝ/ℂ, ⟨ , ⟩ prod. scalare/Hermitiano def. pos. (⟨v, v⟩ > 0 ∀ v ≠ 0).
Allora T: V → V è autoaggiunto ⟺ T è diagonalizzabile, con autovalori reali, e base ORTONORMALE di autovettori.
(sotto, a 05:20, una freccia «⟹» isolata: è la direzione che verrà dimostrata; a 44:20 il docente la cerchia)

[verifica] Corrisponde al Teorema 26.1 delle dispense. Nessun calcolo da controllare.

## Perché «spettrale»? Lo spettro (06:00 – 12:00)
(pannello in basso a destra, scritto a 06:00 – 11:40; a ≈ 12:00 fatto scorrere in alto)
Perché "Spettrale"?   A ∈ M(n, K) ⟿ { λ autovalori di A } (sotto, con «‖»:) SPETTRO di A
**Fisica** (sottolineato) 1666 Newton
(disegno, 07:40 – 08:20: un sole con raggi, un raggio che entra in un prisma triangolare e ne esce aperto a ventaglio su uno schermo verticale, dove è colorato con i colori dell'arcobaleno)
 freccia verso i colori: «Spettro di luce» ↘ «"Immagine"» (scritto a 08:40 – 09:00)
(disegno, 09:20 – 10:20: un'ampolla con la scritta GAS, scaldata da un fornello (tre cerchietti sotto), da cui partono onde ondulate verso un secondo prisma; sullo schermo solo alcune righe sottili, una in rosso)
 freccia verso le righe: «SPETTRO DI EMISSIONE DEL GAS» (scritto a 11:00 – 11:40)

## Hilbert e la meccanica quantistica (13:00 – 25:00)
(pannello in basso a destra, dopo lo scorrimento; scritto a 13:00 – 23:40; i due lati di destra vengono fatti scorrere più volte, l'ultimo stato completo è a 24:40)
1800 – 1900   Hilbert
(disegno: una specie di lampada/proiettore che illumina la lettera A, a destra di A alcune righe tratteggiate e una colonna di punti con accanto λ₁, λ₂, …, λₙ)
1920 – 30 Meccanica quantistica.
Particelle ⟷ onde ⟷ vettori in V = L²(ℝ³, ℂ), con ⟨ , ⟩   (scritto a 15:00 – 16:40)
gas ⟷ onda φ, che soddisfa  Hφ = Eφ   Eq. Schroedinger
 (sotto H, con una freccia: «operatore autoaggiunto»; freccia verso E: «autovalore = Energia», «Energia» sottolineato; scritti a 18:00 – 19:40)
(a sinistra, 20:20 – 21:40, un disegnino dei livelli: E₂ in alto, E₁ in basso, puntini tra i due e la scritta «Gas E₁»)
 ⟶ «luce, con energia E₂ − E₁» (freccia ondulata) ⟶ frequenza = m(E₂ − E₁)   (scritto a 21:40 – 22:40)
 ⟶ spettro di emissione = { E₂ − E₁ | E₁, E₂ autovalori di H }   (scritto a 23:20 – 24:00)

[verifica] Non sono conti di algebra lineare. Fisicamente la frequenza della luce emessa è ν = (E₂ − E₁)/h (h costante di Planck): la «m» alla lavagna va letta come una costante di proporzionalità (= 1/h), non come una massa. La spiegazione è solo una motivazione del nome «spettro»; non è in programma.

## Esempio dalla meccanica: la matrice d'inerzia (26:00 – 33:00)
(pannello in basso a sinistra, dopo aver fatto scorrere a ≈ 25:20 i pannelli di sinistra e cancellato il «Prev.»; scritto a 26:00 – 31:40)
**Es.** (sottolineato) **MECCANICA**
(disegno: un oggetto irregolare (una forma a più lobi) con tre assi uscenti da un punto, v₁ verso sinistra, v₂ verso il basso a sinistra, v₃ verso l'alto, e un vettore v obliquo verso l'alto a destra)
⟿ Matrice momento angolare M (freccia sotto M:) 3×3 simmetrica
ruotare oggetto attorno all'asse v, richiede lavoro ᵗv M v   (scritto a 29:00 – 29:40)
(disegno, 31:20 – 31:40: un ellissoide con i tre semiassi tracciati)

[verifica] Imprecisione di nome: la matrice 3×3 simmetrica che descrive come «ruota» un corpo rigido è la **matrice (tensore) d'inerzia**, non la «matrice momento angolare» (il momento angolare è il vettore L = Mω). L'energia cinetica di rotazione con velocità angolare ω è ½ ᵗω M ω. Il senso della lavagna (il teorema spettrale dà tre assi principali ortogonali v₁, v₂, v₃ = autovettori di M, e l'ellissoide disegnato è quello d'inerzia) è giusto.

## Compressione dati (33:00 – 42:20)
(pannello in basso a destra, scritto a 33:00 – 40:40; a ≈ 35:20 e 38:40 i pannelli di destra scorrono, lo stato completo è a 40:40; a 42:00 sotto, nel pannello nuovo)
**COMPRESSIONE DATI:**
(disegno: una macchina fotografica che fotografa un cervo; una freccia verso un quadrato con dentro A e i lati segnati 1000 e 1000)
A simm.
⟿ A = P D P⁻¹   (sopra P⁻¹, con «‖»: ᵗP)
 P = [ v₁ | … | v₁₀₀₀ ] con freccia «base ON»;  D = diag( λ₁, …, λ₁₀₀₀ ), con un riquadro intorno ai primi λ₁, …, λ₁₀ e la scritta «grandi»; gli altri λ₁₁, …, λ₁₀₀₀ con la scritta «≪ λ₁₀»   (scritto a 37:20 – 38:20)
⟿ Â = P̂ D̂ ᵗP̂   con P̂ = [ v₁ | … | v₁₀ | 0 | … | 0 ],  D̂ = diag( λ₁, …, λ₁₀, 0, …, 0 )   (scritto a 38:40 – 39:40)
Â tiene poco spazio in memoria e d(A, Â) piccola   (scritto a 40:00 – 40:40)
Â = versione "compressa" di A   (pannello sotto, 42:00)

[verifica] Con un esempio numerico (S simmetrica 6×6 casuale, k = 2): l'approssimazione Σ_{i≤k} λᵢ vᵢ ᵗvᵢ con i k autovalori più grandi **in valore assoluto** ha lo stesso errore (norma di Frobenius 3,765) della migliore approssimazione di rango k data dalla SVD (teorema di Eckart–Young) ✓; prendendo invece i k autovalori più grandi con il segno l'errore è maggiore (4,608) se ci sono autovalori negativi grandi. Quindi «λ₁, …, λ₁₀ grandi» va inteso in valore assoluto. Inoltre la matrice di una foto non è in generale simmetrica: alla lavagna «A simm.» è un'ipotesi semplificativa (nel caso generale si usa la SVD). La dispensa dice la stessa idea con la PCA (riquadro «Collegamento con l'informatica»).

## Dimostrazione ①: gli autovalori sono reali (44:00 – 48:40)
(pannello in basso a sinistra, dopo che a ≈ 43:00 è stato cancellato l'esempio di meccanica e a 44:00 i pannelli di sinistra sono scorsi: in fondo al pannello alto compare «DIM:»; scritto a 44:20 – 48:20)
**DIM:**
① T autoagg. ⟹ autovalori di T sono reali   (K = ℂ)
λ autovalore, v ≠ 0 autovettore t.c. Tv = λv
⟨Tv, v⟩ = ⟨v, Tv⟩
λ‖v‖² = ⟨λv, v⟩ = ⟨Tv, v⟩ = ⟨v, Tv⟩ = ⟨v, λv⟩ = λ̄‖v‖²   (sotto i due ‖v‖² una graffa con «≠ 0»)
λ‖v‖² = λ̄‖v‖² ⟹ λ = λ̄ ⟹ λ ∈ ℝ

[verifica] Passaggi corretti con la convenzione ⟨v, λw⟩ = λ̄⟨v, w⟩. Controllo con una matrice hermitiana 2×2 generica ( a b+ic ; b−ic d ): gli autovalori sono (a + d ± √((a − d)² + 4(b² + c²)))/2, con discriminante ≥ 0, quindi reali ✓ (SymPy).

## Dimostrazione ②: autospazi di autovalori diversi sono ortogonali (48:40 – 51:50)
(pannello in basso a destra, scritto a 48:40 – 51:40; a ≈ 51:00 fatto scorrere in alto)
② E₁ autospazio di T con autovalore λ₁,  E₂ 〃 λ₂ ≠ λ₁
⟹ E₁, E₂ sono ortogonali tra loro.
 (frecce: v₁ ∈ E₁, v₂ ∈ E₂) vogliamo dim. che ⟨v₁, v₂⟩ = 0
⟨λ₁v₁, v₂⟩ = ⟨Tv₁, v₂⟩ = ⟨v₁, Tv₂⟩ = ⟨v₁, λ₂v₂⟩
 (le due estremità collegate con «‖» in diagonale:) λ₁⟨v₁, v₂⟩ = λ₂⟨v₁, v₂⟩
⟿ (λ₁ − λ₂)⟨v₁, v₂⟩ = 0 (sopra λ₁ − λ₂: «≠ 0») ⟹ ⟨v₁, v₂⟩ = 0

[verifica] Corretto, ma il passaggio ⟨v₁, λ₂v₂⟩ = λ₂⟨v₁, v₂⟩ usa λ̄₂ = λ₂, cioè il punto ① (autovalori reali): alla lavagna non è detto. Nell'esempio finale si vede: E₀ = Span( −1 ; 0 ; 1 ) e E₂ = Span( ( 1 ; 0 ; 1 ), ( 0 ; 1 ; 0 ) ) sono ortogonali ✓.

**Pausa: tagliata (tra 51:50 e 51:52).** Alla ripresa i pannelli di destra e il pannello in basso a sinistra sono cancellati e sotto l'enunciato (pannello in alto a sinistra) c'è il riassunto:
DIM ① T autoaggiunto ⟹ autovalori sono reali
  ② Autospazi di T con autovalori diversi sono tra loro ortogonali

## Dimostrazione ③: il caso complesso, per induzione (52:20 – 71:00)
(pannello in basso a sinistra, scritto a 52:20 – 57:40; a 57:00 i pannelli di sinistra scorrono e ③ va in alto)
③ K = ℂ. Vogliamo dimostrare che, dato T: ℂⁿ → ℂⁿ autoaggiunto, ∃ base ON di autovett.
**Per induzione su n** (sottolineato)
ⓐ n = 1:  T: ℂ → ℂ ⟿ T(z) = λz  (freccia:) ∀ z ∈ ℂ è un autovettore
  ⟹ {1} è una base ON di autovettori
ⓑ Supponiamo che S: ℂⁿ⁻¹ → ℂⁿ⁻¹ autoagg. ⟹ ∃ base ON di autovett.   (riga sottolineata: ipotesi induttiva)
 Vogliamo mostrare che T: ℂⁿ → ℂⁿ autoagg. ⟹ ∃ base ON di autovett.

(pannello in basso a destra, scritto a 58:00 – 63:20; a 63:00 fatto scorrere in alto)
λ autovalore di T (esiste per il Teorema fond. dell'algebra)
v₁ autovettore corrispondente.   T v₁ = λ v₁
Possiamo assumere ‖v₁‖ = 1
U = Span{v₁}  (dim U = 1)
U è T-invariante: ∀ u ∈ U, Tu ∈ U
T autoagg. ⟹ U⊥ è T-invariante
⟿ definisco S: U⊥ → U⊥, S(w) = Tw   (sotto U⊥: w)
(disegno, 61:00 – 62:40: la retta U con il vettore v₁ e il piano U⊥ perpendicolare, disegnato in giallo; più tardi, a 67:00 – 68:20, dentro il piano U⊥ frecce rosse/arancio v₂, …)

(pannello in basso a destra, scritto a 64:00 – 70:40; a 67:00 fatto scorrere in alto)
S è autoaggiunto. Inoltre, il fatto che ℂⁿ = U ⊕ U⊥
⟿ dim ℂⁿ = dim U + dim U⊥ (sotto, con «‖»: n e 1) ⟹ dim U⊥ = n − 1
⟿ S: U⊥ → U⊥ è un end. autoaggiunto con dim U⊥ = n − 1
⟹ ∃ base ORTONORMALE di autovettori di S, {v₂, …, vₙ}
**OSS.** λ₂v₂ = Sv₂ = Tv₂ ⟹ v₂, …, vₙ sono autovettori di T
 B = {v₁, v₂, …, vₙ} sono • tanti quanti dim ℂⁿ • ORTONORMALI • Autovettori di T  } = Base ortonormale di autovett.

[verifica] Schema corretto (è la dimostrazione della dispensa, Teorema 26.1). Passaggi lasciati impliciti alla lavagna: (a) «S è autoaggiunto» non è dimostrato (segue da ⟨Sw, w′⟩ = ⟨Tw, w′⟩ = ⟨w, Tw′⟩ = ⟨w, Sw′⟩ per w, w′ ∈ U⊥); (b) «T autoagg. ⟹ U⊥ T-invariante» è la Prop. 25.10 della dispensa (se w ⊥ v₁ allora ⟨Tw, v₁⟩ = ⟨w, Tv₁⟩ = λ̄⟨w, v₁⟩ = 0); (c) l'ipotesi induttiva è scritta per S: ℂⁿ⁻¹ → ℂⁿ⁻¹ ma viene applicata a U⊥, che è un sottospazio di dimensione n − 1 con il prodotto ristretto (va bene perché la dimostrazione vale per ogni spazio hermitiano di dimensione n − 1, come nella dispensa); (d) v₁ è ortogonale a v₂, …, vₙ perché questi stanno in U⊥; (e) «λ₂v₂» indica l'autovalore di S relativo a v₂.

## Dimostrazione ④: il caso reale (71:20 – 75:00)
(pannello in basso a destra, scritto a 71:20 – 74:00; il disegno U, U⊥ è rimasto a destra)
④ K = ℝ
 T = L_A: ℝⁿ → ℝⁿ
 (freccia ondulata ↓) [ L_A: ℂⁿ → ℂⁿ ] (riquadrato)
 ↪ L_A diagonalizzabile, con base on di autovettori
 A ha coeff. reali + autovalori reali
  ⇓
 ∃ base {v₁ … vₙ} ortonormale di ℝⁿ

[verifica] Passaggio sintetico: dagli autovalori reali di A (caso complesso) si ottengono autovettori reali risolvendo (A − λI)x = 0 su ℝ, e poi si ripete l'induzione di ③ (così la dispensa). Alla lavagna il caso reale è fatto solo per V = ℝⁿ e T = L_A; il caso di un V reale qualunque si riduce a questo prendendo una base ortonormale di V (dispensa).

## Corollario: matrici simmetriche reali (75:00 – 78:20)
(pannello in basso a destra, dopo aver cancellato a 74:40 – 75:00 il pannello «S è autoaggiunto»; scritto a 75:20 – 78:20; a 78:20 i pannelli scorrono e ④ torna sotto)
**COR** (sottolineato) A ∈ M(n, ℝ). Allora sono equivalenti
① A simmetrica
② A ha autovalori reali, e una base {v₁ … vₙ} ortonormale di ℝⁿ di autovettori di A
③ A = P D P⁻¹ = P D ᵗP,  D = diag( λ₁, …, λₙ ) (freccia: autovalori),  P = [ v₁ | … | vₙ ] (freccia: autovettori) matrice ortogonale, P⁻¹ = ᵗP

[verifica] Corrisponde al Corollario 26.2 delle dispense ✓ (nella dispensa la ③ è scritta ᵗM A M = M⁻¹AM = D). Verificato sull'esempio finale: P ortogonale e A = P D ᵗP (sotto).

## Come si calcola una base ortonormale di autovettori (78:40 – 83:40)
(pannello in basso a sinistra, dopo aver cancellato a ≈ 78:40 l'enunciato del teorema e il riassunto; scritto a 79:00 – 83:20; a 82:40 i pannelli di sinistra scorrono)
**Come calcoliamo base on di autovettori di A** (sottolineato, «on» sottolineato due volte)
① Calcoliamo autovalori λ₁, …, λₘ
② Per ogni λ autovalore, calcoliamo E_λ = Ker(A − λI) e calcoliamo base B_λ ⊆ E_λ
③ Per ogni λ, applichiamo Gram Smith per ortonormalizzare B_λ ⟿ base B̂_λ ⊆ E_λ ortonormale
④ Mettiamo assieme B̂_λ₁, …, B̂_λₘ = B base ortonormale di autovettori
(a 83:20 – 83:40 la dimostrazione ③ riappare in basso a sinistra e viene cancellata)

[verifica] Metodo corretto: per ② della dimostrazione i vettori di autospazi diversi sono già ortogonali, quindi basta ortonormalizzare dentro ogni autospazio. Refuso: «Gram Smith» = **Gram–Schmidt**.

## Esempio: base ortonormale di autovettori di A = ( 1 0 1 ; 0 2 0 ; 1 0 1 ) (84:00 – 101:20)
(pannello in basso a sinistra, poi in alto a sinistra dopo lo scorrimento a 87:40; scritto a 84:00 – 89:20)
**Es.** (sottolineato) A = ( 1 0 1 ; 0 2 0 ; 1 0 1 ).  Calcolare base on di autovettori.
① p_A(t) = det(A − tI) = det( 1−t 0 1 ; 0 2−t 0 ; 1 0 1−t ) = (2 − t) det( 1−t 1 ; 1 1−t )   (freccia ↓ sopra lo 0 della seconda colonna: sviluppo lungo la colonna centrale; l'ultimo determinante è dietro il proiettore dopo 87:40, si legge a 85:40 – 87:20)
 = (2 − t)((1 − t)² − 1) = (2 − t)(t² − 2t) = −t(t − 2)²   (sotto (1 − t)² − 1: «t² − 2t + 1 − 1», con 1 − 1 barrati)
autovalori 0 con m_a(0) = 1, 2 con m_a(2) = 2   (scritto a 87:40 – 88:20)

[verifica] p_A(t) = −t³ + 4t² − 4t = −t(t − 2)² ✓; det( 1−t 1 ; 1 1−t ) = t² − 2t ✓; tutti i passaggi intermedi coincidono ✓ (SymPy). Autovalori 0 (m_a = 1) e 2 (m_a = 2) ✓.

(pannello in basso a destra, scritto a 90:20 – 97:00, dopo aver cancellato a 90:00 il corollario dal pannello basso; a 93:40 e 96:00 i pannelli scorrono)
② λ = 0
E₀ = Ker A (sotto A, con «‖»: ( 1 0 1 ; 0 2 0 ; 1 0 1 )) = { v = ( x ; y ; z ) | Av = 0 } = { ( x ; y ; z ) | x + z = 0, 2y = 0, x + z = 0 } = { ( −z ; 0 ; z ) | z ∈ ℝ } = Span( −1 ; 0 ; 1 )
 (sotto il sistema, con una freccia: x = −z, y = 0, z = z; la terza equazione x + z = 0 è barrata perché uguale alla prima)
B₀ = { v₁ = ( −1 ; 0 ; 1 ) } base di E₀   (il segno «−» è piccolo, letto anche dal ritaglio a 101:20 dove compare (−1 ; 0 ; 1)/√2)
(riga orizzontale)
λ = 2
E₂ = Ker(A − 2I) (sotto, con «‖»: ( −1 0 1 ; 0 0 0 ; 1 0 −1 )) = { ( x ; y ; z ) | −x + z = 0, 0 = 0, x − z = 0 } = { ( z ; y ; z ) | z, y ∈ ℝ } = Span( ( 1 ; 0 ; 1 ), ( 0 ; 1 ; 0 ) )
 (sotto il sistema: x = z, y = y, z = z; sotto ( z ; y ; z ): ( z ; 0 ; z ) + ( 0 ; y ; 0 ) = z( 1 ; 0 ; 1 ) + y( 0 ; 1 ; 0 ); le righe −x + z = 0 e 0 = 0 sono barrate)

[verifica] Ker A = Span( −1 ; 0 ; 1 ) ✓ e Ker(A − 2I) = Span( ( 1 ; 0 ; 1 ), ( 0 ; 1 ; 0 ) ) ✓ (SymPy, nullspace); A − 2I = ( −1 0 1 ; 0 0 0 ; 1 0 −1 ) ✓. Controlli diretti: A( −1 ; 0 ; 1 ) = 0, A( 1 ; 0 ; 1 ) = ( 2 ; 0 ; 2 ), A( 0 ; 1 ; 0 ) = ( 0 ; 2 ; 0 ) ✓. m_g(2) = 2 = m_a(2) ✓.

(pannello in basso a destra nuovo, scritto a 97:00 – 101:00)
B₂ = { v₂ = ( 1 ; 0 ; 1 ), v₃ = ( 0 ; 1 ; 0 ) } base di E₂
B̂₀ = { u₁ = (1/‖v₁‖) v₁ = (1/√2)( −1 ; 0 ; 1 ) }   (sottolineato due volte)
B̂₂ = { u₂ = (1/‖v₂‖) v₂ = (1/√2)( 1 ; 0 ; 1 ), u₃ = v₃ }   (sottolineati)
⟹ base on = { u₁, u₂, u₃ }   (scritto a 101:00; il video finisce a 101:35)

[verifica] v₂ e v₃ sono già ortogonali (⟨v₂, v₃⟩ = 0), quindi Gram–Schmidt si riduce a normalizzare ✓; ‖v₁‖ = ‖v₂‖ = √2, ‖v₃‖ = 1 ✓. Con P = [ u₁ | u₂ | u₃ ]: ᵗP P = I₃ ✓, ᵗP A P = diag(0, 2, 2) ✓, P diag(0, 2, 2) ᵗP = A ✓ (SymPy; det P = 1). La matrice P e la D non sono scritte alla lavagna (il video finisce prima).

## Errori e sviste del docente
- **«Matrice momento angolare» (≈ 28:20):** la matrice 3×3 simmetrica del corpo rigido è la matrice (tensore) **d'inerzia**; il momento angolare è un vettore. Il «lavoro ᵗv M v» va inteso come energia cinetica di rotazione ½ ᵗω M ω.
- **«frequenza = m(E₂ − E₁)» (≈ 22:20):** la relazione è ν = (E₂ − E₁)/h; «m» va letto come costante (1/h), non come massa (fuori programma).
- **Compressione dati (≈ 38:20):** i 10 autovalori da tenere sono i più grandi **in valore assoluto**; e la matrice di una foto in generale non è simmetrica («A simm.» è un'ipotesi).
- **Dimostrazione ② (≈ 50:20):** ⟨v₁, λ₂v₂⟩ = λ₂⟨v₁, v₂⟩ usa λ₂ ∈ ℝ (punto ①), non detto.
- **Dimostrazione ③ (≈ 64:00):** «S è autoaggiunto» non dimostrato; l'ipotesi induttiva è scritta per ℂⁿ⁻¹ e applicata a U⊥ (sottospazio di dimensione n − 1, non ℂⁿ⁻¹).
- **Dimostrazione ④ (≈ 73:00):** solo V = ℝⁿ, T = L_A, con il passaggio «autovalori reali ⟹ base ON di ℝⁿ» non spiegato.
- **Refuso (≈ 81:40):** «Gram Smith» per Gram–Schmidt.
- **Titolo (00:20):** «LEZIONE ◯» con un cerchio vuoto al posto del numero 26.

Nessun errore di calcolo: p_A(t) = −t(t − 2)², autovalori 0 e 2, E₀ = Span( −1 ; 0 ; 1 ), E₂ = Span( ( 1 ; 0 ; 1 ), ( 0 ; 1 ; 0 ) ), base on { (1/√2)( −1 ; 0 ; 1 ), (1/√2)( 1 ; 0 ; 1 ), ( 0 ; 1 ; 0 ) } sono tutti corretti.

## Punti di lettura incerta
- Il segno di v₁ = ( −1 ; 0 ; 1 ) in B₀ (93:20 – 97:00): il «−» è piccolo; confermato da Span( −1 ; 0 ; 1 ) nella riga sopra e da (1/√2)( −1 ; 0 ; 1 ) a 101:20.
- Il secondo autovalore nella colonna del disegno di Hilbert (13:40 – 14:20): sembra «λ₂», ma è scritto come λ₁ (lettura al limite).
- Il simbolo davanti a (E₂ − E₁) nella frequenza (22:20): letto «m».
- Fine della prima riga del titolo e del «Prev.» (dietro il proiettore): ricostruiti dal ritaglio a 25:20 («prodotto scal/Hermit… def pos») e dall'enunciato.

## Note dalla trascrizione audio (aggiunte il 20 dic 2026)
Da `trascrizioni/algebra_L26_2025.txt` (Whisper; i tempi sono quelli dell'audio, pausa tagliata).
- **[a voce] 04:12 – 05:20** «Il teorema che vi cambierà la vita»: la direzione più interessante è autoaggiunto ⟹ base ON di autovettori, autovalori reali.
- **[a voce] 06:40 – 14:28** Storia del nome: spettro di Newton (dal latino, «immagine»), spettri di emissione come impronta digitale dei gas (spettroscopia), Hilbert chiama «spettro» l'insieme degli autovalori per somiglianza.
- **[a voce] 29:45 – 30:54** Matrice del corpo rigido: gli autovettori sono le direzioni preferenziali di rotazione; il minimo e il massimo sforzo sono il più piccolo e il più grande autovalore, il terzo è un punto critico. Si può sostituire il corpo con un ellissoide con la stessa inerzia.
- **[a voce] 34:54** Per la compressione si assume la matrice simmetrica («c'è sempre un modo» di renderla tale).
- **[a voce] 36:36 – 38:23** La ridondanza dei dati si vede in pochi autovalori molto grandi e tanti piccoli, che si possono buttare.
- **[a voce] 43:07** Davanti a una matrice simmetrica il primo pensiero deve essere: diagonalizzabile, autovalori reali, autovettori ortonormali.
- **[a voce] 01:00:00 – 01:05:52** «S = T ristretto a U⊥ continua a essere autoaggiunto» è detto senza conti.
- **[a voce] 01:11:10 – 01:13:41** Caso reale: «è solo l'idea», contano il concetto (si passa dai complessi per tornare ai reali) più dei dettagli.
- **[a voce] 01:21:48** Gram-Schmidt un autospazio alla volta, altrimenti si rischia di perdere la proprietà di autovettore.
- **[a voce] 01:25:50** Il polinomio caratteristico va tenuto scomposto in fattori: non aprire le parentesi.
- **[a voce] 01:28:12 – 01:29:57** Controlli: autovalori reali (matrice simmetrica); dim E₀ = 1 e dim E₂ = 2, come le molteplicità algebriche.
- **[a voce] 01:37:21 – 01:38:22** Un autospazio contiene sempre un vettore non nullo: se viene solo 0 c'è un errore nel sistema o nell'autovalore.
- **[a voce] 01:40:38 – 01:41:21** Fine del corso; nessuna indicazione specifica sull'esame.

## Confronto con la dispensa §26
- **In più alla lavagna:** la motivazione del nome «spettrale» (Newton 1666, spettro di emissione dei gas, Hilbert, meccanica quantistica: Hφ = Eφ con H autoaggiunto e livelli di energia = autovalori); l'esempio della matrice d'inerzia di un corpo rigido (assi principali, ellissoide); la compressione dati con Â = P̂ D̂ ᵗP̂ (la dispensa ha la stessa idea come PCA nel riquadro «Collegamento con l'informatica»); la ricetta in 4 passi «Come calcoliamo base on di autovettori» (Gram–Schmidt dentro ogni autospazio); la dimostrazione separata di ② (autospazi di autovalori diversi ortogonali), che nella dispensa è solo citata nell'esercizio 26.4.
- **Ordine diverso:** la lavagna fa ① autovalori reali, ② ortogonalità, ③ induzione nel caso complesso, ④ caso reale; la dispensa dimostra prima (⇐) e poi (⇒) con lo stesso schema (realtà degli autovalori, induzione, caso reale con una base ON).
- **Della dispensa non fatto a lezione:** la direzione (⇐) del teorema (base ON di autovettori con autovalori reali ⟹ T autoaggiunto, via Prop. 25.6) è solo enunciata (a lezione si cerchia «⟹»); l'osservazione che una matrice reale simmetrica ha tutti gli autovalori reali vista come matrice complessa (alla lavagna è implicita in ④); l'Esercizio 26.3 (( 3 1 ; 1 1 ) ha base ortonormale di autovettori, ( 3 1 ; 0 1 ) no); l'Esercizio 26.5 (matrice hermitiana complessa ( 2 i i ; −i 1 0 ; −i 0 1 ), autovalori 0, 1, 3). L'Esercizio 26.4 della dispensa è **lo stesso esempio** fatto alla lavagna (stessa A, stessi autospazi; la dispensa normalizza (1/√2)( 1 ; 0 ; −1 ), la lavagna (1/√2)( −1 ; 0 ; 1 ): differiscono solo per il segno, entrambe giuste).
- **Errori della lavagna:** nessun errore di calcolo; imprecisioni elencate sopra (matrice «momento angolare» al posto di matrice d'inerzia, autovalori «grandi» da intendere in valore assoluto, passaggi impliciti in ② ③ ④, refuso «Gram Smith»).
