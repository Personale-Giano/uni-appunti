# 60. Il teorema spettrale

Gli endomorfismi più semplici da studiare sono quelli diagonalizzabili, che hanno una base di autovettori (capitolo 32). Su uno spazio con un prodotto scalare (o hermitiano) definito positivo viene naturale chiedere di più: **quando la base di autovettori si può scegliere ortonormale?** Il teorema spettrale risponde: esattamente quando l'endomorfismo è autoaggiunto (capitolo 59). È uno dei risultati più importanti dell'algebra lineare, perché collega la diagonalizzabilità e i prodotti scalari.

V è uno spazio reale con un prodotto scalare definito positivo, oppure complesso con un prodotto hermitiano definito positivo (capitolo 58).

## Enunciato

**Teorema (spettrale).** Un endomorfismo T : V → V è autoaggiunto se e solo se T è diagonalizzabile, con tutti gli autovalori **reali** e una base **ortonormale** di autovettori.

(In parole povere: gli endomorfismi autoaggiunti, cioè le matrici simmetriche o hermitiane in una base ortonormale, sono quelli che si diagonalizzano nel modo migliore possibile: con autovettori perpendicolari fra loro e di lunghezza 1, e con autovalori reali anche nel caso complesso.)

**Perché «spettrale» (registrazione 2025).** L'insieme degli autovalori di una matrice A si chiama **spettro** di A. Il nome viene dalla fisica: Newton (1666) scompose la luce con un prisma nello «spettro» dei colori; un gas scaldato emette luce solo di certi colori, il suo **spettro di emissione** (alcune righe sottili). Nella meccanica quantistica (anni 1920-30) lo stato di un sistema è un vettore di uno spazio con un prodotto hermitiano e soddisfa l'equazione di Schrödinger Hφ = Eφ: H è un operatore autoaggiunto e i suoi autovalori E sono le energie possibili. La luce emessa passando da un livello E₂ a un livello E₁ ha frequenza proporzionale a E₂ − E₁, quindi le righe dello spettro di emissione corrispondono alle differenze fra autovalori. È solo una motivazione del nome.

## Dimostrazione

(⇐) Se B è una base ortonormale di autovettori con autovalori reali λ₁, …, λₙ, la matrice [T]^{B}_{B} è diagonale con λ₁, …, λₙ sulla diagonale. Una diagonale reale è hermitiana, quindi T è autoaggiunto per la proposizione del capitolo 59 (la base è ortonormale).

(⇒) A lezione (registrazione 2025) lo schema è in quattro passi; i dettagli sono quelli della dispensa.

**Passo 1: gli autovalori sono reali.** Si lavora sui complessi. Sia λ un autovalore e v ≠ 0 un autovettore, T(v) = λv. Usando la (2) e la (5) del capitolo 58 e il fatto che T è autoaggiunto:

λ⟨v, v⟩ = ⟨λv, v⟩ = ⟨T(v), v⟩ = ⟨v, T(v)⟩ = ⟨v, λv⟩ = λ̄⟨v, v⟩.

Poiché ⟨v, v⟩ = ‖v‖² > 0, si può dividere: λ = λ̄, cioè λ ∈ ℝ.

**Passo 2: autospazi di autovalori diversi sono ortogonali** (registrazione 2025). Siano v₁ ∈ E_{λ₁} e v₂ ∈ E_{λ₂} con λ₁ ≠ λ₂. Allora

λ₁⟨v₁, v₂⟩ = ⟨T(v₁), v₂⟩ = ⟨v₁, T(v₂)⟩ = ⟨v₁, λ₂v₂⟩ = λ₂⟨v₁, v₂⟩,

dove l'ultimo passaggio usa che λ₂ è reale (passo 1), quindi λ̄₂ = λ₂. Allora (λ₁ − λ₂)⟨v₁, v₂⟩ = 0 e, poiché λ₁ − λ₂ ≠ 0, ⟨v₁, v₂⟩ = 0.

**Passo 3: caso complesso, per induzione sulla dimensione n di V.**
- n = 1: ogni vettore non nullo è un autovettore (T(z) = λz); un vettore di norma 1 è una base ortonormale di autovettori.
- Da n − 1 a n: per il teorema fondamentale dell'algebra (capitolo 5) il polinomio caratteristico ha una radice, quindi T ha un autovalore λ e un autovettore v₁, che si può scegliere con ‖v₁‖ = 1. La retta U = Span(v₁) è T-invariante (capitolo 59), quindi anche U^{⊥} lo è, perché T è autoaggiunto. Dalla decomposizione V = U ⊕ U^{⊥} (capitolo 43) segue dim U^{⊥} = n − 1.
- La restrizione S : U^{⊥} → U^{⊥}, S(w) = T(w), è ancora autoaggiunta: per w, w′ ∈ U^{⊥}, ⟨S(w), w′⟩ = ⟨T(w), w′⟩ = ⟨w, T(w′)⟩ = ⟨w, S(w′)⟩. Per l'ipotesi induttiva U^{⊥} ha una base ortonormale {v₂, …, vₙ} di autovettori di S.
- Ogni v_{i} è anche autovettore di T, perché T(v_{i}) = S(v_{i}) = λ_{i}v_{i}. I vettori v₂, …, vₙ stanno in U^{⊥}, quindi sono ortogonali a v₁. In tutto B = {v₁, v₂, …, vₙ} sono n vettori ortonormali di autovettori di T: una base ortonormale di autovettori.

