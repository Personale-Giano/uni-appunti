from comune import *
import sympy as sp

# ===================== 3. RELAZIONI =====================
S = sezione("relazioni", "Relazioni, equivalenze, partizioni", "∼", [4, 5, 6, 33, 34])

V(S, "rel-def", "definizione", "Relazione binaria",
  "Una relazione su S è un sottoinsieme R ⊆ S × S; si scrive x R y se (x, y) ∈ R. Si disegna come grafo di frecce x → y.",
  [5, 34], 0, esempio="Su A = {−1, 0, 1}, A × A ha 3 · 3 = 9 coppie: una relazione è una qualunque scelta di alcune di esse.")

V(S, "rel-proprieta", "tabella", "Le quattro proprietà",
  tab(["Proprietà", "Definizione", "Sul grafo"], [
      ["Riflessiva", "∀ x: x R x", "ogni x ha l'anello (x, x)"],
      ["Simmetrica", "x R y ⟹ y R x", "ogni freccia ha quella di ritorno"],
      ["Antisimmetrica", "x R y ∧ y R x ⟹ x = y", "mai due frecce opposte tra elementi diversi"],
      ["Transitiva", "x R y ∧ y R z ⟹ x R z", "ogni catena di due frecce si chiude"]])
  + "≤ è riflessiva, antisimmetrica e transitiva (relazione d'ordine); ⊥ tra rette è simmetrica ma non transitiva.",
  [5], 0)

V(S, "rel-equivalenza", "definizione", "Relazione di equivalenza",
  "Riflessiva + simmetrica + transitiva. Esempi: =, parallelismo, «stessa parità», congruenza modulo N. Controesempi: ≤ e la divisibilità (non simmetriche).",
  [5], 1)

V(S, "rel-classi", "teorema", "Classi di equivalenza e quoziente",
  "[x] = {y ∈ S | x R y}; x è un <i>rappresentante</i>. Le classi sono non vuote (x ∈ [x]) e due classi sono <b>uguali o disgiunte</b>: "
  "formano una partizione di S. L'insieme delle classi è il <b>quoziente</b> S/R ⊆ 𝒫(S).",
  [5], 1, formula="[x] ∩ [y] = ∅ oppure [x] = [y]")

V(S, "rel-partizione", "definizione", "Ricoprimento e partizione",
  "Una famiglia {A<sub>i</sub>} di sottoinsiemi di S è un <b>ricoprimento</b> se ⋃ A<sub>i</sub> = S; è una <b>partizione</b> se in più i blocchi sono <b>non vuoti</b> "
  "e <b>a due a due disgiunti</b>. Partizioni di S e relazioni di equivalenza su S si corrispondono: x R y ⟺ x e y stanno nello stesso blocco.",
  [4, 5], 1,
  esempio="Pari e dispari: partizione di ℕ. Gli intervalli [n, n + 1), n ∈ ℤ: partizione di ℝ; i [n, n + 1] solo un ricoprimento (n + 1 sta in due blocchi).")


def tipo_famiglia(X, fam):
    cop = set().union(*fam) == X
    part = cop and all(fam) and all(not (a & b) for i, a in enumerate(fam) for b in fam[i + 1:])
    return cop, part


X8 = set(range(1, 9))
check("ricoprimento non partizione", tipo_famiglia(X8, [{1, 2, 3}, {3, 4, 5}, {6, 7, 8}]) == (True, False)
      and tipo_famiglia(X8, [{1, 2}, {3, 4}, {5, 6}])[0] is False and tipo_famiglia({1, 2, 3, 4}, [{1, 2}, {3, 4}, set()]) == (True, False))
V(S, "rel-trap-partizione", "trappola", "Il blocco vuoto e i blocchi sovrapposti",
  "{{1, 2}, {3, 4}, ∅} non è una partizione di {1, 2, 3, 4}: c'è il blocco vuoto. {1, 2, 3}, {3, 4, 5}, {6, 7, 8} ricopre {1, …, 8} ma non è una partizione (3 sta in due blocchi). "
  "{1, 2}, {3, 4}, {5, 6} non è nemmeno un ricoprimento (mancano 7 e 8).",
  [4, 33], 1)

V(S, "rel-trap-quoziente", "trappola", "|S/R| conta i blocchi",
  "Il quoziente di ℕ per «stessa parità» ha 2 elementi, anche se ogni blocco è infinito. ℤ<sub>N</sub> ha N elementi, ciascuno un insieme infinito di interi.",
  [4, 30], 1)

