from comune import *

# ===================== 1. NUMERI COMPLESSI =====================
S = sezione("complessi", "Numeri complessi", "ℂ", [1, 2, 3, 29])

check("prodotto (1+2i)(3-i)", sp.expand((1 + 2 * I) * (3 - I)) == 5 + 5 * I)
V(S, "cx-forma-algebrica", "definizione", "Forma algebrica",
  "z = a + bi con a, b ∈ ℝ e i<sup>2</sup> = −1. <b>Re(z) = a</b>, <b>Im(z) = b</b>. Si calcola come con i polinomi e si sostituisce ogni i<sup>2</sup> con −1. "
  "Se b = 0, z è reale (ℝ ⊂ ℂ); se a = 0 e b ≠ 0, z è un immaginario puro.",
  [1], 3, ["forma algebrica"],
  formula="(a + bi) + (c + di) = (a + c) + (b + d)i<br>(a + bi)(c + di) = (ac − bd) + (ad + bc)i",
  esempio="(1 + 2i)(3 − i) = 3 − i + 6i − 2i<sup>2</sup> = 3 + 5i + 2 = 5 + 5i.")

check("moduli confronto", sp.Abs(2 + 3 * I) ** 2 == 13 and sp.Abs(4 - I) ** 2 == 17)
V(S, "cx-trap-im", "trappola", "Im(z) è b, non bi; ℂ non è ordinato",
  "Per z = 2 + 3i la parte immaginaria è <b>3</b> (un numero reale), non 3i. "
  "In ℂ non esiste un ordine compatibile con le operazioni (sarebbe −1 = i<sup>2</sup> &gt; 0): «3i &gt; 2 + i» o «z &gt; 0» sono scritture senza senso. "
  "Si confrontano solo grandezze reali: |2 + 3i| = √13 è minore di |4 − i| = √17.",
  [1, 2], 2, ["quiz"])

check("modulo prodotto", sp.Abs((3 + 4 * I) * (5 - 12 * I)) == 65 and sp.expand((3 + 4 * I) * (5 - 12 * I)) == 63 - 16 * I)
V(S, "cx-coniugato-modulo", "formula", "Coniugato e modulo",
  "z̄ = a − bi (riflessione rispetto all'asse reale), |z| = √(a<sup>2</sup> + b<sup>2</sup>) (distanza dall'origine). "
  "z = z̄ ⟺ z ∈ ℝ. Il coniugato rispetta somme e prodotti; il modulo è moltiplicativo.",
  [2], 2, ["modulo", "coniugato"],
  formula="z · z̄ = |z|<sup>2</sup> = a<sup>2</sup> + b<sup>2</sup>  ·  |z<sub>1</sub>z<sub>2</sub>| = |z<sub>1</sub>| · |z<sub>2</sub>|",
  esempio="|(3 + 4i)(5 − 12i)| = 5 · 13 = 65; controllo: (3 + 4i)(5 − 12i) = 63 − 16i e √(63<sup>2</sup> + 16<sup>2</sup>) = 65.")

check("quozienti", sp.simplify((1 + 3 * I) / (2 - I) - (-1 + 7 * I) / 5) == 0 and sp.simplify(5 / (2 - I) - (2 + I)) == 0
      and sp.simplify(1 / (3 - 4 * I) - (3 + 4 * I) / 25) == 0)
V(S, "cx-inverso", "formula", "Inverso e quoziente",
  "Per z ≠ 0 l'inverso è z̄ diviso |z|<sup>2</sup>. Per un quoziente si moltiplicano numeratore e denominatore per il <b>coniugato del denominatore</b>: "
  "sotto resta un numero reale.",
  [2], 3, ["inverso"],
  formula="z<sup>−1</sup> = z̄ / |z|<sup>2</sup> = (a − bi)/(a<sup>2</sup> + b<sup>2</sup>)",
  esempio="(1 + 3i)/(2 − i) = (1 + 3i)(2 + i)/5 = (−1 + 7i)/5. 5/(2 − i) = 5(2 + i)/5 = 2 + i. (3 − 4i)<sup>−1</sup> = (3 + 4i)/25.")

