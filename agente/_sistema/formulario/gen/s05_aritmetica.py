from comune import *
import sympy as sp


def bezout(a, b):
    """Coefficienti di Bezout dall'algoritmo esteso: A*a + B*b = MCD."""
    A, B, d = sp.gcdex(a, b)
    return int(A), int(B), int(d)


def base(nm, b):
    cif = []
    while nm:
        nm, r = divmod(nm, b)
        cif.append(r)
    return cif[::-1]


# ===================== 8. DIVISIBILITA' =====================
S = sezione("divisibilita", "Divisibilità, MCD, Bézout, primi, basi", "∣", [22, 23, 24, 25, 26, 27, 28, 47, 50])

V(S, "div-def", "definizione", "Divisibilità",
  "m | n se esiste k ∈ ℤ con n = k · m (m è un divisore, n un multiplo). Ogni intero divide 0; 0 divide solo 0; ±1 dividono tutto; i segni non contano. "
  "Non è una relazione di equivalenza (non è simmetrica).",
  [22, 23], 1, esempio="3 | 12, −4 | 20, 2 ∤ −7.")

V(S, "div-trap-def", "trappola", "m | n è una frase, non un numero",
  "3 | 12 è vera; 12/3 = 4 è un numero; 12 | 3 è falsa. Non confondere MCD(m, n) con la coppia (m, n) o con un ciclo: nel dubbio si scrive MCD.",
  [22, 23], 1)

V(S, "div-proprieta", "formula", "Proprietà utili",
  "<ul><li>Se d divide due dei tre numeri a, b, a + b, divide anche il terzo.</li><li>n | a ⟹ n | a·b; il viceversa «n | ab ⟹ n | a o n | b» vale solo per n primo (6 | 2 · 3).</li>"
  "<li>n ≠ 0 e d | n ⟹ |d| ≤ |n|: i divisori sono finiti.</li></ul>",
  [22, 23], 1)

check("div euclidea", divmod(47, 5) == (9, 2) and divmod(-2575, 14) == (-184, 1) and 2575 == (-14) * (-183) + 13 and divmod(2575, 14) == (183, 13))
V(S, "div-euclidea", "teorema", "Divisione euclidea",
  "Il resto non è mai negativo ed è minore di |b|; q e r sono unici. b | a ⟺ r = 0.",
  [23], 2, formula="a = q · b + r,  0 ≤ r &lt; |b|",
  esempio="47 = 9 · 5 + 2 (non 10 · 5 − 3). −2575 = (−184) · 14 + 1; 2575 = (−183) · (−14) + 13.")

V(S, "div-trap-negativi", "trappola", "Resto con dividendo negativo",
  "Per a &lt; 0 e b &gt; 0: se −a diviso b dà q e r ≠ 0, allora a diviso b dà quoziente −q − 1 e resto b − r. Da 2575 = 183 · 14 + 13 segue −2575 = (−184) · 14 + 1: "
  "resto 1, non −13 e non 13. Controllare sempre 0 ≤ r &lt; |b|.",
  [23], 2)

check("MCD esempi", (gcd(18, 21), gcd(15, -40), gcd(24, -6), gcd(0, 7)) == (3, 5, 6, 7))
V(S, "div-mcd", "definizione", "Massimo comun divisore",
  "MCD(m, n) è il più grande divisore comune (m, n non entrambi 0). È sempre &gt; 0; MCD(a, b) = MCD(|a|, |b|); se n | m, MCD(m, n) = |n|; MCD(0, n) = |n|. "
  "Ogni divisore comune divide il MCD.",
  [23, 24], 2, esempio="MCD(18, 21) = 3; MCD(15, −40) = 5; MCD(24, −6) = 6.")

check("Euclide 252 198", [divmod(252, 198), divmod(198, 54), divmod(54, 36), divmod(36, 18)] == [(1, 54), (3, 36), (1, 18), (2, 0)])
V(S, "div-euclide", "teorema", "Algoritmo di Euclide",
  "Si divide il maggiore per il minore, poi il divisore per il resto, e così via fino al resto 0: <b>l'ultimo resto non nullo</b> è il MCD. Funziona perché MCD(a, b) = MCD(b, r).",
  [24], 3, ["MCD"], formula="MCD(a, b) = MCD(b, r),  r = resto di a diviso b",
  esempio="252 = 198 · 1 + 54; 198 = 54 · 3 + 36; 54 = 36 · 1 + 18; 36 = 18 · 2 + 0: MCD = 18.")

