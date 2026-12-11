from comune import *

# ===================== 7. PERMUTAZIONI =====================
S = sezione("permutazioni", "Permutazioni", "σ", [16, 17, 18, 19, 20, 21, 47, 49])

V(S, "perm-def", "definizione", "Permutazioni e Sₙ",
  "Una permutazione di X è una biiezione X → X. S<sub>n</sub> = permutazioni di {1, …, n}. Tabella a due righe: sopra 1 … n, sotto le immagini; "
  "è una permutazione solo se la seconda riga contiene ogni numero una e una sola volta.",
  [16], 3, formula="|S<sub>n</sub>| = n!")

check("(12)(13) vs (13)(12)", norm(disj(comp([(1, 2), (1, 3)], 3))) == [(1, 3, 2)] and norm(disj(comp([(1, 3), (1, 2)], 3))) == [(1, 2, 3)])
V(S, "perm-composizione", "definizione", "Composizione: da destra a sinistra",
  "In σ ∘ τ (scritto anche στ) si applica <b>prima τ</b>, poi σ. Con più cicli si segue ogni numero attraverso i fattori, partendo da quello più a destra. "
  "La composizione è associativa, ha neutro id = (1), ogni permutazione ha l'inversa; non è commutativa per n ≥ 3.",
  [16, 37], 3, ["composizione"], formula="(σ ∘ τ)(x) = σ(τ(x))",
  esempio="(1 2) ∘ (1 3) = (1 3 2), mentre (1 3) ∘ (1 2) = (1 2 3).")

sig = [(1, 2, 4), (2, 7), (4, 5)]
tau = [(3, 5), (1, 2, 4, 7, 6), (1, 3, 5, 7)]
ps, pt = comp(sig, 7), comp(tau, 7)
check("verso sbagliato", disj(ps) == [(1, 2, 7, 4, 5)] and disj(comp_sx(sig, 7)) == [(1, 7, 2, 5, 4)]
      and norm(disj(pmul(ps, pt))) == [(2, 5, 6)] and norm(disj(pmul(pt, ps))) == [(1, 4, 6)] and norm(disj(pt)) == [(1, 5, 6), (2, 4, 7)])
V(S, "perm-trap-verso", "trappola", "Il verso sbagliato",
  "È l'errore più frequente. σ = (1 2 4)(2 7)(4 5), da destra a sinistra, dà (1 2 7 4 5); leggendo da sinistra a destra si otterrebbe (1 7 2 5 4), un'altra permutazione. "
  "Anche σ ∘ τ ≠ τ ∘ σ in generale: con τ = (3 5)(1 2 4 7 6)(1 3 5 7) = (1 5 6)(2 4 7) si ha σ ∘ τ = (2 5 6) e τ ∘ σ = (1 4 6).",
  [16, 47, 49], 3, ["composizione"])

V(S, "perm-cicli", "definizione", "Cicli e cicli disgiunti",
  "Un ciclo (i<sub>1</sub> i<sub>2</sub> … i<sub>ℓ</sub>), ℓ ≥ 2, manda i<sub>1</sub> → i<sub>2</sub> → … → i<sub>ℓ</sub> → i<sub>1</sub> e fissa il resto; ℓ è la lunghezza. "
  "Si scrive in ℓ modi: (1 3 7) = (3 7 1) = (7 1 3). Un 2-ciclo è uno <b>scambio</b>. Due cicli sono <b>disgiunti</b> se non hanno elementi in comune; cicli disgiunti <b>commutano</b>.",
  [16], 3)

al = comp([(1, 5, 6, 3), (2, 8, 4, 9, 7)], 9)
check("inversa alpha", norm(disj(pinv(al))) == norm([(1, 3, 6, 5), (2, 7, 9, 4, 8)]) and pmul(al, pinv(al)) == ident(9)
      and [al[i] for i in range(1, 10)] == [5, 8, 1, 9, 6, 3, 2, 4, 7])
V(S, "perm-inversa", "formula", "Inversa",
  "Ciclo: si legge al contrario. In cicli disgiunti: si inverte ogni ciclo (l'ordine dei cicli non conta). Prodotto qualunque: si invertono i fattori e se ne rovescia l'ordine. "
  "Tabella: si scambiano le due righe e si riordina.",
  [16, 47], 3, formula="(i<sub>1</sub> i<sub>2</sub> … i<sub>ℓ</sub>)<sup>−1</sup> = (i<sub>ℓ</sub> … i<sub>2</sub> i<sub>1</sub>),  (στ)<sup>−1</sup> = τ<sup>−1</sup>σ<sup>−1</sup>",
  esempio="α = (1 5 6 3)(2 8 4 9 7): α<sup>−1</sup> = (1 3 6 5)(2 7 9 4 8).")

