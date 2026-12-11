from comune import *
from sympy import totient as phi
from sympy.ntheory import n_order

# ===================== 10. EULERO =====================
S = sezione("eulero", "φ di Eulero, ℤ_N^×, teorema di Eulero-Fermat", "φ", [35, 47, 51])

inv = lambda N: [a for a in range(1, N + 1) if gcd(a, N) == 1]
check("Z_N^x esempi", inv(8) == [1, 3, 5, 7] and inv(9) == [1, 2, 4, 5, 7, 8] and len(inv(42)) == 12)
V(S, "phi-zn-x", "definizione", "Il gruppo ℤ_N^×",
  "ℤ<sub>N</sub><sup>×</sup> = classi invertibili = {[a] : MCD(a, N) = 1}: è un gruppo abeliano con il prodotto. Contiene sempre [1] e [−1] = [N − 1]; non contiene [0]. "
  "Non è chiuso per la somma ([1] + [−1] = [0]).",
  [35, 36], 3, ["ℤ_N^×"],
  esempio="ℤ<sub>8</sub><sup>×</sup> = {[1], [3], [5], [7]}; ℤ<sub>9</sub><sup>×</sup> = {[1], [2], [4], [5], [7], [8]}; ℤ<sub>42</sub><sup>×</sup> ha 12 elementi.")

vals = [int(phi(k)) for k in range(1, 25)]
check("tabella phi", vals == [1, 1, 2, 2, 4, 2, 6, 4, 6, 4, 10, 4, 12, 6, 8, 8, 16, 6, 18, 8, 12, 10, 22, 8])
V(S, "phi-def", "definizione", "La funzione φ di Eulero",
  "Conta i numeri tra 1 e N coprimi con N; φ(1) = 1."
  + tab(["N"] + [str(k) for k in range(1, 13)], [["φ(N)"] + [str(v) for v in vals[:12]]])
  + tab(["N"] + [str(k) for k in range(13, 25)], [["φ(N)"] + [str(v) for v in vals[12:]]]),
  [35], 3, ["φ"], formula="φ(N) = |ℤ<sub>N</sub><sup>×</sup>| = #{1 ≤ r ≤ N : MCD(r, N) = 1}")

check("phi potenze di primi", [int(phi(k)) for k in (7, 8, 9, 125, 32)] == [6, 4, 6, 100, 16])
V(S, "phi-potenza-primo", "formula", "φ di un primo e di una potenza di primo",
  "Tra 1 e p<sup>m</sup> si tolgono solo i p<sup>m−1</sup> multipli di p.",
  [35], 3, ["φ"], formula="φ(p) = p − 1,  φ(p<sup>m</sup>) = p<sup>m</sup> − p<sup>m−1</sup> = p<sup>m−1</sup>(p − 1)",
  esempio="φ(7) = 6, φ(8) = 4, φ(9) = 6, φ(125) = 100, φ(32) = 16.")

check("phi moltiplicativa", [int(phi(k)) for k in (360, 90, 80, 1000, 36, 60)] == [96, 24, 32, 400, 12, 16])
V(S, "phi-moltiplicativa", "teorema", "φ è moltiplicativa sui coprimi",
  "Metodo: si fattorizza N = p<sub>1</sub><sup>e<sub>1</sub></sup> ⋯ p<sub>t</sub><sup>e<sub>t</sub></sup> e si moltiplicano i φ(p<sub>i</sub><sup>e<sub>i</sub></sup>).",
  [35, 51], 3, ["φ"], formula="MCD(a, b) = 1 ⟹ φ(a · b) = φ(a) · φ(b)",
  esempio="φ(360) = φ(8)φ(9)φ(5) = 4 · 6 · 4 = 96; φ(90) = 1 · 6 · 4 = 24; φ(80) = φ(16)φ(5) = 8 · 4 = 32; φ(1000) = 4 · 100 = 400.")

check("phi trappola", phi(4) * phi(6) == 4 != phi(24) == 8 == phi(8) * phi(3) and phi(8) * phi(10) == 16 != phi(80))
V(S, "phi-trap", "trappola", "φ si spezza solo su fattori coprimi",
  "φ(24) ≠ φ(4) · φ(6) = 4 (giusto: φ(8) · φ(3) = 8); φ(80) ≠ φ(8) · φ(10) = 16 (giusto: 32). Si spezza sempre nelle potenze di primi distinti.",
  [35, 51], 3, ["φ"])

