@@ dopo cap10.21
**Quando k non divide N.** I multipli di k tra 1 e N sono ⌊N/k⌋, con ⌊x⌋ la parte intera (il più grande intero ≤ x, capitolo 12): ogni k-esimo numero della lista 1, 2, 3, … è un multiplo di k, e gli ultimi numeri che non completano un gruppo di k non ne contengono altri.

**Esempio (riassunto del docente).** Quanti sono gli interi tra 1 e 500 né divisibili per 3 né per 7? Si pone A = {1, …, 500}, B = {n ∈ A : 3 divide n}, C = {n ∈ A : 7 divide n}; si cerca |X| con X = A ∖ (B ∪ C).
- |B| = ⌊500/3⌋ = 166 e |C| = ⌊500/7⌋ = 71.
- B ∩ C sono i multipli di 21 (mcm di 3 e 7), quindi |B ∩ C| = ⌊500/21⌋ = 23.
- |B ∪ C| = 166 + 71 − 23 = 214, e |X| = |A| − |B ∪ C| = 500 − 214 = 286.

@@ dopo cap10.22
Notazione: la somma |A₁| + … + |A_{n}| si scrive Σ_{i=1}^{n} |A_{i}|.

@@ dopo cap10.25
Notazione: il prodotto n₁ · n₂ · … · n_{k} si scrive ∏_{i=1}^{k} n_{i}, quindi |A₁ × … × A_{k}| = ∏_{i=1}^{k} |A_{i}|. Come Σ indica una somma al variare dell'indice, ∏ indica un prodotto.

@@ dopo cap10.35
**Esempio (riassunto del docente).** Le funzioni f : {1, 2, 3} → {4, 5}: nell'albero la radice ha 2 rami (f(1) = 4 o 5), ognuno ne ha 2 (f(2)) e ognuno di questi altri 2 (f(3)). Ogni percorso dalla radice a un punto finale è una funzione: sono 2 · 2 · 2 = 2³ = 8, cioè |B|^{|A|}. Con le stesse scelte successive, i modi di elencare i sette colori dell'arcobaleno sono 7 · 6 · … · 1 = 7! = 5040 (ordinamenti, capitolo 11).

@@ dopo cap11.14
In forma precisa: un anagramma di P : I_{ℓ} → A è la parola P ∘ g, dove g : I_{ℓ} → I_{ℓ} è una biiezione (g rimescola le posizioni). Il numero di copie di una lettera a è |P^{-1}(a)|, la sua **molteplicità**.

@@ dopo cap13.15
(n su k) è sempre un **intero**: dalla formula con i fattoriali non si vede, ma (n su k) conta dei sottoinsiemi.

**Osservazione.** Si estende (n su k) a k ∉ {0, 1, …, n} ponendo (n su k) = 0 se k > n o k < 0: non ci sono sottoinsiemi con un numero negativo di elementi, né con più elementi dell'insieme. Serve per esempio nella formula di Stiefel con k = n (capitolo 15).

@@ dopo cap14.18
Un altro modo di dirlo: con A = {a₁, …, a_{n}}, una combinazione con ripetizione di ordine k è determinata da quante volte r_{i} si sceglie ogni a_{i}, con 0 ≤ r_{i} ≤ k e r₁ + … + r_{n} = k. Scegliere gli r_{i} è come spezzare la striscia di k caselle in n pezzi (anche vuoti), cioè scegliere n − 1 punti di rottura tra k + n − 1 posti: (n + k − 1 su n − 1), che per la simmetria dei binomiali (dimostrata più avanti in questo capitolo) è uguale a (n + k − 1 su k).

@@ dopo cap14.22
## Esempio: i punti di arrivo di un cammino (riassunto del docente)

Un punto parte dall'origine dell'asse x e a ogni passo si sposta di 1 a destra o a sinistra. Quanti sono i possibili punti di arrivo dopo 543 passi?
- Un cammino è una scelta **ordinata** di 543 passi, ma il punto di arrivo non dipende dall'ordine.
- Con d passi a destra e s a sinistra il punto di arrivo è x = d − s, e s = 543 − d: d determina il punto.
- I punti sono tanti quante le scelte di d, cioè le combinazioni con ripetizione di ordine 543 in {destra, sinistra}: (543 + 2 − 1 su 2 − 1) = (544 su 1) = 544.

