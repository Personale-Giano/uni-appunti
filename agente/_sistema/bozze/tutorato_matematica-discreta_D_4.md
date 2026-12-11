# 51. Esercizi svolti dal tutorato: congruenze lineari, teorema di Eulero e potenze

## Gli esercizi

Sono gli esercizi del terzo tutorato del canale B su congruenze e potenze modulo N. Usano la funzione φ (capitolo 35), gli inversi con Bézout (capitolo 32) e il teorema di Eulero (capitolo 47). Servono anche alcuni argomenti che **non sono ancora nei riassunti**: le congruenze lineari, i sistemi di congruenze, il minimo esponente con a^{m} ≡ 1, i quadrati modulo un primo. Dove servono, sono enunciati in breve. Le parti a) e b) dell'esercizio su ℤ_{125} e l'inverso di 352 modulo 533 sono già svolti nel capitolo 35 e non si ripetono. I conti sono ricontrollati al calcolatore.

## Esercizio 1: quante classi invertibili in ℤ₉₀ e ℤ₈₀

**Testo.** Determinare il numero delle classi invertibili di ℤ₉₀ e di ℤ₈₀.

Idea: le classi invertibili sono φ(N); si fattorizza N e si usano φ(p^{m}) = p^{m} − p^{m−1} e la moltiplicatività (capitolo 35).

- 90 = 2 · 3² · 5: φ(90) = φ(2) · φ(9) · φ(5) = 1 · 6 · 4 = **24**.

- 80 = 2⁴ · 5: φ(80) = φ(16) · φ(5) = 8 · 4 = **32**.

Trappola d'esame: φ(80) ≠ φ(8) · φ(10) = 4 · 4 = 16, perché 8 e 10 non sono coprimi. Si spezza sempre nelle potenze di primi distinti.

## Esercizio 2: il resto di 3^{3199} diviso 125

**Testo.** Calcolare il resto della divisione per 125 di 3^{3199}. (Che [3]₁₂₅ sia invertibile con inverso [42] è svolto nel capitolo 35.)

Il teorema è enunciato nel capitolo 47 (esercizio 12), perché nelle lezioni non c'è ancora. In breve, il **teorema di Eulero** dice: se MCD(a, N) = 1, allora a^{φ(N)} ≡ 1 (mod N). Il caso N = p primo è il **piccolo teorema di Fermat**: se p ∤ a, allora a^{p−1} ≡ 1 (mod p). (Si ottiene dal teorema di Lagrange (capitolo 43) applicato al sottogruppo di ℤ_{N}^{×} generato da [a]: il suo numero di elementi m divide φ(N), e a^{m} ≡ 1 dà a^{φ(N)} ≡ 1.)

Idea: con a^{φ(N)} ≡ 1 l'esponente si riduce modulo φ(N).

MCD(3, 125) = 1 e φ(125) = 100, quindi 3^{100} ≡ 1 (mod 125). Si divide l'esponente: 3199 = 31 · 100 + 99, e

3^{3199} = (3^{100})^{31} · 3^{99} ≡ 3^{99} (mod 125).

Per non calcolare 3^{99}: 3 · 3^{99} = 3^{100} ≡ 1, quindi [3^{99}] è l'inverso di [3], cioè [42]. Il resto è **42**.

Trappola d'esame: l'esponente si riduce modulo φ(N) = 100, non modulo N = 125. Ridurre 3199 modulo 125 (resto 74) dà un risultato sbagliato.

## Esercizio 3: congruenze lineari

**Testo.** Risolvere, se possibile: a) 12x ≡ 16 (mod 500); b) 6x ≡ 3 (mod 500); c) 18x ≡ 6 (mod 33); d) 34x ≡ 6 (mod 38).

L'argomento non è ancora nei riassunti. ax ≡ b (mod N) vuol dire N | ax − b, cioè ax + Ny = b per qualche y ∈ ℤ: è un'equazione diofantina (capitolo 26).

**Proposizione (congruenze lineari).** Sia d = MCD(a, N). La congruenza ax ≡ b (mod N) ha soluzioni se e solo se d | b; in quel caso le soluzioni formano d classi modulo N.

