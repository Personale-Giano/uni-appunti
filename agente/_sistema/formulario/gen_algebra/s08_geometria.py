from comune import *

s_, u_ = sp.symbols("s u")


def dist_punto_retta(P, P0, v):
    return sp.nsimplify(norm(cross(v, col(*P) - col(*P0))) / norm(v))


def dist_sghembe(P1, v1, P2, v2):
    n = cross(v1, v2)
    return sp.nsimplify(abs(dot(col(*P2) - col(*P1), n)) / norm(n))


def dist_punto_piano(P, n, d):
    return sp.nsimplify(abs(dot(col(*P), col(*n)) - d) / norm(col(*n)))


def posizione(P1, v1, P2, v2):
    v1, v2 = col(*v1), col(*v2)
    w = col(*P2) - col(*P1)
    if cross(v1, v2) == sp.zeros(3, 1):
        return "coincidenti" if cross(v1, w) == sp.zeros(3, 1) else "parallele"
    return "incidenti" if v1.row_join(v2).row_join(w).det() == 0 else "sghembe"


# ===================== 16. GEOMETRIA AFFINE NELLO SPAZIO =====================
S = sezione("geometria", "Geometria affine: rette e piani", "△", [50, 51, 52, 53, 57])

V(S, "geo-retta-parametrica", "formula", "Retta: forma parametrica e cartesiana",
  "Parametrica: r = P<sub>0</sub> + Span(v), cioè P<sub>0</sub> + tv (punto e vettore direzione). Cartesiana in ℝ<sup>3</sup>: <b>due</b> equazioni (intersezione di due piani non paralleli). "
  "Da cartesiana a parametrica si risolve il sistema (1 parametro); da parametrica a cartesiana si elimina t.",
  [50], 3, ["rette"],
  formula="r : (x, y, z) = P<sub>0</sub> + t v  ·  r : { a<sub>1</sub>x + b<sub>1</sub>y + c<sub>1</sub>z = d<sub>1</sub> ; a<sub>2</sub>x + b<sub>2</sub>y + c<sub>2</sub>z = d<sub>2</sub> }",
  esempio="Retta per A = (1, 0, 2) e B = (3, 1, 1): direzione B − A = (2, 1, −1), r = (1 + 2t, t, 2 − t); eliminando t = y: x − 2y = 1, y + z = 2.")
check("retta per due punti", all(eq((1 + 2 * t) - 2 * t, 1) and eq(t + 2 - t, 2) for _ in [0]))

pn = cross(col(1, 0, 1), col(2, -1, 0))
check("piano parametrico -> cartesiano", pn == col(1, 2, -1) and dot(pn, col(1, 2, -3)) == 8)
V(S, "geo-piano", "formula", "Piano: cartesiana, parametrica, normale",
  "ax + by + cz = d ha vettore <b>normale</b> n = (a, b, c) (perpendicolare al piano). Parametrica: P<sub>0</sub> + Span(v, w) con v, w indipendenti (giacitura). "
  "Da parametrica a cartesiana: n = v × w e d = ⟨n, P<sub>0</sub>⟩. Piano per tre punti non allineati A, B, C: giacitura Span(B − A, C − A).",
  [50, 57], 3, ["piani"],
  formula="π : ⟨n, X − P<sub>0</sub>⟩ = 0  ·  n = v × w",
  esempio="(1, 2, −3) + Span((1, 0, 1), (2, −1, 0)): n = (1, 0, 1) × (2, −1, 0) = (1, 2, −1), d = 1 + 4 + 3 = 8: x + 2y − z = 8.")

V(S, "geo-giacitura", "definizione", "Spazi affini e giacitura",
  "Un sottospazio affine è P + W: la giacitura W è un sottospazio vettoriale (le direzioni). Retta: dim W = 1; piano: dim W = 2. "
  "La giacitura di {Ax = b} è {Ax = 0}: si toglie il termine noto. Due spazi affini sono <b>paralleli</b> se una giacitura contiene l'altra.",
  [50], 2, ["affine"],
  esempio="π : x + 2y − z = 8 ha giacitura {x + 2y − z = 0}; π′ : x + 2y − z = 0 è parallelo a π (stessa giacitura) e passa per l'origine.")

