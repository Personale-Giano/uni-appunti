# 47. Esercizi svolti dal tutorato: permutazioni, MCD, Bézout e congruenze

## La scheda

Sono gli esercizi del secondo e del terzo incontro dello stesso gruppo di tutorato del capitolo 46: permutazioni (esercizi 7-8), MCD e Bézout (9-10), congruenze e teorema di Eulero (11-13). I testi sono riformulati e i conti ricontrollati al calcolatore.

Al tutorato le permutazioni si compongono **da destra a sinistra**, come nel Quaderno (capitolo 16): in σ ∘ τ si applica prima τ. Il prodotto senza simbolo, (1 2 4)(2 7), vuol dire (1 2 4) ∘ (2 7) (capitolo 18).

## Esercizio 7: cicli disgiunti, periodo e parità

**Testo.** σ = (1 2 4) ∘ (2 7) ∘ (4 5) e τ = (3 5) ∘ (1 2 4 7 6) ∘ (1 3 5 7) in S_{7}. Scrivere σ, τ e σ ∘ τ in cicli disgiunti; trovarne tipo, periodo e parità.

Idea: i cicli dati non sono disgiunti, quindi si segue ogni numero attraverso i fattori da destra a sinistra (capitolo 17); poi tipo, periodo e parità si leggono dai cicli disgiunti.

**σ.** Si applica prima (4 5), poi (2 7), poi (1 2 4):

- 1 → 1 → 1 → 2, quindi σ(1) = 2;

- 2 → 2 → 7 → 7, quindi σ(2) = 7;

- 7 → 7 → 2 → 4, quindi σ(7) = 4;

- 4 → 5 → 5 → 5, quindi σ(4) = 5;

- 5 → 4 → 4 → 1, quindi σ(5) = 1; 3 e 6 restano fermi.

σ = (1 2 7 4 5): tipo (5), per(σ) = 5 (capitolo 18), pari, perché un ciclo di lunghezza 5 si scrive con 4 scambi (capitolo 21): (1 2 7 4 5) = (1 5) ∘ (1 4) ∘ (1 7) ∘ (1 2), con la scrittura sul primo elemento del capitolo 19.

**τ.** Con il metodo a tre righe (capitolo 16): sotto 1 2 3 4 5 6 7 si scrivono le immagini dopo (1 3 5 7), poi dopo (1 2 4 7 6), poi dopo (3 5):

- dopo (1 3 5 7): 3 2 5 4 7 6 1;

- dopo (1 2 4 7 6): 3 4 5 7 6 1 2;

- dopo (3 5): 5 4 3 7 6 1 2.

Quindi τ manda 1 → 5 → 6 → 1 e 2 → 4 → 7 → 2, con 3 fermo: τ = (1 5 6) ∘ (2 4 7). Tipo (3, 3), per(τ) = mcm(3, 3) = 3, pari (2 + 2 = 4 scambi: (1 6) ∘ (1 5) ∘ (2 7) ∘ (2 4)).

**σ ∘ τ.** Prima τ, poi σ: 1 → 5 → 1; 2 → 4 → 5; 5 → 6 → 6; 6 → 1 → 2; 3, 4, 7 tornano su sé stessi (per esempio 4 → 7 → 4). Quindi σ ∘ τ = (2 5 6) = (2 6) ∘ (2 5): tipo (3), periodo 3, pari. Torna con la regola pari ∘ pari = pari (capitolo 21).

Trappola d'esame: l'ordine. τ ∘ σ = (1 4 6) ≠ σ ∘ τ. E componendo σ da sinistra a destra si troverebbe (1 7 2 5 4), un'altra permutazione. Al tutorato il tipo di σ è scritto (5, 1, 1): nel Quaderno i punti fissi non si scrivono, quindi (5) (capitolo 19).

## Esercizio 8: una permutazione di S_{9} e la sua inversa