(In parole povere: si guarda se il MCD divide il termine noto; se sì, si divide tutto per il MCD e si risolve con l'inverso.)

In pratica, con d = MCD(a, N):

- se d ∤ b non ci sono soluzioni;

- se d | b si dividono per d coefficiente, termine noto **e modulo**: (a/d)x ≡ b/d (mod N/d). Ora a/d è invertibile modulo N/d e si ottiene una sola classe modulo N/d, che corrisponde a d classi modulo N.

a) MCD(12, 500) = 4 e 4 | 16: 3x ≡ 4 (mod 125). L'inverso di 3 modulo 125 è 42 (esercizio 2), quindi x ≡ 168 ≡ 43 (mod 125). Modulo 500: **43, 168, 293, 418**.

b) MCD(6, 500) = 2 e 2 ∤ 3: **nessuna soluzione**. Infatti 6x − 3 è dispari e non può essere multiplo di 500.

c) MCD(18, 33) = 3 e 3 | 6: 6x ≡ 2 (mod 11). 6 · 2 = 12 ≡ 1, quindi 6^{−1} = 2 e x ≡ 4 (mod 11). Modulo 33: **4, 15, 26**.

d) MCD(34, 38) = 2 e 2 | 6: 17x ≡ 3 (mod 19). 17 ≡ −2 e (−2) · 9 = −18 ≡ 1, quindi 17^{−1} = 9 e x ≡ 27 ≡ 8 (mod 19). Modulo 38: **8, 27**.

Controllo di a): 12 · 43 = 516 = 500 + 16.

Trappola d'esame: dividendo per d si divide anche il modulo. 3x ≡ 4 (mod 500) avrebbe una sola soluzione e perderebbe le altre tre.

## Esercizio 4: due sistemi di congruenze

**Testo.** Risolvere i sistemi a) 6x ≡ 3 (mod 9) e 2x ≡ 10 (mod 15); b) 6x ≡ 2 (mod 9) e 2x ≡ 10 (mod 15).

L'argomento non è ancora nei riassunti. Idea: si risolve ogni congruenza da sola (esercizio 3), poi si sostituisce la forma generale delle soluzioni di una nell'altra.

a) Prima: MCD(6, 9) = 3 divide 3, quindi 2x ≡ 1 (mod 3) e x ≡ 2 (mod 3). Seconda: 2 è invertibile modulo 15 (2 · 8 = 16 ≡ 1), quindi x ≡ 80 ≡ 5 (mod 15), cioè x = 5 + 15k. Sostituendo nella prima: 5 + 15k ≡ 2 (mod 3) è vera per ogni k, perché 5 ≡ 2 e 15 ≡ 0. Soluzioni: **x = 5 + 15k, k ∈ ℤ**.

b) La prima congruenza non ha soluzioni (3 ∤ 2): **il sistema è impossibile**, qualunque cosa dica la seconda.

Trappola d'esame: in a) la prima condizione non aggiunge nulla, perché x ≡ 5 (mod 15) implica già x ≡ 2 (mod 3). Capita: il risultato è la sola seconda congruenza, e non va «moltiplicato» il modulo per 3.

## Esercizio 5: MCD, diofantine e congruenza con 1392 e 120

**Testo.** a) MCD(1392, 120) con Bézout. b) 1392x + 120y = 10 e 1392x + 120y = 72 hanno soluzioni intere? Se sì, trovarne una. c) Risolvere 1392x ≡ 24^{46} (mod 120).

a) 1392 = 11 · 120 + 72; 120 = 72 + 48; 72 = 48 + 24; 48 = 2 · 24. MCD = 24, e risalendo 24 = 72 − 48 = 2 · 72 − 120 = **2 · 1392 − 23 · 120**.

b) 24 ∤ 10: la prima **non ha soluzioni**. 72 = 3 · 24: la seconda sì; moltiplicando Bézout per 3, 72 = 6 · 1392 − 69 · 120, quindi **(x, y) = (6, −69)**. Tutte le soluzioni (capitolo 26): x = 6 + 5k, y = −69 − 58k, con 5 = 120/24 e 58 = 1392/24.