V(S, "geo-trap-piano-r3", "trappola", "In ℝ³ una sola equazione è un piano, non una retta",
  "ax + by + cz = d in ℝ<sup>3</sup> è un piano; una retta richiede due equazioni (o la forma parametrica). "
  "In ℝ<sup>2</sup> invece ax + by = c è una retta. E ax + by = c letta in ℝ<sup>3</sup> è un piano parallelo all'asse z.",
  [50], 2, ["rette", "piani"])

check("posizioni", posizione((0, 0, 0), (1, 0, 0), (0, 1, 0), (2, 0, 0)) == "parallele"
      and posizione((3, 1, 0), (1, 3, 2), (1, 1, 0), (-1, 0, 1)) == "sghembe"
      and posizione((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)) == "incidenti")
V(S, "geo-posizione-rette", "metodo", "Posizione reciproca di due rette",
  "r = P<sub>1</sub> + tv<sub>1</sub>, s = P<sub>2</sub> + uv<sub>2</sub>.<ol><li>v<sub>1</sub>, v<sub>2</sub> proporzionali (v<sub>1</sub> × v<sub>2</sub> = 0): <b>parallele</b>, "
  "<b>coincidenti</b> se in più P<sub>2</sub> ∈ r.</li><li>Altrimenti det(v<sub>1</sub> | v<sub>2</sub> | P<sub>2</sub> − P<sub>1</sub>) = 0: <b>incidenti</b> (complanari); ≠ 0: <b>sghembe</b>.</li></ol>"
  "In alternativa si risolve P<sub>1</sub> + tv<sub>1</sub> = P<sub>2</sub> + uv<sub>2</sub>: una soluzione = incidenti, nessuna con direzioni non parallele = sghembe.",
  [51, 57], 3, ["posizione reciproca"],
  esempio="r : (3 + t, 1 + 3t, 2t), s : (1 − u, 1, u): v<sub>1</sub> = (1, 3, 2), v<sub>2</sub> = (−1, 0, 1) non proporzionali, P<sub>2</sub> − P<sub>1</sub> = (−2, 0, 0), "
  "det = −6 ≠ 0: sghembe (simulazione 2025/26).")
check("det sghembe quiz", Mx("1 -1 -2; 3 0 0; 2 1 0").det() == -6)

V(S, "geo-trap-sghembe", "trappola", "Non parallele non vuol dire incidenti",
  "Nel piano due rette non parallele si incontrano sempre; nello spazio possono essere <b>sghembe</b>. "
  "Prima di cercare il punto d'intersezione si controlla det(v<sub>1</sub> | v<sub>2</sub> | P<sub>2</sub> − P<sub>1</sub>). "
  "Usare due parametri diversi (t e u) per le due rette: con lo stesso parametro si cercano «punti che passano insieme», non l'intersezione.",
  [51], 3, ["posizione reciproca", "quiz"])

V(S, "geo-posizione-piani", "tabella", "Posizioni reciproche con i piani",
  tab(["Oggetti", "Criterio", "Esito"],
      [["due piani", "normali proporzionali?", "sì: paralleli (o coincidenti se anche d proporzionale); no: si incontrano in una retta"],
       ["retta e piano", "⟨v, n⟩ = 0?", "no: un punto; sì: retta parallela al piano (contenuta se P<sub>0</sub> ∈ π)"],
       ["tre piani", "rango di A e di (A | b)", "rk 3: un punto; incompatibile: nessun punto comune"]])
  + "È sempre Rouché-Capelli sul sistema delle equazioni.",
  [51], 3, ["posizione reciproca"])

r_ = col(t, 4 - 3 * t, 7 - 5 * t)
check("retta intersezione piani", sp.expand(r_[0] + 2 * r_[1] - r_[2]) == 1 and sp.expand(2 * r_[0] - r_[1] + r_[2]) == 3
      and cross(col(1, 2, -1), col(2, -1, 1)) == col(1, -3, -5))
V(S, "geo-intersezione-piani", "metodo", "Retta come intersezione di due piani",
  "Direzione: v = n<sub>1</sub> × n<sub>2</sub>. Punto: si risolve il sistema fissando una coordinata (per esempio x = 0). "
  "Esce in 5 appelli su 15.",
  [51, 57], 2, ["rette", "intersezioni"],
  esempio="π<sub>1</sub> : x + 2y − z = 1, π<sub>2</sub> : 2x − y + z = 3: v = (1, 2, −1) × (2, −1, 1) = (1, −3, −5); con x = 0: 2y − z = 1, −y + z = 3 ⟹ y = 4, z = 7. "
  "r = (0, 4, 7) + t(1, −3, −5).")

