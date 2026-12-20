@@ dopo cap53.7
La scrittura f^{−1}(W) indica un insieme, non un elemento, e non presuppone che esista la funzione inversa. Le due inclusioni qui sopra conviene ricordarle, perché tornano negli esercizi. (lezione 2026)

@@ dopo cap53.18
Per n = 1 c'è solo l'identità, che è pari: Im sg = {1}. Il segno è iniettivo solo per n = 1 e n = 2, ed è suriettivo per ogni n ≥ 2. (lezione 2026)

@@ dopo cap53.25
Il teorema è lo stesso dell'algebra lineare: un'applicazione lineare è iniettiva se e solo se ha nucleo banale. (lezione 2026)

Per la riduzione ℤ → ℤ_{N}, con N ≥ 2, c'è anche un modo più rapido per escludere che sia un isomorfismo: ℤ è infinito e ℤ_{N} è finito, quindi tra i due non esiste nessuna biiezione. (lezione 2026)

@@ dopo cap53.38
Tra tutti questi nomi il più importante è isomorfismo. Gli altri si possono sempre dire a parole, per esempio «omomorfismo iniettivo» o «omomorfismo suriettivo». (lezione 2026)

@@ dopo cap53.43
Essere isomorfi è una relazione di equivalenza tra gruppi: l'identità dà G ≅ G, l'inversa di un isomorfismo dà la simmetria e la composizione di due isomorfismi è un isomorfismo. L'idea intuitiva è che un isomorfismo accoppia gli elementi uno a uno e porta prodotti in prodotti: G_{2} è G_{1} con i nomi degli elementi cambiati. (lezione 2026)

@@ dopo cap53.50
Un altro controesempio con cui provare è m = 7 e n = 2: [0]_{7} = [7]_{7}, ma [0]_{2} ≠ [7]_{2} = [1]_{2}. (lezione 2026)

@@ dopo cap54.6
Il sottogruppo ⟨x⟩ è il **più piccolo** sottogruppo di G che contiene x: un sottogruppo che contiene x deve contenere anche e, x^{−1} e tutte le potenze di x, positive e negative. (lezione 2026)

@@ dopo cap54.23
Neanche (ℚ, +) è ciclico. Qui contare gli elementi non basta, perché ℚ è numerabile. Però x = 0 genera solo {0}, e se un x ≠ 0 fosse un generatore, il numero razionale x/2 non sarebbe della forma nx con n intero. (lezione 2026)

@@ dopo cap54.28
Le classi di ℤ_{N}^{×} si possono quindi descrivere in tre modi: sono le [a] con MCD(a, N) = 1, sono gli elementi di ℤ_{N} invertibili per il prodotto e sono i generatori del gruppo (ℤ_{N}, +). (lezione 2026)

@@ dopo cap54.39
Negli esercizi può essere chiesto il periodo di una classe in un gruppo moltiplicativo, per esempio di [4] in ℤ_{11}^{×}. Se non viene un'idea migliore, si calcolano le potenze una dopo l'altra finché si torna a [1]: 4, 5, 9, 3, 1. Il periodo è 5. (lezione 2026)

@@ dopo cap55.9
## Il test di primalità di Fermat
Il piccolo teorema di Fermat, letto al contrario, serve a riconoscere i numeri che non sono primi. Dato un intero p, si sceglie una base a con 1 < a < p e si calcola a^{p−1} modulo p. (lezione 2026)

- Se il risultato non è 1, p non è primo: è sicuro.
- Se il risultato è 1, non si può concludere che p sia primo: si riprova con un'altra base.

Esempio con p = 15. Con a = 2 si ha 2^{14} = 16384 ≡ 4 (mod 15), quindi 15 non è primo. Con a = 4 invece si ha 4^{14} ≡ 1 (mod 15), anche se 15 è composto. (lezione 2026)

Il test è rapido anche per numeri molto grandi, per i quali provare i divisori uno per uno non è praticabile. (lezione 2026)

@@ dopo cap55.18
Chiedere il resto della divisione di a^{B} per N è lo stesso che chiedere il rappresentante canonico, cioè quello tra 0 e N − 1, della classe [a]^{B} in ℤ_{N}. (lezione 2026)

@@ dopo cap56.34
L'errore è stato riconosciuto anche in aula: il numero da usare è il prodotto 3^{2} · 5 · 11^{3}, e il risultato resta 29040. (lezione 2026)

Per calcolare φ(N) bisogna fattorizzare N, e per farlo non si conosce un algoritmo efficiente: su questa difficoltà si basano diverse tecniche di crittografia. Per gli esercizi basta la formula applicata alla fattorizzazione. (lezione 2026)