c5 = comp([(2, 8, 4, 9, 7)], 9)
check("inversa 5-ciclo", norm(disj(pinv(c5))) == norm([(7, 9, 4, 8, 2)]) == [(2, 7, 9, 4, 8)] and pinv(c5) != c5)
V(S, "perm-trap-inversa", "trappola", "Invertire tutto il ciclo",
  "(2 8 4 9 7)<sup>−1</sup> = (7 9 4 8 2) = (2 7 9 4 8): non (2 8 4 9 7) e non «scambiare i primi due». Si rovescia l'ordine dei numeri dentro ogni ciclo, "
  "non solo l'ordine dei cicli; uno scambio è inverso di sé stesso.",
  [47, 49], 3)

m12 = {1: 7, 2: 9, 3: 11, 4: 1, 5: 6, 6: 2, 7: 5, 8: 4, 9: 12, 10: 3, 11: 10, 12: 8}
check("scomposizione 12", disj(m12) == [(1, 7, 5, 6, 2, 9, 12, 8, 4), (3, 11, 10)] and tipo(m12) == (9, 3))
V(S, "perm-scomposizione", "teorema", "Scomposizione in cicli disgiunti",
  "Ogni π ≠ id si scrive in modo essenzialmente unico (a meno dell'ordine) come prodotto di cicli a due a due disgiunti. "
  "Il ciclo che contiene a è a → π(a) → π(π(a)) → … fino a tornare ad a; poi si riparte da un numero non ancora usato.",
  [17], 3,
  esempio="1→7, 2→9, 3→11, 4→1, 5→6, 6→2, 7→5, 8→4, 9→12, 10→3, 11→10, 12→8: π = (1 7 5 6 2 9 12 8 4)(3 11 10), tipo (9, 3).")

cnt4 = Counter = __import__("collections").Counter
tipi_s4 = cnt4(tipo({i + 1: p[i] for i in range(4)}) for p in itertools.permutations(range(1, 5)))
check("tipi S4", tipi_s4 == {(4,): 6, (3,): 8, (2, 2): 3, (2,): 6, (): 1}
      and tipo(comp([(1, 3), (2, 4), (5, 6, 7)], 7)) == (3, 2, 2))
V(S, "perm-tipo", "definizione", "Tipo",
  "Le lunghezze dei cicli disgiunti in ordine decrescente, <b>senza i punti fissi</b>. La somma non supera n; se è minore ci sono punti fissi. "
  "Tipi di S<sub>4</sub>: (4), (3), (2, 2), (2) e l'identità, con 6, 8, 3, 6, 1 elementi (in tutto 24).",
  [17, 19], 3, esempio="(1 3)(2 4)(5 6 7) ha tipo (3, 2, 2).")

check("tipo da cicli non disgiunti", disj(comp([(1, 2, 3), (3, 4, 5), (1, 5)], 5)) == [(2, 3, 4, 5)] and disj(comp([(1, 3), (1, 2, 3)], 3)) == [(1, 2)])
V(S, "perm-trap-tipo", "trappola", "Il tipo si legge solo dai cicli disgiunti",
  "Le lunghezze dei fattori non disgiunti non dicono niente: (1 2 3)(3 4 5)(1 5) = (2 3 4 5), tipo (4); (1 3)(1 2 3) = (1 2), uno scambio. "
  "Al tutorato il tipo si scrive con gli 1, come (5, 1, 1); nel Quaderno si scrive (5).",
  [17, 47], 3)