tt = sp.solve((1 + t) + 2 * (2 - t) + (3 * t) - 1, t)
check("retta-piano intersezione", tt == [-2] and col(1 - 2, 2 + 2, -6) == col(-1, 4, -6) and -1 + 8 - 6 == 1)
V(S, "geo-intersezione-retta-piano", "metodo", "Intersezione retta-piano",
  "Si sostituisce la parametrica della retta nell'equazione del piano: un'equazione in t. Una soluzione: un punto; 0 = c ≠ 0: parallela esterna; "
  "0 = 0: retta contenuta. Esce in 8 appelli su 15.",
  [51], 3, ["intersezioni"],
  esempio="r = (1 + t, 2 − t, 3t), π : x + 2y + z = 1: (1 + t) + 2(2 − t) + 3t = 1 ⟹ 5 + 2t = 1 ⟹ t = −2, punto (−1, 4, −6).")

ang = sp.acos(sp.Rational(1, 3))
check("angolo piani", dot(col(1, 1, -1), col(1, -1, -1)) == 1 and norm(col(1, 1, -1)) ** 2 == 3)
V(S, "geo-angolo-rette", "formula", "Angolo tra due rette e tra due piani",
  "Tra rette (anche sghembe) si usano le direzioni, tra piani le normali, sempre con il <b>valore assoluto</b>: l'angolo è in [0, π/2].",
  [52], 3, ["angoli"],
  formula="cos ϑ = |⟨v<sub>1</sub>, v<sub>2</sub>⟩| / (‖v<sub>1</sub>‖ ‖v<sub>2</sub>‖)  ·  cos ϑ = |⟨n<sub>1</sub>, n<sub>2</sub>⟩| / (‖n<sub>1</sub>‖ ‖n<sub>2</sub>‖)",
  esempio="Rette con direzioni (0, 1, 2), (1, −1, 0): cos ϑ = 1/(√5·√2) = 1/√10. Piani x + y − z = 3 e x − y − z = 9: cos ϑ = 1/3, ϑ = arccos(1/3).")

V(S, "geo-trap-angolo-acuto", "trappola", "L'angolo tra rette o piani è al massimo π/2",
  "Senza valore assoluto si può trovare l'angolo ottuso tra i vettori: tra due piani le normali possono formare 2π/3, ma l'angolo tra i piani è <b>π/3</b> "
  "(simulazione 2023/24, opzione 2π/3 tra i distrattori). Tra vettori invece l'angolo va in [0, π] e il segno del coseno conta.",
  [52], 3, ["angoli", "quiz"])

ang_rp = sp.asin(3 / sqrt(30))
check("angolo retta-piano", abs(dot(col(1, 0, 2), col(1, 2, 1))) == 3 and norm(col(1, 0, 2)) * norm(col(1, 2, 1)) == sqrt(30))
V(S, "geo-angolo-retta-piano", "formula", "Angolo tra retta e piano: col seno",
  "L'angolo tra la retta (direzione v) e il piano (normale n) è il complementare dell'angolo tra v e n: si usa il <b>seno</b>. "
  "Esce in 8 appelli su 15.",
  [52], 3, ["angoli"],
  formula="sen ϑ = |⟨v, n⟩| / (‖v‖ ‖n‖),  ϑ ∈ [0, π/2]",
  esempio="v = (1, 0, 2), π : x + 2y + z = 1: sen ϑ = 3/(√5·√6) = 3/√30, ϑ = arcsen(3/√30).")

check("π/6 vs π/3", dot(col(2, 2, 0), col(1, 0, 1)) / (norm(col(2, 2, 0)) * norm(col(1, 0, 1))) == sp.Rational(1, 2) and sp.asin(sp.Rational(1, 2)) == pi / 6 and sp.acos(sp.Rational(1, 2)) == pi / 3
      and abs(sp.N(sp.asin(1 / sqrt(11)) + sp.acos(1 / sqrt(11)) - pi / 2)) < 1e-12)
V(S, "geo-trap-seno-coseno", "trappola", "Retta-piano: seno, non coseno",
  "Usando il coseno si trova l'angolo tra la retta e la <b>normale</b>, cioè π/2 − ϑ. Luglio 2025: piano x + z = 3 (n = (1, 0, 1)) e retta di direzione (2, 2, 0): "
  "|⟨v, n⟩|/(‖v‖‖n‖) = 2/4 = 1/2, quindi ϑ = <b>π/6</b> col seno; chi usa il coseno risponde π/3 (opzione presente). Esercizio 9 del cap. 57: il tutor scrive cos α = −1/√11 (angolo con la normale e senza modulo); "
  "l'angolo con il piano è arcsen(1/√11).",
  [52, 57], 3, ["angoli", "quiz", "tutorato"])

