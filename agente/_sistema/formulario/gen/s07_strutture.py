from comune import *
import sympy as sp
from sympy.ntheory import n_order

# ===================== 11. STRUTTURE ALGEBRICHE =====================
S = sezione("strutture", "Strutture algebriche e gruppi", "∗", [36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 53, 54, 56])

V(S, "str-struttura", "definizione", "Struttura algebrica e chiusura",
  "(X, ∗) con ∗ : X × X → X. Prima di tutto si controlla la <b>chiusura</b>: x, y ∈ X ⟹ x ∗ y ∈ X. Senza chiusura non è nemmeno una struttura.",
  [36], 3, esempio="(ℤ ∖ {0}, +) non è una struttura: 1 + (−1) = 0. (ℕ, −) neppure: 3 − 5 ∉ ℕ.")

V(S, "str-gerarchia", "definizione", "Semigruppo, monoide, gruppo",
  tab(["Struttura", "Richiede"], [
      ["Semigruppo", "∗ associativa"],
      ["Monoide", "+ elemento neutro e: e ∗ x = x ∗ e = x"],
      ["Gruppo", "+ ogni x ha un inverso: x ∗ y = y ∗ x = e"],
      ["Abeliano", "+ commutativo"]])
  + "Ordine dei controlli: chiusura, associatività, neutro, inversi, commutatività. Il neutro è uno per tutta la struttura; l'inverso dipende dall'elemento.",
  [36], 3)

check("(Z,-) non associativa", (1 - 2) - 3 == -4 and 1 - (2 - 3) == 2)
V(S, "str-esempi", "tabella", "Riconoscere la struttura",
  tab(["Struttura", "Che cos'è"], [
      ["(ℕ, +)", "monoide commutativo (solo 0 ha opposto)"],
      ["(ℕ ∖ {0}, +)", "semigruppo (manca il neutro)"],
      ["(ℤ, +), (ℚ, +), (ℝ, +)", "gruppi abeliani"],
      ["(ℤ, ·), (ℚ, ·)", "monoidi commutativi (0 non è invertibile)"],
      ["(ℚ<sup>×</sup>, ·), (ℝ<sup>×</sup>, ·)", "gruppi abeliani"],
      ["(ℤ<sub>N</sub>, +)", "gruppo abeliano con N elementi"],
      ["(ℤ<sub>N</sub>, ·)", "monoide, non gruppo"],
      ["(ℤ<sub>N</sub><sup>×</sup>, ·)", "gruppo abeliano con φ(N) elementi"],
      ["(ℤ<sub>N</sub><sup>×</sup>, +)", "non è una struttura ([1] + [−1] = [0])"],
      ["(𝒫(X), ∪), (𝒫(X), ∩)", "monoidi commutativi, neutri ∅ e X"],
      ["(ℱ(X), ∘), funzioni X → X", "monoide non commutativo se |X| ≥ 2"],
      ["(S<sub>n</sub>, ∘)", "gruppo, non abeliano per n ≥ 3"],
      ["GL<sub>n</sub>(ℝ) con il prodotto", "gruppo, non abeliano per n ≥ 2"],
      ["parole con la giustapposizione", "monoide (neutro: la parola vuota)"],
      ["(ℤ, −)", "non associativa: (1 − 2) − 3 ≠ 1 − (2 − 3)"]]),
  [36, 37], 3)

V(S, "str-convenzione", "trappola", "Quale operazione è sottintesa",
  "ℤ, ℚ, ℝ, ℤ<sub>N</sub> senza × in apice: si intende la <b>somma</b>. ℚ<sup>×</sup>, ℝ<sup>×</sup>, ℤ<sub>N</sub><sup>×</sup>: il <b>prodotto</b>. In un gruppo prodotto ogni componente usa la propria operazione. "
  "In notazione additiva il neutro è 0, l'inverso −a, la «potenza» è il multiplo ka = a + … + a.",
  [36, 37, 39], 3)