om = comp([(1, 2, 3, 4, 5), (6, 7, 8), (9, 10)], 10)
check("periodi", periodo(al) == 20 and periodo(om) == 30 and periodo(ident(5)) == 1)
V(S, "perm-periodo", "teorema", "Periodo = mcm delle lunghezze",
  "per(π) = il minimo p &gt; 0 con π<sup>p</sup> = id. Un ℓ-ciclo ha periodo ℓ. Se π = c<sub>1</sub> ⋯ c<sub>r</sub> in cicli disgiunti, π<sup>m</sup> = c<sub>1</sub><sup>m</sup> ⋯ c<sub>r</sub><sup>m</sup>. "
  "Il periodo dipende solo dal tipo; per(id) = 1.",
  [18], 3, formula="per(π) = mcm(ℓ<sub>1</sub>, …, ℓ<sub>r</sub>)",
  esempio="α = (1 5 6 3)(2 8 4 9 7): mcm(4, 5) = 20. ω = (1 2 3 4 5)(6 7 8)(9 10): mcm(5, 3, 2) = 30.")

p1 = comp([(1, 6, 3, 7, 4), (3, 2, 5, 1)], 7)
check("periodo prodotto", norm(disj(p1)) == [(1, 7, 4), (2, 5, 6, 3)] and periodo(p1) == 12
      and periodo(comp([(1, 2, 3, 4), (5, 6)], 6)) == 4 and periodo(comp([(1, 2), (1, 3)], 3)) == 3)
V(S, "perm-trap-periodo-prodotto", "trappola", "Periodo: mcm sui cicli disgiunti, non prodotto",
  "(1 6 3 7 4)(3 2 5 1): non 5 · 4 = 20, perché 1 e 3 stanno in entrambi. Scomponendo si ha (1 7 4)(2 5 6 3), periodo mcm(3, 4) = 12. "
  "Anche con cicli disgiunti si usa il mcm, non il prodotto: (1 2 3 4)(5 6) ha periodo 4, non 8. E (1 2)(1 3) = (1 3 2) ha periodo 3, non mcm(2, 2) = 2.",
  [18], 3, ["periodo"])

c4 = comp([(1, 4, 6, 8)], 9); c3 = comp([(2, 5, 9)], 9)
check("potenze cicli", norm(disj(ppow(c4, 2))) == [(1, 6), (4, 8)] and norm(disj(ppow(c3, 2))) == [(2, 9, 5)]
      and 1000 % 7 == 6 and (-3) % 14 == 25 % 14 == 11)
V(S, "perm-potenze", "formula", "Potenze",
  "π<sup>k</sup> = π<sup>r</sup>, con r = resto di k diviso per(π); π<sup>−1</sup> = π<sup>p−1</sup>. In un ℓ-ciclo c<sup>k</sup> sposta ogni elemento di k posti; c<sup>k</sup> = id ⟺ ℓ | k. "
  "Il quadrato di un ciclo di lunghezza pari si spezza: (1 4 6 8)<sup>2</sup> = (1 6)(4 8); di lunghezza dispari no: (2 5 9)<sup>2</sup> = (2 9 5).",
  [18, 29, 49], 3, ["periodo"], formula="π<sup>a</sup> = π<sup>b</sup> ⟺ a ≡ b (mod per(π))",
  esempio="Periodo 7: π<sup>1000</sup> = π<sup>6</sup> (1000 = 7 · 142 + 6). Periodo 14: π<sup>−3</sup> = π<sup>25</sup> (−3 ≡ 25 ≡ 11 mod 14).")

s_, t_ = comp([(1, 2)], 3), comp([(1, 3)], 3)
st = pmul(s_, t_)
check("(st)^2", norm(disj(ppow(st, 2))) == [(1, 2, 3)] and pmul(ppow(s_, 2), ppow(t_, 2)) == ident(3))
V(S, "perm-trap-potenze", "trappola", "(στ)ᵏ = σᵏτᵏ solo se commutano",
  "π<sup>k</sup> = c<sub>1</sub><sup>k</sup>c<sub>2</sub><sup>k</sup> vale perché i cicli disgiunti commutano. Per permutazioni qualunque (στ)<sup>2</sup> ≠ σ<sup>2</sup>τ<sup>2</sup>: "
  "con σ = (1 2), τ = (1 3) si ha (στ)<sup>2</sup> = (1 2 3), mentre σ<sup>2</sup>τ<sup>2</sup> = id. Prima si scompone, poi si eleva.",
  [18], 2)

rho = comp([(1, 4, 6, 8), (2, 5, 9), (3, 7)], 9)
sg8 = comp([(1, 6, 7, 8, 2, 4, 3, 5)], 8)
check("esponenti", [k for k in range(12) if ppow(rho, k)[1] == 6 and ppow(rho, k)[2] == 9] == [2]
      and [h for h in range(64) if ppow(sg8, h)[5] == 1 and ppow(sg8, h)[2] == 3] == [])
