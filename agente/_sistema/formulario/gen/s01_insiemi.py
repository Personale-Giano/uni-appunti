from comune import *
from itertools import chain, combinations
import sympy as sp


def parti(s):
    s = list(s)
    return {frozenset(c) for c in chain.from_iterable(combinations(s, r) for r in range(len(s) + 1))}


# ===================== 1. INSIEMI =====================
S = sezione("insiemi", "Insiemi", "∈", [1, 2, 33, 46])

V(S, "ins-appartenenza", "definizione", "Appartenenza ∈ e inclusione ⊆",
  "<b>x ∈ A</b>: x è un <i>elemento</i> di A. <b>S ⊆ A</b>: ogni elemento di S sta in A (S è un <i>sottoinsieme</i>). "
  "Sono due livelli diversi: se B = {A, 3}, allora A ∈ B, ma gli elementi di A non sono elementi di B, quindi in generale A ⊄ B.<br>"
  "«A non è sottoinsieme di B» si scrive: ∃ x ∈ A con x ∉ B.",
  [1, 33], 3, ["∈", "⊆", "quiz"],
  formula="S ⊆ T ⟺ ∀ x (x ∈ S ⟹ x ∈ T)",
  esempio="A = {a, b}: a ∈ A e {a} ⊆ A sono vere; {a} ∈ A è falsa; scrivere a ⊆ A è un errore di notazione.")

A = set("behkmpqsux")
check("quiz {h,s} non elemento", frozenset("hs") not in A and set("hs") <= A and not set("esy") <= A and set("kqu") <= A)
V(S, "ins-trap-graffe", "trappola", "Un insieme non è un elemento",
  "Con A = {b, e, h, k, m, p, q, s, u, x} (quiz del 13 gennaio 2026): <b>{h, s} ∈ A è falsa</b>, perché gli elementi di A sono lettere, "
  "non insiemi di lettere; è vera {h, s} ⊆ A. Anche {e, s, y} ⊆ A è falsa, perché y ∉ A. Prima di rispondere: a sinistra c'è un elemento o un insieme?",
  [1, 33], 3, ["∈", "⊆", "quiz"])

V(S, "ins-vuoto", "trappola", "∅ e {∅} sono diversi",
  "∅ non ha elementi (|∅| = 0); {∅} ha <b>un</b> elemento, l'insieme vuoto. ∅ ⊆ A vale per ogni A; ∅ ∈ A solo se ∅ compare tra gli elementi di A.",
  [1], 2, ["vuoto"],
  esempio="A = {1, ∅}: ∅ ∈ A e ∅ ⊆ A sono entrambe vere; per A = {1} vale solo ∅ ⊆ A.")

V(S, "ins-trap-sottoinsieme", "trappola", "Nei testi d'esame ⊂ vuol dire ⊆",
  "Nel libro e nei quiz ⊂ è l'inclusione in senso lato: «A ⊂ A» e «∅ ⊂ A» sono vere. Il sottoinsieme <i>proprio</i> si dice a parole: S ⊆ A con S ≠ A.",
  [1], 2, ["⊆", "notazione"])

V(S, "ins-doppia-inclusione", "teorema", "Uguaglianza e doppia inclusione",
  "Due insiemi sono uguali se hanno gli stessi elementi (ordine e ripetizioni non contano: {1, 2} = {2, 1, 1}). "
  "Per dimostrare A = B: si prende x ∈ A e si deduce x ∈ B, poi si prende y ∈ B e si deduce y ∈ A. I diagrammi di Venn danno l'idea, non sono una dimostrazione.",
  [1], 1, ["dimostrazioni"], formula="A = B ⟺ A ⊆ B ∧ B ⊆ A")

An = [(-sp.Rational(1, n), sp.Rational(1, n)) for n in range(1, 50)]
check("famiglia (-1/n,1/n)", max(b for a, b in An) == 1 and min(b for a, b in An) > 0)
V(S, "ins-operazioni", "definizione", "Intersezione, unione, differenza",
  tab(["Operazione", "Definizione"], [["A ∩ B", "{x | x ∈ A ∧ x ∈ B}"], ["A ∪ B", "{x | x ∈ A ∨ x ∈ B}"], ["A ∖ B", "{x ∈ A | x ∉ B}"]])
  + "A e B sono <b>disgiunti</b> se A ∩ B = ∅. Per una famiglia {A<sub>i</sub>}: ⋃ A<sub>i</sub> = chi sta in almeno un A<sub>i</sub>; ⋂ A<sub>i</sub> = chi sta in tutti.",
  [1, 2], 2, ["operazioni"],
  esempio="{1, 2, 3} ∩ {2, 3, 4} = {2, 3}; {1, 2} ∪ {2, 3} = {1, 2, 3}. Con A<sub>n</sub> = (−1/n, 1/n), n ≥ 1: ⋃ A<sub>n</sub> = (−1, 1), ⋂ A<sub>n</sub> = {0}.")