V(S, "cx-trap-segni", "trappola", "i² = −1 e il denominatore |z|²",
  "Due errori frequentissimi: nel prodotto il termine bd·i<sup>2</sup> diventa <b>−bd</b> (z · z̄ = a<sup>2</sup> + b<sup>2</sup>, non a<sup>2</sup> − b<sup>2</sup>); "
  "nell'inverso si divide per |z|<sup>2</sup>, <b>non</b> per |z|: (3 − 4i)<sup>−1</sup> = (3 + 4i)/25, non (3 + 4i)/5.",
  [1, 2], 3, ["quiz"])

check("polari esempi", polare(-3 + 3 * I) == (3 * sqrt(2), 3 * pi / 4) and sp.expand(4 * sp.exp(2 * pi * I / 3), complex=True) == -2 + 2 * sqrt(3) * I
      and sp.expand(2 * sp.exp(pi * I / 4), complex=True) == sqrt(2) + sqrt(2) * I)
V(S, "cx-polare", "definizione", "Forma polare (esponenziale)",
  "Ogni z ≠ 0 si scrive z = r(cos θ + i sen θ) = r e<sup>iθ</sup>, con <b>r = |z| &gt; 0</b> e θ = Arg(z), definito a meno di 2kπ "
  "(si dichiara la convenzione: [0, 2π) oppure (−π, π]). Per z = 0 l'argomento non è definito. "
  "r<sub>1</sub>e<sup>iθ<sub>1</sub></sup> = r<sub>2</sub>e<sup>iθ<sub>2</sub></sup> ⟺ r<sub>1</sub> = r<sub>2</sub> e θ<sub>2</sub> = θ<sub>1</sub> + 2kπ.",
  [3], 3, ["forma polare"],
  formula="a = r cos θ, b = r sen θ  ·  r = √(a<sup>2</sup> + b<sup>2</sup>)  ·  e<sup>iπ</sup> = −1, e<sup>2πi</sup> = 1",
  esempio="−3 + 3i = 3√2 e<sup>i3π/4</sup>; 4e<sup>i2π/3</sup> = 4(−1/2 + i√3/2) = −2 + 2√3 i; 2e<sup>iπ/4</sup> = √2 + i√2.")

check("tabella argomenti", polare(-1 - I)[1] == 5 * pi / 4 and polare(1 - sqrt(3) * I)[1] == 5 * pi / 3
      and polare(-I)[1] == 3 * pi / 2 and polare(sqrt(3) + I)[1] == pi / 6)
V(S, "cx-argomento", "tabella", "Argomento dal quadrante (θ ∈ [0, 2π))",
  tab(["Caso", "θ"], [["a &gt; 0, b ≥ 0", "arctan(b/a)"], ["a &gt; 0, b &lt; 0", "arctan(b/a) + 2π"], ["a &lt; 0", "arctan(b/a) + π"],
                      ["a = 0, b &gt; 0", "π/2"], ["a = 0, b &lt; 0", "3π/2"]])
  + "Nel dubbio si disegna il punto e si controlla il quadrante.",
  [3], 3, ["forma polare"],
  esempio="−1 − i: arctan 1 = π/4, a &lt; 0, θ = 5π/4. 1 − √3 i: arctan(−√3) = −π/3, + 2π: θ = 5π/3. √3 + i: θ = π/6. −i: θ = 3π/2.")