V(S, "perm-esponenti", "metodo", "Quando πᵏ manda a in b",
  "Nel ciclo di a si contano i passi s da a fino a b: π<sup>k</sup>(a) = b ⟺ k ≡ s (mod ℓ). Con più condizioni si risolve il sistema sugli esponenti (che può essere impossibile).",
  [49], 2,
  esempio="ρ = (1 4 6 8)(2 5 9)(3 7): ρ<sup>k</sup>(1) = 6 ⟺ k ≡ 2 (mod 4); ρ<sup>k</sup>(2) = 9 ⟺ k ≡ 2 (mod 3); con 0 ≤ k &lt; 12 solo k = 2. "
          "σ = (1 6 7 8 2 4 3 5): σ<sup>h</sup>(5) = 1 e σ<sup>h</sup>(2) = 3 chiedono h ≡ 1 e h ≡ 2 (mod 8): nessun h.")


def periodi_possibili(n):
    def parts(m, mx):
        if m == 0:
            yield ()
            return
        for k in range(min(m, mx), 0, -1):
            for r in parts(m - k, k):
                yield (k,) + r
    return sorted({lcm(*p) for p in parts(n, n)})


check("periodi S6 S7", periodi_possibili(6) == [1, 2, 3, 4, 5, 6] and 8 not in periodi_possibili(7) and 10 in periodi_possibili(7))
V(S, "perm-periodi-possibili", "metodo", "Periodi possibili in Sₙ",
  "Si elencano i tipi (somma ≤ n) e si calcola il mcm. Per un periodo dato si cerca il tipo con somma minima.",
  [19], 2,
  esempio="In S<sub>6</sub> i periodi sono 1, 2, 3, 4, 5, 6 (il tipo (3, 2) dà 6). Il periodo 8 richiede un 8-ciclo (non c'è in S<sub>6</sub> né in S<sub>7</sub>); "
          "il periodo 10 c'è già in S<sub>7</sub>: (1 2 3 4 5)(6 7).")