V(S, "ins-proprieta", "formula", "Proprietà di ∩ e ∪",
  "Commutative e associative. Ciascuna <b>distribuisce rispetto all'altra</b> (con i numeri solo · distribuisce su +):"
  "<ul><li>(X ∪ Y) ∩ Z = (X ∩ Z) ∪ (Y ∩ Z)</li><li>(X ∩ Y) ∪ Z = (X ∪ Z) ∩ (Y ∪ Z)</li></ul>Si dimostrano con la doppia inclusione o con la logica (∧, ∨).",
  [1], 1, ["operazioni"])

check("differenza", {1, 2} - {2, 3} == {1} and {2, 3} - {1, 2} == {3})
V(S, "ins-trap-differenza", "trappola", "La differenza non è commutativa",
  "A = {1, 2}, B = {2, 3}: A ∖ B = {1}, ma B ∖ A = {3}. A ∖ B si calcola per insiemi qualunque; il complementare richiede invece S ⊆ A.",
  [2], 2, ["operazioni"])

V(S, "ins-complementare", "definizione", "Complementare",
  "Se S ⊆ A, il complementare di S in A è 𝒞<sub>A</sub>(S) = A ∖ S. Valgono 𝒞<sub>A</sub>(∅) = A, 𝒞<sub>A</sub>(A) = ∅, 𝒞<sub>A</sub>(𝒞<sub>A</sub>(S)) = S, "
  "S ∩ 𝒞<sub>A</sub>(S) = ∅ e S ∪ 𝒞<sub>A</sub>(S) = A. (Il libro scrive 𝒞<sub>X</sub>(A), con X l'universo.)",
  [2], 1, ["complementare"])

U = set(range(1, 7)); s1, t1 = {1, 2}, {2, 3}
check("De Morgan esempio", U - (s1 | t1) == {4, 5, 6} == (U - s1) & (U - t1) and U - (s1 & t1) == (U - s1) | (U - t1))
V(S, "ins-demorgan", "teorema", "Leggi di De Morgan",
  "Il complementare scambia ∪ e ∩. Valgono anche per famiglie e, con la differenza, per insiemi qualunque: "
  "X ∖ (S ∪ T) = (X ∖ S) ∩ (X ∖ T), X ∖ (S ∩ T) = (X ∖ S) ∪ (X ∖ T).",
  [2], 1, ["complementare"],
  formula="𝒞<sub>A</sub>(S ∪ T) = 𝒞<sub>A</sub>(S) ∩ 𝒞<sub>A</sub>(T)<br>𝒞<sub>A</sub>(S ∩ T) = 𝒞<sub>A</sub>(S) ∪ 𝒞<sub>A</sub>(T)",
  esempio="A = {1, …, 6}, S = {1, 2}, T = {2, 3}: 𝒞<sub>A</sub>(S ∪ T) = {4, 5, 6} = {3, 4, 5, 6} ∩ {1, 4, 5, 6}.")

P0 = parti([]); P1 = parti([frozenset()])
check("parti", len(parti("ab")) == 4 and len(P0) == 1 and len(P1) == 2 and all(len(parti(range(n))) == 2 ** n for n in range(6)))
V(S, "ins-parti", "definizione", "Insieme delle parti",
  "𝒫(A) = {S | S ⊆ A}: i suoi <b>elementi</b> sono i sottoinsiemi di A, sempre compresi ∅ e A (quindi ∅ ∈ 𝒫(A) e A ∈ 𝒫(A)). "
  "Se |A| = n, |𝒫(A)| = 2<sup>n</sup>: ogni elemento o c'è o non c'è.",
  [2, 3], 2, ["insieme delle parti"],
  formula="|𝒫(A)| = 2<sup>|A|</sup>",
  esempio="𝒫({a, b}) = {∅, {a}, {b}, {a, b}}: 4 elementi. 𝒫(∅) = {∅} ha 1 elemento; 𝒫(𝒫(∅)) = {∅, {∅}} ne ha 2.")

a_, b_ = {1, 3}, {2, 5}
check("P(A)∩P(B)={∅}", parti(a_) & parti(b_) == {frozenset()})
check("P(A)∪P(B) sottoinsieme proprio", (parti(a_) | parti(b_)) < parti(a_ | b_) and frozenset({1, 2}) not in (parti(a_) | parti(b_)))
check("P(A)∩P(B)=P(A∩B)", parti({1, 2, 3}) & parti({2, 3, 4}) == parti({2, 3}))
V(S, "ins-trap-parti", "trappola", "𝒫(A) ∩ 𝒫(B) non è mai vuoto",
  "Vale 𝒫(A) ∩ 𝒫(B) = 𝒫(A ∩ B), che contiene sempre ∅. Se A ∩ B = ∅ l'intersezione è <b>{∅}</b> (un elemento), non ∅: errore presente negli appunti dei tutor. "
  "Per l'unione vale solo 𝒫(A) ∪ 𝒫(B) ⊆ 𝒫(A ∪ B), con l'uguale solo se A ⊆ B o B ⊆ A.",
  [2, 33], 2, ["insieme delle parti", "tutor"],
  esempio="A = {1, 3}, B = {2, 5}: 𝒫(A) ∩ 𝒫(B) = {∅}; {1, 2} ∈ 𝒫(A ∪ B) ma {1, 2} ∉ 𝒫(A) ∪ 𝒫(B).")