check("trap arctan", polare((-sqrt(3) + I) / 2) == (1, 5 * pi / 6) and sp.atan(-1 / sqrt(3)) == -pi / 6)
V(S, "cx-trap-arctan", "trappola", "arctan(b/a) da solo sbaglia quadrante",
  "arctan dà solo angoli in (−π/2, π/2). Per z = ½(−√3 + i) (secondo quadrante) arctan(b/a) = arctan(−1/√3) = −π/6, che è nel quarto: "
  "poiché a &lt; 0 si aggiunge π e <b>θ = 5π/6</b>. Errore di una tutor (2025/26): «arctan(−√3) = 5π/6». "
  "Partendo da −π/6 si calcolano potenze e radici di un altro numero (√3/2 − i/2).",
  [3, 29], 3, ["forma polare", "tutorato"])

check("prodotto polare", sp.expand((1 + I) ** 2) == 2 * I and sp.simplify(-3 * I * 2 * sp.exp(I * pi / 4) - 6 * sp.exp(7 * pi * I / 4)) == 0)
V(S, "cx-prodotto-polare", "teorema", "Prodotto, quoziente, coniugato in forma polare",
  "Moltiplicare = <b>moltiplicare i moduli e sommare gli argomenti</b> (rotazione più dilatazione); dividere = dividere i moduli e sottrarre gli argomenti. "
  "Coniugato e inverso cambiano segno all'argomento.",
  [3], 3, ["forma polare"],
  formula="r<sub>1</sub>e<sup>iθ<sub>1</sub></sup> · r<sub>2</sub>e<sup>iθ<sub>2</sub></sup> = r<sub>1</sub>r<sub>2</sub> e<sup>i(θ<sub>1</sub> + θ<sub>2</sub>)</sup>  ·  z̄ = r e<sup>−iθ</sup>  ·  z<sup>−1</sup> = (1/r) e<sup>−iθ</sup>",
  esempio="1 + i = √2 e<sup>iπ/4</sup>, quindi (1 + i)<sup>2</sup> = 2e<sup>iπ/2</sup> = 2i. Con z = 2e<sup>iπ/4</sup>: −3i · z = 3e<sup>i3π/2</sup> · 2e<sup>iπ/4</sup> = 6e<sup>i7π/4</sup> (appello di gennaio 2025).")

check("r negativo", sp.simplify(-6 * sp.exp(3 * pi * I / 4) - 6 * sp.exp(7 * pi * I / 4)) == 0)
V(S, "cx-trap-r-negativo", "trappola", "In forma polare il modulo è positivo",
  "−6e<sup>i3π/4</sup> è lo stesso numero di 6e<sup>i7π/4</sup>, ma <b>non</b> è una forma polare: r deve essere &gt; 0. "
  "Il segno meno si assorbe aggiungendo π all'argomento (−1 = e<sup>iπ</sup>). Nell'appello di gennaio 2025 entrambe le scritture erano tra le opzioni.",
  [3], 2, ["quiz", "forma polare"])

check("De Moivre", sp.expand((1 - sqrt(3) * I) ** 18) == 2 ** 18 and sp.expand((sqrt(3) + I) ** 6) == -64
      and sp.expand((1 - I) ** 10) == -32 * I and sp.expand((sp.Rational(3, 2) - sp.Rational(3, 2) * I) ** 4) == sp.Rational(-81, 4))
V(S, "cx-de-moivre", "teorema", "Potenze: De Moivre",
  "Il modulo si eleva alla n, l'argomento si moltiplica per n; poi si tolgono i giri interi (multipli di 2π).",
  [3], 3, ["potenze"],
  formula="(r e<sup>iθ</sup>)<sup>n</sup> = r<sup>n</sup> e<sup>inθ</sup> = r<sup>n</sup>(cos nθ + i sen nθ)",
  esempio="1 − i√3 = 2e<sup>−iπ/3</sup>: (1 − i√3)<sup>18</sup> = 2<sup>18</sup>e<sup>−6πi</sup> = 2<sup>18</sup>. (√3 + i)<sup>6</sup> = 2<sup>6</sup>e<sup>iπ</sup> = −64. "
  "(1 − i)<sup>10</sup> = 32e<sup>−i5π/2</sup> = −32i. (3/2 − 3i/2)<sup>4</sup> = −81/4.")