check("4-cicli in S6", conta_tipo(6, (4,)) == 90 == F(6) // (F(2) * 4) and conta_tipo(5, (2,)) == comb(5, 2))
V(S, "perm-num-cicli", "formula", "Quanti ℓ-cicli in Sₙ",
  "Si scelgono ℓ numeri in ordine (D<sub>n,ℓ</sub>) e si divide per ℓ (i punti di partenza).",
  [17, 19], 3, formula="n!/((n − ℓ)! · ℓ)",
  esempio="4-cicli in S<sub>6</sub>: 360/4 = 90. Scambi in S<sub>n</sub>: (n su 2). 4-cicli in S<sub>4</sub>: 3! = 6.")

check("numero per tipo", conta_tipo(8, (3, 2, 2)) == formula_tipo(8, (3, 2, 2)) == 1680 and conta_tipo(8, (4, 4)) == 1260 == formula_tipo(8, (4, 4))
      and conta_tipo(8, (4, 3)) == 3360 and formula_tipo(9, (4, 3)) == 15120 == comb(9, 4) * 6 * comb(5, 3) * 2)
V(S, "perm-num-tipo", "formula", "Quante permutazioni di un tipo",
  "Se il tipo ha m<sub>j</sub> cicli di lunghezza j (contando come cicli di lunghezza 1 i punti fissi), si divide n! per la lunghezza di ogni ciclo e per m<sub>j</sub>! "
  "(i cicli della stessa lunghezza si possono riordinare). A scelte successive: (n su ℓ<sub>1</sub>) · (ℓ<sub>1</sub> − 1)! · …, e alla fine si divide per m<sub>j</sub>!. <i>Visto al tutorato</i>.",
  [49], 3, ["visto al tutorato"],
  formula="n! / (1<sup>m<sub>1</sub></sup> m<sub>1</sub>! · 2<sup>m<sub>2</sub></sup> m<sub>2</sub>! · 3<sup>m<sub>3</sub></sup> m<sub>3</sub>! ⋯)",
  esempio="S<sub>9</sub>, tipo (4, 3): 9!/(4 · 3 · 2!) = 15 120 (2 punti fissi danno 1<sup>2</sup> · 2!). S<sub>8</sub>: tipo (3, 2, 2): 8!/(3 · 2<sup>2</sup> · 2!) = 1680; "
          "tipo (4, 4): 8!/(4<sup>2</sup> · 2!) = 1260; tipo (4, 3): 8!/(4 · 3) = 3360.")

check("doppio conteggio", comb(8, 3) * 2 * comb(5, 2) * comb(3, 2) == 3360 == 2 * 1680)
V(S, "perm-trap-num-tipo", "trappola", "Cicli uguali: dividere per m!",
  "Per (3, 2, 2) in S<sub>8</sub>: (8 su 3) · 2 · (5 su 2) · (3 su 2) = 3360 conta ogni permutazione <b>due volte</b>, perché (1 2)(3 4) = (3 4)(1 2): "
  "si divide per 2! e si ottiene 1680. Tra cicli di lunghezze diverse non si divide.",
  [49], 3, ["visto al tutorato"])

check("scambi", comp([(1, 4), (1, 3), (1, 2)], 4) == comp([(1, 2, 3, 4)], 4) == comp([(3, 4), (2, 4), (1, 4)], 4)
      and comp([(1, 3), (1, 2)], 3) == comp([(1, 2, 3)], 3) == comp([(2, 3), (1, 3)], 3))
V(S, "perm-scambi", "formula", "Scrivere un ciclo con gli scambi",
  "Un ciclo di lunghezza ℓ è prodotto di ℓ − 1 scambi. Ogni permutazione è prodotto di scambi, ma la scrittura non è unica e gli scambi non commutano.",
  [19], 2, formula="(s<sub>1</sub> s<sub>2</sub> … s<sub>ℓ</sub>) = (s<sub>1</sub> s<sub>ℓ</sub>) ⋯ (s<sub>1</sub> s<sub>3</sub>)(s<sub>1</sub> s<sub>2</sub>)",
  esempio="(1 2 3 4) = (1 4)(1 3)(1 2) = (3 4)(2 4)(1 4); (1 2 3) = (1 3)(1 2) = (2 3)(1 3).")

check("(23)=(13)(12)(13)", comp([(1, 3), (1, 2), (1, 3)], 3) == comp([(2, 3)], 3) and comp([(1, 2)], 3) != comp([(2, 3)], 3))
V(S, "perm-trap-scambi", "trappola", "Non si cancellano scambi che non commutano",
  "(2 3) = (1 3)(1 2)(1 3): i due (1 3) non si cancellano, perché non commutano con (1 2). Uno scambio si scrive con 1, 3, 5, … scambi, mai con un numero pari.",
  [19, 20], 2)

V(S, "perm-parita", "teorema", "Parità",
  "Tutte le scritture di π come prodotto di scambi hanno un numero di scambi della stessa parità (teorema della parità): π è <b>pari</b> o <b>dispari</b>. "
  "id è pari, ogni scambio è dispari.",
  [20, 21], 3, ["parità"], formula="pari ∘ pari = pari,  dispari ∘ dispari = pari,  pari ∘ dispari = dispari ∘ pari = dispari")

p8 = comp([(1, 3, 5), (2, 4, 6, 8), (1, 2, 7)], 8)
check("parità esempi", (2 + 4 + 5) % 2 == 1 and disj(p8) == [(1, 4, 6, 8, 2, 7, 3, 5)] and not pari(p8)
      and all(pari(ppow(om, k)) == (k % 2 == 0) for k in range(1, 12)))
V(S, "perm-parita-calcolo", "formula", "Calcolare la parità",
  "Dal tipo: si contano gli scambi Σ(ℓ<sub>i</sub> − 1). Da un prodotto di cicli <b>anche non disgiunti</b>: si sommano i (ℓ − 1) dei fattori, senza scomporre. "
  "π<sup>−1</sup> ha la parità di π; π<sup>k</sup> è dispari solo se π è dispari e k è dispari.",
  [21, 49], 3, ["parità"], formula="π pari ⟺ Σ (ℓ<sub>i</sub> − 1) pari",
  esempio="Tipo (3, 5, 6): 2 + 4 + 5 = 11, dispari. (1 3 5)(2 4 6 8)(1 2 7): 2 + 3 + 2 = 7, dispari (è l'8-ciclo (1 4 6 8 2 7 3 5)). "
          "Con π, σ dispari e τ pari, τ<sup>3</sup> ∘ π ∘ σ<sup>2</sup> è dispari.")

p7 = comp([(1, 5, 3, 2), (2, 6, 4), (1, 7)], 7)
check("7-ciclo pari", disj(p7) == [(1, 7, 5, 3, 2, 6, 4)] and pari(p7) and pari(comp([(1, 2, 3)], 3)) and not pari(sg8))
V(S, "perm-trap-parita-ciclo", "trappola", "Ciclo di lunghezza dispari = permutazione pari",
  "Si contano gli scambi, non gli elementi: (1 2 3) = (1 3)(1 2) è <b>pari</b>; un 7-ciclo è pari (6 scambi); un 8-ciclo è dispari. La parità di un ciclo è contraria a quella della sua lunghezza.",
  [21, 49], 3, ["parità"])

perm5 = [{i + 1: p[i] for i in range(5)} for p in itertools.permutations(range(1, 6))]
check("A5 metà", sum(pari(p) for p in perm5) == 60)
V(S, "perm-alterno", "teorema", "Pari e dispari: metà e metà",
  "Per n ≥ 2 le permutazioni pari (A<sub>n</sub>) e le dispari sono n!/2 ciascuna: π ↦ π ∘ (1 2) è una biiezione tra le due. A<sub>n</sub> è un sottogruppo di S<sub>n</sub> "
  "(gruppo alterno); le dispari no (non contengono id e non sono chiuse).",
  [21, 40], 2, ["parità"], formula="|A<sub>n</sub>| = n!/2",
  esempio="A<sub>3</sub> = {id, (1 2 3), (1 3 2)}; |A<sub>4</sub>| = 12; S<sub>5</sub> ha 60 pari e 60 dispari.")

se = comp([(1, 2), (5, 9, 4), (4, 2, 7), (9, 5, 6, 2, 3)], 9)
check("esame 13 gen 2026", disj(se) == [(1, 2, 3, 4), (5, 6, 7)] and periodo(se) == 12 and not pari(se)
      and norm(disj(pinv(se))) == norm([(1, 4, 3, 2), (5, 7, 6)]) and norm(disj(ppow(se, 8))) == [(5, 7, 6)]
      and norm(disj(ppow(se, 4))) == [(5, 6, 7)] and formula_tipo(9, (4, 3)) == 15120)
V(S, "perm-esempio-esame", "esempio", "Problema tipo (13 gennaio 2026)",
  "σ = (1 2)(5 9 4)(4 2 7)(9 5 6 2 3) ∈ S<sub>9</sub>. Da destra a sinistra: σ = (1 2 3 4)(5 6 7), tipo (4, 3), periodo 12, dispari (3 + 2 = 5 scambi). "
  "σ<sup>−1</sup> = (1 4 3 2)(5 7 6). σ<sup>8</sup> = (1 2 3 4)<sup>8</sup>(5 6 7)<sup>8</sup> = (5 6 7)<sup>2</sup> = (5 7 6). Permutazioni dello stesso tipo: 15 120. "
  "H = {id, σ<sup>8</sup>} non è un sottogruppo, perché (σ<sup>8</sup>)<sup>2</sup> = σ<sup>4</sup> = (5 6 7) ∉ H; il più piccolo che lo contiene è ⟨σ<sup>8</sup>⟩ = {id, (5 7 6), (5 6 7)}.",
  [17, 18, 21, 49], 3, ["tipo esame"])

check("PDF 1 luglio", norm(disj(ppow(sg8, 3))) == norm([(1, 8, 3, 6, 2, 5, 7, 4)]) and norm(disj(ppow(sg8, 5))) == norm([(1, 4, 7, 5, 2, 6, 3, 8)])
      and pmul(ppow(sg8, 3), ppow(sg8, 5)) == ident(8) and sg8 == comp([(1, 3, 5), (1, 2, 4), (1, 6, 7, 8)], 8))
V(S, "perm-trap-pdf", "trappola", "Anche le soluzioni ufficiali sbagliano",
  "Nel PDF delle soluzioni (1 luglio 2026), per σ = (1 3 5)(1 2 4)(1 6 7 8) = (1 6 7 8 2 4 3 5), σ<sup>3</sup> e σ<sup>5</sup> sono scritte male: "
  "σ<sup>3</sup> = (1 8 3 6 2 5 7 4), σ<sup>5</sup> = (1 4 7 5 2 6 3 8). Controllo rapido: σ<sup>3</sup> ∘ σ<sup>5</sup> = σ<sup>8</sup> deve dare id.",
  [18], 2)