V(S, "div-trap-euclide", "trappola", "Ultimo resto non nullo",
  "Il MCD non è l'ultimo resto (0) né l'ultimo quoziente: in 2 = 1 · 2 + 0 il MCD è 1. Alla riga successiva si portano <b>divisore e resto</b>, non dividendo e quoziente.",
  [24], 3, ["MCD"])

check("Bezout esempi", 2 * 126 - 7 * 35 == 7 == gcd(126, 35) and 4 * 252 - 5 * 198 == 18 and 9 * 5355 - 74 * 651 == 21 == gcd(5355, 651)
      and -152 * 26125 + 233 * 17043 == 19 == gcd(26125, 17043) and all((2 + 5 * k) * 126 + (-7 - 18 * k) * 35 == 7 for k in range(-5, 6)))
V(S, "div-bezout", "teorema", "Identità di Bézout",
  "Se d = MCD(a, b), esistono A, B ∈ ℤ (non unici) con d = A·a + B·b; si trovano risalendo l'algoritmo di Euclide. "
  "Tutte le altre coppie: A + (b/d)k, B − (a/d)k.",
  [25, 47, 50], 3, ["MCD"], formula="MCD(a, b) = A · a + B · b",
  esempio="7 = 2 · 126 − 7 · 35; 18 = 4 · 252 − 5 · 198; 21 = 9 · 5355 − 74 · 651; 19 = −152 · 26125 + 233 · 17043.")

check("errore tutor 115 25", 2 * 115 - 9 * 25 == 5 == gcd(115, 25) and 115 * 2 - 24 * 9 != 5)
V(S, "div-trap-bezout", "trappola", "Risalire senza fare i prodotti",
  "Durante la risalita i numeri (126, 35, 21, …) restano simboli: si raccolgono solo i coefficienti e si sostituisce un resto alla volta, il più recente; a e b non si sostituiscono mai. "
  "Alla fine si fa <b>sempre</b> la prova moltiplicando: gli appunti dei tutor contengono errori come 115 · 2 − 24 · 9 = 5 (giusto: 2 · 115 − 9 · 25 = 5).",
  [25], 3, ["MCD", "tutor"])

check("diofantee", 6 * 8 + 10 * (-4) == 8 and all(6 * (8 + 5 * k) + 10 * (-4 - 3 * k) == 8 for k in range(-9, 9)) and 22 % gcd(9, 12) != 0
      and sorted((x, y) for x in range(-20, 21) for y in range(-20, 21) if 6 * x + 10 * y == 8) == sorted((8 + 5 * k, -4 - 3 * k) for k in range(-5, 6) if abs(8 + 5 * k) <= 20 and abs(-4 - 3 * k) <= 20))
V(S, "div-diofantee", "teorema", "Equazioni diofantine lineari",
  "a·x + b·y = c ha soluzioni intere <b>se e solo se d = MCD(a, b) divide c</b>. Una soluzione: si moltiplica Bézout per c/d. Tutte le soluzioni: si aggiunge b/d a x e si toglie a/d a y.",
  [26], 3, ["diofantee"], formula="x = x<sub>0</sub> + (b/d)k,  y = y<sub>0</sub> − (a/d)k,  k ∈ ℤ",
  esempio="6x + 10y = 8: d = 2 e 2 = 2 · 6 − 10, quindi (8, −4), e tutte x = 8 + 5k, y = −4 − 3k. 9x − 12y = 22: 3 ∤ 22, nessuna soluzione.")

check("28x+49y=91", 28 * 26 + 49 * (-13) == 91 and 28 * 6 + 49 * (-3) == 21 and all(28 * (26 + 7 * k) + 49 * (-13 - 4 * k) == 91 for k in range(-5, 6))
      and 4 * 3 + 6 * (-2) == 0 and not any((3, -2) == (-6 * k, 4 * k) for k in range(-5, 6)))
