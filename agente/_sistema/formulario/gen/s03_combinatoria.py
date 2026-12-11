from comune import *
from collections import Counter
import math
import sympy as sp
from sympy.utilities.iterables import multiset_permutations


def Cr(n, k):
    return comb(k + n - 1, n - 1)


def composizioni(tot, parti, minimo=0):
    """Tutte le n-uple di naturali >= minimo con somma tot."""
    if parti == 1:
        if tot >= minimo:
            yield (tot,)
        return
    for v in range(minimo, tot + 1):
        for r in composizioni(tot - v, parti - 1, minimo):
            yield (v,) + r


# ===================== 5. CARDINALITA' =====================
S = sezione("cardinalita", "Cardinalità e principio dei cassetti", "♯", [12, 46])

V(S, "card-equipollenza", "definizione", "Stessa cardinalità",
  "A e B sono <b>equipollenti</b> (|A| = |B|) se esiste una biiezione A → B; |A| ≤ |B| se esiste una funzione iniettiva A → B. "
  "Se |A| ≤ |B| e |B| ≤ |A| allora |A| = |B| (Schröder-Bernstein, senza dimostrazione).",
  [12], 1)

V(S, "card-finito", "teorema", "Insiemi finiti: iniettiva = suriettiva",
  "A è <b>infinito</b> se è equipollente a un suo sottoinsieme proprio (esiste f : A → A iniettiva non suriettiva), <b>finito</b> altrimenti. "
  "Se A e B sono finiti con |A| = |B|, per f : A → B sono equivalenti: iniettiva, suriettiva, biettiva.",
  [12], 1, esempio="ℕ è infinito: n ↦ n + 1 è iniettiva ma 0 non è raggiunto. ℕ e i pari sono equipollenti (n ↦ 2n).")

check("PIN e punti medi", 10 ** 4 == 10000 and len({(x % 2, y % 2) for x in range(4) for y in range(4)}) == 4)
V(S, "card-cassetti", "teorema", "Principio dei cassetti",
  "Se |A| &gt; |B| non esistono funzioni iniettive A → B: con più piccioni che gabbie, una gabbia ha almeno due piccioni. "
  "Bisogna scegliere bene i «cassetti» (le classi) e contarli.",
  [12], 1,
  esempio="10 001 telefoni con PIN di 4 cifre (10<sup>4</sup> possibilità): due hanno lo stesso PIN. Tra 5 punti a coordinate intere due hanno punto medio intero: le coppie di parità (x mod 2, y mod 2) sono solo 4.")

check("rose 21", 5 * 4 + 1 == 21 and max(Counter(c) for c in [[0, 1, 2, 3, 4] * 4]) is not None)
V(S, "card-cassetti-generale", "formula", "Cassetti, forma generale",
  "Con n cassetti e <b>n(k − 1) + 1</b> oggetti, un cassetto ne contiene almeno k. «Per essere sicuri» = caso peggiore + 1: "
  "si mettono k − 1 oggetti in ogni cassetto e se ne aggiunge uno. <i>Visto al tutorato</i>.",
  [46], 1, ["visto al tutorato"], formula="n(k − 1) + 1",
  esempio="Rose di 5 colori, per averne almeno 5 dello stesso colore: 5 · 4 + 1 = <b>21</b> (con 20 si possono avere 4 rose per colore).")

V(S, "card-trap-cassetti", "trappola", "Né 25 né 20",
  "Nell'esempio delle rose la risposta non è 5 · 5 = 25 (bastano 21) né 20 (con 4 + 4 + 4 + 4 + 4 nessun colore arriva a 5). "
  "Non si contano i mazzi: si cerca il mazzo più sfavorevole.",
  [46], 1)

fZ = lambda a: -2 * a if a <= 0 else 2 * a - 1
check("biiezione Z->N", [fZ(a) for a in (0, 1, -1, 2, -2)] == [0, 1, 2, 3, 4] and sorted(fZ(a) for a in range(-50, 51)) == list(range(101)))
V(S, "card-numerabili", "definizione", "Numerabili e non numerabili",
  "X è <b>numerabile</b> se è equipollente a ℕ (si elenca a<sub>1</sub>, a<sub>2</sub>, …). ℤ (0, 1, −1, 2, −2, …), ℕ × ℕ e ℚ sono numerabili; ℝ e 𝒫(ℕ) no. "
  "Per ogni X vale |X| &lt; |𝒫(X)| (Cantor; dimostrazione non richiesta).",
  [12], 0, esempio="Biiezione ℤ → ℕ: f(a) = −2a se a ≤ 0, f(a) = 2a − 1 se a &gt; 0 (0, 1, −1, 2, −2 ↦ 0, 1, 2, 3, 4).")