**Passo 4: caso reale.** Si prende una base ortonormale di V; la matrice M di T in questa base è reale e simmetrica (capitolo 59). Vista come matrice complessa, M è hermitiana, quindi L_{M} : ℂⁿ → ℂⁿ è autoaggiunto per il prodotto hermitiano euclideo (corollario del capitolo 59) e, per il passo 1, tutti i suoi autovalori sono reali. Allora il polinomio caratteristico di M ha una radice λ ∈ ℝ, e det(M − λIₙ) = 0 dà un autovettore v **reale** non nullo (si risolve (M − λIₙ)x = 0 su ℝ). Con questo autovettore reale si ripete l'induzione del passo 3. ∎

(Precisazione.) Alla lavagna il passo 4 è fatto solo per V = ℝⁿ e T = L_{A}; il caso generale si riduce a questo con una base ortonormale, come sopra.

Una conseguenza importante del passo 1: **una matrice reale simmetrica ha tutti gli autovalori reali** (il polinomio caratteristico si scompone in fattori di primo grado reali).

## Il teorema per le matrici

**Corollario.** Sia A ∈ M(n, ℝ). Sono equivalenti:
- (1) A è simmetrica;
- (2) A ha autovalori reali e una base ortonormale {v₁, …, vₙ} di ℝⁿ formata da autovettori di A;
- (3) esiste una matrice **ortogonale** P tale che ᵗP A P = P⁻¹ A P = D sia diagonale; equivalentemente A = P D ᵗP.

(In parole povere: una matrice reale è simmetrica esattamente quando si può diagonalizzare con una matrice di cambio di base ortogonale, che si inverte semplicemente trasponendola.)

~Spiegazione.~ (1) ⟺ (2) è il teorema spettrale per L_{A}, che è autoaggiunto se e solo se A è simmetrica (capitolo 59). Data la base ortonormale di autovettori, la matrice P = ( v₁ | … | vₙ ) che li ha in colonna diagonalizza A, con D = diag(λ₁, …, λₙ) (capitolo 32), ed è ortogonale perché le sue colonne sono una base ortonormale (capitolo 47), quindi P⁻¹ = ᵗP. Viceversa, se P è ortogonale e P⁻¹AP = D, le colonne di P sono una base ortonormale (capitolo 47) e, da AP = PD, ogni colonna v_{i} soddisfa A v_{i} = λ_{i} v_{i}: sono autovettori.

Trappola d'esame: P è ortogonale solo se le colonne hanno **norma 1**. Con autovettori ortogonali ma non normalizzati P diagonalizza ancora A, ma P⁻¹ ≠ ᵗP. Il metodo e gli esempi sono nel capitolo 61.

## Dove si usa

- **Meccanica (registrazione 2025).** Un corpo rigido ha una matrice 3 × 3 simmetrica M; alla lavagna, far ruotare il corpo intorno all'asse v «richiede lavoro ᵗv M v». Il teorema spettrale dà tre assi ortogonali, gli autovettori, detti assi principali; si visualizzano con un ellissoide. (Precisazione: alla lavagna è chiamata «matrice momento angolare»; il nome corretto è matrice, o tensore, d'inerzia.)
- **Compressione dati (registrazione 2025).** Una matrice A simmetrica 1000 × 1000 si scrive A = P D ᵗP con P ortogonale. Se solo i primi 10 autovalori sono grandi e gli altri sono molto più piccoli, si tengono solo quelli: Â = P̂ D̂ ᵗP̂, con P̂ = ( v₁ | … | v₁₀ | 0 | … | 0 ) e D̂ = diag(λ₁, …, λ₁₀, 0, …, 0). Â occupa poca memoria (servono 10 vettori e 10 numeri) ed è vicina ad A: è una versione «compressa» di A. (Precisazione: «grandi» va inteso in valore assoluto; per una foto, che in generale non dà una matrice simmetrica, si usa un'estensione di questa idea.)
- **Analisi dei dati: la PCA (dispensa).** Dati centrati x₁, …, x_{N} ∈ ℝⁿ danno la matrice simmetrica S = (1/N) Σ x_{i} ᵗx_{i}. Gli autovettori di S con gli autovalori più grandi sono le direzioni in cui i dati variano di più; proiettando i dati sul sottospazio generato da poche di queste direzioni si ottiene una rappresentazione in dimensione più bassa che conserva gran parte dell'informazione. È il principio della Principal Component Analysis.