V(S, "div-trap-diofantee", "trappola", "Dividere per d e non scambiare i coefficienti",
  "Con x<sub>0</sub> + b·k, y<sub>0</sub> − a·k (senza dividere per d) si perdono soluzioni: 4x + 6y = 0 ha (3, −2), che non è della forma (−6k, 4k). "
  "Il coefficiente di k nella x è quello di y nell'equazione, diviso per d, e i segni sono opposti. Con a, b coprimi, a·x + b·y = 0 ha le soluzioni (−bk, ak): un solo parametro, non due indipendenti (errore negli appunti).",
  [26, 47], 3, ["diofantee", "tutor"],
  esempio="28x + 49y = 91: 7 = 2 · 28 − 49, per 13: (26, −13); tutte (26 + 7k, −13 − 4k). Il tutor moltiplica per 3 invece che per 13 e ottiene (6, −3), che dà 21.")

check("lemma Euclide", 72 % 9 == 0 and gcd(9, 4) == 1 and 18 % 9 == 0 and 12 % 6 == 0 and 4 % 6 and 3 % 6)
V(S, "div-coprimi", "teorema", "Coprimi e lemma di Euclide",
  "a, b sono coprimi se MCD(a, b) = 1 (non serve che siano primi: 8 e 9). Allora A·a + B·b = 1, e a·x + b·y = c ha soluzioni per ogni c.",
  [27, 47], 2, formula="MCD(n, a) = 1 e n | a·b ⟹ n | b",
  esempio="9 | 4 · 18 e MCD(9, 4) = 1, quindi 9 | 18. Senza l'ipotesi è falso: 6 | 4 · 3, ma 6 ∤ 4 e 6 ∤ 3.")

V(S, "div-primi", "teorema", "Primi e irriducibili",
  "n ≠ 0, ±1 è <b>irriducibile</b> se i suoi soli divisori sono ±1 e ±n; è <b>primo</b> se n | ab ⟹ n | a o n | b. In ℤ le due nozioni coincidono. "
  "1 non è primo (la fattorizzazione non sarebbe unica). Anche −2, −3, … sono primi.",
  [22, 23, 27], 1)

check("fattorizzazioni", sp.factorint(360) == {2: 3, 3: 2, 5: 1} and sp.factorint(6125) == {5: 3, 7: 2} and sp.factorint(17901) == {3: 4, 13: 1, 17: 1}
      and sp.factorint(224) == {2: 5, 7: 1} and 13 * 17 == 221)
V(S, "div-tfa", "teorema", "Teorema fondamentale dell'aritmetica",
  "Ogni n ≠ 0 si scrive in modo unico (a meno dell'ordine) come ±p<sub>1</sub> ⋯ p<sub>s</sub> con p<sub>i</sub> primi positivi. Si divide per il primo più piccolo possibile. "
  "Per dire che n è primo basta provare i primi ≤ √n.",
  [28, 50], 1,
  esempio="360 = 2<sup>3</sup> · 3<sup>2</sup> · 5; 6125 = 5<sup>3</sup> · 7<sup>2</sup>; 17901 = 3<sup>4</sup> · 13 · 17 (221 = 13 · 17 sembra primo ma non lo è).")

check("Euclide primi", 2 * 3 * 5 * 7 * 11 * 13 + 1 == 30031 == 59 * 509 and sp.isprime(59) and sp.isprime(509) and 2 * 5 * 11 + 1 == 111 == 3 * 37)
V(S, "div-infiniti", "teorema", "I primi sono infiniti",
  "Dati primi p<sub>1</sub>, …, p<sub>k</sub>, N = p<sub>1</sub> ⋯ p<sub>k</sub> + 1 ha un fattore primo fuori dalla lista. <b>N non è sempre primo</b>: "
  "2 · 3 · 5 · 7 · 11 · 13 + 1 = 30 031 = 59 · 509.",
  [28], 0)

check("mcm", lcm(12, 18) == 36 and gcd(12, 18) * lcm(12, 18) == 12 * 18 and lcm(115, 25) == 575)
V(S, "div-mcm", "formula", "mcm e MCD",
  "mcm(a, b) è il più piccolo multiplo positivo comune. Dalle fattorizzazioni: MCD con gli esponenti minimi, mcm con i massimi. Serve per i periodi delle permutazioni e per i multipli comuni.",
  [18, 41], 2, formula="MCD(a, b) · mcm(a, b) = |a · b|", esempio="MCD(12, 18) = 6, mcm(12, 18) = 36 e 6 · 36 = 216 = 12 · 18; mcm(115, 25) = 575.")

