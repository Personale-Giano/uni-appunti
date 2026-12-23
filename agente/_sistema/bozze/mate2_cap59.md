# 59. Teorema cinese dei resti, criteri di divisibilità e generatori di ℤ_{N}^{×}

## Il teorema cinese dei resti
**Teorema (cinese dei resti).** Siano a, b ≥ 2 con MCD(a, b) = 1. Per ogni r, s ∈ ℤ il sistema x ≡ r (mod a), x ≡ s (mod b) ha soluzione, ed è unica modulo ab.

(In parole povere: se i due moduli non hanno fattori in comune, si possono scegliere i due resti a piacere, e il numero cercato esiste sempre. Per esempio un numero che diviso per 3 dà 2 e diviso per 5 dà 3 è 8.)

**Dimostrazione.** È l'isomorfismo del capitolo 56 letto con altre parole. La funzione ℤ_{ab} → ℤ_{a} × ℤ_{b}, [x]_{ab} ↦ ([x]_{a}, [x]_{b}), è biiettiva: suriettiva vuol dire che ogni coppia di resti ([r], [s]) si ottiene, iniettiva che si ottiene da una sola classe modulo ab. ∎

Le due forme, «ℤ_{ab} ≅ ℤ_{a} × ℤ_{b} se MCD(a, b) = 1» e «il sistema ha una sola soluzione modulo ab», sono quindi lo stesso teorema.

## Risolvere un sistema
**Metodo 1: sostituzione.** Si scrive x = r + ak e si mette nella seconda congruenza, che diventa una congruenza lineare in k (capitolo 57).

Esempio: x ≡ 5 (mod 8), x ≡ 2 (mod 9). Da x = 5 + 8k si ha 8k ≡ −3 (mod 9); 8 ≡ −1, quindi k ≡ 3 (mod 9) e x = 5 + 24 = 29. Soluzione: **x ≡ 29 (mod 72)**.

**Metodo 2: Bézout.** Se ua + vb = 1, allora x = s · ua + r · vb è una soluzione: modulo a resta r · vb ≡ r, modulo b resta s · ua ≡ s. Nell'esempio (−1) · 8 + 1 · 9 = 1, quindi x = 2 · (−8) + 5 · 9 = 29.

Trappola d'esame: nel metodo 2 i resti si incrociano. Il resto modulo a moltiplica il termine con b, e viceversa.

**Con i coefficienti.** Si risolve prima ogni congruenza da sola. Esempio: 3x ≡ 4 (mod 5), 2x ≡ 3 (mod 7). Gli inversi sono [3]_{5}^{−1} = [2] e [2]_{7}^{−1} = [4], quindi x ≡ 3 (mod 5) e x ≡ 5 (mod 7). Da x = 5 + 7k: 7k ≡ −2 (mod 5), cioè 2k ≡ 3 e k ≡ 4. Soluzione: **x ≡ 33 (mod 35)**.

**Con tre congruenze.** Se i moduli sono a due a due coprimi, si uniscono le prime due e poi si aggiunge la terza. Esempio: x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7). Le prime due danno x ≡ 8 (mod 15). Da 8 + 15k ≡ 2 (mod 7) segue k ≡ 1 (mod 7): **x ≡ 23 (mod 105)**.

**Moduli non coprimi.** Il teorema non si applica (precisazione). Il sistema x ≡ r (mod a), x ≡ s (mod b) ha soluzioni se e solo se MCD(a, b) divide r − s, e in quel caso la soluzione è unica modulo mcm(a, b). Infatti r + ak ≡ s (mod b) è la congruenza ak ≡ s − r (mod b), risolubile se e solo se MCD(a, b) | s − r (capitolo 57).
- x ≡ 3 (mod 4), x ≡ 1 (mod 6): MCD = 2 divide 2, e la soluzione è x ≡ 7 (mod 12).
- x ≡ 3 (mod 4), x ≡ 2 (mod 6): impossibile, perché x dovrebbe essere sia dispari sia pari.

## I criteri di divisibilità
Sia k = c_{n} … c_{1}c_{0} un numero scritto in base 10, cioè k = c_{0} + c_{1} · 10 + … + c_{n} · 10^{n} (capitolo 24).

**Proposizione (criteri di divisibilità).** k è divisibile:
- per 2 se e solo se c_{0} è pari;
- per 5 se e solo se c_{0} è 0 oppure 5;
- per 10 se e solo se c_{0} = 0;
- per 3 se e solo se la somma delle cifre è divisibile per 3;
- per 9 se e solo se la somma delle cifre è divisibile per 9;
- per 11 se e solo se la somma a segni alterni c_{0} − c_{1} + c_{2} − … è divisibile per 11.

(In parole povere: invece di dividere un numero enorme si guardano le sue cifre. Tutto dipende da quanto vale 10 modulo il divisore: 0, 1 oppure −1.)

