# 53. Nucleo, immagine e isomorfismi

## Immagine e controimmagine di un sottogruppo
Qui f: G_{1} → G_{2} è un omomorfismo di gruppi (capitolo 45), e_{1} ed e_{2} sono gli elementi neutri. Si usa la notazione moltiplicativa (capitolo 37).

Le tre proprietà di base si dimostrano in poche righe:
- **f(e_{1}) = e_{2}**: da e_{1} = e_{1}e_{1} segue f(e_{1}) = f(e_{1})f(e_{1}); si cancella f(e_{1}) (capitolo 38) e resta e_{2} = f(e_{1});
- **f(x^{−1}) = f(x)^{−1}**: f(x)f(x^{−1}) = f(x x^{−1}) = f(e_{1}) = e_{2};
- **f(x^{n}) = f(x)^{n}** per ogni n ∈ ℤ: per n ≥ 0 si applica ripetutamente la definizione, per n negativo si usa il punto precedente.

Per una funzione tra insiemi, l'immagine di Z ⊆ X è f(Z) = {f(x) : x ∈ Z} e la controimmagine di W ⊆ Y è f^{−1}(W) = {x ∈ X : f(x) ∈ W} (capitolo 7). La controimmagine esiste sempre, anche se f non ha inversa. In generale Z ⊆ f^{−1}(f(Z)), con uguaglianza se f è iniettiva, e f(f^{−1}(W)) ⊆ W, con uguaglianza se f è suriettiva.

**Proposizione.** Se H ≤ G_{1}, allora f(H) ≤ G_{2}. Se K ≤ G_{2}, allora f^{−1}(K) ≤ G_{1}.

**Dimostrazione.** Si usa il criterio dei sottogruppi (capitolo 40): insieme non vuoto e chiuso per x y^{−1}.
- f(H) contiene f(e_{1}) = e_{2}. Se h = f(x) e k = f(y) con x, y ∈ H, allora h k^{−1} = f(x)f(y^{−1}) = f(x y^{−1}), e x y^{−1} ∈ H: quindi h k^{−1} ∈ f(H).
- f^{−1}(K) contiene e_{1}, perché f(e_{1}) = e_{2} ∈ K. Se f(x), f(y) ∈ K, allora f(x y^{−1}) = f(x)f(y)^{−1} ∈ K: quindi x y^{−1} ∈ f^{−1}(K). ∎

## Nucleo e immagine
I due casi più importanti si ottengono con H = G_{1} e con K = {e_{2}}.

**Definizione.** L'**immagine** di f è Im f = f(G_{1}) = {f(x) : x ∈ G_{1}}. Il **nucleo** di f è Ker f = f^{−1}({e_{2}}) = {x ∈ G_{1} : f(x) = e_{2}}.

(In parole povere: l'immagine è quello che f riesce a produrre; il nucleo è tutto ciò che f schiaccia sull'elemento neutro.)

Per la proposizione precedente, **Ker f ≤ G_{1}** e **Im f ≤ G_{2}**. Tre esempi:
- **Riduzione modulo N**, f: ℤ → ℤ_{N}, k ↦ [k]_{N}. È suriettiva, quindi Im f = ℤ_{N}. Il nucleo è {k : [k]_{N} = [0]_{N}} = {k : N | k} = Nℤ.
- **Segno**, sg: S_{n} → {1, −1}. Per n ≥ 2 è Im sg = {1, −1}, e Ker sg = A_{n}, il gruppo alterno (capitolo 40).
- **Esponenziale**, exp: (ℝ, +) → (ℝ^{×}, ·), x ↦ e^{x}. Im exp = {y ∈ ℝ : y > 0}; Ker exp = {x : e^{x} = 1} = {0}.

Trappola d'esame: il nucleo si calcola con il neutro del **codominio**. In (ℤ_{N}, +) è [0], in (ℝ^{×}, ·) è 1.

## Quando un omomorfismo è iniettivo
**Teorema (iniettività).** Un omomorfismo f è iniettivo se e solo se Ker f = {e_{1}}.

(In parole povere: per sapere se f confonde due elementi basta guardare quanti finiscono sul neutro.)

**Dimostrazione.** «⟹»: f(e_{1}) = e_{2}; se f è iniettiva, nessun altro elemento va in e_{2}. «⟸»: sia f(x) = f(y). Allora f(x y^{−1}) = f(x)f(y)^{−1} = e_{2}, quindi x y^{−1} ∈ Ker f = {e_{1}}, cioè x = y. ∎

Negli esempi: la riduzione modulo N non è iniettiva se N ≠ 0, perché Nℤ ≠ {0}; sg non è iniettiva se n ≥ 3, perché |A_{n}| = n!/2 ≥ 3 (per n = 2 invece lo è); exp è iniettiva.

Il nucleo dice anche **quali** elementi hanno la stessa immagine.

**Proposizione.** Per x, a ∈ G_{1} si ha f(x) = f(a) se e solo se x = ak con k ∈ Ker f.

**Dimostrazione.** f(x) = f(a) ⟺ f(a)^{−1}f(x) = e_{2} ⟺ f(a^{−1}x) = e_{2} ⟺ a^{−1}x ∈ Ker f ⟺ x ∈ a Ker f. ∎