V(S, "str-proprieta", "teorema", "Proprietà di ogni gruppo",
  "<ul><li>Il neutro è unico; l'inverso di ogni elemento è unico; (x<sup>−1</sup>)<sup>−1</sup> = x.</li><li>(xy)<sup>−1</sup> = y<sup>−1</sup>x<sup>−1</sup> (ordine rovesciato).</li>"
  "<li>Cancellazione: xy = xz ⟹ y = z e yx = zx ⟹ y = z (dallo stesso lato).</li><li>ax = b ha l'unica soluzione x = a<sup>−1</sup>b.</li></ul>",
  [38], 2, esempio="Se g<sup>2</sup> = e per ogni g, il gruppo è abeliano: xy = (xy)<sup>−1</sup> = y<sup>−1</sup>x<sup>−1</sup> = yx.")

check("cancellazione Z6", (2 * 1) % 6 == (2 * 4) % 6)
V(S, "str-trap-cancellazione", "trappola", "Cancellazione solo nei gruppi",
  "In (ℤ<sub>6</sub>, ·), che è un monoide, [2][1] = [2][4] ma [1] ≠ [4]. In un gruppo non abeliano si cancella solo dallo stesso lato: da xy = zx non segue y = z.",
  [38], 2)

pS3 = lambda c: comp(c, 3)
el = (pmul(pS3([(1, 2)]), pS3([(1, 2, 3)])))
check("prodotto diretto", norm(disj(el)) == [(2, 3)] and len({((a * 1) % 2, (a * 1) % 3) for a in range(6)}) == 6)
V(S, "str-prodotto", "teorema", "Gruppo prodotto",
  "Su G<sub>1</sub> × G<sub>2</sub> si opera componente per componente: (a<sub>1</sub>, b<sub>1</sub>)(a<sub>2</sub>, b<sub>2</sub>) = (a<sub>1</sub>a<sub>2</sub>, b<sub>1</sub>b<sub>2</sub>). "
  "Neutro (e<sub>1</sub>, e<sub>2</sub>), inverso (a<sup>−1</sup>, b<sup>−1</sup>); è abeliano ⟺ G<sub>1</sub> e G<sub>2</sub> lo sono.",
  [39], 2, formula="|G<sub>1</sub> × G<sub>2</sub>| = |G<sub>1</sub>| · |G<sub>2</sub>|",
  esempio="ℤ<sub>2</sub> × ℤ<sub>3</sub>: 6 elementi, e (1, 1) li genera tutti. S<sub>3</sub> × ℤ<sub>2</sub>: ((1 2), [1]) · ((1 2 3), [1]) = ((2 3), [0]); non abeliano. |ℤ<sub>5</sub><sup>×</sup> × ℤ<sub>5</sub>| = 20.")

op = lambda p, q: ((p[0] * q[0]) % 5, (p[0] * q[1] + p[1]) % 5)
X = [(a_, b_) for a_ in range(1, 5) for b_ in range(5)]
H1 = [(a_, 0) for a_ in range(1, 5)]
check("Z5x x Z5 non diretto", op((2, 3), (1, 4)) == (2, 1) and op((1, 4), (2, 3)) == (2, 2) and op((2, 3), (3, 1)) == (1, 0) == op((3, 1), (2, 3))
      and op(op((2, 3), (2, 3)), (2, 3)) == (3, 1) and all(op(p, q) in H1 for p in H1 for q in H1) and len(X) == 20)
V(S, "str-trap-non-diretto", "trappola", "Operazione non componente per componente",
  "Su ℤ<sub>5</sub><sup>×</sup> × ℤ<sub>5</sub> con (a, b) ∗ (c, d) = (ac, ad + b) (esame del 4 febbraio 2025): (2, 3) ∗ (1, 4) = (2, 1) ma (1, 4) ∗ (2, 3) = (2, 2): <b>non abeliano</b>, "
  "pur avendo gli stessi 20 elementi del prodotto diretto. (2, 3)<sup>3</sup> = (3, 1), (2, 3)<sup>−1</sup> = (3, 1); ℤ<sub>5</sub><sup>×</sup> × {[0]} è un sottogruppo, "
  "ℤ<sub>5</sub><sup>×</sup> × {[1]} no (manca il neutro (1, 0)). Calcolare sempre i due ordini.",
  [42], 3, ["tipo esame"])