check("basi", base(587, 3) == [2, 1, 0, 2, 0, 2] and base(45, 2) == [1, 0, 1, 1, 0, 1] and int("2BA7", 13) == 6390
      and int("3154", 6) == 718 and base(718, 8) == [1, 3, 1, 6] and int("1BA8", 12) == 3440 and int("20110", 3) == 174)
V(S, "div-basi", "metodo", "Cambi di base",
  "<b>Da base b a base 10</b>: ogni cifra per la sua potenza di b, poi si somma. <b>Da base 10 a base b</b>: divisioni successive per b fino al quoziente 0; "
  "i resti letti <b>dall'ultimo al primo</b>. In base &gt; 10: A = 10, B = 11, …",
  [24, 50], 2, ["basi"],
  esempio="587 = (210202)<sub>3</sub>; 45 = (101101)<sub>2</sub>; (2BA7)<sub>13</sub> = 6390; (3154)<sub>6</sub> = 718 = (1316)<sub>8</sub>; (20110)<sub>3</sub> = 174.")

check("basi trappole", int("202012", 3) == 545 and int("100010101", 2) == 277 and base(357, 2) == [int(c) for c in "101100101"])
V(S, "div-trap-basi", "trappola", "Resti letti nell'ordine sbagliato",
  "Il primo resto è la cifra delle unità e va scritto per ultimo: per 587 leggere i resti in ordine di uscita dà (202012)<sub>3</sub> = 545, sbagliato. "
  "Non ci si ferma prima del quoziente 0; gli zeri contano come posizioni. Il tutor scrive 357 = (100010101)<sub>2</sub>, che vale 277, invece di (101100101)<sub>2</sub>.",
  [24, 50], 2, ["basi", "tutor"])

check("somma cifre", 17901 % 9 == 0 and 1234567 % 4 == 3 == 67 % 4)
V(S, "div-somma-cifre", "formula", "Resti con le cifre",
  "Poiché 10 ≡ 1 (mod 9), un numero è congruo alla somma delle sue cifre modulo 9 e modulo 3. Modulo 10 conta l'ultima cifra; modulo 4 e modulo 100 le ultime due.",
  [47, 50], 1, esempio="17901: somma delle cifre 18, quindi 9 | 17901. 1234567 ≡ 67 ≡ 3 (mod 4).")

# ===================== 9. CONGRUENZE E Z_N =====================
S = sezione("congruenze", "Congruenze e ℤ_N", "≡", [29, 30, 31, 32, 47, 50, 51])

check("congruenze def", (16 - 4) % 12 == 0 and (-3 - 5) % 8 == 0 and [m for m in range(2, 13) if (5 + 7) % m == 0] == [2, 3, 4, 6, 12] and (7 - 1) % 12)
V(S, "cong-def", "definizione", "Congruenza modulo N",
  "Con N ≥ 2. È una relazione di equivalenza; a ≡ 0 vuol dire N | a. Prima di sommare o moltiplicare si può sostituire un numero con uno congruente (per esempio il resto).",
  [29, 30], 3, formula="a ≡ b (mod N) ⟺ N | a − b",
  esempio="16 ≡ 4 (mod 12); −3 ≡ 5 (mod 8); 5 ≡ −7 modulo 2, 3, 4, 6 e 12 (i divisori &gt; 1 di 12).")

V(S, "cong-trap-verso", "trappola", "È N che divide la differenza",
  "7 e 1 non sono congruenti modulo 12: la differenza 6 divide 12, ma 12 non divide 6.",
  [29], 2)

check("classi", {(-3) % 11, 8 % 11, 19 % 11, 107 % 11} == {8} and (-7) % 5 == 3)
V(S, "cong-classi", "definizione", "Classi resto e ℤ_N",
  "[a]<sub>N</sub> = {a + kN | k ∈ ℤ} = a + Nℤ. Ci sono N classi, [0], …, [N − 1], che formano una partizione di ℤ; ℤ<sub>N</sub> è l'insieme delle classi (il quoziente). "
  "[a] = [b] ⟺ a ≡ b (mod N). Il <b>rappresentante canonico</b> è il resto della divisione per N.",
  [30], 3, esempio="[−3]<sub>11</sub> = [8]<sub>11</sub> = [19]<sub>11</sub> = [107]<sub>11</sub>; [−7]<sub>5</sub> = [3]<sub>5</sub>.")