check("prodotto cartesiano", len(list(itertools.product([1, 2], "ab"))) == 4)
V(S, "ins-cartesiano", "definizione", "Prodotto cartesiano",
  "A × B = {(a, b) | a ∈ A, b ∈ B}: coppie <b>ordinate</b>, (a, b) ≠ (b, a) se a ≠ b. Non è l'unione: crea oggetti nuovi. ∅ × B = A × ∅ = ∅. Con n insiemi si hanno le n-uple.",
  [1, 10], 2, ["prodotto cartesiano"],
  formula="|A × B| = |A| · |B|",
  esempio="{1, 2} × {a, b} = {(1, a), (1, b), (2, a), (2, b)}: 2 · 2 = 4 coppie.")

R_, S_ = [2, 5, 6, 9], list("dgnz")
RS = set(itertools.product(R_, S_))
check("quiz R×S", ("g", 6) not in RS and ("d", "z") not in RS and (2, "d") in RS and (3, "n") not in RS)
V(S, "ins-trap-cartesiano", "trappola", "Ordine e lunghezza delle coppie",
  "R = {2, 5, 6, 9}, S = {d, g, n, z} (quiz del 13 gennaio 2026): (g, 6) ∉ R × S, perché la prima componente deve stare in R; "
  "la terna (5, 6, g) non sta in R × S (non è una coppia); (2, d) ∈ R × S. In generale A × B ≠ B × A.",
  [1], 2, ["prodotto cartesiano", "quiz"])

A1, B1, C1 = {1, 2}, {1, 3}, {1}
check("controesempi semplificazione", A1 & C1 == B1 & C1 and A1 != B1 and ({1} | {1, 2}) == ({2} | {1, 2})
      and (A1 | B1) & C1 != A1 | (B1 & C1))
V(S, "ins-trap-semplificare", "trappola", "Un insieme non si «semplifica»",
  "A ∩ C = B ∩ C <b>non</b> implica A = B: A = {1, 2}, B = {1, 3}, C = {1}. Neanche A ∪ C = B ∪ C da sola basta (A = {1}, B = {2}, C = {1, 2}). "
  "Con <b>entrambe</b> le uguaglianze invece A = B. Anche (A ∪ B) ∩ C = A ∪ (B ∩ C) è falsa in generale (vale solo ⊆).",
  [33], 1, ["operazioni", "vero/falso"])

E = frozenset()
A2 = {1, frozenset({2}), E}
check("vf A={1,{2},∅}", 1 in A2 and {1} <= A2 and frozenset({1}) not in A2 and frozenset({2}) in A2
      and not {2} <= A2 and E in A2 and set() <= A2 and {E} <= A2 and len(A2) == 3)
V(S, "ins-esempio-vf", "esempio", "Vero o falso con elementi che sono insiemi",
  "A = {1, {2}, ∅}, |A| = 3."
  + tab(["Affermazione", "", "Perché"], [
      ["1 ∈ A", "V", "1 è un elemento"], ["{1} ⊆ A", "V", "il suo unico elemento sta in A"], ["{1} ∈ A", "F", "{1} non è tra gli elementi"],
      ["{2} ∈ A", "V", "{2} è un elemento"], ["{2} ⊆ A", "F", "2 ∉ A"], ["∅ ∈ A", "V", "∅ è scritto tra gli elementi"],
      ["∅ ⊆ A", "V", "sempre"], ["{∅} ⊆ A", "V", "perché ∅ ∈ A"]]),
  [1, 33], 3, ["∈", "⊆", "quiz"])

# ===================== 2. INDUZIONE =====================
S = sezione("induzione", "Induzione", "ℕ", [3, 23, 28])

V(S, "ind-peano", "definizione", "I naturali e il principio del minimo",
  "ℕ = {0, 1, 2, …} (assiomi di Peano: lo 0, il successore e il quinto assioma, che dà l'induzione). "
  "Ogni sottoinsieme non vuoto di ℕ ha un minimo: lo usano le dimostrazioni con il «minimo controesempio» (teorema fondamentale dell'aritmetica, sottogruppi di ℤ).",
  [3, 28, 41], 0, ["mai uscita all'esame"])

