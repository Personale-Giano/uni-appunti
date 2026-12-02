# 72. L'Angolo e i Vettori Ortogonali
## Da dove si riparte
La lezione 21 si apre (registrazione 2025) con un riepilogo della lezione precedente: V è uno spazio vettoriale reale, g : V × V → ℝ è un prodotto scalare **definito positivo** (g(v, v) > 0 per ogni v ≠ 0), la norma è ‖v‖ = √g(v, v) (cap. 70) e la distanza fra due punti è d(P, Q) = ‖P − Q‖ (cap. 71; alla lavagna è scritta P − Q invece di Q − P, ma per la simmetria della distanza è la stessa cosa). Alla lavagna il prodotto scalare si scrive g(v, w), come nei capitoli precedenti; le dispense usano anche ⟨v, w⟩.

In tutto il capitolo g è definito positivo: l'angolo usa la norma, e la norma ha senso solo con questa ipotesi.

## Cauchy-Schwarz e l'angolo, alla lavagna
Il docente riscrive la **disuguaglianza di Cauchy-Schwarz**: per ogni v, w ∈ V

|g(v, w)| ≤ ‖v‖ · ‖w‖.

La dimostrazione è quella del cap. 70 (lezione 20); in questa lezione è solo richiamata. Se v, w ≠ 0 si può dividere per ‖v‖ · ‖w‖ > 0 e si ottiene

| g(v, w) / (‖v‖ · ‖w‖) | ≤ 1,

quindi esiste un unico ϑ ∈ [0, π] con cos ϑ = g(v, w) / (‖v‖ · ‖w‖). Da qui la definizione di **angolo** fra v e w, la stessa del cap. 71 (Def. 20.12): l'unico ϑ ∈ [0, π] tale che

cos ϑ = g(v, w) / (‖v‖ · ‖w‖).