V(S, "cong-trap-canonico", "trappola", "Il canonico non è mai negativo",
  "−7 ≡ 3 (mod 5), perché −7 = (−2) · 5 + 3: il canonico è 3, non 2 (valore assoluto) e non −2 (rappresentante, ma non canonico). "
  "Un numero non è la sua classe: 8 = −3 è falso, [8]<sub>11</sub> = [−3]<sub>11</sub> è vero.",
  [30, 50], 3)

check("operazioni Z6", ((4 + 5) % 6, (4 * 5) % 6) == (3, 2) and (17 * 9) % 12 == (5 * -3) % 12 == 9)
V(S, "cong-operazioni", "teorema", "Somma e prodotto in ℤ_N",
  "Sono ben definite (non dipendono dai rappresentanti), associative, commutative, con la distributiva; neutri [0] e [1]; opposto −[a] = [−a]. (ℤ<sub>N</sub>, +) è un gruppo abeliano.",
  [31], 3, formula="[a] + [b] = [a + b],  [a] · [b] = [a · b]",
  esempio="In ℤ<sub>6</sub>: [4] + [5] = [3], [4] · [5] = [2]. 17 · 9 modulo 12: 5 · (−3) = −15 ≡ 9.")

check("cancellazione Z6", (2 * 3) % 6 == 0 and (3 * 2) % 6 == (3 * 4) % 6)
V(S, "cong-trap-cancellazione", "trappola", "In ℤ_N non si semplifica",
  "In ℤ<sub>6</sub>: [2] · [3] = [0] con [2], [3] ≠ [0] (divisori dello zero); [3] · [2] = [3] · [4], ma [2] ≠ [4]. "
  "Si può «semplificare» [c] solo se è invertibile, moltiplicando per [c]<sup>−1</sup>.",
  [31, 32], 3)

check("invertibili Z10", [a for a in range(1, 10) if gcd(a, 10) == 1] == [1, 3, 7, 9] and pow(3, -1, 10) == 7 and pow(9, -1, 10) == 9
      and [a for a in range(1, 10) if any((a * b_) % 10 == 0 for b_ in range(1, 10))] == [2, 4, 5, 6, 8])
V(S, "cong-invertibili", "teorema", "Classi invertibili e divisori dello zero",
  "[a] ≠ [0] in ℤ<sub>N</sub> è <b>invertibile</b> se e solo se MCD(a, N) = 1; altrimenti è un <b>divisore dello zero</b> (se a = ds e N = dt con d &gt; 1, [a][t] = [0]). "
  "Se N è primo tutte le classi non nulle sono invertibili. ℤ<sub>N</sub> = {[0]} ∪ ℤ<sub>N</sub><sup>×</sup> ∪ {divisori dello zero}, disgiunti.",
  [32, 35], 3, formula="[a] ∈ ℤ<sub>N</sub><sup>×</sup> ⟺ MCD(a, N) = 1",
  esempio="ℤ<sub>10</sub>: invertibili [1], [3], [7], [9] ([3]<sup>−1</sup> = [7], [9]<sup>−1</sup> = [9]); divisori dello zero [2], [4], [5], [6], [8].")

check("inversi", (pow(11, -1, 35), pow(73, -1, 125), pow(352, -1, 533), pow(4, -1, 9), pow(3, -1, 125)) == (16, 12, 53, 7, 42)
      and 16 * 11 - 5 * 35 == 1 and 12 * 73 - 7 * 125 == 1)
V(S, "cong-inverso", "metodo", "Inverso con Bézout",
  "Se MCD(a, N) = 1, Euclide + Bézout danno a·A + N·B = 1; allora [a]<sup>−1</sup> = [A] (B non serve). Si riporta A al canonico e si fa la prova a · A ≡ 1. "
  "Con N piccolo si cerca tra N + 1, 2N + 1, … un multiplo di a.",
  [32, 35, 50], 3, ["inverso"],
  esempio="[11]<sup>−1</sup> = [16] in ℤ<sub>35</sub>; [73]<sup>−1</sup> = [12] in ℤ<sub>125</sub>; [352]<sup>−1</sup> = [53] in ℤ<sub>533</sub>; [4]<sup>−1</sup> = [7] in ℤ<sub>9</sub> (28 = 4 · 7).")