V(S, "str-sottogruppo", "teorema", "Sottogruppi: i criteri",
  "H ⊆ G è un sottogruppo (H ≤ G) se con la stessa operazione è un gruppo. Basta verificare <b>A)</b> chiusura, <b>B)</b> e ∈ H, <b>C)</b> x ∈ H ⟹ x<sup>−1</sup> ∈ H "
  "(l'associatività si eredita). Criterio rapido: H ≠ ∅ e xy<sup>−1</sup> ∈ H per ogni x, y ∈ H (in notazione additiva: x − y ∈ H).",
  [40], 3, ["sottogruppi"], formula="H ≤ G ⟺ H ≠ ∅ e ∀ x, y ∈ H: x y<sup>−1</sup> ∈ H")

check("controesempi sottogruppi", 0 not in (1, 2) and (1 + 2) % 6 == 3)
V(S, "str-trap-sottogruppo", "trappola", "Quando non è un sottogruppo",
  "<ul><li>«Dimostrare che è» richiede x, y generici; «dire se è», con risposta no, chiede solo un controesempio.</li>"
  "<li>Controllare subito il neutro: {[1], [2]} ⊆ ℤ<sub>6</sub> non contiene [0] (e [1] + [2] = [3] ∉); ℤ<sub>5</sub><sup>×</sup> × {[1]} non contiene (1, 0).</li>"
  "<li>Stessa operazione: ℚ<sup>×</sup> ⊆ ℚ e ℤ<sub>N</sub><sup>×</sup> ⊆ ℤ<sub>N</sub> non sono sottogruppi.</li>"
  "<li>ℕ ≰ ℤ (manca −1); i dispari non sono chiusi; le permutazioni dispari nemmeno.</li><li>{id, σ<sup>8</sup>} non è chiuso se σ<sup>8</sup> ha periodo 3.</li></ul>",
  [40, 44], 3, ["sottogruppi"])

V(S, "str-intersezione", "teorema", "Intersezione sì, unione no",
  "H<sub>1</sub> ∩ H<sub>2</sub> è sempre un sottogruppo; l'unione in generale no: 2, 3 ∈ 2ℤ ∪ 3ℤ, ma 2 + 3 = 5 ∉ 2ℤ ∪ 3ℤ.",
  [41], 2, ["sottogruppi"])

check("sottogruppi di Z", lcm(2, 3) == 6 and lcm(12, 18) == 36 and gcd(12, 18) == 6 and [M for M in range(1, 13) if 12 % M == 0] == [1, 2, 3, 4, 6, 12])
V(S, "str-sottogruppi-z", "teorema", "Sottogruppi di ℤ",
  "Ogni sottogruppo di (ℤ, +) è Nℤ per un unico N ∈ ℕ (N = il minimo elemento positivo). Nℤ ⊆ Mℤ ⟺ M | N.",
  [41], 2, ["sottogruppi"], formula="Nℤ ∩ Mℤ = mcm(N, M)ℤ,  aℤ + bℤ = MCD(a, b)ℤ",
  esempio="2ℤ ∩ 3ℤ = 6ℤ; 12ℤ ∩ 18ℤ = 36ℤ; 12ℤ + 18ℤ = 6ℤ; i sottogruppi che contengono 12ℤ sono ℤ, 2ℤ, 3ℤ, 4ℤ, 6ℤ, 12ℤ.")