(In parole povere, come nel cap. 71: il prodotto scalare diviso le due lunghezze è il coseno dell'angolo.)

**Precisazione.** Alla lavagna la definizione comincia con «Dati v, w ∈ V», senza ripetere che devono essere **non nulli** (detto solo nella riga prima) e che g deve essere definito positivo (detto nel riepilogo iniziale). Entrambe le ipotesi servono: con v = 0 si dividerebbe per ‖v‖ = 0, e senza g definito positivo la norma non esisterebbe.

## Il prodotto euclideo dà l'angolo di sempre
**Osservazione (alla lavagna, registrazione 2025; nelle dispense non c'è).** Il docente ricorda che in fisica il lavoro compiuto da una forza è un prodotto scalare euclideo fra due vettori; lì lo spazio è ℝ² o ℝ³ e i vettori sono frecce. In quel contesto il prodotto scalare euclideo si può anche definire con la formula della fisica (• indica il prodotto scalare euclideo, come alla lavagna)

v • w = ‖v‖ · ‖w‖ · cos ϑ,

dove ϑ è l'angolo "col goniometro" fra le due frecce (alla lavagna c'è il disegno di due frecce v e w con l'angolo ϑ fra loro). Dividendo per ‖v‖ · ‖w‖ si ottiene esattamente cos ϑ = (v • w) / (‖v‖ · ‖w‖), cioè la formula della definizione. Quindi, per V = ℝ³ (o ℝ²) con il prodotto euclideo, l'angolo definito sopra **coincide con il concetto classico di angolo**. La definizione generale non inventa niente di nuovo: estende a ogni prodotto scalare definito positivo l'angolo che si conosce già.

## Un esempio: e₁ ed e₂ non sono sempre perpendicolari
**Esempio (alla lavagna, registrazione 2025).** Sia S = ( 2 1 ; 1 2 ) e g_{S}(v, w) = ᵗv S w il prodotto scalare associato su ℝ² (cap. 66). Si vuole l'angolo ϑ fra e_{1} = (1, 0) ed e_{2} = (0, 1) rispetto a g_{S}.

Il docente fa notare che con la base canonica i conti si leggono direttamente nella matrice, perché g_{S}(e_{i}, e_{j}) = S_{ij} (alla lavagna è cerchiata l'entrata S_{12}):
- g_{S}(e_{1}, e_{2}) = (1 0) · S · ᵗ(0 1) = S_{12} = 1;
- ‖e_{1}‖ = √g_{S}(e_{1}, e_{1}) = √S_{11} = √2;
- ‖e_{2}‖ = √g_{S}(e_{2}, e_{2}) = √S_{22} = √2.

Quindi

cos ϑ = 1 / (√2 · √2) = 1/2,   ϑ = π/3.

Il docente avverte (registrazione 2025): con il prodotto euclideo e_{1} ed e_{2} formerebbero un angolo di 90°, ma con g_{S} bisogna "fidarsi della formula". Spesso il coseno viene un valore "strano", e allora ci si può fermare a "ϑ è l'angolo il cui coseno è …"; qui cos ϑ = 1/2 dà 60°, e alla lavagna c'è la circonferenza goniometrica con l'angolo π/3.

È lo stesso prodotto scalare dell'Esercizio 20.13 (cap. 71, punto 3), dove si è anche dimostrato che g_{S} è definito positivo; alla lavagna questa verifica non è ripetuta, ma è ciò che rende legittimo il conto (controllo: gli autovalori di S sono 1 e 3, entrambi positivi). La morale, che il disegno alla lavagna fa vedere: e_{1} ed e_{2} sono perpendicolari per il prodotto euclideo, ma per g_{S} formano un angolo di π/3, cioè 60°. **L'angolo, come la lunghezza, dipende dal prodotto scalare.**

## Vettori ortogonali
Il caso più importante è l'angolo retto: cos(π/2) = 0, quindi l'angolo è retto esattamente quando il prodotto scalare è zero.

**Definizione.** Due vettori v, w ∈ V si dicono **ortogonali** (o **perpendicolari**) se

g(v, w) = 0.

(In parole povere: due vettori sono ortogonali quando il loro prodotto scalare fa zero; se nessuno dei due è nullo, vuol dire che formano un angolo retto. Con il prodotto euclideo è la solita perpendicolarità, come quella fra i due lati di un quadrato.)

**Precisazione.** Alla lavagna la definizione è «hanno angolo ϑ = π/2 ⟺ g(v, w) = 0». L'equivalenza vale solo per v, w ≠ 0, perché l'angolo con il vettore nullo non è definito. Le dispense (§21.A) prendono come definizione g(v, w) = 0, che ha senso sempre: con questa scelta il vettore nullo è ortogonale a ogni vettore, perché g(0, w) = 0 per la bilinearità.

A voce il docente sottolinea (registrazione 2025) che i vettori ortogonali compaiono ogni volta che c'è di mezzo un prodotto scalare, perché danno direzioni "in qualche senso indipendenti" l'una dall'altra; torneranno con le basi ortogonali (cap. 75).

**Esempio (Esempio 21.2 delle dispense).** In ℝⁿ con il prodotto euclideo, e_{i} • e_{j} = 0 per i ≠ j: i vettori della base canonica sono ortogonali a due a due. Con g_{S} dell'esempio precedente, invece, g_{S}(e_{1}, e_{2}) = 1 ≠ 0: e_{1} ed e_{2} non sono ortogonali per g_{S}.

**Esempio (aggiunto, controllato).** In ℝ² con il prodotto euclideo, (2, 1) e (−1, 2) sono ortogonali: 2 · (−1) + 1 · 2 = 0. Lo stesso trucco funziona sempre: (a, b) • (−b, a) = −ab + ba = 0. Il cap. 73 mostra che i multipli di (−b, a) sono **tutti** i vettori ortogonali a (a, b).

## Sottospazi ortogonali
L'idea si estende dai vettori ai sottospazi (≤ significa "è sottospazio di").

**Definizione.** Due sottospazi U_{1}, U_{2} ≤ V si dicono **ortogonali** se

g(u_{1}, u_{2}) = 0   per ogni u_{1} ∈ U_{1} e per ogni u_{2} ∈ U_{2}.

(In parole povere: ogni vettore del primo sottospazio è perpendicolare a ogni vettore del secondo. L'immagine è quella di un pavimento e di un palo piantato dritto: il palo è perpendicolare a ogni direzione del pavimento.)

A voce (registrazione 2025): ogni coppia di vettori, uno in U_{1} e l'altro in U_{2}, deve formare un angolo di 90°. Alla lavagna c'è proprio questo disegno, con «V = ℝ³»: un piano U_{1} attraversato da una retta U_{2} perpendicolare, con il segno dell'angolo retto.

**Esempio (aggiunto, controllato).** In ℝ³ con il prodotto euclideo, il piano U_{1} = Span(e_{1}, e_{2}) (il "pavimento" z = 0) e la retta U_{2} = Span(e_{3}) (l'asse z) sono ortogonali: un vettore di U_{1} è (x, y, 0), uno di U_{2} è (0, 0, z), e il loro prodotto è x · 0 + y · 0 + 0 · z = 0.

**Trabocchetto d'esame (aggiunto).** Per gli spazi la condizione deve valere per **tutte** le coppie, non basta trovarne una. Il piano z = 0 e la retta Span(1, 0, 1) non sono ortogonali, anche se e_{2} ∈ U_{1} è perpendicolare a (1, 0, 1): basta e_{1} • (1, 0, 1) = 1 ≠ 0 per negarlo. Per controllare che due sottospazi siano ortogonali basta però verificarlo su una base di ciascuno, perché g è bilineare (osservazione aggiunta: se g(a_{i}, b_{j}) = 0 per i vettori delle due basi, allora g(Σ x_{i}a_{i}, Σ y_{j}b_{j}) = Σ_{i,j} x_{i}y_{j} g(a_{i}, b_{j}) = 0).

Il passo successivo è chiedersi: dato un sottospazio, quali sono **tutti** i vettori perpendicolari a esso? È il complemento ortogonale (cap. 73).