**Un esempio che non funziona.** Ci si può muovere anche sull'asse y: a ogni passo si sceglie in {destra, sinistra, alto, basso}, e con a passi in alto e b in basso il punto di arrivo è (d − s, a − b).
- Le combinazioni con ripetizione di ordine 543 sono (546 su 3) = (546 · 545 · 544)/6 = 26 979 680: contano le quaterne di naturali (d, s, a, b) con d + s + a + b = 543.
- Ma quaterne diverse portano allo stesso punto: (1, 0) si raggiunge sia con (272, 271, 0, 0) sia con (2, 1, 270, 270).
- Non c'è più una biiezione tra combinazioni e punti di arrivo, quindi 26 979 680 non è la risposta.

Prima di usare una formula di conteggio bisogna controllare che la corrispondenza con gli oggetti da contare sia una **biiezione**: sulla retta lo è, nel piano no.

**Il conteggio giusto.** Per k ∈ ℕ sia S_{k} = {(x, y) ∈ ℤ² : |x| + |y| = k}: per P ∈ S_{k}, k è il minimo numero di passi per arrivare in P (P è a «distanza» k). Esempio: S₂ = {(2,0), (1,1), (0,2), (−1,1), (−2,0), (−1,−1), (0,−2), (1,−1)}.
- Distanze raggiungibili con 543 passi: senza tornare mai indietro si arriva a distanza 543; tornando indietro una volta, 541 (542 passi avanti, 1 indietro); due volte, 539; e così via fino a 1 (272 avanti, 271 indietro). Ogni passo indietro ne annulla uno avanti, quindi la distanza ha sempre la parità di 543: T = {1, 3, …, 541, 543} = {2n + 1 : 0 ≤ n ≤ 271}.
- |S_{k}| = 4k per k ≥ 1: i punti si elencano in quattro gruppi di k, a partire da (k, 0), (k − 1, 1), …, (1, k − 1), poi da (0, k), da (−k, 0) e da (0, −k).
- N = Σ_{k∈T} 4k = 4 Σ_{n=0}^{271} (2n + 1) = 4 · 272 + 8 Σ_{n=1}^{271} n = 4 · 272 + 4 · 271 · 272 = 4 · 272² = 295 936.

L'ultimo passaggio usa **Σ_{n=1}^{h} n = h(h + 1)/2**, che si dimostra per induzione su h: per h = 1 vale 1 = 1 · 2/2; se vale per h, allora Σ_{n=1}^{h+1} n = h(h + 1)/2 + (h + 1) = (h + 1)(h + 2)/2.

(Controllo: 4 · 272² = 544².)

@@ dopo cap15.35
**Altre due dimostrazioni di |𝒫(A)| = 2^{n} (riassunto del docente).** Il teorema del capitolo 2 è dimostrato per induzione nel capitolo 3; ecco due dimostrazioni alternative, con |A| = n.
- Contando i sottoinsiemi per numero di elementi, come sopra: con 𝒫_{k}(A) = {C ⊆ A : |C| = k}, |𝒫(A)| = Σ_{k=0}^{n} |𝒫_{k}(A)| = Σ_{k=0}^{n} (n su k).
- Sia S = {f : A → {0, 1}}. Si definisce α : 𝒫(A) → S, α(C) = f_{C}, con f_{C}(x) = 1 se x ∈ C e f_{C}(x) = 0 se x ∉ C; e β : S → 𝒫(A), β(f) = f^{-1}(1). Si verifica che β ∘ α = id_{𝒫(A)} (gli elementi dove f_{C} vale 1 sono proprio quelli di C) e α ∘ β = id_{S} (f vale 1 esattamente su f^{-1}(1)). Quindi α è biiettiva e |𝒫(A)| = |S| = 2^{n}, perché |{f : A → B}| = |B|^{|A|} (capitolo 10).

La seconda dimostrazione non usa né l'induzione né il binomio, e insieme alla prima dà di nuovo Σ_{k=0}^{n} (n su k) = 2^{n}. Un sottoinsieme è un elenco di «sì/no», uno per ogni elemento di A.