**Dimostrazione.** a divide k se e solo se [k]_{a} = [0], e [k]_{a} = [c_{0}] + [c_{1}][10] + … + [c_{n}][10]^{n}.
- Modulo 2, 5 e 10 si ha [10] = [0]: resta solo [c_{0}].
- Modulo 3 e 9 si ha [10] = [1]: ogni potenza vale [1] e resta [c_{0} + c_{1} + … + c_{n}].
- Modulo 11 si ha [10] = [−1]: le potenze valgono [1] e [−1] alternate, e resta [c_{0} − c_{1} + c_{2} − …]. ∎

La dimostrazione dice di più: k e la somma delle sue cifre hanno lo **stesso resto** modulo 3 e modulo 9, e lo stesso vale per la somma alterna modulo 11.

Esempio: k = 2517090248794. La somma delle cifre è 58, quindi k non è divisibile per 3. La somma alterna, partendo dalle unità, è 4 − 9 + 7 − 8 + 4 − 2 + 0 − 9 + 0 − 7 + 1 − 5 + 2 = −22: **k è divisibile per 11**.

Trappola d'esame: per l'11 si parte dalle unità con il segno +. Partendo dall'altra parte il segno può cambiare: la divisibilità non cambia, ma il resto può cambiare.

## Potenze con base non coprima: spezzare la base
Se MCD(a, N) > 1 il teorema di Eulero non si applica ad a (capitolo 55). Un metodo è scrivere a come prodotto: si usa Eulero sul fattore coprimo con N e per l'altro si cerca il giro delle potenze, guardando da quale esponente comincia.

Esempio: il resto di 6^{755} diviso 62. Si ha [6]^{755} = [2]^{755} · [3]^{755}.
- MCD(3, 62) = 1 e φ(62) = 30. Da 755 = 30 · 25 + 5 segue [3]^{755} = [3]^{5} = [243] = [57].
- Le potenze di [2] sono 2, 4, 8, 16, 32 e poi [64] = [2]: si ripetono ogni 5. 755 è multiplo di 5, quindi [2]^{755} = [2]^{5} = [32].
- [57] · [32] = [−5] · [32] = [−160] = [26]. Il resto è **26**.

Esempio: le ultime due cifre di 28^{203}, cioè il resto modulo 100. Si ha 28 = 4 · 7.
- φ(100) = 40 e 203 = 40 · 5 + 3: [7]^{203} = [7]^{3} = [343] = [43].
- Le potenze di [4] sono 4, 16, 64, 56, 24, 96, 84, 36, 44, 76 e poi di nuovo 4: si ripetono ogni 10. Quindi [4]^{203} = [4]^{3} = [64].
- [64] · [43] = [2752] = [52]. Le ultime due cifre sono **52**.

Attenzione: nel libro il risultato di questo esempio è 48, perché si usa 4^{5} = 512. In realtà 4^{5} = 1024 ≡ 24 (mod 100), e il valore giusto è 52.

Trappola d'esame: con la base non coprima [a]^{0} = [1] non fa parte del giro. Se il giro comincia già dall'esponente 1 e l'esponente è multiplo della sua lunghezza, si prende l'ultimo elemento del giro, non [1]. Se il giro comincia più avanti, si conta da dove comincia: modulo 100 le potenze di 35 sono 35, 25, 75, 25, 75, …

## I generatori di ℤ_{N}^{×}
I generatori del gruppo additivo ℤ_{N} sono le classi con MCD(a, N) = 1 (capitolo 54). Per il gruppo moltiplicativo ℤ_{N}^{×}, che ha φ(N) elementi, bisogna prima vedere se è ciclico.

**Trovare un generatore.** [g] genera ℤ_{N}^{×} se e solo se ha periodo φ(N). Il periodo divide φ(N); se fosse più piccolo, dividerebbe φ(N)/q per qualche primo q. Quindi basta controllare che [g]^{φ(N)/q} ≠ [1] per ogni primo q che divide φ(N).

Esempio: ℤ_{17}^{×} ha 16 elementi e l'unico primo che divide 16 è 2. Basta guardare l'esponente 8: 3^{4} = 81 ≡ −4 e 3^{8} ≡ 16 ≡ −1 ≠ 1. Quindi **[3] è un generatore**. Invece 2^{4} ≡ −1 e 2^{8} ≡ 1: [2] ha periodo 8 e non genera.

**Trovarli tutti.** Se [g] è un generatore, gli altri sono le potenze [g]^{k} con MCD(k, φ(N)) = 1 (capitolo 54): sono φ(φ(N)). In ℤ_{17}^{×} gli esponenti sono i dispari da 1 a 15, e i generatori sono 8: [3], [5], [6], [7], [10], [11], [12], [14].

**Dimostrare che non è ciclico.** Si fa vedere che nessun elemento ha periodo φ(N). In ℤ_{24}^{×} = {1, 5, 7, 11, 13, 17, 19, 23} ogni elemento al quadrato dà 1, quindi i periodi sono 1 o 2 e nessuno arriva a 8.

Trappola d'esame: ℤ_{N} con la somma è sempre ciclico, ℤ_{N}^{×} con il prodotto no. ℤ_{8}^{×}, ℤ_{15}^{×} e ℤ_{24}^{×} non lo sono.