check("Eulero esempio", pow(3, 4, 10) == 1 and all(pow(a, int(phi(N)), N) == 1 for N in range(2, 60) for a in range(1, N) if gcd(a, N) == 1))
V(S, "eul-teorema", "teorema", "Teorema di Eulero-Fermat",
  "Segue da Lagrange applicato a ℤ<sub>N</sub><sup>×</sup>, che ha φ(N) elementi. Caso N = p primo (piccolo teorema di Fermat): p ∤ a ⟹ a<sup>p−1</sup> ≡ 1 (mod p), "
  "e a<sup>p</sup> ≡ a (mod p) per ogni a. <i>Visto al tutorato</i> (al tutorato lo chiamano anche «Fermat-Eulero»).",
  [47, 51], 3, ["visto al tutorato", "Eulero"], formula="MCD(a, N) = 1 ⟹ a<sup>φ(N)</sup> ≡ 1 (mod N)",
  esempio="φ(10) = 4: 3<sup>4</sup> = 81 ≡ 1 (mod 10).")

check("riduzione", pow(7, 344, 18) == 13 == 49 % 18 and 344 % 6 == 2 and pow(3, 100, 7) == 4 == 81 % 7 and 100 % 6 == 4)
V(S, "eul-riduzione", "metodo", "Ridurre base ed esponente",
  "La <b>base</b> si riduce modulo N; l'<b>esponente</b> si riduce modulo φ(N) (o modulo il periodo, se è noto), <b>solo se MCD(a, N) = 1</b>.",
  [47, 51], 3, ["visto al tutorato", "Eulero"], formula="a<sup>k</sup> ≡ a<sup>r</sup> (mod N),  r = resto di k diviso φ(N),  se MCD(a, N) = 1",
  esempio="7<sup>344</sup> mod 18: φ(18) = 6, 344 = 6 · 57 + 2, quindi 7<sup>344</sup> ≡ 49 ≡ 13. 3<sup>100</sup> mod 7: 3<sup>6</sup> ≡ 1, 100 = 6 · 16 + 4, 3<sup>4</sup> = 81 ≡ 4.")

check("14^15", 14 ** 4 == 38416 and pow(14, 15, 10) == 4 and pow(7, 15, 10) == 3 and pow(2, 15, 10) == 8)
V(S, "eul-trap-mcd", "trappola", "Eulero con MCD ≠ 1 è sbagliato",
  "14 e 10 non sono coprimi: «14<sup>4</sup> ≡ 1 (mod 10)» è falso, 14<sup>4</sup> = 38 416 finisce per 6. Si spezza la base (14 = 2 · 7: 2<sup>15</sup> ≡ 8, 7<sup>15</sup> ≡ 3, 8 · 3 ≡ 4) "
  "oppure si riduce prima: 14 ≡ 4, e le potenze di 4 modulo 10 alternano 4, 6. 14<sup>15</sup> finisce per 4.",
  [47], 3, ["visto al tutorato", "Eulero"])

check("3^3199", pow(3, 3199, 125) == 42 == pow(3, -1, 125) and 3199 % 100 == 99 and 3199 % 125 == 74 and pow(3, 74, 125) != 42
      and pow(2, 25, 13) == 2 and pow(2, 2, 13) == 4)
V(S, "eul-trap-esponente", "trappola", "L'esponente si riduce modulo φ(N), non N",
  "3<sup>3199</sup> mod 125: φ(125) = 100, 3199 = 31 · 100 + 99, quindi 3<sup>3199</sup> ≡ 3<sup>99</sup> ≡ [3]<sup>−1</sup> = 42. Ridurre 3199 modulo 125 (resto 74) dà un risultato sbagliato. "
  "Anche 2<sup>25</sup> mod 13: 2<sup>12</sup> ≡ 1 e 25 = 2 · 12 + 1, quindi 2<sup>25</sup> ≡ 2 (il tutor scrive 2<sup>2</sup>).",
  [47, 51], 3, ["visto al tutorato", "Eulero", "tutor"])

check("potenza come inverso", pow(3, 99, 125) == pow(3, -1, 125) and pow(35, 2, 97) == 61 == pow(35, -1, 97) and pow(35, 3, 97) == 1)
V(S, "eul-inverso-potenza", "metodo", "a^(m−1) è l'inverso",
  "Se a<sup>m</sup> ≡ 1 allora a<sup>m−1</sup> ≡ a<sup>−1</sup>: invece di calcolare una potenza alta si calcola un inverso con Bézout (e viceversa).",
  [51], 2, ["visto al tutorato"],
  esempio="3<sup>99</sup> ≡ [3]<sup>−1</sup> = [42] (mod 125); 35<sup>2</sup> ≡ [35]<sup>−1</sup> = [61] (mod 97), perché 35<sup>3</sup> ≡ 1.")

check("periodi classi", n_order(35, 97) == 3 and n_order(7, 32) == 4 and n_order(2, 11) == 10 and pow(35, 7513, 97) == 35 and 7513 % 3 == 1
      and n_order(7, 18) == 3)
