# 50. Esercizi svolti dal tutorato: MCD, Bézout, basi e classi resto

## Gli esercizi

Sono gli esercizi di aritmetica dei tutorati di dicembre (canali A e B) che usano soprattutto i capitoli 24-32: algoritmo di Euclide, Bézout, equazioni diofantine, basi, fattorizzazione, funzioni tra ℤ_{n} e ℤ_{m}, inversi. Congruenze lineari e potenze sono nel capitolo seguente. I conti sono ricontrollati al calcolatore.

## Esercizio 1: un MCD con Bézout

**Testo.** Calcolare MCD(1156, 75) e MCD(26125, 17043) e scriverli con l'identità di Bézout. La prima coppia è svolta nel capitolo 47 (esercizio 9): MCD = 1 = −29 · 1156 + 447 · 75. Qui si fa la seconda.

Idea: divisioni successive (capitolo 24), poi si risale sostituendo un resto alla volta (capitolo 25).

**MCD(26125, 17043) = 19.**

- 26125 = 1 · 17043 + 9082; 17043 = 1 · 9082 + 7961; 9082 = 1 · 7961 + 1121;

- 7961 = 7 · 1121 + 114; 1121 = 9 · 114 + 95; 114 = 1 · 95 + 19; 95 = 5 · 19 + 0.

Risalendo: 19 = 114 − 95 = 10 · 114 − 1121 = 10 · 7961 − 71 · 1121 = 81 · 7961 − 71 · 9082 = 81 · 17043 − 152 · 9082, e infine

**19 = −152 · 26125 + 233 · 17043** (controllo: −3 971 000 + 3 971 019 = 19).

Trappola d'esame: a ogni passo di risalita si raccolgono i coefficienti dei due resti rimasti; un segno perso all'inizio si trascina fino alla fine. Il controllo finale con la moltiplicazione costa poco e va fatto sempre.

## Esercizio 2: Euclide, Bézout e tre classi resto

**Testo.** N = 1147, M = 5. a) MCD(N, 1000) e identità di Bézout. b) Rappresentanti canonici di [N − 1]_{M}, [1000]_{N}^{−1}, [M^{10} − 7]_{M}.

a) 1147 = 1 · 1000 + 147; 1000 = 6 · 147 + 118; 147 = 1 · 118 + 29; 118 = 4 · 29 + 2; 29 = 14 · 2 + 1. Quindi MCD = 1 e, risalendo,

1 = 29 − 14 · 2 = 57 · 29 − 14 · 118 = 57 · 147 − 71 · 118 = 483 · 147 − 71 · 1000 = **483 · 1147 − 554 · 1000**.

b) Il rappresentante canonico è il resto della divisione per il modulo (capitolo 30).

- [N − 1]_{5} = [1146]_{5} = **[1]_{5}**, perché 1146 = 229 · 5 + 1.

- Modulo 1147 il termine 483 · 1147 sparisce: (−554) · 1000 ≡ 1, quindi [1000]^{−1} = [−554] = **[593]_{1147}** (capitolo 32).

- 5^{10} è multiplo di 5, quindi 5^{10} − 7 ≡ −7 ≡ 3: **[3]_{5}**.

Trappola d'esame: il rappresentante canonico di una classe negativa non è il valore assoluto: −7 ≡ 3 (mod 5), non 2, perché −7 = (−2) · 5 + 3.

## Esercizio 3: equazioni diofantine, esistenza di soluzioni

**Testo.** Dire se hanno soluzioni intere: 1) 8x − 11y = 6; 2) 15x − 6y = 42; 3) 9x − 12y = 22; 4) 28x + 49y = 91.

Idea: c'è soluzione se e solo se MCD dei coefficienti divide il termine noto (capitolo 26); il segno dei coefficienti non conta per il MCD.

1. MCD(8, 11) = 1, che divide 6: **sì**. Una soluzione: x = 9, y = 6 (72 − 66 = 6).