V(S, "rel-trap-insieme", "trappola", "La proprietà dipende dall'insieme",
  "La divisibilità su ℕ è antisimmetrica, su ℤ no: 1 | −1 e −1 | 1, ma 1 ≠ −1. Per «non vale» basta un controesempio concreto; "
  "per «vale» serve una dimostrazione con x, y, z generici (un caso numerico non basta).",
  [5, 34], 1)

A3 = [-1, 0, 1]
R3 = {(-1, 1), (1, 0), (-1, -1), (1, 1), (0, 0)}
check("relazione su {-1,0,1}", all((x, x) in R3 for x in A3) and (1, -1) not in R3
      and [(x, z) for (x, y) in R3 for (y2, z) in R3 if y == y2 and (x, z) not in R3] == [(-1, 0)])
V(S, "rel-trap-transitiva", "trappola", "Controllare tutte le catene",
  "A = {−1, 0, 1}, R = {(−1, 1), (1, 0), (−1, −1), (1, 1), (0, 0)}: riflessiva sì; simmetrica no ((−1, 1) senza (1, −1)); "
  "transitiva no: (−1, 1), (1, 0) ∈ R ma (−1, 0) ∉ R. Le catene con una coppia (x, x) si chiudono da sole: si guardano le altre.",
  [34], 1)

Z = range(-20, 21)
check("a+b dispari", not any((a + a) % 2 for a in Z) and (1 + 2) % 2 and (2 + 3) % 2 and not (1 + 3) % 2)
check("5|2x+3y equiv x≡y mod 5", all(((2 * x + 3 * y) % 5 == 0) == ((x - y) % 5 == 0) for x in Z for y in Z))
V(S, "rel-esempi", "esempio", "Due relazioni svolte",
  "<ul><li>a R b ⟺ a + b dispari, su ℤ: non riflessiva (a + a è pari), simmetrica, non transitiva (1 R 2, 2 R 3, ma 1 + 3 è pari).</li>"
  "<li>x R y ⟺ 5 | 2x + 3y: è di equivalenza (2x + 3x = 5x; 2y + 3x = 5(x + y) − (2x + 3y); sommando le due ipotesi 2x + 5y + 3z) e coincide con x ≡ y (mod 5).</li></ul>",
  [34], 1)

check("partizioni di {1,2,3}", sp.bell(3) == 5)
V(S, "rel-partizioni-3", "esempio", "Le partizioni di {1, 2, 3}",
  "Sono 5: {{1, 2, 3}}; {{1}, {2, 3}}, {{2}, {1, 3}}, {{3}, {1, 2}}; {{1}, {2}, {3}}. Corrispondono alle 5 relazioni di equivalenza su {1, 2, 3}. "
  "Non si aggiunge ∅ e non si conta due volte la stessa famiglia scritta in un altro ordine.",
  [33], 1)

V(S, "rel-ben-definita", "definizione", "Funzioni sul quoziente: ben definite",
  "Una regola f([x]) = g(x) data con un rappresentante è <b>ben definita</b> se x ∼ y ⟹ g(x) = g(y): il risultato non deve dipendere dal rappresentante. "
  "Per dire sì serve una dimostrazione con rappresentanti generici; per dire no basta un controesempio. È il controllo da fare per le operazioni di ℤ<sub>N</sub> e per le funzioni tra classi resto.",
  [6, 31, 50], 2)

# ===================== 4. FUNZIONI =====================
S = sezione("funzioni", "Funzioni", "↦", [5, 6, 7, 8, 9, 34, 48])

V(S, "fun-def", "definizione", "Funzione",
  "f : A → B è una terna (dominio A, codominio B, grafico Γ ⊆ A × B) in cui ogni a ∈ A ha <b>una e una sola</b> immagine. "
  "Due funzioni sono uguali solo con stesso dominio, stesso codominio e stessa legge.",
  [5, 6], 2)

V(S, "fun-immagine", "definizione", "Immagine e controimmagine",
  "f(S) = {f(s) | s ∈ S} ⊆ B; Im f = f(A). La <b>controimmagine</b> f<sup>−1</sup>(T) = {a ∈ A | f(a) ∈ T} ⊆ A esiste per <b>ogni</b> funzione ed è un insieme, anche vuoto; "
  "f<sup>−1</sup>({b}) è la fibra di b.",
  [7], 2, esempio="f(x) = x<sup>2</sup> su ℝ: f<sup>−1</sup>({4}) = {−2, 2}; f<sup>−1</sup>({−1}) = ∅; f<sup>−1</sup>([−1, 4]) = [−2, 2].")

