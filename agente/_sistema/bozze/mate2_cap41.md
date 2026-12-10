# 41. Intersezione di sottogruppi e sottogruppi di ℤ

## L'intersezione è un sottogruppo, l'unione no

**Proposizione.** Se H_{1} e H_{2} sono sottogruppi di G, allora H_{1} ∩ H_{2} ≤ G.

(In parole povere: gli elementi che appartengono a entrambi i sottogruppi formano ancora un sottogruppo.)

Dimostrazione (criterio dei sottogruppi, capitolo 40).

- i) Il neutro e di G sta in H_{1} e in H_{2}, quindi e ∈ H_{1} ∩ H_{2} ≠ ∅.
- ii) Siano x, y ∈ H_{1} ∩ H_{2}. Poiché x, y ∈ H_{1} e H_{1} è un sottogruppo, x \* y^{−1} ∈ H_{1}; lo stesso vale in H_{2}. Quindi x \* y^{−1} ∈ H_{1} ∩ H_{2}. ∎

In generale l'unione di due sottogruppi **non** è un sottogruppo. Controesempio in (ℤ, +): 2ℤ e 3ℤ sono sottogruppi, e 2, 3 ∈ 2ℤ ∪ 3ℤ, ma 2 + 3 = 5 ∉ 2ℤ ∪ 3ℤ (5 non è multiplo né di 2 né di 3). L'unione non è stabile rispetto alla somma.

Succede lo stesso con i sottospazi vettoriali in algebra lineare: l'intersezione di due sottospazi è un sottospazio (due piani per l'origine si tagliano in una retta, due rette in un punto), mentre l'unione di due rette non è un sottospazio. Il motivo è lo stesso: l'intersezione conserva la chiusura rispetto alla somma, l'unione no.

## I sottogruppi Nℤ

Per N ∈ ℕ, Nℤ = { multipli di N } = { Nk : k ∈ ℤ }. Per il criterio, Nℤ ≤ ℤ: Nℤ ≠ ∅ perché 0 = N · 0 ∈ Nℤ; se m_{1} = Nk_{1} e m_{2} = Nk_{2}, allora m_{1} − m_{2} = N(k_{1} − k_{2}) ∈ Nℤ (in notazione additiva «x \* y^{−1}» diventa x − y). Si ha 0ℤ = {0} e 1ℤ = ℤ.

Si può prendere N ∈ ℕ senza perdere nulla: i multipli di −N sono gli stessi di N ((−N)ℤ = Nℤ, per esempio (−6)ℤ = 6ℤ).

Intersezioni di sottogruppi di questa forma:

- 2ℤ ∩ 3ℤ = 6ℤ;
- 6ℤ ∩ 4ℤ = 12ℤ;
- Nℤ ∩ Mℤ = mℤ, dove m = mcm(N, M).

(La ragione: un intero è multiplo di N e di M insieme se e solo se è multiplo del minimo comune multiplo.) Esempio: 12ℤ ∩ 18ℤ = 36ℤ, perché mcm(12, 18) = 36.

Aggiunta, non dagli appunti del docente: Nℤ ⊆ Mℤ se e solo se M | N. I sottogruppi di ℤ che contengono 12ℤ sono quindi Mℤ con M | 12: ℤ, 2ℤ, 3ℤ, 4ℤ, 6ℤ, 12ℤ.

## Teorema: tutti i sottogruppi di ℤ sono Nℤ

**Teorema.** (Negli appunti del docente è una «Proposizione»; è il teorema 6.11 del libro.) Ogni sottogruppo di (ℤ, +) è della forma Nℤ per un opportuno N ∈ ℕ.

(In parole povere: l'unico modo di avere un gruppo di interi chiuso per somma e opposto è prendere tutti i multipli di un numero; non esistono sottogruppi «strani».)

Dimostrazione.

1. Sia H ≤ ℤ. Se H = {0}, allora H = 0ℤ.
2. Altrimenti esiste x ∈ H con x ≠ 0; poiché H contiene anche −x, esiste un elemento positivo. L'insieme S = { a ∈ H : a > 0 } ⊆ ℕ non è vuoto, quindi per il principio del minimo (capitolo 3) ha un minimo N = min S.
3. N ∈ H e H è un sottogruppo, dunque tutti i multipli di N sono in H: Nℤ ⊆ H.
4. Sia y ∈ H. Si divide y per N: y = Nq + r, con 0 ≤ r < N. Allora r = y − Nq è differenza di due elementi di H (Nq ∈ H per il punto 3), quindi r ∈ H. Poiché r < N e N è il minimo dei positivi di H, deve essere r = 0. Quindi y = Nq ∈ Nℤ, cioè H ⊆ Nℤ.
5. Da 3 e 4, H = Nℤ. ∎

Passaggio chiave (punto 4): r potrebbe essere 0 oppure no, ma r ∈ H e r < N; se fosse positivo sarebbe in S più piccolo del minimo, quindi r = 0. È la stessa idea della divisione euclidea (capitolo 23).

Dettaglio del punto 3: da N ∈ H, per chiusura N + N = 2N ∈ H, 2N + N = 3N ∈ H e così via; per gli opposti −N, −2N, … ∈ H; e 0 ∈ H perché è il neutro. Quindi ogni multiplo di N sta in H.

## Esempio aggiunto: aℤ + bℤ

Questo esempio non è negli appunti del docente, ma è un'applicazione diretta del teorema. Siano a, b ∈ ℤ non entrambi nulli. L'insieme H = { ax + by : x, y ∈ ℤ } (somme di un multiplo di a e uno di b) è un sottogruppo di ℤ (contiene 0 e la differenza di due elementi è a(x − x') + b(y − y')). Per il teorema H = dℤ, dove d è il minimo elemento positivo di H. Per l'identità di Bézout (capitolo 25), d = MCD(a, b). Esempio: 12ℤ + 18ℤ = 6ℤ, perché MCD(12, 18) = 6 (ad esempio 6 = 18 − 12).

## Collegamento con ℤ_{N}

La classe di resto [r]_{N} = { r + Nk : k ∈ ℤ } si ottiene sommando r ai multipli di N: [r]_{N} = r + Nℤ. Le classi di resto sono quindi i «traslati» del sottogruppo Nℤ: è il caso più semplice dei laterali (capitolo 43).