V(S, "ind-principio", "teorema", "Principio di induzione",
  "Se vale la <b>base</b> P(n<sub>0</sub>) e il <b>passo</b>: per ogni n ≥ n<sub>0</sub>, P(n) ⟹ P(n + 1) (si assume P(n), l'ipotesi induttiva, e si dimostra P(n + 1)), "
  "allora P(n) vale per ogni n ≥ n<sub>0</sub>. È l'effetto domino.",
  [3], 0, ["mai uscita all'esame"],
  formula="P(n<sub>0</sub>) ∧ ∀ n ≥ n<sub>0</sub> (P(n) ⟹ P(n + 1)) ⟹ ∀ n ≥ n<sub>0</sub> P(n)")

V(S, "ind-forte", "teorema", "Induzione forte",
  "Nel passo si può assumere P(m) vera per <b>tutti</b> gli m con n<sub>0</sub> ≤ m &lt; n. Serve quando da n si scende a numeri più piccoli non adiacenti: "
  "divisione euclidea (da a ad a − b), esistenza della fattorizzazione in primi (n = a · b con a, b &lt; n). Equivale al «minimo controesempio».",
  [23, 28], 0)

check("2^n>n^2 da 5", [n for n in range(0, 30) if not 2 ** n > n * n] == [2, 3, 4])
V(S, "ind-trap-base", "trappola", "La base va controllata, e scelta bene",
  "Il passo da solo non prova niente. 2<sup>n</sup> &gt; n<sup>2</sup> è falsa per n = 2, 3, 4 (4 = 4, 8 &lt; 9, 16 = 16) e vera da n = 5 (32 &gt; 25): la base è n<sub>0</sub> = 5. "
  "Un esempio numerico non è una dimostrazione.",
  [3], 0)

V(S, "ind-trap-ipotesi", "trappola", "Usare davvero l'ipotesi induttiva",
  "Nel passo si parte dal membro sinistro di P(n + 1) e si fa comparire P(n): per una somma si separa l'ultimo addendo, per una disuguaglianza si moltiplica o si somma. "
  "Se l'ipotesi non viene usata, la dimostrazione è sospetta. Alla fine si scrive che cosa si è ottenuto: la formula con n + 1 al posto di n.",
  [3], 0)

n = sp.symbols("n")
check("somma quadrati", sp.simplify(sp.summation(sp.Symbol("k") ** 2, (sp.Symbol("k"), 1, n)) - n * (n + 1) * (2 * n + 1) / 6) == 0
      and sp.expand(n * (2 * n + 1) + 6 * (n + 1) - (n + 2) * (2 * n + 3)) == 0)
V(S, "ind-somma-quadrati", "esempio", "Somma dei quadrati",
  "Base n = 1: 1 = 1 · 2 · 3/6. Passo: si somma (n + 1)<sup>2</sup> ai due membri e si raccoglie (n + 1)/6: n(2n + 1) + 6(n + 1) = 2n<sup>2</sup> + 7n + 6 = (n + 2)(2n + 3), "
  "che è la formula con n + 1 al posto di n.",
  [3], 0, formula="1<sup>2</sup> + 2<sup>2</sup> + … + n<sup>2</sup> = n(n + 1)(2n + 1)/6")

check("n^2>2n+1 da 3", all(k * k > 2 * k + 1 for k in range(3, 200)) and not 2 * 2 > 5)
V(S, "ind-disuguaglianze", "esempio", "Disuguaglianze per induzione",
  "<b>n<sup>2</sup> &gt; 2n + 1 per n ≥ 3</b>: base 9 &gt; 7; passo (n + 1)<sup>2</sup> = n<sup>2</sup> + 2n + 1 &gt; (2n + 1) + (2n + 1) ≥ 2(n + 1) + 1.<br>"
  "<b>2<sup>n</sup> &gt; n<sup>2</sup> per n ≥ 5</b>: base 32 &gt; 25; passo 2<sup>n+1</sup> = 2 · 2<sup>n</sup> &gt; 2n<sup>2</sup> = n<sup>2</sup> + n<sup>2</sup> &gt; n<sup>2</sup> + 2n + 1 = (n + 1)<sup>2</sup>, usando la prima.",
  [3], 0)

V(S, "ind-parti", "esempio", "|𝒫(A)| = 2ⁿ per induzione",
  "Base: 𝒫(∅) = {∅}, 1 = 2<sup>0</sup>. Passo: con |A| = n + 1 si fissa un elemento a; i sottoinsiemi che non contengono a sono 2<sup>n</sup> (ipotesi induttiva), "
  "quelli che lo contengono sono altrettanti (T ↦ T ∪ {a}): 2<sup>n</sup> + 2<sup>n</sup> = 2<sup>n+1</sup>.",
  [3], 0)