**Testo.** α ∈ S_{9} manda 1, 2, …, 9 rispettivamente in 5, 8, 1, 9, 6, 3, 2, 4, 7. Scriverla in cicli disgiunti, trovarne parità e periodo, calcolare α^{−1}.

Idea: si seguono le frecce dalla tabella; l'inversa si ottiene leggendo ogni ciclo al contrario.

**Cicli.** 1 → 5 → 6 → 3 → 1 e 2 → 8 → 4 → 9 → 7 → 2: α = (1 5 6 3) ∘ (2 8 4 9 7), tipo (5, 4).

**Periodo.** per(α) = mcm(5, 4) = **20**.

**Parità.** 3 + 4 = 7 scambi, quindi **dispari**: α = (1 3) ∘ (1 6) ∘ (1 5) ∘ (2 7) ∘ (2 9) ∘ (2 4) ∘ (2 8).

**Inversa.** L'inversa di un ciclo è lo stesso ciclo letto all'indietro, e i due cicli disgiunti commutano:

α^{−1} = (3 6 5 1) ∘ (7 9 4 8 2) = (1 3 6 5) ∘ (2 7 9 4 8).

Controllo: α(1) = 5 e α^{−1}(5) = 1; in generale α^{−1} ∘ α manda ogni numero in sé stesso. α^{−1} ha lo stesso tipo di α, quindi è anch'essa dispari, di periodo 20 (capitolo 20).

Trappola d'esame: invertire l'ordine dei numeri dentro ogni ciclo, non solo l'ordine dei cicli. (2 8 4 9 7)^{−1} = (7 9 4 8 2), non (2 8 4 9 7).

## Esercizio 9: MCD e Bézout di quattro coppie

**Testo.** Calcolare MCD e una coppia di coefficienti di Bézout per: a) 5355 e 651; b) 1156 e 75; c) 1377 e 1071; d) 623 e 71.

Idea: algoritmo di Euclide (capitolo 24), poi si risale sostituendo un resto alla volta (capitolo 25), raccogliendo sempre sugli ultimi due numeri.

**a) 5355 e 651.** 5355 = 8 · 651 + 147; 651 = 4 · 147 + 63; 147 = 2 · 63 + 21; 63 = 3 · 21. **MCD = 21.** Risalendo:

21 = 147 − 2 · 63 = 147 − 2(651 − 4 · 147) = 9 · 147 − 2 · 651 = 9(5355 − 8 · 651) − 2 · 651 = **9 · 5355 − 74 · 651**.

Controllo: 48 195 − 48 174 = 21.

**b) 1156 e 75.** 1156 = 15 · 75 + 31; 75 = 2 · 31 + 13; 31 = 2 · 13 + 5; 13 = 2 · 5 + 3; 5 = 3 + 2; 3 = 2 + 1; 2 = 2 · 1. **MCD = 1.** Risalendo:

1 = 3 − 2 = 2 · 3 − 5 = 2 · 13 − 5 · 5 = 12 · 13 − 5 · 31 = 12 · 75 − 29 · 31 = **447 · 75 − 29 · 1156**.

Ogni passaggio sostituisce il resto più piccolo: per esempio 2 · 3 − 5 = 2(13 − 2 · 5) − 5 = 2 · 13 − 5 · 5. Controllo: 33 525 − 33 524 = 1.

**c) 1377 e 1071.** 1377 = 1071 + 306; 1071 = 3 · 306 + 153; 306 = 2 · 153. **MCD = 153.**

153 = 1071 − 3 · 306 = 1071 − 3(1377 − 1071) = **4 · 1071 − 3 · 1377**. Controllo: 4284 − 4131 = 153.

**d) 623 e 71.** 623 = 8 · 71 + 55; 71 = 55 + 16; 55 = 3 · 16 + 7; 16 = 2 · 7 + 2; 7 = 3 · 2 + 1; 2 = 2 · 1. **MCD = 1.** Risalendo:

1 = 7 − 3 · 2 = 7 · 7 − 3 · 16 = 7 · 55 − 24 · 16 = 31 · 55 − 24 · 71 = **31 · 623 − 272 · 71**.

Controllo: 19 313 − 19 312 = 1.

Trappola d'esame: nel risalire si sbagliano facilmente i segni; il controllo finale con la moltiplicazione costa poco e va sempre fatto. I coefficienti non sono unici (capitolo 25): per d) anche (31 − 71) · 623 + (−272 + 623) · 71 = −40 · 623 + 351 · 71 = 1.

## Esercizio 10: le soluzioni di a · x + b · y = 0

**Testo.** Siano a, b ≠ 0 coprimi. Trovare tutte le soluzioni intere di a · x + b · y = 0.

Idea: a divide b · y ed è coprimo con b, quindi divide y.

Al tutorato si è prima dimostrato che, se MCD(a, b) = 1 e a | b · c, allora a | c: è la proposizione del capitolo 27, con la stessa dimostrazione (Bézout moltiplicato per c).

**Svolgimento.** Sia (x, y) una soluzione. Da a · x = −b · y segue a | b · y; poiché MCD(a, b) = 1, a | y (capitolo 27): y = a · k con k ∈ ℤ. Sostituendo, a · x + a · b · k = 0, cioè a(x + b · k) = 0, e poiché a ≠ 0, x = −b · k. Viceversa, ogni coppia di questa forma è una soluzione: a(−b · k) + b(a · k) = 0.

**Risultato.** Le soluzioni sono tutte e sole le coppie (x, y) = (−b · k, a · k), con k ∈ ℤ.

È la formula del capitolo 26 con (x_{0}, y_{0}) = (0, 0) e d = 1, a segni scambiati (k ↦ −k). In più qui si dimostra che non ci sono altre soluzioni, cosa che a lezione era stata solo enunciata. Ne segue anche il caso generale: la differenza di due soluzioni di a · x + b · y = c risolve l'equazione con c = 0, e dividendo per d i coefficienti a/d e b/d diventano coprimi.

Trappola d'esame: senza l'ipotesi di coprimi la formula perde soluzioni. 4x + 6y = 0 ha la soluzione (3, −2), che non è della forma (−6k, 4k). Prima si divide per d = 2: 2x + 3y = 0 dà (−3k, 2k).

## Esercizio 11: 1234567 non è un quadrato

**Testo.** Trovare il resto della divisione di 1234567 per 4 e dedurne che √1234567 non è intero.

Idea: modulo 4 contano solo le ultime due cifre, e un quadrato modulo 4 può essere solo [0] o [1].

**Il resto.** 1234567 = 12345 · 100 + 67 e 100 = 25 · 4, quindi [100]_{4} = [0]_{4}. Con le operazioni tra classi (capitolo 31):

[1234567]_{4} = [12345]_{4} · [0]_{4} + [67]_{4} = [67]_{4} = [3]_{4},

perché 67 = 16 · 4 + 3. Il resto è **3**.

**I quadrati modulo 4.** Ogni intero x sta in una delle 4 classi (capitolo 30): [0]^{2} = [0], [1]^{2} = [1], [2]^{2} = [4] = [0], [3]^{2} = [9] = [1]. Un quadrato è sempre congruo a 0 o a 1 modulo 4.

**Conclusione.** Se fosse x^{2} = 1234567 con x intero, si avrebbe [x]^{2} = [3]_{4}, impossibile. Quindi 1234567 non è un quadrato e √1234567 non è intero.

Trappola d'esame: il criterio funziona solo in un verso. Resto 2 o 3 esclude che sia un quadrato; resto 0 o 1 non prova niente (12 ≡ 0 e 5 ≡ 1 modulo 4, ma non sono quadrati).

## Esercizio 12: il resto di 7^{344} modulo 18

Al tutorato si è usato un teorema che nei capitoli di teoria non c'è ancora (è stato solo enunciato, senza dimostrazione).