check("inverso 3 mod 7 e 5", 3 * (-2) + 7 == 1 and pow(3, -1, 7) == 5 and pow(3, -1, 5) == 2 and (3 * 3) % 5 == 4)
V(S, "cong-trap-inverso", "trappola", "Inverso: canonico e prova",
  "Da 3 · (−2) + 7 · 1 = 1 si ha [3]<sup>−1</sup> = [−2] = [5] in ℤ<sub>7</sub>. Il PDF ufficiale (8 giugno 2026) scrive [3]<sup>−1</sup> = [3] in ℤ<sub>5</sub>: falso, 3 · 3 = 9 ≡ 4; "
  "giusto [2]. La prova finale a · inverso ≡ 1 evita l'errore.",
  [32, 51], 3, ["inverso"])


def solcong(a, b_, N):
    return [x for x in range(N) if (a * x - b_) % N == 0]


check("congruenze lineari", solcong(12, 16, 500) == [43, 168, 293, 418] and solcong(6, 3, 500) == [] and solcong(18, 6, 33) == [4, 15, 26]
      and solcong(34, 6, 38) == [8, 27] and solcong(16, 8, 86) == [22, 65])
V(S, "cong-lineare", "teorema", "Congruenze lineari",
  "ax ≡ b (mod N), d = MCD(a, N): ci sono soluzioni <b>se e solo se d | b</b>, e in tal caso sono <b>d classi</b> modulo N. Si divide tutto, <b>modulo compreso</b>, per d; "
  "si moltiplica per l'inverso di a/d modulo N/d; si riportano le soluzioni modulo N aggiungendo N/d. <i>Visto al tutorato</i>.",
  [51], 3, ["visto al tutorato", "congruenze lineari"], formula="x ≡ (a/d)<sup>−1</sup> · (b/d)  (mod N/d)",
  esempio="12x ≡ 16 (mod 500): d = 4, 3x ≡ 4 (mod 125), x ≡ 42 · 4 ≡ 43: x ∈ {43, 168, 293, 418}. 6x ≡ 3 (mod 500): 2 ∤ 3, nessuna. 18x ≡ 6 (mod 33): x ∈ {4, 15, 26}.")

check("12x=16 mod 140", solcong(12, 16, 140) == [13, 48, 83, 118] and len(solcong(3, 4, 500)) == 1)
V(S, "cong-trap-lineare", "trappola", "Dividere anche il modulo e contare le classi",
  "Dividendo per d si divide anche il modulo: altrimenti si trova una sola soluzione e se ne perdono d − 1. Tornando modulo N si aggiunge N/d: "
  "12x ≡ 16 (mod 140) dà x ≡ 13 (mod 35), cioè 13, 48, 83, 118 (la tutor scrive 87 e 122).",
  [51], 3, ["visto al tutorato", "congruenze lineari", "tutor"])

sis1 = [x for x in range(45) if (6 * x - 3) % 9 == 0 and (2 * x - 10) % 15 == 0]
sis2 = [x for x in range(45) if (6 * x - 2) % 9 == 0 and (2 * x - 10) % 15 == 0]
check("sistemi tutorato", sis1 == [5, 20, 35] and sis2 == [])
V(S, "cong-sistemi", "metodo", "Sistemi di congruenze",
  "Si risolve ogni congruenza da sola (x ≡ r (mod m)); si scrive x = r + mk e si sostituisce nella successiva, ottenendo una congruenza in k. "
  "Se una congruenza è impossibile, il sistema è impossibile. Con moduli coprimi la soluzione esiste sempre ed è unica modulo il prodotto (teorema cinese del resto, non nei riassunti). "
  "<i>Visto al tutorato</i>.",
  [51], 2, ["visto al tutorato", "sistemi"],
  esempio="6x ≡ 3 (mod 9) e 2x ≡ 10 (mod 15): x ≡ 2 (mod 3) e x ≡ 5 (mod 15); la prima è già contenuta nella seconda, soluzione x ≡ 5 (mod 15). "
          "Con 6x ≡ 2 (mod 9) al posto della prima il sistema è impossibile (3 ∤ 2).")