2. MCD(15, 6) = 3 e 3 | 42: **sì**. Dividendo per 3, 5x − 2y = 14: x = 2, y = −2 (30 + 12 = 42).

3. MCD(9, 12) = 3 e 3 ∤ 22: **no**. Il primo membro è sempre multiplo di 3.

4. MCD(28, 49) = 7 e 91 = 7 · 13: **sì**. Dividendo per 7, 4x + 7y = 13: x = 5, y = −1 (140 − 49 = 91).

Al tutorato ci si ferma all'esistenza; la soluzione si trova col metodo del capitolo 26 (Bézout moltiplicato per c/d) o, con numeri piccoli, a occhio, verificandola.

## Esercizio 4: cambi di base

**Testo.** a) Scrivere in base 10: (11001)_{2}, (20110)_{3}, (13203)_{4}, (14403)_{5}, (1BA8)_{12} (con B = 11, A = 10). b) Scrivere in base 8 il numero (3154)_{6}.

a) Si moltiplica ogni cifra per la potenza della base corrispondente alla sua posizione (capitolo 24):

- (11001)_{2} = 16 + 8 + 1 = **25**;

- (20110)_{3} = 2 · 81 + 0 · 27 + 1 · 9 + 1 · 3 + 0 = **174**;

- (13203)_{4} = 256 + 3 · 64 + 2 · 16 + 0 · 4 + 3 = **483**;

- (14403)_{5} = 625 + 4 · 125 + 4 · 25 + 0 · 5 + 3 = **1228**;

- (1BA8)_{12} = 1728 + 11 · 144 + 10 · 12 + 8 = **3440**.

b) Prima in base 10: (3154)_{6} = 3 · 216 + 1 · 36 + 5 · 6 + 4 = 718. Poi divisioni successive per 8: 718 = 8 · 89 + 6; 89 = 8 · 11 + 1; 11 = 8 · 1 + 3; 1 = 8 · 0 + 1. I resti letti dall'ultimo al primo danno **(1316)_{8}**. Controllo: 512 + 3 · 64 + 8 + 6 = 718.

Trappola d'esame: le cifre 0 contano come posizioni (in (20110)_{3} la cifra delle unità è 0 e il 2 vale 2 · 3^{4}); in base 12 le lettere vanno tradotte prima di moltiplicare.

## Esercizio 5: tre fattorizzazioni

**Testo.** Fattorizzare in primi 224, 6125, 17901.

Si divide ripetutamente per il primo più piccolo che funziona (capitolo 28):

- 224 = 2 · 112 = 2² · 56 = 2³ · 28 = 2⁵ · 7, quindi **224 = 2⁵ · 7**;

- 6125 = 5 · 1225 = 5² · 245 = 5³ · 49, quindi **6125 = 5³ · 7²**;

- 17901: la somma delle cifre è 18, quindi 3 divide; 17901 = 3 · 5967 = 3² · 1989 = 3³ · 663 = 3⁴ · 221, e 221 = 13 · 17. Quindi **17901 = 3⁴ · 13 · 17**.

Trappola d'esame: 221 sembra primo, ma non lo è. Prima di dichiarare primo un numero si prova con tutti i primi fino alla sua radice (qui √221 < 15: si provano 2, 3, 5, 7, 11, 13).

## Esercizio 6: funzioni tra classi resto, ben definite o no

**Testo.** Dire se sono ben definite: f₁ : ℤ₈ → ℤ₁₂, [k]₈ ↦ [3k]₁₂; f₂ : ℤ₁₄ → ℤ₁₅, [k]₁₄ ↦ [5k]₁₅; f₃ : ℤ₃₀ → ℤ₃₆, [k]₃₀ ↦ [k²]₃₆; f₄ : ℤ₁₂ → ℤ₁₆, [k]₁₂ ↦ [4k]₁₆; f₅ : ℤ₂₁ → ℤ₄₂, [k]₂₁ ↦ [2k + 3]₄₂.