check("potenze di i", I ** 2025 == I and all(I ** n == I ** (n % 4) for n in range(40)))
V(S, "cx-potenze-i", "formula", "Potenze di i",
  "Le potenze di i si ripetono con periodo 4: 1, i, −1, −i. Si divide l'esponente per 4 e si guarda il resto.",
  [1, 3], 1, ["potenze"], formula="i<sup>n</sup> = i<sup>n mod 4</sup>", esempio="i<sup>2025</sup> = i<sup>4·506 + 1</sup> = i.")

rad8i = [2 * sp.exp(I * (pi / 6 + 2 * j * pi / 3)) for j in range(3)]
check("radici di 8i", [sp.expand(w, complex=True) for w in rad8i] == [sqrt(3) + I, -sqrt(3) + I, -2 * I]
      and all(sp.simplify(w ** 3 - 8 * I) == 0 for w in rad8i))
V(S, "cx-radici", "teorema", "Radici n-esime",
  "Se z<sub>0</sub> = r<sub>0</sub>e<sup>iθ<sub>0</sub></sup> ≠ 0, l'equazione w<sup>n</sup> = z<sub>0</sub> ha <b>esattamente n</b> soluzioni distinte, "
  "con lo stesso modulo e argomenti distanti 2π/n: sono i vertici di un poligono regolare di n lati. Per z<sub>0</sub> = 0 c'è solo w = 0.",
  [3, 29], 3, ["radici"],
  formula="w<sub>k</sub> = ⁿ√r<sub>0</sub> · e<sup>i(θ<sub>0</sub>/n + 2kπ/n)</sup>,  k = 0, 1, …, n − 1",
  esempio="z<sup>3</sup> = 8i, con 8i = 8e<sup>iπ/2</sup>: modulo 2, angoli π/6, 5π/6, 3π/2, cioè √3 + i, −√3 + i, −2i.")

check("radici terze di 8e^{3πi/5}", all(sp.simplify((2 * sp.exp(I * (pi / 5 + 2 * j * pi / 3))) ** 3 - 8 * sp.exp(3 * pi * I / 5)) == 0 for j in range(3))
      and sp.simplify((2 * sp.exp(I * (pi / 5 + pi / 3))) ** 3 - 8 * sp.exp(3 * pi * I / 5)) != 0)
V(S, "cx-trap-radici", "trappola", "Nelle radici l'argomento si divide per n e si aggiunge 2kπ/n",
  "Errori tipici: aggiungere 2kπ (si ottiene sempre la stessa radice) o kπ/n invece di 2kπ/n; non dividere il modulo (si prende ⁿ√r<sub>0</sub>); "
  "dare una radice sola. Appello di settembre 2025: le radici terze di 8e<sup>i3π/5</sup> sono 2e<sup>i(π/5 + 2kπ/3)</sup>; "
  "le opzioni sbagliate avevano modulo 8 o 4, oppure π/5 + π/3.",
  [3], 3, ["radici", "quiz"])

check("e^{iπ/1013}", sp.simplify(sp.exp(I * pi / 1013) ** 2026) == 1 and sp.simplify(sp.exp(I * pi / 2026) ** 2026) == -1)
V(S, "cx-trap-componenti", "trappola", "Radici: mai «per componenti», controllare elevando",
  "ⁿ√(a + bi) ≠ ⁿ√a + i ⁿ√b: si passa sempre dalla forma polare. Per verificare un candidato si eleva alla n con De Moivre. "
  "Appello di febbraio 2026: e<sup>iπ/1013</sup> <b>non</b> risolve z<sup>2026</sup> = −1, perché dà e<sup>2πi</sup> = 1; lo risolve e<sup>iπ/2026</sup>.",
  [3], 2, ["radici", "quiz"])