V(S, "cong-trap-sistemi", "trappola", "Non moltiplicare i moduli a caso",
  "Se una condizione segue dall'altra (x ≡ 5 (mod 15) implica x ≡ 2 (mod 3)) il risultato è la sola congruenza più forte: il modulo non diventa 45. "
  "Il risultato si controlla sostituendolo in tutte le equazioni.",
  [51], 2, ["visto al tutorato", "sistemi"])


def ben_definita(n, m, f):
    return all((f(k) - f(k + n * r)) % m == 0 for k in range(n) for r in range(-3, 4))


check("funzioni ben definite", ben_definita(8, 12, lambda k: 3 * k) and not ben_definita(14, 15, lambda k: 5 * k) and ben_definita(21, 42, lambda k: 2 * k + 3)
      and not ben_definita(30, 36, lambda k: k * k) and ben_definita(12, 16, lambda k: 4 * k) and (31 ** 2 - 1) == 960 and 960 % 36
      and all(ben_definita(n_, m_, lambda k: a_ * k + 1) == ((a_ * n_) % m_ == 0) for n_ in range(2, 13) for m_ in range(2, 13) for a_ in range(1, 7)))
V(S, "cong-funzioni", "formula", "Funzioni tra classi resto: ben definite?",
  "Una legge [k]<sub>n</sub> ↦ [ak + b]<sub>m</sub> è ben definita se e solo se <b>m | a · n</b> (cambiando rappresentante il risultato si sposta di un multiplo di a·n). "
  "Per dire no basta un controesempio concreto.",
  [6, 31, 50], 2, ["ben definita"], formula="[k]<sub>n</sub> ↦ [ak + b]<sub>m</sub> ben definita ⟺ m | a·n",
  esempio="[k]<sub>8</sub> ↦ [3k]<sub>12</sub>: sì (12 | 24). [k]<sub>14</sub> ↦ [5k]<sub>15</sub>: no ([0] = [14], ma 0 ≢ 70 mod 15). [k]<sub>21</sub> ↦ [2k + 3]<sub>42</sub>: sì. "
          "[k]<sub>30</sub> ↦ [k<sup>2</sup>]<sub>36</sub>: no (1 e 31: 960 non è multiplo di 36).")

check("quadrati", sorted({(k * k) % 4 for k in range(4)}) == [0, 1] and sorted({(k * k) % 11 for k in range(11)}) == [0, 1, 3, 4, 5, 9])
V(S, "cong-quadrati", "esempio", "Quadrati modulo N",
  "Si provano tutte le classi (bastano 0, …, N/2, perché (−n)<sup>2</sup> = n<sup>2</sup>). Un quadrato è ≡ 0 o 1 modulo 4: 1234567 ≡ 3 (mod 4) non è un quadrato. "
  "Quadrati di ℤ<sub>11</sub>: [0], [1], [3], [4], [5], [9]; quindi x<sup>2</sup> ≡ 2 (mod 11) non ha soluzioni. Il criterio esclude, non conferma: 12 ≡ 0 (mod 4) non è un quadrato.",
  [47, 51], 2)

check("x da x^2 x^3", pow(6, -1, 19) == 16 and (16 * 8) % 19 == 14 and pow(14, 2, 19) == 6 and pow(14, 3, 19) == 8
      and [x for x in range(19) if pow(x, 2, 19) == 6 and pow(x, 3, 19) == 8] == [14])
V(S, "cong-esempio-x", "esempio", "Trovare x da x² e x³",
  "In ℤ<sub>19</sub>, con x<sup>2</sup> = [6] e x<sup>3</sup> = [8]: [6] · x = [8], [6]<sup>−1</sup> = [16], x = [16 · 8] = [14]. Prova: 14<sup>2</sup> ≡ 6 e 14<sup>3</sup> ≡ 8 (mod 19). "
  "Si moltiplica per l'inverso, non si «divide per 6».",
  [50], 2)

V(S, "cong-tabella-z6", "tabella", "Il prodotto in ℤ₆",
  tab(["·"] + [str(j) for j in range(6)], [[str(i)] + [str((i * j) % 6) for j in range(6)] for i in range(6)])
  + "Le righe di [2], [3], [4] non contengono [1] e hanno [0] fuori dalla prima colonna (divisori dello zero); quelle di [1] e [5] contengono tutte le classi.",
  [31], 1)