check("distanza punto-piano", dist_punto_piano((2, 1, -2), (2, -1, 1), 4) == sqrt(6) / 2
      and dist_punto_piano((0, 4, 3), (1, 2, 2), -1) == 5 and sp.Rational(abs(8 + 6 - 1), 3) == sp.Rational(13, 3))
V(S, "geo-dist-punto-piano", "formula", "Distanza punto-piano",
  "Si sostituisce il punto nell'equazione <b>scritta come ax + by + cz − d</b> e si divide per la norma della normale.",
  [53], 2, ["distanze"],
  formula="d(P, π) = |ax<sub>0</sub> + by<sub>0</sub> + cz<sub>0</sub> − d| / √(a<sup>2</sup> + b<sup>2</sup> + c<sup>2</sup>)",
  esempio="P = (2, 1, −2), π : 2x − y + z = 4: |4 − 1 − 2 − 4|/√6 = 3/√6 = √6/2.")

V(S, "geo-trap-segno-d", "trappola", "Il termine noto va portato a sinistra",
  "Con π : x + 2y + 2z = −1 e P = (0, 4, 3): |0 + 8 + 6 <b>+ 1</b>|/3 = <b>5</b>. Chi sostituisce in x + 2y + 2z − 1 (segno sbagliato) trova 13/3, "
  "che era tra le opzioni. Ricordare anche di dividere per ‖n‖ (qui 3).",
  [53], 3, ["distanze", "quiz"])

check("distanza punto-retta", dist_punto_retta((1, -2, 3), (-1, 0, 1), col(3, 2, 1)) == 2 * sqrt(133) / 7)
V(S, "geo-dist-punto-retta", "formula", "Distanza punto-retta",
  "Con r = P<sub>0</sub> + tv: area del parallelogramma di lati v e P − P<sub>0</sub> diviso la base ‖v‖. "
  "In alternativa: si trova il punto H di r con P − H ⊥ v e si calcola ‖P − H‖.",
  [53], 1, ["distanze"],
  formula="d(P, r) = ‖v × (P − P<sub>0</sub>)‖ / ‖v‖",
  esempio="P = (1, −2, 3), r = (−1, 0, 1) + t(3, 2, 1): P − P<sub>0</sub> = (2, −2, 2), v × (P − P<sub>0</sub>) = (6, −4, −10), d = √152/√14 = 2√133/7.")
check("prodotto punto-retta", cross(col(3, 2, 1), col(2, -2, 2)) == col(6, -4, -10))

check("distanza sghembe", dist_sghembe((2, -5, 1), col(2, 0, 1), (1, 1, 0), col(-1, -2, 3)) == 40 / sqrt(69)
      and dist_sghembe((0, 1, 0), col(1, 0, 1), (0, 1, 1), col(1, 1, 0)) == 1 / sqrt(3))
V(S, "geo-dist-sghembe", "formula", "Distanza tra rette sghembe",
  "Si proietta P<sub>2</sub> − P<sub>1</sub> sulla direzione perpendicolare a entrambe, n = v<sub>1</sub> × v<sub>2</sub>. "
  "Esce in 7 appelli su 15 (spesso come problema aperto con parametro).",
  [53, 57], 3, ["distanze", "sghembe"],
  formula="d(r, s) = |⟨P<sub>2</sub> − P<sub>1</sub>, v<sub>1</sub> × v<sub>2</sub>⟩| / ‖v<sub>1</sub> × v<sub>2</sub>‖ = |det(v<sub>1</sub> | v<sub>2</sub> | P<sub>2</sub> − P<sub>1</sub>)| / ‖v<sub>1</sub> × v<sub>2</sub>‖",
  esempio="r = (0, 1, 0) + t(1, 0, 1), s = (0, 1, 1) + u(1, 1, 0): v<sub>1</sub> × v<sub>2</sub> = (−1, 1, 1), P<sub>2</sub> − P<sub>1</sub> = (0, 0, 1), d = 1/√3. "
  "Per (2, −5, 1) + t(2, 0, 1) e (1, 1, 0) + u(−1, −2, 3): d = 40/√69.")