V(S, "eul-periodo-classe", "definizione", "Periodo di una classe in ℤ_N^×",
  "Il periodo di [a] ∈ ℤ<sub>N</sub><sup>×</sup> è il minimo m &gt; 0 con a<sup>m</sup> ≡ 1 (mod N). Vale a<sup>k</sup> ≡ 1 ⟺ m | k, e m divide φ(N): "
  "si cerca tra i divisori di φ(N), dal più piccolo. <i>Visto al tutorato</i>.",
  [51], 3, ["visto al tutorato", "periodo"], formula="a<sup>k</sup> ≡ 1 ⟺ per([a]) | k;  per([a]) | φ(N)",
  esempio="35 mod 97: 35<sup>2</sup> ≡ 61, 35<sup>3</sup> ≡ 1: periodo 3, e 35<sup>7513</sup> ≡ 35 (7513 = 3 · 2504 + 1). 7 mod 32: periodo 4. 2 mod 11: periodo 10 = φ(11).")

V(S, "eul-trap-periodo", "trappola", "φ(N) non è il minimo",
  "Fermat dà 35<sup>96</sup> ≡ 1 (mod 97), ma il periodo è 3; 7<sup>3</sup> ≡ 1 (mod 18) già prima di 7<sup>6</sup>. Il teorema dà un esponente che funziona, non il più piccolo.",
  [47, 51], 2, ["visto al tutorato", "periodo"])

check("ultime cifre", (pow(7, 803, 100) - pow(3, 522, 100)) % 100 == 34 and pow(7, 803, 100) == 43 and pow(3, 522, 100) == 9 and int(phi(100)) == 40
      and pow(4, 2706, 13) == 1 and 2706 % 12 == 6 and (pow(3, 40, 13) - pow(2, 25, 13)) % 13 == 1 and 79 % 13 == 1 and pow(3, 40, 13) == 3)
V(S, "eul-ultime-cifre", "esempio", "Ultime cifre e resti tipici",
  "<ul><li>Ultime due cifre di 7<sup>803</sup> − 3<sup>522</sup>: si lavora modulo 100, φ(100) = 40; 7<sup>803</sup> ≡ 7<sup>3</sup> ≡ 43 e 3<sup>522</sup> ≡ 3<sup>2</sup> = 9: 43 − 9 = <b>34</b>.</li>"
  "<li>4<sup>2706</sup> mod 13: 4<sup>12</sup> ≡ 1, 2706 = 12 · 225 + 6, 4<sup>6</sup> = 4096 ≡ 1: resto <b>1</b>.</li>"
  "<li>[3<sup>40</sup> − 2<sup>25</sup>]<sub>13</sub>: 3<sup>40</sup> ≡ 3<sup>4</sup> = 81 ≡ 3 e 2<sup>25</sup> ≡ 2, quindi <b>[1]</b>.</li></ul>",
  [47], 3, ["visto al tutorato", "Eulero"])

N1 = 1843
check("1843", N1 == 19 * 97 and all(pow(19, 96 * k + h, N1) == pow(19, h, N1) for k in range(4) for h in range(1, 6))
      and (pow(2, 5187, N1) + pow(19, 1634, N1)) % N1 == 369 and pow(19, 96, N1) == 874
      and (pow(2, 15839, 3 * 7919) + pow(7919, 11, 3 * 7919)) % (3 * 7919) == 7927 and pow(7919, 11, 3 * 7919) == 7919)
V(S, "eul-base-non-coprima", "metodo", "Base non coprima: due moduli separati",
  "Se N = p · q con p, q coprimi e la base non è coprima con N, si calcola modulo p e modulo q separatamente e si rimette insieme: se p | D e q | D, allora pq | D.",
  [51], 2, ["visto al tutorato"],
  esempio="N = 1843 = 19 · 97: 19<sup>96k+h</sup> ≡ 19<sup>h</sup> (mod 1843) per h ≥ 1; quindi 2<sup>5187</sup> + 19<sup>1634</sup> ≡ 8 + 361 = 369. "
          "Con N = 7919 primo: N<sup>11</sup> ≡ N (mod 3N), e 2<sup>15839</sup> + N<sup>11</sup> ≡ 8 + 7919 = 7927.")

V(S, "eul-trap-h0", "trappola", "Attenzione all'esponente 0 e ai multipli",
  "19<sup>96k</sup> ≢ 1 (mod 1843): 19<sup>96</sup> ≡ 874, perché modulo 19 la potenza vale 0. Allo stesso modo N<sup>11</sup> ≡ 0 (mod 3N) è falso: N divide N<sup>11</sup>, ma 3 no.",
  [51], 2, ["visto al tutorato"])