Idea: la regola usa un rappresentante, quindi il risultato non deve cambiare cambiando rappresentante (capitolo 6). Per dire «sì» serve una dimostrazione per k e l qualsiasi; per dire «no» basta un controesempio.

- f₁: se k − l = 8r, allora 3k − 3l = 24r = 12 · 2r, multiplo di 12: **ben definita**.

- f₂: [0]₁₄ = [14]₁₄, ma 5 · 0 = 0 e 5 · 14 = 70 = 4 · 15 + 10, quindi [0]₁₅ ≠ [10]₁₅: **non ben definita**.

- f₃: [1]₃₀ = [31]₃₀, ma 31² − 1² = 960 = 26 · 36 + 24 non è multiplo di 36, quindi [961]₃₆ ≠ [1]₃₆: **non ben definita**.

- f₄: se k − l = 12r, allora 4k − 4l = 48r = 16 · 3r: **ben definita**.

- f₅: se k − l = 21r, allora (2k + 3) − (2l + 3) = 2(k − l) = 42r: **ben definita** (il + 3 si cancella).

Regola rapida per le leggi del tipo [k]_{n} ↦ [ak + b]_{m}: cambiando rappresentante il risultato si sposta di un multiplo di a · n, quindi la funzione è ben definita se e solo se m | a · n. Infatti 12 | 24, 15 ∤ 70, 16 | 48, 42 | 42.

Negli appunti del tutorato f₂ è scartata con «5 · 14r = 70r, e 70 non è multiplo di 15». L'argomento è abbreviato e va letto con r = 1: per r = 3 la differenza (210) sarebbe multipla di 15, ma per negare la buona definizione basta un solo r che fallisce, come nel caso concreto sopra.

## Esercizio 7: quattro inversi

**Testo.** Dire se sono invertibili e, se sì, calcolare l'inversa: [4]₉, [6]₉, [7]₁₀, [2]₁₁.

Idea: [a]_{N} è invertibile se e solo se MCD(a, N) = 1 (capitolo 32). Con il modulo piccolo l'inverso si trova elencando i numeri ≡ 1 (mod N) e cercando un multiplo di a.

- [4]₉: MCD = 1. Tra 10, 19, 28, … il primo multiplo di 4 è 28 = 4 · 7: **[4]₉^{−1} = [7]₉**.

- [6]₉: MCD(6, 9) = 3: **non invertibile** (è un divisore dello zero: [6][3] = [18] = [0]).

- [7]₁₀: tra 11, 21, 31, … c'è 21 = 7 · 3: **[7]₁₀^{−1} = [3]₁₀**.

- [2]₁₁: 12 = 2 · 6: **[2]₁₁^{−1} = [6]₁₁**.

Con numeri grandi il metodo dell'elenco non è pratico: si usa Bézout, come nell'esercizio 2. Per esempio l'inverso di 352 modulo 533, svolto anche nel capitolo 35, è 53.

## Esercizio 8: trovare x da x² e x³

**Testo.** Di x ∈ ℤ₁₉ si sa che x² = [6]₁₉ e x³ = [8]₁₉. Determinare x.

Idea: x³ = x² · x, quindi [6] · x = [8]; si moltiplica per l'inverso di [6] (non si «divide per 6»).

19 = 3 · 6 + 1 dà 1 = 19 − 3 · 6, quindi [6]^{−1} = [−3] = [16]. Allora

x = [16] · [8] = [128] = **[14]₁₉** (128 = 6 · 19 + 14).

Controllo: 14² = 196 = 10 · 19 + 6 e 14 · 6 = 84 = 4 · 19 + 8, quindi [14]² = [6] e [14]³ = [14]² · [14] = [6] · [14] = [8]. La soluzione è unica, perché [6] è invertibile e da [6]x = [8] si ricava un solo x.

Trappola d'esame: il controllo con x² è indispensabile: da [6]x = [8] si usa solo il legame tra x² e x³, e se i dati fossero incompatibili il valore trovato non soddisferebbe x² = [6].