c) Il termine noto 24^{46} è multiplo di 24 = MCD(1392, 120): ci sono soluzioni. Si divide tutto per 24: 58x ≡ 24^{45} (mod 5). Modulo 5, 58 ≡ 3 e 24 ≡ −1, quindi 24^{45} ≡ (−1)^{45} = −1 e la congruenza è 3x ≡ −1 ≡ 4 (mod 5). L'inverso di 3 modulo 5 è 2: x ≡ 8 ≡ 3 (mod 5). Modulo 120 sono le **24 classi [3 + 5k]₁₂₀, k = 0, …, 23** (3, 8, 13, …, 118).

Trappola d'esame: dividendo 24^{46} per 24 si ottiene 24^{45}, non 1. Poi conviene ridurre la base (24 ≡ −1) prima di elevare.

## Esercizio 6: il minimo esponente che dà 1

**Testo.** a) Dimostrare che 35 è invertibile in ℤ₉₇ e trovarne l'inverso. b) Il minimo m > 0 con 35^{m} ≡ 1 (mod 97). c) Il resto di 35^{7513} diviso 97. d) [7]₃₂ è invertibile? Il minimo m > 0 con 7^{m} ≡ 1 (mod 32).

L'argomento del punto b) non è ancora nei riassunti.

**Definizione (periodo di una classe).** Se MCD(a, N) = 1, il **periodo** di [a] nel gruppo ℤ_{N}^{×} è il minimo m > 0 con a^{m} ≡ 1 (mod N).

(In parole povere: quante volte bisogna moltiplicare a per sé stesso per tornare a 1, come il periodo di una permutazione nel capitolo 18.)

Vale a^{k} ≡ 1 se e solo se m | k, e m divide φ(N).

a) 97 è primo e non divide 35, quindi MCD = 1. Euclide: 97 = 2 · 35 + 27; 35 = 27 + 8; 27 = 3 · 8 + 3; 8 = 2 · 3 + 2; 3 = 2 + 1. Risalendo: 1 = 3 · 3 − 8 = 3 · 27 − 10 · 8 = 13 · 27 − 10 · 35 = 13 · 97 − 36 · 35. Quindi [35]^{−1} = [−36] = **[61]₉₇**.

b) 35² = 1225 = 12 · 97 + 61 ≡ 61; 35³ ≡ 35 · 61 = 2135 = 22 · 97 + 1 ≡ 1. Le prime due potenze non danno 1: **m = 3**. (Coerente: 35² ≡ 61 è proprio l'inverso, e 3 divide φ(97) = 96.)

c) 7513 = 3 · 2504 + 1, quindi 35^{7513} = (35³)^{2504} · 35 ≡ 35: il resto è **35**.

d) 7 è dispari e 32 = 2⁵, quindi MCD = 1: invertibile. 7² = 49 ≡ 17; 7³ ≡ 17 · 7 = 119 ≡ 23; 7⁴ ≡ 23 · 7 = 161 ≡ 1 (mod 32). **m = 4**, che divide φ(32) = 16.

Trappola d'esame: Fermat dà 35^{96} ≡ 1, ma 96 non è il minimo: il minimo va cercato tra i divisori di 96, partendo dai più piccoli.

## Esercizio 7: i quadrati di ℤ₁₁ e due congruenze

**Testo.** a) Determinare i quadrati di ℤ₁₁, cioè {[n²]₁₁ : n ∈ ℤ}. b) Risolvere 36x^{3572} ≡ 6 (mod 11). c) Risolvere 26x^{−1} ≡ 6 (mod 38), con x invertibile modulo 38.

I quadrati modulo un primo non sono ancora nei riassunti; il conto però è elementare.

a) Basta provare n = 0, …, 10, e siccome (−n)² = n², i quadrati di 6, …, 10 sono quelli di 5, …, 1. Si calcolano 0, 1, 4, 9, 16, 25 modulo 11: 0, 1, 4, 9, 5, 3. Quadrati: **{[0], [1], [3], [4], [5], [9]}**; [2], [6], [7], [8], [10] non sono quadrati.

