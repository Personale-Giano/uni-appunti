@@ dopo cap3.18
**Esempio (lezione 2026).** Un passo giusto con la base falsa: «tutti i cavalli sono bianchi». Passo: se n cavalli qualsiasi sono sempre bianchi, lo sono anche n + 1, perché togliendone uno i rimanenti n sono bianchi, e togliendone un altro si vede che è bianco anche il primo. Il passo è corretto, ma la base n = 1 è falsa: un cavallo può essere nero. Senza la base non si è dimostrato niente.

@@ dopo cap9.16
**Trappola d'esame (lezione 2026).** La regola x ↦ x da sola non basta per dire «identità»: dominio e codominio devono essere lo stesso insieme. L'inclusione j : ℤ → ℝ, j(x) = x, non è né id_{ℤ} né id_{ℝ}. Infatti id_{ℝ} ∘ id_{ℤ} non è definita (id_{ℤ} arriva in ℤ, id_{ℝ} parte da ℝ), mentre id_{ℝ} ∘ j ∘ id_{ℤ} si può fare ed è j.

@@ dopo cap9.49
**Esempio (lezione 2026).** Se di x² si tiene il ramo negativo, f : (−∞, 0] → [0, +∞), f(x) = x², l'inversa è g(y) = −√y, non √y. Controllo: f(g(y)) = (−√y)² = y, e g(f(x)) = −√(x²) = −|x| = x, perché x ≤ 0. Il segno dell'inversa si sceglie guardando il dominio di f: g deve arrivare lì.

@@ dopo cap9.66
**Esempio (lezione 2026).** Dipende anche dall'operazione, non solo dal sottoinsieme: gli interi negativi sono chiusi rispetto alla somma, ma non rispetto al prodotto, perché (−1) · (−2) = 2 non è negativo.

@@ dopo cap10.43
**Trappola d'esame (lezione 2026).** Non confondere tre conteggi. Con A = {1, 2, 3} e B = {4, 5}:
- le coppie di A × B sono 3 · 2 = 6;
- i sottoinsiemi di A × B sono 2⁶ = 64;
- le funzioni A → B sono solo 2³ = 8: sono i sottoinsiemi con esattamente una coppia per ogni elemento di A.

@@ dopo cap12.14
**Osservazione (lezione 2026).** Perché le due forme della definizione di infinito dicono la stessa cosa:
- se g : A → B è biettiva, con B sottoinsieme proprio di A, si compone con l'inclusione j : B → A: j ∘ g : A → A è iniettiva e ha immagine B ≠ A, quindi non è suriettiva;
- se f : A → A è iniettiva ma non suriettiva, B = f(A) è un sottoinsieme proprio e a ↦ f(a) è una biiezione da A a B.

@@ dopo cap14.56
**Scorciatoia (lezione 2026).** Si può anche contare direttamente: dopo N passi x = d − s = N − 2s, quindi x ha la stessa parità di N e sta tra −N e N. I punti di arrivo sono tutti e soli questi, e sono N + 1. Con 300 passi: i numeri pari tra −300 e 300, zero compreso, cioè 301.

@@ dopo cap14.61
**Metodo (lezione 2026).** Per accorgersi dell'errore basta una stima. Dopo 543 passi le due coordinate stanno tra −543 e 543, quindi i punti di arrivo sono al massimo 1087² = 1 181 569: 26 979 680 è impossibile. Dopo un conteggio conviene sempre confrontare il risultato con un limite facile.

@@ dopo cap15.30
**Esempio (lezione 2026).** Quanti termini ha lo sviluppo di (x + y + z + w)^{83}, dopo aver sommato quelli simili? Qui non si chiedono i coefficienti, ma quanti monomi diversi compaiono: sono i monomi di grado 83 in 4 variabili, cioè combinazioni con ripetizione (capitolo 14): (83 + 4 − 1 su 4 − 1) = (86 su 3) = (86 · 85 · 84)/6 = 102 340. Controllo su un caso piccolo: (x + y + z)² ha (4 su 2) = 6 termini, x², y², z², xy, xz, yz; il coefficiente 2 dei doppi prodotti non cambia il conteggio.

@@ dopo cap15.39
**Osservazione (lezione 2026).** La biiezione α vale anche se A è infinito. Con A = ℕ, i sottoinsiemi di ℕ corrispondono alle successioni di 0 e 1; poiché 𝒫(ℕ) non è numerabile (capitolo 12), non lo sono nemmeno queste successioni. È l'idea per cui ℝ non è numerabile: i numeri reali si scrivono in base 2 con successioni di 0 e 1 (i dettagli non sono richiesti).