f7 = lambda k: k * k - 3 * k + 5
rng = range(-1000, 1001)
check("controimmagini polinomio", [k for k in rng if f7(k) == 5] == [0, 3] and not [k for k in rng if f7(k) in (0, 7)])
V(S, "fun-trap-controimmagine", "trappola", "f⁻¹(T) non vuol dire che f sia invertibile",
  "La controimmagine si calcola sempre; la funzione inversa f<sup>−1</sup> : B → A esiste solo se f è biettiva. Si scrive f<sup>−1</sup>({0}) = ∅, non «non esiste». "
  "Con dominio ℤ le soluzioni devono essere intere.",
  [7, 34], 2,
  esempio="f : ℤ → ℤ, f(n) = n<sup>2</sup> − 3n + 5: f<sup>−1</sup>({5}) = {0, 3}; f<sup>−1</sup>({0}) = ∅ (Δ = −11); f<sup>−1</sup>({7}) = ∅ (le soluzioni (3 ± √17)/2 non sono intere).")

V(S, "fun-iniettiva-suriettiva", "definizione", "Iniettiva, suriettiva, biettiva",
  tab(["", "Definizione", "Con le fibre"], [
      ["Iniettiva", "a<sub>1</sub> ≠ a<sub>2</sub> ⟹ f(a<sub>1</sub>) ≠ f(a<sub>2</sub>)", "|f<sup>−1</sup>({b})| ≤ 1 per ogni b"],
      ["Suriettiva", "f(A) = B", "|f<sup>−1</sup>({b})| ≥ 1 per ogni b"],
      ["Biettiva", "iniettiva e suriettiva", "|f<sup>−1</sup>({b})| = 1 per ogni b"]])
  + "Le due proprietà sono indipendenti.",
  [7], 2)

V(S, "fun-come-si-verifica", "metodo", "Come si decide in pratica",
  "<ul><li><b>Iniettiva, sì</b>: da f(x) = f(y) si deduce x = y.</li><li><b>Suriettiva, sì</b>: dato y nel codominio, si risolve f(x) = y e si controlla che x stia nel dominio.</li>"
  "<li><b>No</b>: basta un controesempio, cioè due elementi diversi con la stessa immagine, oppure un elemento del codominio mai raggiunto.</li></ul>",
  [8, 48], 2)

check("2n+1 su Z non suriettiva", all((2 * k + 1) % 2 == 1 for k in rng))
V(S, "fun-trap-dominio", "trappola", "Stessa formula, funzione diversa",
  "Prima di rispondere leggere dominio e codominio. 2n + 1 è biettiva da ℝ in ℝ, ma da ℤ in ℤ non è suriettiva (dà solo dispari: 2n + 1 = 2 non ha soluzione intera). "
  "x<sup>2</sup> : ℝ → ℝ non è né iniettiva né suriettiva; x<sup>2</sup> : [0, +∞) → [0, +∞) è biettiva.",
  [6, 8], 2)

fm = lambda m, k: m * m - k
check("m^2-n", fm(1, 0) == fm(-1, 0) and all(fm(0, -a) == a for a in rng))
V(S, "fun-esempi", "tabella", "Funzioni da sapere",
  tab(["Funzione", "Iniettiva", "Suriettiva"], [
      ["id<sub>A</sub>", "sì", "sì"],
      ["ax + b su ℝ, a ≠ 0", "sì", "sì (inversa (y − b)/a)"],
      ["proiezione A × B → A, (a, b) ↦ a", "no se |B| ≥ 2", "sì se B ≠ ∅"],
      ["x<sup>2</sup> : ℝ → ℝ", "no: f(−1) = f(1)", "no: −1 non è raggiunto"],
      ["3n : ℤ → ℤ", "sì", "no: immagine 3ℤ"],
      ["(m, n) ↦ m<sup>2</sup> − n, ℤ × ℤ → ℤ", "no: f(1, 0) = f(−1, 0)", "sì: f(0, −a) = a"]]),
  [8, 34, 48], 2)

V(S, "fun-composizione", "definizione", "Composizione",
  "Se f : A → B e g : B → C (codominio di f = dominio di g), g ∘ f : A → C. Si applica <b>prima f</b>, la funzione scritta a destra. "
  "È associativa, non commutativa.",
  [7, 9], 3, ["composizione", "quiz"], formula="(g ∘ f)(a) = g(f(a))")


def definita(catena, tipi):
    """catena: lista di nomi letta come composizione (l'ultimo si applica per primo)."""
    cur = tipi[catena[-1]][1]
    for nome in reversed(catena[:-1]):
        if tipi[nome][0] != cur:
            return False
        cur = tipi[nome][1]
    return True