**Teorema (Eulero-Fermat).** Siano N ≥ 1 e a un intero con MCD(a, N) = 1. Allora a^{φ(N)} ≡ 1 (mod N).

Segue dal teorema di Lagrange (capitolo 43) applicato al gruppo ℤ_{N}^{×}, che ha φ(N) elementi (capitolo 35). Al tutorato si chiama anche «teorema di Fermat-Eulero».

(In parole povere: se a non ha fattori in comune con N, elevandolo alla φ(N) (capitolo 35) si torna a 1 modulo N. Con N = 10: φ(10) = 4 e 3^{4} = 81 finisce per 1.)

Caso particolare (piccolo teorema di Fermat): se p è primo e p ∤ a, allora a^{p−1} ≡ 1 (mod p); di conseguenza a^{p} ≡ a (mod p) per ogni intero a.

**Testo.** Trovare x con 0 ≤ x < 18 e [x]_{18} = [7^{344}]_{18}.

Idea: con il teorema l'esponente si riduce modulo φ(18).

**Svolgimento.** MCD(7, 18) = 1, quindi il teorema si applica. φ(18) = φ(2) · φ(9) = 1 · 6 = 6 (capitolo 35: 2 e 9 sono coprimi, φ(9) = 3 · 2). Dunque 7^{6} ≡ 1 (mod 18). Si divide l'esponente: 344 = 6 · 57 + 2, e

7^{344} = (7^{6})^{57} · 7^{2} ≡ 1 · 49 = 2 · 18 + 13 ≡ 13 (mod 18).

**Risultato.** x = **13**.

Controllo a mano: 7^{2} = 49 ≡ 13 e 7^{3} ≡ 13 · 7 = 91 = 5 · 18 + 1 ≡ 1. Quindi già 7^{3} ≡ 1, e 344 = 3 · 114 + 2 dà di nuovo 7^{2} ≡ 13. Il teorema fornisce un esponente che funziona, non necessariamente il più piccolo.

Trappola d'esame: la base si riduce modulo N, l'esponente modulo φ(N), e solo se MCD(a, N) = 1 (esercizio 13).

## Esercizio 13: l'ultima cifra di 14^{15}

**Testo.** Determinare la cifra finale di 14^{15}.

Idea: la cifra finale è il resto della divisione per 10. Il teorema di Eulero non si applica a 14, perché MCD(14, 10) = 2: si spezza 14 = 2 · 7.

**Svolgimento al tutorato.** 14^{15} = 2^{15} · 7^{15}.

- **Potenza di 7.** MCD(7, 10) = 1 e φ(10) = φ(2)φ(5) = 4, quindi 7^{4} ≡ 1. Con 15 = 4 · 3 + 3: 7^{15} ≡ 7^{3} = 343 ≡ 3 (mod 10).

- **Potenza di 2.** Le potenze di 2 modulo 10 sono 2, 4, 8, 6, 2, 4, …: 2^{5} = 32 ≡ 2. Quindi 2^{15} = (2^{5})^{3} ≡ 2^{3} = 8 (mod 10).

Il prodotto: 8 · 3 = 24 ≡ 4 (mod 10). La cifra finale è **4**.

**Strada più corta.** 14 ≡ 4 (mod 10); 4^{2} = 16 ≡ 6 e 6 · 4 = 24 ≡ 4: le potenze di 4 alternano 4, 6, 4, 6, …, e con esponente dispari si ha 4.

Attenzione: negli appunti del tutorato le potenze di 2 sono elencate come 2, 4, 6, 8, 16, 32: il 6 è di troppo (2^{3} = 8, 2^{4} = 16 ≡ 6). Il risultato non cambia.

Trappola d'esame: non usare Eulero con MCD ≠ 1. Si direbbe 14^{4} ≡ 1 (mod 10), ma 14^{4} = 38 416 finisce per 6.
