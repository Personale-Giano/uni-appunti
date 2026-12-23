@@ dopo cap58.50
## Esercizio 10: quali sottoinsiemi di S_{7} sono sottogruppi
Gli esercizi 10-14 vengono dal quarto tutorato del canale A (teoria: capitoli 36, 38, 39, 40, 43, 45 e 53).

Testo. Dire quali sono sottogruppi di S_{7}: a) A = {π : π(4) = 5}; b) B = {π : π(6) = 6}; c) C = {π : π^{2} = id}.

a) **No**: id(4) = 4 ≠ 5, quindi il neutro non sta in A.

b) **Sì**. Neutro: id(6) = 6. Prodotto: se π(6) = 6 e σ(6) = 6, allora (π ∘ σ)(6) = π(6) = 6. Inverso: applicando π^{−1} a π(6) = 6 si ottiene 6 = π^{−1}(6).

c) **No**: (1 2) e (2 3) stanno in C, ma (1 2) ∘ (2 3) = (1 2 3), e (1 2 3)^{2} = (1 3 2) ≠ id. C contiene il neutro e gli inversi, ma non è chiuso.

Trappola d'esame: per dire «no» basta un controesempio a una sola condizione; per dire «sì» vanno verificate tutte.

## Esercizio 11: sottoinsiemi di G × G
Testo. G è un gruppo con neutro e. Quali sono sottogruppi di G × G? a) A = {(g, g) : g ∈ G}; b) B = {(g, g^{−1}) : g ∈ G}; c) C = {(g, e) : g ∈ G}.

a) **Sì**: (e, e) ∈ A; (g, g)(h, h) = (gh, gh) ∈ A; (g, g)^{−1} = (g^{−1}, g^{−1}) ∈ A.

b) **Solo se G è abeliano**. (g, g^{−1})(h, h^{−1}) = (gh, g^{−1}h^{−1}) sta in B se e solo se g^{−1}h^{−1} = (gh)^{−1} = h^{−1}g^{−1}. Questo vale per ogni g, h esattamente quando G è abeliano. Il neutro (e, e) e l'inverso (g^{−1}, g) di (g, g^{−1}) stanno sempre in B: l'unico problema è la chiusura. In S_{3} non funziona: con g = (1 2) e h = (2 3) si ha g^{−1}h^{−1} = (1 2 3), ma (gh)^{−1} = (1 3 2).

Attenzione: negli appunti del tutorato la risposta è «non è un sottogruppo», senza condizioni. Vale solo quando G non è abeliano: se G è abeliano, B è un sottogruppo.

c) **Sì**: (e, e) ∈ C; (g, e)(h, e) = (gh, e); (g, e)^{−1} = (g^{−1}, e). Inoltre g ↦ (g, e) è un isomorfismo G → C.

## Esercizio 12: i laterali di ⟨(1 2 3 4)⟩ in S_{4}
Testo. Trovare i laterali sinistri e destri di H = ⟨(1 2 3 4)⟩ in S_{4}.

H = {id, (1 2 3 4), (1 3)(2 4), (1 4 3 2)} ha 4 elementi: per Lagrange i laterali sono 24/4 = **6** per parte. Si parte da H, si prende un elemento non ancora comparso e lo si moltiplica per gli elementi di H (a sinistra di H per gH, a destra per Hg), fino a esaurire S_{4}.

Laterali sinistri gH:
- H
- (1 2)H = {(1 2), (2 3 4), (1 3 2 4), (1 4 3)}
- (1 3)H = {(1 3), (1 2)(3 4), (2 4), (1 4)(2 3)}
- (1 4)H = {(1 4), (1 2 3), (1 3 4 2), (2 4 3)}
- (2 3)H = {(2 3), (1 3 4), (1 2 4 3), (1 4 2)}
- (3 4)H = {(3 4), (1 2 4), (1 4 2 3), (1 3 2)}

Laterali destri Hg:
- H
- H(1 2) = {(1 2), (1 3 4), (1 4 2 3), (2 4 3)}
- H(1 3) = {(1 3), (1 4)(2 3), (2 4), (1 2)(3 4)}
- H(1 4) = {(1 4), (2 3 4), (1 2 4 3), (1 3 2)}
- H(2 3) = {(2 3), (1 2 4), (1 3 4 2), (1 4 3)}
- H(3 4) = {(3 4), (1 2 3), (1 3 2 4), (1 4 2)}

Le due partizioni sono diverse: coincidono solo H e il laterale di (1 3). Controllo utile: ogni elenco deve avere 4 elementi e nessuna permutazione può comparire in due laterali dello stesso tipo.

## Esercizio 13: omomorfismi ℤ → ℤ × ℤ
Testo. Quali sono omomorfismi (con la somma)? Per quelli che lo sono, dire se sono iniettivi e suriettivi. a) f(n) = (n − 1, n + 1); b) g(n) = (3n, 0); c) h(n) = (1, 5n); d) k(n) = (2n, −n).

a) e c) **No**: f(0) = (−1, 1) e h(0) = (1, 0), invece di (0, 0). Un omomorfismo manda sempre il neutro nel neutro: è il controllo più rapido.

b) **Sì**: g(n + m) = (3n + 3m, 0) = g(n) + g(m). Ker g = {0}, quindi è iniettivo. Non è suriettivo: Im g = {(3n, 0) : n ∈ ℤ} non contiene, per esempio, (0, 1).

d) **Sì**: k(n + m) = (2n + 2m, −n − m) = k(n) + k(m). Ker k = {0}, quindi è iniettivo. Non è suriettivo: (1, 1) richiederebbe 2n = 1, impossibile in ℤ.

## Esercizio 14: il gruppo con l'operazione rovesciata
Testo. (G, \*) è un gruppo e si pone x ∘ y = y \* x. Dimostrare che: a) (G, ∘) è un gruppo; b) f: (G, \*) → (G, ∘), f(g) = g^{−1}, è un isomorfismo.

a) Chiusura: x ∘ y = y \* x ∈ G. Associatività: (x ∘ y) ∘ z = z \* (y \* x) = (z \* y) \* x = x ∘ (y ∘ z). Il neutro e di \* va bene anche per ∘, perché y ∘ e = e \* y = y ed e ∘ y = y \* e = y. L'inverso di y è lo stesso y^{−1}: y ∘ y^{−1} = y^{−1} \* y = e, e così dall'altro lato.

b) f(g \* h) = (g \* h)^{−1} = h^{−1} \* g^{−1} = f(h) \* f(g) = f(g) ∘ f(h): è un omomorfismo. Se g^{−1} = e allora g = e, quindi Ker f = {e} e f è iniettiva. È suriettiva perché ogni g è f(g^{−1}).

Trappola d'esame: come funzione (G, \*) → (G, \*), g ↦ g^{−1} è un omomorfismo solo se G è abeliano, perché l'inverso rovescia l'ordine del prodotto.