Quindi la controimmagine di u ∈ G_{2} è **vuota** se u ∉ Im f; altrimenti è il laterale a Ker f (capitolo 43), dove a è un elemento qualsiasi con f(a) = u. Esempio: per la riduzione f: ℤ → ℤ_{5}, f^{−1}({[2]}) = 2 + 5ℤ.

## I nomi degli omomorfismi
**Definizione.** Un omomorfismo f: G_{1} → G_{2} si dice:
- **monomorfismo** se è iniettivo;
- **epimorfismo** se è suriettivo;
- **isomorfismo** se è biiettivo;
- **endomorfismo** se G_{1} = G_{2};
- **automorfismo** se è un endomorfismo biiettivo.

(In parole povere: «mono» non schiaccia, «epi» copre tutto, «iso» fa le due cose insieme.)

Esempio di automorfismo: fissato x ∈ G, il **coniugio** c_{x}(g) = x g x^{−1}. È un omomorfismo perché x g h x^{−1} = (x g x^{−1})(x h x^{−1}), ed è biiettivo perché ha per inversa c_{x^{−1}}. Invece k ↦ 3k su ℤ è un endomorfismo iniettivo ma non suriettivo.

## Gruppi isomorfi
**Definizione.** Due gruppi G_{1} e G_{2} si dicono **isomorfi**, e si scrive G_{1} ≅ G_{2}, se esiste un isomorfismo f: G_{1} → G_{2}.

(In parole povere: sono lo stesso gruppo con i nomi degli elementi cambiati.)

**Proposizione.** Se f è un isomorfismo, anche f^{−1}: G_{2} → G_{1} è un isomorfismo.

**Dimostrazione.** f^{−1} è biiettiva. Dati u, v ∈ G_{2}, siano x = f^{−1}(u) e y = f^{−1}(v): allora f(xy) = uv, cioè f^{−1}(uv) = xy = f^{−1}(u)f^{−1}(v). ∎

Due gruppi isomorfi hanno le stesse proprietà di gruppo: stesso numero di elementi (in particolare uno è finito se lo è l'altro), uno è abeliano se lo è l'altro, uno è ciclico se lo è l'altro (capitolo 54). Per dimostrare che due gruppi **non** sono isomorfi basta trovare una proprietà che uno ha e l'altro no.

Esempio: exp è un isomorfismo tra (ℝ, +) e il gruppo moltiplicativo dei reali positivi, con inversa il logaritmo. Controesempio: S_{3} e ℤ_{6} hanno 6 elementi ma non sono isomorfi, perché ℤ_{6} è abeliano e S_{3} no.

Trappola d'esame: avere lo stesso numero di elementi serve solo a non escludere l'isomorfismo, non basta a concluderlo.

## L'esempio da sapere: da ℤ_{m} a ℤ_{n}
Siano m, n ≥ 2 con **n | m** e sia f: ℤ_{m} → ℤ_{n}, [a]_{m} ↦ [a]_{n}.

**Buona definizione.** Il risultato non deve dipendere dal rappresentante: se [a]_{m} = [a']_{m} allora m | a − a'; poiché n | m, anche n | a − a', cioè [a]_{n} = [a']_{n}.

L'ipotesi n | m è necessaria. Con m = 5 e n = 3 si ha [0]_{5} = [5]_{5}, ma [0]_{3} ≠ [5]_{3} = [2]_{3}: la formula non definisce una funzione.

**Proprietà.** f è un omomorfismo additivo, perché f([a] + [b]) = [a + b]_{n} = [a]_{n} + [b]_{n}. È sempre suriettiva. Se m = n è l'identità; se m > n non è iniettiva.

Esempio: per f: ℤ_{45} → ℤ_{9} il nucleo è fatto dalle classi con 9 | a, cioè Ker f = {[0], [9], [18], [27], [36]}.

## La versione con gli invertibili
Sempre con n | m si considera g: ℤ_{m}^{×} → ℤ_{n}^{×}, [a]_{m} ↦ [a]_{n}, con il prodotto.
- Arriva davvero in ℤ_{n}^{×}: se MCD(a, m) = 1 e n | m, allora MCD(a, n) = 1.
- È ben definita per lo stesso motivo di f.
- È un omomorfismo: g([a][b]) = [ab]_{n} = [a]_{n}[b]_{n}.
- È suriettiva: il fatto non è banale e si accetta senza dimostrazione.

Esempio: per g: ℤ_{45}^{×} → ℤ_{9}^{×} il nucleo è fatto dagli invertibili con a ≡ 1 (mod 9). Tra 1, 10, 19, 28, 37 si scarta 10, che non è coprimo con 45: **Ker g = {[1], [19], [28], [37]}**. Poiché Ker g ≠ {[1]}, g non è iniettiva. I conti tornano: φ(45) = 24, φ(9) = 6 e ogni immagine ha 4 controimmagini.

Trappola d'esame: nel nucleo di g si cercano le classi congrue a 1, non a 0, e solo tra quelle invertibili.
