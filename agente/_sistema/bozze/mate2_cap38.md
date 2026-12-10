# 38. Proprietà fondamentali dei gruppi

## Quattro fatti che valgono in ogni gruppo

Lavorando in un gruppo generico (G, \*), senza sapere se sono numeri, permutazioni o classi resto, si possono dimostrare alcune proprietà che poi valgono in tutti gli esempi. Di seguito si usa la notazione moltiplicativa (capitolo 37): gh = g \* h, inverso g^{−1}, neutro e.

**Proposizione.** Sia (G, \*) un gruppo. Allora:

1. l'elemento neutro è unico;
2. per ogni x ∈ G l'inverso di x è unico (si indica x^{−1});
3. per ogni x, y ∈ G si ha (x \* y)^{−1} = y^{−1} \* x^{−1};
4. valgono le **leggi di cancellazione** sinistra e destra: x \* y = x \* z ⟹ y = z, e x \* y = z \* y ⟹ x = z.

(In parole povere: in un gruppo c'è un solo «elemento che non cambia niente», ogni elemento ha un solo «contrario», per disfare un prodotto si disfano i fattori in ordine inverso, e si può «semplificare» un fattore comune.)

Dimostrazione.

1. (Dagli appunti del docente.) Siano e ed e' due elementi neutri. Allora e \* e' = e', perché e è neutro; e e \* e' = e, perché e' è neutro. Quindi e = e'.
2. (Dimostrazione non negli appunti del docente: lasciata vuota nel PDF; qui scritta in modo standard.) Siano y e y' due inversi di x, cioè x \* y = y \* x = e e x \* y' = y' \* x = e. Allora y = y \* e = y \* (x \* y') = (y \* x) \* y' = e \* y' = y', usando l'associatività.
3. (Anche questa non è negli appunti del docente: scritta in modo standard.) Basta verificare che y^{−1} \* x^{−1} sia un inverso di x \* y, perché l'inverso è unico per il punto 2: (x \* y) \* (y^{−1} \* x^{−1}) = x \* (y \* y^{−1}) \* x^{−1} = x \* e \* x^{−1} = x \* x^{−1} = e, e analogamente (y^{−1} \* x^{−1}) \* (x \* y) = e.
4. (Dagli appunti del docente.) Se x \* y = x \* z, si moltiplica a sinistra per x^{−1}: x^{−1} \* (x \* y) = x^{−1} \* (x \* z). Per associatività (x^{−1} \* x) \* y = (x^{−1} \* x) \* z, cioè e \* y = e \* z, quindi y = z. La cancellazione a destra è analoga (si moltiplica a destra per y^{−1}). ∎

Esempio di (3) (non dagli appunti del docente). In S_{3} (composizione da destra a sinistra) siano σ = (1 2) e τ = (1 2 3). Allora σ ∘ τ = (2 3), il cui inverso è (2 3). D'altra parte τ^{−1} = (1 3 2), σ^{−1} = (1 2), e τ^{−1} ∘ σ^{−1} = (1 3 2) ∘ (1 2) = (2 3): coincide. Invece σ^{−1} ∘ τ^{−1} = (1 2) ∘ (1 3 2) = (1 3), diverso: l'ordine va invertito.

La regola (3) è la stessa delle funzioni composte: l'inversa di f ∘ g è g^{−1} ∘ f^{−1} (capitolo 9). Anche la cancellazione (4) ha un significato semplice: «semplificare» x vuol dire moltiplicare per x^{−1} dallo stesso lato, e la dimostrazione usa proprio l'associatività per spostare le parentesi.

Altre due conseguenze utili (non dagli appunti del docente). L'inverso dell'inverso è l'elemento stesso: (x^{−1})^{−1} = x, perché x è un inverso di x^{−1} e l'inverso è unico. L'equazione a \* x = b ha l'unica soluzione x = a^{−1} \* b (si moltiplica a sinistra per a^{−1}; unicità per la cancellazione).

Trappola d'esame (non dagli appunti del docente): la legge di cancellazione vale nei gruppi, non in tutti i monoidi. In (ℤ_{6}, ·), che è un monoide ma non un gruppo, [2][1] = [2][4] = [2] ma [1] ≠ [4]: non si può «semplificare» [2] perché non è invertibile. In ℤ_{6}^{×} = {[1], [5]} invece la semplificazione funziona.

Inoltre nella cancellazione si semplifica solo dallo stesso lato: da x \* y = z \* x non segue y = z (se il gruppo non è commutativo).

## Come si usa

Le proprietà permettono di risolvere senza calcoli esercizi tipici (esempi aggiunti, non dagli appunti del docente):

- «Dimostrare che in un gruppo l'equazione x \* x = x ha come unica soluzione l'elemento neutro»: da x \* x = x = x \* e, per cancellazione x = e (cancellando x a sinistra).
- «Dimostrare che se G è un gruppo in cui g \* g = e per ogni g ∈ G, allora G è abeliano»: per ogni x, y vale x \* y = (x \* y)^{−1} = y^{−1} \* x^{−1} = y \* x, usando (3) e il fatto che ogni elemento coincide con il proprio inverso. (Esercizio aggiunto, non dagli appunti del docente.)
- In ℤ_{12}^{×} = {[1], [5], [7], [11]} ogni elemento coincide con il proprio inverso (1, 25, 49, 121 sono tutti ≡ 1 mod 12), quindi per l'esercizio precedente il gruppo è abeliano (cosa già nota, perché il prodotto in ℤ_{12} è commutativo).