check("parte intera", math.floor(-math.sqrt(2)) == -2 and math.floor(math.sqrt(2)) == 1
      and [len([k for k in range(1, 1001) if k % d == 0]) for d in (3, 6, 90)] == [333, 166, 11])
V(S, "card-parte-intera", "formula", "Parte intera e multipli",
  "⌊x⌋ è il più grande intero ≤ x: ⌊1/2⌋ = 0, ⌊√2⌋ = 1, ⌊−√2⌋ = −2 (con i negativi si scende). I multipli di k tra 1 e N sono ⌊N/k⌋.",
  [10, 12], 2, formula="#{1 ≤ m ≤ N : k | m} = ⌊N/k⌋",
  esempio="Tra 1 e 1000: multipli di 3 = 333, di 6 = 166, di 90 = 11.")

check("trappole cardinalità", math.floor(-2.5) == -3 and int(-2.5) == -2 and sum(1 for k in range(10, 101) if k % 7 == 0) == 100 // 7 - 9 // 7 == 13)
V(S, "card-trap-infiniti", "trappola", "Sottoinsieme proprio non vuol dire più piccolo (se infinito)",
  "Per insiemi infiniti l'intuizione «la parte è più piccola del tutto» è falsa: i pari sono un sottoinsieme proprio di ℕ ma hanno la stessa cardinalità. "
  "Per dire |A| = |B| serve una biiezione esplicita; per dire |A| ≠ |B| non basta che una funzione particolare non sia biettiva.",
  [12], 1)

V(S, "card-trap-parte-intera", "trappola", "Parte intera dei negativi e intervalli che non partono da 1",
  "⌊−2,5⌋ = −3, non −2 (troncare toglie i decimali, la parte intera scende). Multipli di k tra a e b: ⌊b/k⌋ − ⌊(a − 1)/k⌋; "
  "tra 10 e 100 i multipli di 7 sono 14 − 1 = 13, non ⌊90/7⌋ = 12.",
  [10, 12], 1)

# ===================== 6. COMBINATORIA =====================
S = sezione("combinatoria", "Combinatoria", "!", [10, 11, 13, 14, 15, 34, 46, 48])

check("quadro n=5 k=3", (math.perm(5, 3), 5 ** 3, comb(5, 3), Cr(5, 3)) == (60, 125, 10, 35)
      and Cr(5, 3) == len(list(itertools.combinations_with_replacement(range(5), 3))))
V(S, "comb-quadro", "tabella", "Il quadro dei quattro conteggi",
  "k scelte tra n oggetti. Due domande: l'ordine conta? si può ripetere?"
  + tab(["", "senza ripetizione", "con ripetizione"], [
      ["<b>ordine conta</b>", "D<sub>n,k</sub> = n!/(n − k)!<br>(funzioni iniettive; con k = n: n!)", "D<sup>r</sup><sub>n,k</sub> = n<sup>k</sup><br>(funzioni qualunque)"],
      ["<b>ordine non conta</b>", "C<sub>n,k</sub> = (n su k) = n!/(k!(n − k)!)<br>(sottoinsiemi)", "C<sup>r</sup><sub>n,k</sub> = (k + n − 1 su n − 1) = (k + n − 1 su k)"]])
  + "Le formule sono la parte facile: il lavoro vero è rispondere alle due domande.",
  [11, 13, 14, 34], 3, ["formule"],
  esempio="n = 5, k = 3: D<sub>5,3</sub> = 60, D<sup>r</sup><sub>5,3</sub> = 125, C<sub>5,3</sub> = 10, C<sup>r</sup><sub>5,3</sub> = 35.")

check("targhe e menù", 26 ** 3 * 10 ** 4 == 175760000 and 12 * 5 * 4 == 240)
V(S, "comb-scelte-successive", "teorema", "Scelte successive: si moltiplica",
  "Se una configurazione si ottiene con k scelte, con n<sub>1</sub> possibilità per la prima, n<sub>2</sub> per la seconda, …, e il <b>numero</b> di possibilità a ogni passo "
  "non dipende dalle scelte precedenti, il totale è il prodotto (è |A<sub>1</sub> × … × A<sub>k</sub>|).",
  [10], 3, formula="n<sub>1</sub> · n<sub>2</sub> ⋯ n<sub>k</sub>",
  esempio="Targhe con 3 lettere (26) e 4 cifre: 26<sup>3</sup> · 10<sup>4</sup> = 175 760 000. Menù con 12 panini, 5 bibite, 4 dolci: 240.")

check("coni", comb(15, 1) + comb(15, 2) + comb(15, 3) == 575)
V(S, "comb-somma-casi", "metodo", "Casi alternativi: si somma",
  "Se il numero di scelte di un passo <b>dipende dal ramo</b>, si divide in casi disgiunti e si sommano i conteggi. «E poi» → ×; «oppure», con casi che non si sovrappongono → +.",
  [13], 3, esempio="Coni da 1, 2 o 3 gusti diversi su 15: (15 su 1) + (15 su 2) + (15 su 3) = 15 + 105 + 455 = 575.")

check("fattoriali", [F(k) for k in (3, 4, 5, 6, 7, 8, 10)] == [6, 24, 120, 720, 5040, 40320, 3628800])
V(S, "comb-fattoriale", "formula", "Fattoriale e ordinamenti",
  "n! = 1 · 2 ⋯ n, 0! = 1. Gli ordinamenti (file) di n oggetti distinti sono n!. Valori: 3! = 6, 4! = 24, 5! = 120, 6! = 720, 7! = 5040, 8! = 40 320, 10! = 3 628 800.",
  [11], 3, formula="n! = n · (n − 1)!")

check("disp rip", 4 ** 5 == 1024 == len(list(itertools.product(range(4), repeat=5))))
V(S, "comb-disp-rip", "formula", "Disposizioni con ripetizione",
  "Successioni di k elementi scelti tra n, anche ripetuti; l'ordine conta. Sono le funzioni qualunque I<sub>k</sub> → A: si sceglie un valore per ogni posto.",
  [11], 3, formula="D<sup>r</sup><sub>n,k</sub> = n<sup>k</sup>",
  esempio="PIN di 4 cifre: 10<sup>4</sup>. 5 oggetti diversi da colorare con 4 colori: 4<sup>5</sup> = 1024 (la funzione va dagli oggetti ai colori).")

check("podio", math.perm(8, 3) == 336 == len(list(itertools.permutations(range(8), 3))))
V(S, "comb-disp-semplici", "formula", "Disposizioni semplici",
  "Successioni di k elementi <b>distinti</b> scelti tra n (k ≤ n); l'ordine conta. Sono le funzioni iniettive I<sub>k</sub> → A.",
  [11], 3, formula="D<sub>n,k</sub> = n(n − 1) ⋯ (n − k + 1) = n!/(n − k)!", esempio="Podio con 8 atleti: 8 · 7 · 6 = 336.")

check("combinazioni", comb(6, 3) == 20 and comb(90, 6) == 622614630)
V(S, "comb-combinazioni", "formula", "Combinazioni semplici",
  "Sottoinsiemi di k elementi di un insieme di n: ordine irrilevante, niente ripetizioni. Si contano le disposizioni e si divide per k!, "
  "perché ogni gruppo è stato contato k! volte. Si semplifica prima di moltiplicare.",
  [13], 3, formula="C<sub>n,k</sub> = (n su k) = D<sub>n,k</sub>/k! = n!/(k!(n − k)!)",
  esempio="(6 su 3) = (6 · 5 · 4)/(3 · 2 · 1) = 20; superenalotto: (90 su 6) = 622 614 630.")

check("monomi e pasticcini", Cr(3, 10) == 66 == len([c for c in composizioni(10, 3)]) and Cr(20, 30) == comb(49, 19) == 18851684897584)
V(S, "comb-comb-rip", "formula", "Combinazioni con ripetizione",
  "Scelte di k elementi tra n tipi, senza ordine e con ripetizioni (k può superare n). Trucco di caselle e separatori: k caselle per le scelte e n − 1 separatori tra i tipi; "
  "si scelgono le posizioni dei separatori.",
  [14], 3, formula="C<sup>r</sup><sub>n,k</sub> = (k + n − 1 su n − 1) = (k + n − 1 su k)",
  esempio="Monomi di grado 10 in 3 variabili: (12 su 2) = 66. Vassoi di 30 pasticcini tra 20 tipi: (49 su 19).")

rose = sum(1 for _ in composizioni(12, 5, 1))
check("rose 330", rose == 330 == Cr(5, 7) == comb(11, 4) and comb(11, 5) == 462 == Cr(7, 5)
      and sum(1 for _ in composizioni(6, 5, 1)) == 5 == comb(5, 4))
V(S, "comb-trap-462", "trappola", "330, non 462: n e k scambiati",
  "Mazzi di 12 rose con tutti i 5 colori: si mette una rosa per colore e restano k = 7 rose tra n = 5 colori: C<sup>r</sup><sub>5,7</sub> = (11 su 4) = <b>330</b>. "
  "Gli appunti del tutor scrivono (11 su 5) = 462, cioè C<sup>r</sup><sub>7,5</sub> (5 rose con 7 colori). In alto c'è sempre k + n − 1; in basso n − 1 o k, <b>mai</b> n. "
  "Controllo su un caso piccolo: 6 rose con tutti i 5 colori sono 5 mazzi, e (5 su 4) = 5.",
  [14, 46], 3, ["tutor"])

check("1820 e identità", comb(16, 12) == 1820 == sum(1 for _ in composizioni(12, 5))
      and all(Cr(n_, k_ - n_) == comb(k_ - 1, n_ - 1) == sum(1 for _ in composizioni(k_, n_, 1)) for n_ in range(1, 6) for k_ in range(n_, 10)))
V(S, "comb-trap-almeno-uno-per-tipo", "trappola", "«Tutti i tipi presenti»: prima uno per tipo",
  "(12 + 5 − 1 su 12) = (16 su 12) = 1820 conta tutti i mazzi di 12 rose, anche quelli a cui manca un colore. "
  "Con il vincolo «almeno uno per tipo» si fissa prima un elemento per tipo e si contano le k − n scelte rimaste.",
  [14, 46], 2, formula="C<sup>r</sup><sub>n,k−n</sub> = (k − 1 su n − 1)")

ana = lambda w: F(len(w)) // math.prod(F(c) for c in Counter(w).values())
check("anagrammi", ana("MATEMATICA") == 151200 == sum(1 for _ in multiset_permutations("MATEMATICA")) and ana("POZZO") == 30
      and ana("RAPPRESENTAZIONE") == F(16) // (F(3) * 2 ** 4))
V(S, "comb-anagrammi", "formula", "Anagrammi (permutazioni con ripetizione)",
  "Parola di lunghezza ℓ con lettere ripetute r<sub>1</sub>, r<sub>2</sub>, … volte: si divide ℓ! per i fattoriali delle ripetizioni (le lettere che compaiono una volta danno 1! = 1).",
  [11, 34], 3, formula="ℓ!/(r<sub>1</sub>! · r<sub>2</sub>! ⋯ r<sub>k</sub>!)",
  esempio="MATEMATICA (A ×3, M ×2, T ×2): 10!/(3! · 2! · 2!) = 151 200. POZZO: 5!/(2! · 2!) = 30. RAPPRESENTAZIONE: 16!/(3! · (2!)<sup>4</sup>).")

AA = AEI = CC = 0
cons = set("MTC")
for w in multiset_permutations("MATEMATICA"):
    if w[0] == "A" and w[-1] == "A":
        AA += 1
    if any(sorted(w[i:i + 3]) == ["A", "E", "I"] for i in range(8)):
        AEI += 1
    if w[0] in cons and w[-1] in cons:
        CC += 1
check("MATEMATICA vincoli", (AA, AEI, CC) == (10080, 27720, 33600) and 3 * 2 * F(8) // 8 == 30240 and 2 * F(7) // 4 == 2520)
V(S, "comb-trap-matematica", "trappola", "MATEMATICA contata due volte",
  "<ul><li>Anagrammi che iniziano e finiscono con A: le A sono uguali, quindi c'è <b>un</b> modo di metterle agli estremi (niente 3 · 2); al centro M, M, A, T, T, E, I, C: 8!/(2! · 2!) = 10 080.</li>"
  "<li>A, E, I consecutive: incollando un blocco con A, E, I (3! ordini) si ottiene 3! · 8!/(2! · 2! · 2!) = 30 240, ma le parole con A E I A o A I E A sono contate <b>due volte</b> "
  "(due blocchi diversi): si tolgono 2 · 7!/(2! · 2!) = 2520 e restano <b>27 720</b>. Il tutor dà 30 240.</li></ul>"
  "Quando nel blocco entra una lettera che compare anche fuori, chiedersi se la stessa parola nasce da due blocchi diversi.",
  [34, 48], 3, ["tutor", "anagrammi"],
  esempio="Con consonanti al primo e all'ultimo posto: 33 600.")

check("INFORMATICA e DISPOSIZIONI", ana("INFORMATICA") == F(11) // 4 == 9979200 and ana("DISPOSIZIONI") == 4989600 and ana("ALGORITMO") == 181440 and ana("TORINO") == 360)
V(S, "comb-trap-ripetute", "trappola", "Tutte le lettere ripetute al denominatore",
  "INFORMATICA ha I ×2 e A ×2: 11!/(2! · 2!) = 9 979 200 (il tutor scrive 11!/2!). DISPOSIZIONI: I ×4, S ×2, O ×2: 12!/(4! · 2! · 2!) = 4 989 600. "
  "Contare le lettere una per una prima di scrivere la formula.",
  [11], 2, ["tutor", "anagrammi"], esempio="ALGORITMO: 9!/2! = 181 440; TORINO: 6!/2! = 360.")

check("gruppi separati", comb(10, 4) * comb(12, 4) == 103950 != comb(22, 8) and comb(5, 4) * comb(15, 3) == 2275)
V(S, "comb-gruppi-separati", "trappola", "Due gruppi separati: prodotto, non un unico binomiale",
  "4 uomini su 10 e 4 donne su 12: (10 su 4) · (12 su 4) = 210 · 495 = 103 950, <b>non</b> (22 su 8). "
  "Allo stesso modo 4 multipli di 4 e 3 non multipli tra 1 e 20: (5 su 4) · (15 su 3) = 2275.",
  [13, 34], 3)

r1 = range(1, 3001); r2 = range(1, 661)
check("incl-escl", sum(1 for k in r1 if k % 3 and k % 5) == 1600 == 3000 - (1000 + 600 - 200)
      and sum(1 for k in r2 if k % 5 == 0 or k % 6 == 0 or k % 11 == 0) == 260 == 132 + 110 + 60 - 22 - 12 - 10 + 2)
V(S, "comb-incl-escl", "formula", "Inclusione-esclusione",
  "Si sommano le cardinalità, si tolgono le intersezioni a due a due, si aggiungono quelle a tre a tre (segni alterni). «Né … né …» = totale − unione.",
  [10], 3,
  formula="|A ∪ B| = |A| + |B| − |A ∩ B|<br>|A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| − |A ∩ C| − |B ∩ C| + |A ∩ B ∩ C|",
  esempio="Tra 1 e 3000, né multipli di 3 né di 5: 3000 − (1000 + 600 − 200) = 1600. Tra 1 e 660, multipli di 5, 6 o 11: 132 + 110 + 60 − 22 − 12 − 10 + 2 = 260.")

check("mcm 6 45", sum(1 for k in range(1, 1001) if k % 6 == 0 and k % 45) == 155 and 166 - 1000 // 270 == 163 and lcm(6, 45) == 90)
check("coprimi con 1000 fino a 500", sum(1 for k in range(1, 501) if gcd(k, 1000) == 1) == 200)
V(S, "comb-trap-mcm", "trappola", "Divisibili per a e per b: multipli del mcm",
  "Per l'intersezione di due divisibilità serve mcm(a, b), non a · b (coincidono solo se a e b sono coprimi). Tra 1 e 1000, divisibili per 6 ma non per 45: "
  "166 − ⌊1000/mcm(6, 45)⌋ = 166 − ⌊1000/90⌋ = 155 (con 6 · 45 = 270 verrebbe 163, sbagliato).",
  [10], 2, esempio="Tra 1 e 500, coprimi con 1000 = 2<sup>3</sup> · 5<sup>3</sup>: 500 − 250 − 100 + 50 = 200.")

# mani di 13 carte: classi K♠, A♠, altre picche (11), altri re (3), altri assi (3), altre carte (33)
tot = 0
for ks in (0, 1):
    for as_ in (0, 1):
        for sp_ in range(0, 12):
            for kk in range(0, 4):
                for aa in range(0, 4):
                    rest = 13 - ks - as_ - sp_ - kk - aa
                    if not 0 <= rest <= 33:
                        continue
                    if ks + kk == 4 or as_ + aa == 4 or ks + as_ + sp_ == 4:
                        tot += comb(11, sp_) * comb(3, kk) * comb(3, aa) * comb(33, rest)
form = 2 * comb(48, 9) + comb(13, 4) * comb(39, 9) - comb(44, 5) - 2 * comb(12, 3) * comb(36, 6) + comb(11, 2) * comb(33, 3)
check("mani 13 carte", tot == form == 154015718252)
V(S, "comb-trap-segno-triplo", "trappola", "Il termine a tre va sommato",
  "Nella formula per tre insiemi l'ultimo termine ha segno <b>+</b>. Mani di 13 carte con 4 re o 4 assi o esattamente 4 picche: "
  "2 · (48 su 9) + (13 su 4)(39 su 9) − (44 su 5) − 2 · (12 su 3)(36 su 6) + (11 su 2)(33 su 3) = 154 015 718 252. "
  "Gli appunti dei tutor sbagliano il segno finale e una delle due intersezioni con le picche.",
  [10, 13], 2, ["tutor"])

check("monete", 25 + 170 + 415 - 22 - 152 == 436)
V(S, "comb-dato-nascosto", "esempio", "Un dato che fa cancellare due termini",
  "25 monete d'argento, 170 europee, 415 tonde; 22 d'argento tonde, 152 europee tonde; le europee d'argento sono tutte tonde. Allora A ∩ E ⊆ T, quindi |A ∩ E ∩ T| = |A ∩ E| "
  "e i due termini si cancellano: 25 + 170 + 415 − 22 − 152 = 436. «Tutte tonde» non vuol dire «zero».",
  [48], 1)

libri = ["M"] * 5 + ["I"] * 4 + ["F"] * 3
file3 = list(itertools.permutations(range(12), 3))
check("libri", len(file3) == 1320 and sum(1 for t in file3 if any(libri[i] == "I" for i in t)) == 984 == 1320 - math.perm(8, 3)
      and sum(1 for t in file3 if sum(libri[i] == "M" for i in t) == 2) == 420 and sum(1 for t in file3 if all(libri[i] != "F" for i in t)) == 504)
gruppo = ["A"] * 7 + ["B"] * 5
check("commissioni", sum(1 for c in itertools.combinations(range(12), 4) if len({gruppo[i] for i in c}) == 2) == 455 and 7 * 5 * comb(10, 2) == 1575)
V(S, "comb-complementare", "metodo", "«Almeno uno»: il complementare",
  "Per «almeno uno» si contano tutte le configurazioni e si tolgono quelle con «nessuno». Contare «uno fissato e poi gli altri a caso» conta più volte "
  "le configurazioni con più elementi del tipo richiesto.",
  [10, 34, 48], 3,
  esempio="3 libri in fila tra 12 (5 di matematica, 4 di informatica, 3 di fisica), almeno uno di informatica: D<sub>12,3</sub> − D<sub>8,3</sub> = 1320 − 336 = 984 "
          "(3 · 4 · 11 · 10 = 1320 è sbagliato: sono tutte le file). Commissioni di 4 con almeno uno per gruppo (7 di A, 5 di B): 495 − 35 − 5 = 455, non 7 · 5 · (10 su 2) = 1575.")

V(S, "comb-esattamente", "trappola", "«Esattamente due»: gli altri fuori dal tipo",
  "3 libri in fila con esattamente 2 di matematica (5 su 12 libri): (5 su 2) · 7 · 3! = 420. Il terzo si sceglie tra i 7 non di matematica (non tra 10), "
  "e i tre libri vanno ancora ordinati (5 · 4 · 7 = 140 conta solo le file con il terzo libro in fondo). Senza libri di fisica: D<sub>9,3</sub> = 504.",
  [34], 2, ["tutor"])

amici = list(itertools.permutations("ABCDEF"))
check("amici", len(amici) == 720 and sum(1 for p in amici if abs(p.index("B") - p.index("D")) == 1) == 240
      and sum(1 for p in amici if {p[2], p[3]} == {"C", "F"}) == 48)
V(S, "comb-blocco", "metodo", "Elementi vicini: incollarli in un blocco",
  "Si incollano in un blocco gli elementi che devono stare vicini, si ordinano blocco e altri, e si moltiplica per gli ordini interni al blocco (attenzione al fattore 2).",
  [46], 2, esempio="6 amici in fila con B e D vicini: 5! · 2 = 240 (non vicini: 720 − 240 = 480). Con C e F nelle due sedie centrali: 2 · 4! = 48.")

simb = list("ABCDEF1234")
cifra = lambda s: s.isdigit()
coppie = [(a_, b_) for a_ in simb for b_ in simb if a_ != b_]
check("estremi", sum(1 for a_, b_ in coppie if cifra(a_) and cifra(b_)) * F(8) == 483840
      and sum(1 for a_, b_ in coppie if cifra(a_) != cifra(b_)) * F(8) == 1935360
      and sum(1 for a_, b_ in coppie if cifra(a_) == cifra(b_)) * F(8) == 1693440)
V(S, "comb-estremi", "esempio", "Vincoli sui posti estremi",
  "Ordinamenti di {A, B, C, D, E, F, 1, 2, 3, 4} con cifre al primo e all'ultimo posto: 4 · 3 · 8! = 483 840. Con una lettera e una cifra agli estremi, in un ordine o nell'altro: "
  "2 · 6 · 4 · 8! = 1 935 360; con estremi dello stesso tipo, il complementare 10! − 1 935 360 = 1 693 440. Si fissano prima i posti vincolati, poi si ordina il resto.",
  [48], 2)

lettere = set("ABCDEF")
check("sottoinsiemi con almeno 3 lettere", sum(1 for r in range(11) for c in itertools.combinations(simb, r) if len(set(c) & lettere) >= 3) == 672
      and len(list(sp.primerange(1, 101))) == 25)
V(S, "comb-sottoinsiemi", "formula", "Contare sottoinsiemi",
  "Un insieme di n elementi ha 2<sup>n</sup> sottoinsiemi; quelli con k elementi sono (n su k); quindi Σ<sub>k</sub> (n su k) = 2<sup>n</sup>.",
  [2, 15], 2, formula="Σ<sub>k=0</sub><sup>n</sup> (n su k) = 2<sup>n</sup>",
  esempio="Sottoinsiemi di {A, …, F, 1, 2, 3, 4} con almeno 3 lettere: 2<sup>4</sup> · ((6 su 3) + (6 su 4) + (6 su 5) + (6 su 6)) = 16 · 42 = 672. "
          "Numeri che sono prodotto di primi distinti ≤ 100 (i primi sono 25): 2<sup>25</sup> − 1.")

check("simmetria", comb(32, 26) == comb(32, 6) == 906192 and comb(10, 3) == comb(10, 7) == 120)
V(S, "comb-binomiali-proprieta", "formula", "Proprietà dei binomiali",
  "Casi banali e simmetria (scegliere chi tenere = scegliere chi lasciare). Per n fissato basta calcolare fino a k = n/2.",
  [14], 2, formula="(n su 0) = (n su n) = 1,  (n su 1) = n,  (n su k) = (n su n − k)",
  esempio="(32 su 26) = (32 su 6) = 906 192; (10 su 3) = (10 su 7) = 120.")

check("Stiefel", comb(11, 4) + comb(11, 5) == comb(12, 5) == 792)
V(S, "comb-stiefel", "teorema", "Formula di Stiefel",
  "Si fissa un elemento x: i sottoinsiemi di k elementi lo contengono (gli altri k − 1 si scelgono tra n − 1) oppure no (tutti i k tra n − 1).",
  [15], 2, formula="(n su k) = (n − 1 su k − 1) + (n − 1 su k)", esempio="(12 su 5) = (11 su 4) + (11 su 5) = 330 + 462 = 792.")

righe = [[comb(m, j) for j in range(m + 1)] for m in range(8)]
check("Tartaglia", righe[7] == [1, 7, 21, 35, 35, 21, 7, 1] and all(sum(r) == 2 ** m for m, r in enumerate(righe)))
V(S, "comb-tartaglia", "tabella", "Triangolo di Tartaglia",
  tab(["n", "(n su 0), …, (n su n)"], [[str(m), " ".join(str(v) for v in r)] for m, r in enumerate(righe)])
  + "Ogni numero interno è la somma dei due che ha sopra (Stiefel); la riga n somma a 2<sup>n</sup>.",
  [15], 1)

a, b = sp.symbols("a b")
check("Newton", sp.expand((a + b) ** 4) == a ** 4 + 4 * a ** 3 * b + 6 * a ** 2 * b ** 2 + 4 * a * b ** 3 + b ** 4
      and sp.Poly(sp.expand((a + b) ** 10), a, b).coeff_monomial(a ** 3 * b ** 7) == 120)
V(S, "comb-newton", "teorema", "Binomio di Newton",
  "Il coefficiente di a<sup>n−k</sup>b<sup>k</sup> conta i modi di scegliere da quali k fattori prendere b: è una combinazione <b>semplice</b>, non con ripetizione. "
  "Con a = b = 1 si ottiene Σ (n su k) = 2<sup>n</sup>.",
  [15, 16], 2, formula="(a + b)<sup>n</sup> = Σ<sub>k=0</sub><sup>n</sup> (n su k) a<sup>n−k</sup> b<sup>k</sup>",
  esempio="(a + b)<sup>4</sup> = a<sup>4</sup> + 4a<sup>3</sup>b + 6a<sup>2</sup>b<sup>2</sup> + 4ab<sup>3</sup> + b<sup>4</sup>; il coefficiente di a<sup>3</sup>b<sup>7</sup> in (a + b)<sup>10</sup> è (10 su 3) = 120.")

check("Vandermonde", [comb(7, j) * comb(5, 4 - j) for j in range(5)] == [5, 70, 210, 175, 35] and sum(comb(7, j) * comb(5, 4 - j) for j in range(5)) == comb(12, 4) == 495
      and comb(7, 2) * comb(5, 2) == 210)
V(S, "comb-vandermonde", "teorema", "Identità di Vandermonde",
  "Per scegliere k persone da due gruppi (m e n), si divide secondo quante vengono dal primo gruppo e si sommano i casi. "
  "<i>Visto al tutorato</i> (gli appunti la chiamano per errore «Stiefel»).",
  [48], 1, ["visto al tutorato"], formula="Σ<sub>j=0</sub><sup>k</sup> (m su j)(n su k − j) = (m + n su k)",
  esempio="Commissioni di 4 da 7 + 5 persone: 5 + 70 + 210 + 175 + 35 = 495 = (12 su 4); con 2 per gruppo: 21 · 10 = 210.")

fun35 = list(itertools.product(range(5), repeat=3))
fun33 = list(itertools.product(range(3), repeat=3))
check("funzioni", len(fun35) == 125 and sum(1 for f_ in fun35 if len(set(f_)) == 3) == 60 and len(fun33) == 27 and sum(1 for f_ in fun33 if len(set(f_)) == 3) == 6)
V(S, "comb-funzioni-contare", "formula", "Quante funzioni tra insiemi finiti",
  "Con |A| = m e |B| = n: funzioni A → B: n<sup>m</sup>; iniettive: D<sub>n,m</sub> = n!/(n − m)! (nessuna se m &gt; n); se m = n le biettive sono n!.",
  [10, 11, 37], 2, esempio="|A| = 3, |B| = 5: 125 funzioni, 60 iniettive. Funzioni {1, 2, 3} → {1, 2, 3}: 27, di cui 6 biettive.")

check("semifinali", comb(16, 8) == 12870 and comb(4, 2) * comb(12, 6) == 5544 and comb(16, 8) // 2 == 6435
      and sum(comb(9, j) * comb(7, 8 - j) for j in range(3, 7)) == 12348)
V(S, "comb-semifinali", "esempio", "Dividere in due gruppi",
  "16 atleti in due semifinali (prima e seconda) da 8: si sceglie chi corre la prima, (16 su 8) = 12 870 (gli appunti scrivono 12 970). "
  "Con i 4 migliori divisi 2 e 2: (4 su 2)(12 su 6) = 5544. Se le due gare non si distinguono si divide per 2: 6435.",
  [48], 2, ["tutor"])

cesti = list(composizioni(6, 5))  # (blu, giallo, c3, c4, c5)
check("cesti", len(cesti) == 210 == Cr(5, 6) and sum(1 for c in cesti if c[0] >= 1 or c[1] == 2) == 141
      and 210 - Cr(4, 6) == 126 and Cr(4, 4) == 35 and Cr(4, 3) == 20 == sum(1 for c in cesti if c[0] >= 1 and c[1] == 2))
V(S, "comb-cesti", "esempio", "Ripetizione + inclusione-esclusione",
  "Cesti di 6 ovetti in 5 colori: C<sup>r</sup><sub>5,6</sub> = (10 su 4) = 210. Con almeno un blu (A) o esattamente 2 gialli (B): "
  "|A| = 210 − C<sup>r</sup><sub>4,6</sub> = 210 − 84 = 126 (complementare: nessun blu); |B| = C<sup>r</sup><sub>4,4</sub> = 35 (gli altri 4 ovetti tra 4 colori); "
  "|A ∩ B| = C<sup>r</sup><sub>4,3</sub> = 20 (2 gialli, un blu fissato, altri 3 tra i 4 colori non gialli). Totale 126 + 35 − 20 = 141.",
  [10, 14], 2)