check("z^2=-4, z^2=i", sp.solve(x ** 2 + 4, x) == [-2 * I, 2 * I]
      and all(sp.simplify((s_ * sqrt(2) / 2 * (1 + I)) ** 2 - I) == 0 for s_ in (1, -1))
      and all(sp.simplify(sp.exp(2 * j * pi * I / 6) ** 6 - 1) == 0 for j in range(6)))
V(S, "cx-radici-unita", "esempio", "Radici dell'unità e radici quadrate",
  "z<sup>n</sup> = 1 ha le soluzioni e<sup>2kπi/n</sup>, k = 0, …, n − 1: poligono regolare inscritto nel cerchio unitario con un vertice in 1. "
  "Le radici quadrate di un numero sono sempre due, opposte.",
  [3], 2, ["radici"],
  esempio="z<sup>2</sup> = −4 = 4e<sup>iπ</sup>: ±2i. z<sup>2</sup> = i = e<sup>iπ/2</sup>: ±(√2/2)(1 + i). z<sup>3</sup> = −8: 1 + i√3, −2, 1 − i√3.")

zz = 2 * I / (1 + I)
check("equazione (1+i)z = 2i", sp.simplify(zz - (1 + I)) == 0 and sp.simplify(1 / (zz + I) - (1 - 2 * I) / 5) == 0
      and sp.simplify(6 + 4 * I - (1 + I) * (3 + 2 * I) * (1 - I)) == 0)
V(S, "cx-equazioni", "metodo", "Equazioni lineari in z",
  "Si isola z e si divide moltiplicando per il coniugato del denominatore; prodotti come (1 + i)(1 − i) = 2 conviene farli prima.",
  [2, 29], 3, ["equazioni"],
  esempio="(1 + i)z = 2i ⟹ z = 2i/(1 + i) = 2i(1 − i)/2 = 1 + i, quindi 1/(z + i) = 1/(1 + 2i) = (1 − 2i)/5 (appello di giugno 2026). "
  "(1 + i)·z·(1 − i) = 6 + 4i ⟹ 2z = 6 + 4i ⟹ z = 3 + 2i.")

V(S, "cx-campi", "definizione", "Campi",
  "Un campo 𝕂 ha somma e prodotto con 9 proprietà: 4 per la somma (commutativa, associativa, neutro 0, opposto), 4 per il prodotto "
  "(commutativa, associativa, neutro 1, inverso di ogni a ≠ 0) e la distributiva. ℚ, ℝ, ℂ sono campi; <b>ℕ no</b> (mancano opposti e inversi), "
  "<b>ℤ no</b> (mancano gli inversi: 1/2 ∉ ℤ). ℂ è un campo ma non è ordinato.",
  [1, 2], 1, ["campi"])

# ===================== 2. POLINOMI =====================
S = sezione("polinomi", "Polinomi", "x²", [4, 5])

q_, r_ = sp.div(x ** 4 - 2 * x ** 3 + 2 * x ** 2 + x - 1, x ** 2 - 1, x)
check("divisione", q_ == x ** 2 - 2 * x + 3 and r_ == -x + 2)
V(S, "pol-divisione", "teorema", "Divisione con resto",
  "Dati p e d ≠ 0 esistono e sono unici q (quoziente) e r (resto) con grado r &lt; grado d (il resto può essere il polinomio nullo). "
  "Si procede come in colonna: si divide il monomio di grado massimo del resto corrente per quello di d, si moltiplica e si sottrae.",
  [4], 1, ["divisione"],
  formula="p(x) = d(x) · q(x) + r(x),  grado r &lt; grado d",
  esempio="x<sup>4</sup> − 2x<sup>3</sup> + 2x<sup>2</sup> + x − 1 = (x<sup>2</sup> − 1)(x<sup>2</sup> − 2x + 3) + (−x + 2).")