a, b, c, d, e, f = sp.symbols("a b c d e f")
st = lambda p, q, k: (p[0] * q[0] + k * p[1] * q[1], p[0] * q[1] + p[1] * q[0])
P, Q, R = (a, b), (c, d), (e, f)
lhs, rhs = st(P, st(Q, R, 7), 7), st(st(P, Q, 7), R, 7)
den = a ** 2 - 7 * b ** 2
invv = st(P, (a / den, -b / den), 7)
check("(Q×Q,*)", all(sp.expand(lhs[i] - rhs[i]) == 0 for i in range(2)) and st(P, (1, 0), 7) == (a, b)
      and [sp.simplify(t) for t in invv] == [1, 0] and st((3, 1), (sp.Rational(3, 2), -sp.Rational(1, 2)), 7) == (1, 0)
      and st((2, 1), (2, -1), 4) == (0, 0))
zz = lambda x_, y_: x_ + y_ - 1
check("a+b-1", all(zz(zz(x_, y_), z_) == zz(x_, zz(y_, z_)) for x_ in range(-4, 5) for y_ in range(-4, 5) for z_ in range(-4, 5))
      and all(zz(x_, 1) == x_ and zz(x_, 2 - x_) == 1 for x_ in range(-20, 20)) and zz(5, 7) == 11)
V(S, "str-verifica-gruppo", "esempio", "Esempi di «è un gruppo?»",
  "<ul><li>a ∗ b = a + b − 1 su ℤ: associativa, neutro 1, inverso 2 − a: gruppo abeliano (5 ∗ 7 = 11; 5 ∗ (−3) = 1).</li>"
  "<li>(ℚ × ℚ, ∗) con (a, b) ∗ (c, d) = (ac + 7bd, ad + bc): associativa, commutativa, neutro (1, 0), ma (0, 0) non ha inverso: non è un gruppo. "
  "Su (ℚ × ℚ) ∖ {(0, 0)} sì, perché a<sup>2</sup> − 7b<sup>2</sup> ≠ 0 (√7 ∉ ℚ); inverso (a/(a<sup>2</sup> − 7b<sup>2</sup>), −b/(a<sup>2</sup> − 7b<sup>2</sup>)), per esempio (3, 1)<sup>−1</sup> = (3/2, −1/2).</li>"
  "<li>Togliere un elemento non basta: con 4 al posto di 7, (2, 1) ∗ (2, −1) = (0, 0) e la chiusura cade.</li></ul>",
  [36, 42], 2)

S3 = [{i + 1: p[i] for i in range(3)} for p in itertools.permutations(range(1, 4))]
key = lambda p: tuple(p[i] for i in (1, 2, 3))
H = [ident(3), pS3([(1, 2)])]
s123 = pS3([(1, 2, 3)])
check("laterali S3", sorted(key(pmul(s123, h)) for h in H) == sorted([key(s123), key(pS3([(1, 3)]))])
      and sorted(key(pmul(h, s123)) for h in H) == sorted([key(s123), key(pS3([(2, 3)]))]))
V(S, "str-laterali", "definizione", "Laterali",
  "Per H ≤ G: laterale sinistro gH = {gh : h ∈ H}, destro Hg. I laterali sinistri formano una partizione di G e hanno tutti |H| elementi; g<sub>1</sub>H = g<sub>2</sub>H ⟺ g<sub>1</sub><sup>−1</sup>g<sub>2</sub> ∈ H. "
  "In ℤ i laterali di Nℤ sono le classi resto r + Nℤ.",
  [43], 1, esempio="H = {id, (1 2)} in S<sub>3</sub>: (1 2 3)H = {(1 2 3), (1 3)}, H(1 2 3) = {(1 2 3), (2 3)}: sinistri e destri diversi (S<sub>3</sub> non è abeliano).")

V(S, "str-lagrange", "teorema", "Teorema di Lagrange",
  "|G| = |H| · (numero dei laterali). Serve per <b>escludere</b>: S<sub>4</sub> (24 elementi) non ha sottogruppi di ordine 5; ℤ<sub>p</sub> con p primo ha solo {[0]} e ℤ<sub>p</sub>. "
  "Conseguenze: il periodo di ogni elemento divide |G|, quindi g<sup>|G|</sup> = e (da qui il teorema di Eulero).",
  [43, 44], 2, ["Lagrange"], formula="H ≤ G, G finito ⟹ |H| divide |G|")