check("prodotto sghembe", cross(col(1, 0, 1), col(1, 1, 0)) == col(-1, 1, 1))

V(S, "geo-trap-distanze", "trappola", "Quale formula per quale distanza",
  "<ul><li>rette <b>incidenti</b>: distanza 0 (non si usa la formula, che dà 0 comunque);</li><li>rette <b>parallele</b>: v<sub>1</sub> × v<sub>2</sub> = 0, la formula delle sghembe divide per 0: "
  "si usa la distanza di un punto di s da r;</li><li>retta parallela a un piano: distanza punto-piano di un suo punto.</li></ul>",
  [53], 3, ["distanze", "quiz"])

check("parallele √2/2", dist_punto_retta((1, 0, 0), (0, 0, 0), col(1, 1, 0)) == sqrt(2) / 2)
V(S, "geo-dist-parallele", "esempio", "Distanza tra rette parallele",
  "Si prende un punto qualsiasi di una e si calcola la distanza dall'altra.",
  [53, 57], 1, ["distanze"],
  esempio="r = t(1, 1, 0) e s = (1, 0, 0) + u(1, 1, 0): d = ‖(1, 1, 0) × (1, 0, 0)‖/√2 = 1/√2 = √2/2.")

V(S, "geo-perpendicolare", "metodo", "Rette e piani perpendicolari",
  "Retta perpendicolare a π per P: direzione n. Piano perpendicolare a r per P: normale v, cioè ⟨v, X − P⟩ = 0. "
  "Proiezione ortogonale di P su π: intersezione di π con la retta P + tn.",
  [52, 53], 2, ["rette", "piani"],
  esempio="Proiezione di P = (0, 4, 3) su x + 2y + 2z = −1: P + t(1, 2, 2) nel piano dà 14 + 9t = −1, t = −5/3, H = (−5/3, 2/3, −1/3); ‖P − H‖ = 5/3 · 3 = 5.")
check("proiezione punto su piano", sp.solve(14 + 9 * t + 1, t) == [sp.Rational(-5, 3)] and norm(sp.Rational(5, 3) * col(1, 2, 2)) == 5
      and dot(col(1, 2, 2), col(sp.Rational(-5, 3), sp.Rational(2, 3), sp.Rational(-1, 3))) == -1)

V(S, "geo-piano-retta-punto", "metodo", "Piano che contiene una retta e un punto (o due rette)",
  "Giacitura: la direzione v della retta e P − P<sub>0</sub> (dal punto della retta al punto dato); n = v × (P − P<sub>0</sub>). "
  "Per due rette incidenti o parallele: le due direzioni (se parallele: v e P<sub>2</sub> − P<sub>1</sub>).",
  [50, 57], 2, ["piani"],
  esempio="Retta (1, 0, 0) + t(0, 1, 1) e P = (0, 0, 0): n = (0, 1, 1) × (−1, 0, 0) = (0, −1, 1), piano −y + z = 0.")
check("piano retta punto", cross(col(0, 1, 1), col(-1, 0, 0)) == col(0, -1, 1) and dot(col(0, -1, 1), col(1, 0, 0)) == 0)

V(S, "geo-trap-normale-direzione", "trappola", "Normale e direzione non vanno confuse",
  "(a, b, c) in ax + by + cz = d è la normale, non una direzione del piano. Retta parallela al piano ⟺ ⟨v, n⟩ = 0 (non v proporzionale a n, che è la perpendicolare). "
  "Piani paralleli ⟺ normali proporzionali; piani perpendicolari ⟺ ⟨n<sub>1</sub>, n<sub>2</sub>⟩ = 0.",
  [50, 52], 2, ["piani", "quiz"])

V(S, "geo-sistema-tre-piani", "esempio", "Tre piani: Rouché-Capelli",
  "Un punto comune ⟺ det ≠ 0 della matrice delle normali; se det = 0, nessun punto o una retta comune a seconda di rk(A | b).",
  [51], 1, ["intersezioni"],
  esempio="x + y + z = 2, x − y = 0, y − z = 0: det = 3 ≠ 0, punto (2/3, 2/3, 2/3).")
check("tre piani", Mx("1 1 1; 1 -1 0; 0 1 -1").det() == 3 and Mx("1 1 1; 1 -1 0; 0 1 -1").solve(col(2, 0, 0)) == col(sp.Rational(2, 3), sp.Rational(2, 3), sp.Rational(2, 3)))