check("resto = p(a)", sp.rem(x ** 2 - 1, x - 2, x) == 3 and (x ** 2 - 1).subs(x, 2) == 3)
V(S, "pol-ruffini", "teorema", "Radice = fattore (x − a)",
  "a è radice di p (p(a) = 0) se e solo se (x − a) divide p. Il resto della divisione di p per (x − a) è il numero p(a).",
  [5], 2, ["radici"],
  formula="p(a) = 0 ⟺ p(x) = (x − a) q(x)",
  esempio="x<sup>2</sup> − 1 = (x − 2)(x + 2) + 3: resto 3 = p(2), quindi 2 non è radice; 1 lo è: x<sup>2</sup> − 1 = (x − 1)(x + 1).")

check("radice -2 fattore x+2", sp.rem(x ** 3 + 8, x + 2, x) == 0 and sp.rem(x ** 3 + 8, x - 2, x) == 16)
V(S, "pol-trap-fattore", "trappola", "Radice a ⟷ fattore (x − a), con il meno",
  "Se −2 è radice il fattore è (x + 2), non (x − 2). Ruffini si fa con a = −2. "
  "x<sup>3</sup> + 8 si annulla in −2 e x<sup>3</sup> + 8 = (x + 2)(x<sup>2</sup> − 2x + 4); dividendo per x − 2 resta 16 = p(2).",
  [5], 1, ["radici"])

check("molteplicità", sp.factor(x ** 3 - 2 * x ** 2 + x) == x * (x - 1) ** 2 and sp.roots(x ** 3 - 2 * x ** 2 + x) == {0: 1, 1: 2})
V(S, "pol-molteplicita", "definizione", "Molteplicità di una radice",
  "È il massimo k con (x − a)<sup>k</sup> | p. Si divide per (x − a) e si controlla se a è ancora radice del quoziente, finché non lo è più. "
  "«Contate con molteplicità» una radice doppia vale due.",
  [5], 2, ["radici"],
  esempio="x<sup>3</sup> − 2x<sup>2</sup> + x = x(x − 1)<sup>2</sup>: 1 ha molteplicità 2, 0 molteplicità 1; 3 radici contate con molteplicità, 2 distinte.")

V(S, "pol-fondamentale", "teorema", "Al più n radici; teorema fondamentale dell'algebra",
  "Un polinomio di grado n ≥ 1 ha al più n radici contate con molteplicità (induzione). In ℂ ne ha <b>esattamente n</b> "
  "(teorema fondamentale, senza dimostrazione): per trovarle tutte servono i complessi. Il polinomio nullo ha infinite radici, una costante non nulla nessuna.",
  [5], 2, ["radici"], esempio="x<sup>2</sup> + 1 non ha radici reali; in ℂ ha i e −i.")

D_ = (1 - I) ** 2 + 4 * I
check("Δ complesso", sp.expand(D_) == 2 * I and sp.expand((1 + I) ** 2) == 2 * I
      and sorted(sp.solve(x ** 2 + (1 - I) * x - I, x), key=str) == sorted([I, -1], key=str))
V(S, "pol-secondo-grado", "formula", "Secondo grado, anche con Δ complesso",
  "Con a ≠ 0 e Δ = b<sup>2</sup> − 4ac: Δ &gt; 0 due radici reali, Δ = 0 una doppia, Δ &lt; 0 due complesse coniugate. "
  "Con coefficienti complessi la formula vale ancora, con ±√Δ le due radici quadrate complesse di Δ.",
  [5], 1, ["radici"],
  formula="x = (−b ± √Δ) / (2a)",
  esempio="x<sup>2</sup> + (1 − i)x − i: Δ = (1 − i)<sup>2</sup> + 4i = 2i, radici quadrate ±(1 + i), quindi x = i oppure x = −1.")

V(S, "pol-coniugate", "teorema", "Radici coniugate",
  "Se p ha coefficienti <b>reali</b> e z è radice, anche z̄ è radice: le radici non reali vanno a coppie. "
  "Quindi un polinomio reale di grado dispari ha sempre almeno una radice reale.",
  [5], 1, ["radici"])