V(S, "str-trap-lagrange", "trappola", "Lagrange non si inverte",
  "Se d divide |G| non è detto che esista un sottogruppo di ordine d: A<sub>4</sub> (12 elementi) non ne ha di ordine 6. Per i gruppi abeliani finiti invece esiste. "
  "Un sottoinsieme con d elementi e d | |G| va comunque verificato.",
  [43, 44], 2, ["Lagrange"])


def sottogruppi(G, mul, e):
    res = []
    for r in range(1, len(G) + 1):
        for sub in itertools.combinations(range(len(G)), r):
            Hs = [G[i] for i in sub]
            if e in Hs and all(mul(x_, y_) in Hs for x_ in Hs for y_ in Hs):
                res.append(Hs)
    return res


S3k = [key(p) for p in S3]
mulk = lambda x_, y_: key(pmul(dict(zip((1, 2, 3), x_)), dict(zip((1, 2, 3), y_))))
sg = sottogruppi(S3k, mulk, (1, 2, 3))
c4_ = comp([(1, 2, 3, 4)], 4)
check("sottogruppi S3", len(sg) == 6 and sorted(len(h) for h in sg) == [1, 2, 2, 2, 3, 6]
      and norm(disj(ppow(c4_, 2))) == [(1, 3), (2, 4)] and norm(disj(ppow(c4_, 3))) == [(1, 4, 3, 2)])
V(S, "str-sottogruppi-s3", "esempio", "Tutti i sottogruppi di S₃",
  "Ordine 1: {id}. Ordine 2: {id, (1 2)}, {id, (1 3)}, {id, (2 3)}. Ordine 3: A<sub>3</sub> = {id, (1 2 3), (1 3 2)}. Ordine 6: S<sub>3</sub>. In tutto 6. "
  "In S<sub>4</sub> c'è anche {id, (1 2 3 4), (1 3)(2 4), (1 4 3 2)}, di ordine 4: le potenze di un k-ciclo formano un sottogruppo con k elementi.",
  [44], 2, ["sottogruppi"])

check("generato", sorted({pow(3, k, 13) for k in range(12)}) == [1, 3, 9] and n_order(3, 13) == 3)
V(S, "str-generato", "definizione", "Sottogruppo generato e periodo di un elemento",
  "⟨g⟩ = {g<sup>k</sup> : k ∈ ℤ} è il più piccolo sottogruppo che contiene g; se g ha periodo p, ⟨g⟩ = {e, g, …, g<sup>p−1</sup>} ha p elementi. "
  "Un gruppo è <b>ciclico</b> se G = ⟨g⟩ per qualche g (un generatore). Il periodo di g divide |G| (se G è finito).",
  [54], 3, ["sottogruppi", "periodo"], formula="|⟨g⟩| = per(g)",
  esempio="⟨(1 2 3)⟩ = {id, (1 2 3), (1 3 2)}; ⟨[3]⟩ in ℤ<sub>13</sub><sup>×</sup> = {[1], [3], [9]}.")