b) 36 ≡ 3 e 3^{−1} = 4 (3 · 4 = 12), quindi x^{3572} ≡ 4 · 6 = 24 ≡ 2. Se 11 | x il primo membro è 0: impossibile. Altrimenti, per Fermat, x^{10} ≡ 1, e da 3572 = 357 · 10 + 2 si ha x^{3572} ≡ x². Servirebbe x² ≡ 2, ma [2] non è un quadrato: **nessuna soluzione**.

c) x è invertibile, quindi si moltiplica per x: 26 ≡ 6x (mod 38). MCD(6, 38) = 2 divide 26: 3x ≡ 13 (mod 19). 3 · 13 = 39 ≡ 1, quindi 3^{−1} = 13 e x ≡ 169 ≡ 17 (mod 19). Modulo 38 i candidati sono 17 e 36; 36 non è invertibile (MCD(36, 38) = 2). Soluzione: **[17]₃₈**.

Controllo di c): 17 · 9 = 153 = 4 · 38 + 1, quindi [17]^{−1} = [9], e 26 · 9 = 234 = 6 · 38 + 6.

Trappola d'esame: in c) si scartano le soluzioni non invertibili, perché per loro x^{−1} non esiste.

## Esercizio 8: potenze di 19 modulo 1843

**Testo.** N = 19 · 97 = 1843 (19 e 97 primi). a) Dimostrare che 19^{96k+h} ≡ 19^{h} (mod N) per ogni k, h ∈ ℕ con h ≥ 1. b) Calcolare il resto di 2^{5187} + 19^{1634} diviso N.

Idea: Eulero modulo N non si applica alla base 19, che non è coprima con N; si ragiona separatamente modulo 97 e modulo 19 e poi si mette insieme.

a) La differenza è D = 19^{96k+h} − 19^{h}.

- Modulo 97: 97 ∤ 19, quindi per Fermat 19^{96} ≡ 1 e 19^{96k+h} = (19^{96})^{k} · 19^{h} ≡ 19^{h}. Quindi 97 | D.

- Modulo 19: con h ≥ 1 entrambe le potenze sono multipli di 19. Quindi 19 | D.

19 e 97 sono primi distinti, quindi coprimi; se due coprimi dividono D, anche il prodotto divide D (come nella dimostrazione del capitolo 35). Dunque 1843 | D. ∎

b) Primo addendo: MCD(2, 1843) = 1 e φ(1843) = 18 · 96 = 1728. Da 5187 = 3 · 1728 + 3 segue 2^{5187} ≡ 2³ = 8. Secondo addendo: 1634 = 17 · 96 + 2, quindi per a) con k = 17, h = 2: 19^{1634} ≡ 19² = 361. Somma: 8 + 361 = 369 < 1843, il resto è **369**.

Trappola d'esame: con h = 0 e k ≥ 1 la formula è falsa: 19^{96k} è multiplo di 19, mentre 19⁰ = 1 no (per esempio 19^{96} ≡ 874, non 1, modulo 1843). Per questo il testo chiede h ≥ 1.

## Esercizio 9: un resto modulo 3N con N primo

**Testo.** N = 7919 è primo. Calcolare il resto della divisione per 3N di 2^{15839} + N^{11}.

Idea: come nell'esercizio 8, Eulero per la base coprima, i due moduli separati per la base che non lo è.

- 2^{15839}: 3N è dispari, quindi MCD(2, 3N) = 1; φ(3N) = φ(3) · φ(N) = 2 · 7918 = 15 836. Da 15 839 = 15 836 + 3 segue 2^{15839} ≡ 2³ = 8 (mod 3N).

- N^{11}: modulo 3, 3 ∤ N e per Fermat N² ≡ 1, quindi N^{11} = (N²)⁵ · N ≡ N. Modulo N, N^{11} ≡ 0 ≡ N. Quindi 3 e N dividono N^{11} − N; sono coprimi, quindi 3N | N^{11} − N, cioè N^{11} ≡ N (mod 3N).

Somma: 8 + 7919 = 7927, minore di 3N = 23 757: il resto è **7927**.

Trappola d'esame: N^{11} ≡ 0 (mod 3N) è falso: N divide N^{11}, ma 3N no, perché 3 ∤ N^{11}.