p3 = x ** 3 - 3 * (1 + I) * x ** 2 - 3 * (1 - 2 * I) * x + 3 + I
check("errore tutor radice i doppia", sp.expand(p3 - (x - I) ** 2 * (x - 3 - I)) == 0 and sp.expand(p3 - (x - I) ** 2 * (x - 3 - 2 * I)) != 0)
V(S, "pol-trap-coniugate", "trappola", "Senza coefficienti reali niente coppie coniugate",
  "x − i ha la radice i ma non −i. Esempio del tutorato 2024/25: p = x<sup>3</sup> − 3(1 + i)x<sup>2</sup> − 3(1 − 2i)x + 3 + i ha i come radice <b>doppia</b> "
  "e p = (x − i)<sup>2</sup>(x − 3 − i); −i non è radice. Il tutor scrive l'ultimo fattore x − (3 + 2i): sbagliato (basta ricontrollare il termine noto).",
  [5], 1, ["tutorato"])

check("biquadratiche", sp.expand(sp.Rational(1, 4) * 2 * (1 + sqrt(3) * I) ** 2) == -1 + sqrt(3) * I
      and all(sp.simplify(z ** 4 + 2 * z ** 2 + 4) == 0 for z in [sqrt(2) / 2 * (a + b * I * sqrt(3)) for a in (1, -1) for b in (1, -1)])
      and set(sp.solve(x ** 4 + 7 * x ** 2 + 12, x)) == {2 * I, -2 * I, sqrt(3) * I, -sqrt(3) * I}
      and sp.factor(x ** 3 + 2 * x ** 2 + x + 2) == (x + 2) * (x ** 2 + 1))
V(S, "pol-biquadratiche", "metodo", "Biquadratiche e raccoglimenti",
  "Se compaiono solo potenze pari si pone t = z<sup>2</sup>, si risolve di secondo grado e poi si fanno le radici quadrate (sono due per ogni t). "
  "Con quattro termini si prova il raccoglimento parziale. Esce nelle crocette sotto forma di «quale numero è radice».",
  [3, 5], 2, ["radici", "quiz"],
  esempio="z<sup>4</sup> + 7z<sup>2</sup> + 12 = (z<sup>2</sup> + 3)(z<sup>2</sup> + 4): z = ±i√3, ±2i. z<sup>3</sup> + 2z<sup>2</sup> + z + 2 = (z + 2)(z<sup>2</sup> + 1): −2, ±i. "
  "z<sup>4</sup> + 2z<sup>2</sup> + 4: t = −1 ± i√3 = 2e<sup>±i2π/3</sup>, z = (√2/2)(±1 ± i√3), tutte e quattro.")

V(S, "pol-spazi", "definizione", "ℝₖ[x]: grado al più k",
  "ℝ[x] sono tutti i polinomi reali; <b>ℝ<sub>k</sub>[x]</b> quelli di grado ≤ k (si usa «≤» perché nella somma il grado può scendere). "
  "Base canonica 1, x, …, x<sup>k</sup>: <b>dim ℝ<sub>k</sub>[x] = k + 1</b>. ℝ[x] ha dimensione infinita.",
  [4, 10], 3, ["dimensione", "polinomi"],
  esempio="ℝ<sub>2</sub>[x] ha base {1, x, x<sup>2</sup>} e dimensione 3; le coordinate di 3x<sup>2</sup> + 2x + 1 nella base canonica sono (1, 2, 3), in ordine di grado crescente.")

V(S, "pol-trap-grado-esatto", "trappola", "Grado esattamente k: niente spazio vettoriale",
  "I polinomi di grado <b>esattamente</b> k non formano un sottospazio: x<sup>2</sup> + (−x<sup>2</sup> + x) = x ha grado 1, e il polinomio nullo non ha grado k. "
  "Attenzione anche a «ℝ<sub>3</sub>[x]» letto come «grado 3»: è grado ≤ 3, dimensione 4.",
  [4, 7], 2, ["dimensione", "quiz"])