per_add = lambda a_, N: next(m for m in range(1, N + 1) if (m * a_) % N == 0)
check("periodo additivo", per_add(35, 97) == 97 and per_add(4, 6) == 3 and all(per_add(a_, N) == N // gcd(a_, N) for N in range(2, 30) for a_ in range(1, N)))
V(S, "str-periodo-additivo", "formula", "Periodo in (ℤ_N, +)",
  "In notazione additiva il periodo di [a] è il minimo m &gt; 0 con m · [a] = [0]. [a] genera ℤ<sub>N</sub> ⟺ MCD(a, N) = 1.",
  [54], 2, ["periodo"], formula="per([a]) in (ℤ<sub>N</sub>, +) = N / MCD(a, N)",
  esempio="[35] in ℤ<sub>97</sub>: periodo 97 (in ℤ<sub>97</sub><sup>×</sup> invece 3). [4] in ℤ<sub>6</sub>: 6/2 = 3.")

pot2 = [pow(2, k, 11) for k in range(1, 11)]
gens = sorted(a_ for a_ in range(1, 11) if n_order(a_, 11) == 10)
check("generatori Z11x", pot2 == [2, 4, 8, 5, 10, 9, 7, 3, 6, 1] and gens == [2, 6, 7, 8] == sorted(pow(2, k, 11) for k in (1, 3, 7, 9)))
V(S, "str-generatori", "esempio", "Generatori di un gruppo ciclico",
  "Se G = ⟨g⟩ ha ordine n, i generatori sono le potenze g<sup>k</sup> con MCD(k, n) = 1: sono φ(n).",
  [54], 2, ["periodo"],
  esempio="ℤ<sub>11</sub><sup>×</sup>: le potenze di 2 sono 2, 4, 8, 5, 10, 9, 7, 3, 6, 1, quindi [2] genera e il gruppo è ciclico; i generatori sono 2<sup>1</sup>, 2<sup>3</sup>, 2<sup>7</sup>, 2<sup>9</sup>, cioè [2], [8], [7], [6].")

V(S, "str-omomorfismo", "definizione", "Omomorfismo",
  "A sinistra c'è l'operazione di G<sub>1</sub>, a destra quella di G<sub>2</sub> (possono essere diverse). <b>Sì</b>: k ↦ 3k su ℤ; la riduzione ℤ → ℤ<sub>N</sub>; e<sup>x</sup> da (ℝ, +) a (ℝ<sup>×</sup>, ·); "
  "log; il segno S<sub>n</sub> → {±1}; x ↦ x<sup>2</sup> su (ℝ<sup>×</sup>, ·); l'omomorfismo banale. <b>No</b>: k ↦ k<sup>2</sup> su (ℤ, +) (f(1 + 1) = 4 ≠ 2 = f(1) + f(1)); g ↦ g<sup>−1</sup> se G non è abeliano.",
  [45], 3, ["omomorfismi"], formula="f(x ∗<sub>1</sub> y) = f(x) ∗<sub>2</sub> f(y)")

V(S, "str-omo-proprieta", "teorema", "Proprietà degli omomorfismi",
  "f(e<sub>1</sub>) = e<sub>2</sub>; f(x<sup>−1</sup>) = f(x)<sup>−1</sup>; f(x<sup>n</sup>) = f(x)<sup>n</sup>; l'immagine di un sottogruppo e la controimmagine di un sottogruppo sono sottogruppi. "
  "Controllo rapido: se f(e<sub>1</sub>) ≠ e<sub>2</sub>, f non è un omomorfismo.",
  [45], 3, ["omomorfismi"])

ker30 = [a_ for a_ in range(30) if pow(2, a_, 7) == 1]
im30 = sorted({pow(2, a_, 7) for a_ in range(30)})
ker_z = [n_ for n_ in range(-40, 41) if (3 * n_) % 12 == 0 and (5 * n_) % 20 == 0]
check("nucleo immagine", ker30 == list(range(0, 30, 3)) and im30 == [1, 2, 4] and len(ker30) * len(im30) == 30
      and ker_z == [n_ for n_ in range(-40, 41) if n_ % 4 == 0] and len({((3 * n_) % 12, (5 * n_) % 20) for n_ in range(40)}) == 4
      and all(pow(2, (a_ + b_) % 30, 7) == pow(2, a_, 7) * pow(2, b_, 7) % 7 for a_ in range(30) for b_ in range(30)))
V(S, "str-nucleo", "teorema", "Nucleo e immagine",
  "ker f = {x ∈ G<sub>1</sub> : f(x) = e<sub>2</sub>} ≤ G<sub>1</sub>; Im f ≤ G<sub>2</sub>. f è iniettiva ⟺ ker f = {e<sub>1</sub>}. Se G<sub>1</sub> è finito, |G<sub>1</sub>| = |ker f| · |Im f|. "
  "Ogni controimmagine f<sup>−1</sup>(y) è vuota oppure un laterale di ker f.",
  [53], 3, ["omomorfismi"], formula="|G<sub>1</sub>| = |ker f| · |Im f|",
  esempio="f : ℤ<sub>30</sub> → ℤ<sub>7</sub><sup>×</sup>, [a] ↦ [2<sup>a</sup>]: ker f = {[0], [3], …, [27]} (10 elementi), Im f = {[1], [2], [4]}; 30 = 10 · 3. "
          "f : ℤ → ℤ<sub>12</sub> × ℤ<sub>20</sub>, n ↦ ([3n], [5n]): ker f = 4ℤ e Im f ha 4 elementi.")

check("ben definite", n_order(2, 11) == 10 and 20 % 10 == 0 and n_order(2, 7) == 3 and 30 % 3 == 0 and 6 % 3 == 0 and 6 % 3 == 0 and 3 % 6 != 0
      and [a_ for a_ in range(6) if a_ % 3 == 0] == [0, 3])
V(S, "str-omo-ben-definito", "trappola", "Omomorfismi da ℤ_m: prima la buona definizione",
  "[n]<sub>m</sub> ↦ g<sup>n</sup> è ben definita se e solo se il periodo di g divide m. [n]<sub>20</sub> ↦ [2]<sub>11</sub><sup>n</sup>: sì (periodo 10, 10 | 20), con nucleo {[0], [10]}; "
  "[a]<sub>30</sub> ↦ [2<sup>a</sup>]<sub>7</sub>: sì (periodo 3); ℤ<sub>6</sub> → ℤ<sub>3</sub>, [a] ↦ [a]: sì (3 | 6), nucleo {[0], [3]}; ℤ<sub>3</sub> → ℤ<sub>6</sub>, [a] ↦ [a]: no.",
  [45, 50], 3, ["omomorfismi", "ben definita"])

V(S, "str-isomorfismo", "definizione", "Isomorfismo",
  "Omomorfismo biiettivo. Gruppi isomorfi hanno la stessa struttura: stesso ordine, stessa commutatività, stessi periodi. Un gruppo ciclico di ordine n è isomorfo a ℤ<sub>n</sub> tramite [k] ↦ g<sup>k</sup>.",
  [53, 54], 2, ["omomorfismi"],
  esempio="ℤ<sub>3</sub> → ⟨[3]⟩ ⊆ ℤ<sub>13</sub><sup>×</sup>, [k] ↦ [3]<sup>k</sup>. ℤ<sub>6</sub> ≅ ℤ<sub>2</sub> × ℤ<sub>3</sub>. Il prodotto diretto ℤ<sub>5</sub><sup>×</sup> × ℤ<sub>5</sub> non è isomorfo alla versione con (ac, ad + b): uno è abeliano, l'altro no.")

check("periodo potenza", all(per_add(k, d) == d // gcd(d, k) for d in range(2, 30) for k in range(1, d)) and 10 // gcd(10, 4) == 5)
V(S, "str-periodo-potenza", "formula", "Periodo di una potenza",
  "Se x ha periodo d, x<sup>k</sup> ha periodo d / MCD(d, k). In un gruppo ciclico di ordine n i generatori sono le x<sup>k</sup> con MCD(n, k) = 1.",
  [54], 3, ["periodo"], formula="per(x<sup>k</sup>) = per(x) / MCD(per(x), k)",
  esempio="per(x) = 10: x<sup>4</sup> ha periodo 5; i generatori sono x, x<sup>3</sup>, x<sup>7</sup>, x<sup>9</sup>.")

V(S, "str-ciclici", "teorema", "Classificazione dei gruppi ciclici",
  "Un gruppo ciclico infinito è isomorfo a ℤ, uno con N elementi è isomorfo a ℤ<sub>N</sub> ([m] ↦ x<sup>m</sup>). Ogni ciclico è abeliano; ogni gruppo di ordine primo è ciclico.",
  [54], 3, ["ciclico", "omomorfismi"], formula="G = ⟨x⟩, |G| = N ⟹ G ≅ ℤ<sub>N</sub>",
  esempio="ℤ<sub>19</sub><sup>×</sup> ≅ ℤ<sub>18</sub> con [n] ↦ [2<sup>n</sup>].")

check("Z8x non ciclico", all((a * a) % 8 == 1 for a in (1, 3, 5, 7)))
V(S, "str-trap-non-ciclici", "trappola", "Abeliano non vuol dire ciclico",
  "Non sono ciclici: ℤ × ℤ, (ℝ, +), ℤ<sub>2</sub> × ℤ<sub>2</sub>, ℤ<sub>8</sub><sup>×</sup> (ogni elemento ha quadrato [1]), S<sub>n</sub> per n ≥ 3.",
  [54, 56], 2, ["ciclico"])

check("prodotto ciclico", all((max(lcm(N // gcd(a_, N), M // gcd(b_, M)) for a_ in range(N) for b_ in range(M)) == N * M) == (gcd(N, M) == 1)
                              for N in range(2, 9) for M in range(2, 9)))
V(S, "str-prodotto-ciclico", "teorema", "Quando un prodotto è ciclico",
  "ℤ<sub>N</sub> × ℤ<sub>M</sub> è ciclico ⟺ MCD(N, M) = 1, e allora è isomorfo a ℤ<sub>NM</sub> con [a] ↦ ([a], [a]). ℤ × ℤ e ℤ × ℤ<sub>N</sub> (N ≥ 2) non sono ciclici. "
  "Il periodo di una coppia è il mcm dei periodi.",
  [56], 3, ["ciclico", "periodo"], formula="per((a, b)) = mcm(per(a), per(b))",
  esempio="ℤ<sub>3</sub> × ℤ<sub>5</sub> ≅ ℤ<sub>15</sub>; ℤ<sub>2</sub> × ℤ<sub>6</sub> non è isomorfo a ℤ<sub>12</sub>.")

V(S, "str-omo-ciclico", "teorema", "Omomorfismi da un gruppo ciclico",
  "f : ⟨x⟩ → H è determinato da h = f(x): f(x<sup>k</sup>) = h<sup>k</sup>. Se per(x) = N, serve h<sup>N</sup> = e; se per(x) = ∞ ogni h va bene.",
  [54], 2, ["omomorfismi", "ciclico"],
  esempio="ℤ<sub>4</sub> → ℤ: solo quello nullo. ℤ<sub>4</sub> → ℤ<sub>6</sub>: [1] va in [0] o in [3].")

V(S, "str-centralizzatore", "esempio", "Dimostrare che è un sottogruppo: il centralizzatore",
  "G = {τ ∈ S<sub>n</sub> : τσ = στ} (esame del 18 gennaio 2024). i) id ∈ G. ii) Da τ<sub>2</sub>σ = στ<sub>2</sub> segue στ<sub>2</sub><sup>−1</sup> = τ<sub>2</sub><sup>−1</sup>σ, quindi "
  "(τ<sub>1</sub>τ<sub>2</sub><sup>−1</sup>)σ = τ<sub>1</sub>στ<sub>2</sub><sup>−1</sup> = σ(τ<sub>1</sub>τ<sub>2</sub><sup>−1</sup>). G contiene id, σ, σ<sup>2</sup>, …",
  [40], 2, ["sottogruppi", "tipo esame"])

check("Lagrange esempio", gcd(12, 5) == 1)
V(S, "str-lagrange-esempio", "esempio", "Lagrange in un problema d'esame",
  "τ = (1 2 3 4 5) e H = ⟨σ⟩ con per(σ) = 12 (esame del 10 settembre 2026): H ∩ ⟨τ⟩ ha ordine che divide sia 12 sia 5, quindi 1. "
  "Allora τ<sup>k</sup> ∈ H solo se τ<sup>k</sup> = id: il minimo k &gt; 0 è 5.",
  [43], 2, ["Lagrange", "tipo esame"])