T = {"f": ("A", "B"), "g": ("B", "C"), "h": ("C", "A"), "k": ("B", "A")}
check("quiz composizioni", not definita(list("fhfh"), T) and definita(list("hgfh"), T) and definita(list("kfkf"), T)
      and definita(list("hgfk"), T) and definita(list("kfhg"), T))
V(S, "fun-trap-composizione-definita", "trappola", "Quando una composizione è definita",
  "Si legge da destra e si controlla ogni passaggio: il codominio di una funzione deve <b>coincidere</b> con il dominio della successiva (non basta l'inclusione). "
  "Con f : A → B, g : B → C, h : C → A: f ∘ h ∘ f ∘ h non è definita (h porta in A, f porta in B, e il secondo h vorrebbe un elemento di C). "
  "Con h : ℤ → ℕ e g : ℤ → ℤ, g ∘ h non è definita, anche se ℕ ⊆ ℤ.",
  [9, 48], 3, ["composizione", "quiz"])

x, a, b = sp.symbols("x a b")
sol1 = sp.solve(sp.Poly(a * (2 * x - 3) + b - (6 * x - 5), x).coeffs(), [a, b])
sol2 = sp.solve(sp.Poly(2 * (a * x + b) - 3 - (6 * x - 5), x).coeffs(), [a, b])
check("g da g∘f", sol1 == {a: 3, b: 4} and sol2 == {a: 3, b: -1})
V(S, "fun-trap-ordine", "trappola", "g ∘ f e f ∘ g sono diverse",
  "f(x) = 2x − 3, (g ∘ f)(x) = 6x − 5, g(x) = ax + b: da g(f(x)) = 2ax − 3a + b si ottiene <b>g(x) = 3x + 4</b>. "
  "Imponendo invece f(g(x)) = 6x − 5 si troverebbe g(x) = 3x − 1, che risolve f ∘ g, non g ∘ f.",
  [9, 34], 2, ["composizione"])

V(S, "fun-composta-proprieta", "teorema", "Composizione, iniettività e suriettività",
  "<ul><li>f, g iniettive ⟹ g ∘ f iniettiva; f, g suriettive ⟹ g ∘ f suriettiva.</li>"
  "<li>g ∘ f iniettiva ⟹ <b>f</b> iniettiva (la prima applicata).</li><li>g ∘ f suriettiva ⟹ <b>g</b> suriettiva (l'ultima applicata).</li></ul>",
  [9], 2, ["composizione"])

V(S, "fun-trap-composta", "trappola", "Da g ∘ f biettiva non segue di più",
  "Se g ∘ f è biettiva si sa solo che f è iniettiva e g è suriettiva. Controesempio: f : {0} → {0, 1}, f(0) = 0, e g : {0, 1} → {0} costante: "
  "g ∘ f = id, ma f non è suriettiva e g non è iniettiva.",
  [9], 2, ["composizione"])

V(S, "fun-inversa", "teorema", "Funzione inversa",
  "f : A → B è <b>invertibile</b> (esiste g con g ∘ f = id<sub>A</sub> e f ∘ g = id<sub>B</sub>) se e solo se è <b>biettiva</b>; l'inversa è unica e si scrive f<sup>−1</sup>. "
  "Per la composta l'ordine si rovescia.",
  [7, 9], 2, formula="(g ∘ f)<sup>−1</sup> = f<sup>−1</sup> ∘ g<sup>−1</sup>,  (f<sup>−1</sup>)<sup>−1</sup> = f")

y = sp.symbols("y", nonnegative=True)
check("inversa x^2+2", sp.simplify(sp.sqrt(y ** 2 + 2 - 2) - y) == 0)
V(S, "fun-rendere-biettiva", "metodo", "Rendere biettiva una funzione",
  "1) Si riduce il codominio all'immagine (calcolata, non indovinata): diventa suriettiva. 2) Si restringe il dominio in modo coerente finché è iniettiva. "
  "Ogni passo dà una funzione diversa.",
  [8, 34], 1,
  esempio="x<sup>2</sup> + 2 : ℝ → ℝ diventa [0, +∞) → [2, +∞), biettiva, con inversa y ↦ √(y − 2). 3n : ℤ → ℤ diventa ℤ → 3ℤ, con inversa m ↦ m/3.")

V(S, "fun-operazione", "definizione", "Operazione e sottoinsieme chiuso",
  "Un'operazione su A è una funzione ∗ : A × A → A. S ⊆ A è <b>chiuso</b> rispetto a ∗ se a, b ∈ S ⟹ a ∗ b ∈ S. "
  "È la prima cosa da controllare per gruppi e sottogruppi.",
  [9, 36], 2, esempio="I pari sono chiusi per +, i dispari no (1 + 3 = 4).")
