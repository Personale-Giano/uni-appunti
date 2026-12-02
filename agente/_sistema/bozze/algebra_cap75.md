# 75. Basi Ortogonali e Ortogonalizzazione di Gram-Schmidt
## Basi ortogonali e ortonormali
Nel cap. 74 si è imparato a proiettare su una retta. Per proiettare su un sottospazio qualsiasi servono basi fatte di vettori perpendicolari fra loro. Come sempre, V è uno spazio vettoriale reale con un prodotto scalare g definito positivo.

**Definizione.** Sia U ≤ V un sottospazio.
- Una **base ortogonale** di U è una base B = {w_{1}, …, w_{k}} di U tale che g(w_{i}, w_{j}) = 0 per ogni i ≠ j.
- B è una **base ortonormale** se, inoltre, ‖w_{i}‖ = 1 per ogni i, cioè g(w_{i}, w_{i}) = 1.

(In parole povere: in una base ortogonale i vettori sono perpendicolari a due a due, come gli spigoli di una scatola che escono da un vertice; in una base ortonormale sono anche lunghi 1, come i tre vettori unitari degli assi.)

**Esempio (alla lavagna, registrazione 2025; Esempio 21.2 delle dispense).** In ℝⁿ con il prodotto euclideo, la base canonica {e_{1}, …, e_{n}} è ortonormale: e_{i} • e_{j} = 0 per i ≠ j ed e_{i} • e_{i} = 1. Alla lavagna c'è il disegno dei tre assi con e_{1}, e_{2}, e_{3} e gli angoli retti.

**Esempio (aggiunto, controllato).** In ℝ³ con il prodotto euclideo, B = {(1, 1, 0), (−1, 1, 1), (1, −1, 2)} è una base ortogonale: i tre prodotti a due a due valgono −1 + 1 + 0 = 0, 1 − 1 + 0 = 0 e −1 − 1 + 2 = 0. Non è ortonormale, perché per esempio ‖(1, 1, 0)‖ = √2.

**Osservazione (aggiunta).** Vettori non nulli e ortogonali a due a due sono sempre linearmente indipendenti. Se a_{1}w_{1} + … + a_{k}w_{k} = 0, facendo il prodotto scalare con w_{i} tutti i termini con j ≠ i si annullano e resta a_{i} g(w_{i}, w_{i}) = 0; poiché g(w_{i}, w_{i}) > 0, si ha a_{i} = 0. Per questo nell'esempio bastava controllare l'ortogonalità: tre vettori indipendenti in ℝ³ sono una base (cap. 26).

## Le coordinate in una base ortogonale
Il docente indica due vantaggi delle basi ortogonali (registrazione 2025): le coordinate di un vettore si ottengono con un solo prodotto scalare ciascuna, e la proiezione su un sottospazio è la somma delle proiezioni sui vettori di una sua base ortogonale. Il primo vantaggio è che le coordinate si calcolano senza risolvere un sistema.

**Proposizione (Prop. 21.6).** Sia B = {v_{1}, …, v_{n}} una base ortogonale di V. Allora per ogni v ∈ V

v = a_{1}v_{1} + … + a_{n}v_{n}   con   a_{i} = g(v, v_{i}) / g(v_{i}, v_{i}),

cioè v = pr_{v_{1}}(v) + … + pr_{v_{n}}(v).

(In parole povere: in una base ortogonale ogni coordinata è un coefficiente di Fourier, cioè si trova con un solo prodotto scalare e una divisione. Il vettore è la somma delle sue ombre sulle direzioni della base.)

Alla lavagna (registrazione 2025) è solo enunciata. **Dimostrazione (dalle dispense).** Si scrive v = a_{1}v_{1} + … + a_{n}v_{n}, che si può fare perché B è una base. Facendo il prodotto scalare con v_{i} e usando la bilinearità, tutti i termini g(v_{j}, v_{i}) con j ≠ i sono nulli, quindi

g(v, v_{i}) = a_{i} g(v_{i}, v_{i}),   cioè   a_{i} = g(v, v_{i}) / g(v_{i}, v_{i}). ∎

Se la base è **ortonormale**, g(v_{i}, v_{i}) = 1 e la formula diventa semplicemente a_{i} = g(v, v_{i}).

**Esempio (aggiunto, controllato).** Con la base ortogonale B dell'esempio precedente e v = (3, −2, 5):
- a_{1} = g(v, (1, 1, 0)) / 2 = (3 − 2) / 2 = 1/2;
- a_{2} = g(v, (−1, 1, 1)) / 3 = (−3 − 2 + 5) / 3 = 0;
- a_{3} = g(v, (1, −1, 2)) / 6 = (3 + 2 + 10) / 6 = 5/2.

Controllo: (1/2) · (1, 1, 0) + (5/2) · (1, −1, 2) = (3, −2, 5).

## Proiettare su un sottospazio
La stessa idea dà la proiezione su un sottospazio, se se ne conosce una base ortogonale.

**Proposizione.** Sia U ≤ V un sottospazio e sia B = {w_{1}, …, w_{k}} una base ortogonale di U. Allora per ogni v ∈ V

pr_{U}(v) = pr_{w_{1}}(v) + … + pr_{w_{k}}(v) = ( g(v, w_{1}) / g(w_{1}, w_{1}) ) · w_{1} + … + ( g(v, w_{k}) / g(w_{k}, w_{k}) ) · w_{k}.

(In parole povere: per proiettare su U si proietta v su ciascuna direzione di una base ortogonale di U e si sommano le ombre. Funziona solo perché le direzioni sono perpendicolari fra loro.)

Alla lavagna (registrazione 2025) è solo enunciata; nelle dispense è scritta (con una base ortonormale) dentro la spiegazione del Teorema 21.8. **Dimostrazione.** Sia u il secondo membro: è combinazione dei w_{i}, quindi u ∈ U. Per il cap. 74 basta far vedere che v − u ∈ U^{⊥}, e per il cap. 73 basta controllarlo sui vettori della base. Per ogni j, nel prodotto g(u, w_{j}) sopravvive solo il termine j-esimo, perché gli altri w_{i} sono ortogonali a w_{j}:

g(v − u, w_{j}) = g(v, w_{j}) − ( g(v, w_{j}) / g(w_{j}, w_{j}) ) · g(w_{j}, w_{j}) = 0.

Quindi v − u ∈ U^{⊥} e u = pr_{U}(v). ∎

Questa è anche la parte mancante della dimostrazione del teorema di decomposizione ortogonale (cap. 74): se U ha una base ortogonale, ogni v si scrive come u + (v − u) con u ∈ U e v − u ∈ U^{⊥}. Resta da vedere che una base ortogonale esiste sempre (in dimensione finita). Il docente lo dice così (registrazione 2025): «una base ortogonale esiste sempre e c'è un algoritmo» che la calcola, l'algoritmo di Gram-Schmidt.

**Trabocchetto d'esame (aggiunto).** Con una base **non** ortogonale la formula è sbagliata. Per il piano U = Span( (1, 1, 0), (0, 1, 1) ) e v = (1, 1, 1), sommare le proiezioni sui due generatori dà (1, 2, 1), mentre la proiezione vera è (2/3, 4/3, 2/3) (esempio finale qui sotto). Prima si rende ortogonale la base, poi si usa la formula.

## L'algoritmo di Gram-Schmidt
L'idea è quella del disegno alla lavagna (registrazione 2025): si tiene il primo vettore, e a ogni vettore successivo si toglie la sua ombra sulle direzioni già costruite. Quello che resta è perpendicolare a tutte.

**Ortogonalizzazione di Gram-Schmidt.**
~Input~: una base {v_{1}, …, v_{n}} di V (o di un sottospazio). ~Output~: una base ortogonale {u_{1}, …, u_{n}} dello stesso spazio.
- u_{1} = v_{1};
- u_{2} = v_{2} − pr_{u_{1}}(v_{2}) = v_{2} − ( g(v_{2}, u_{1}) / ‖u_{1}‖^{2} ) · u_{1};
- u_{3} = v_{3} − pr_{u_{1}}(v_{3}) − pr_{u_{2}}(v_{3}) = v_{3} − ( g(v_{3}, u_{1}) / ‖u_{1}‖^{2} ) · u_{1} − ( g(v_{3}, u_{2}) / ‖u_{2}‖^{2} ) · u_{2};
- …
- u_{n} = v_{n} − pr_{u_{1}}(v_{n}) − pr_{u_{2}}(v_{n}) − … − pr_{u_{n−1}}(v_{n}).

In una formula sola (dispense, §21.C): per i ≥ 2,

u_{i} = v_{i} − Σ_{j = 1}^{i−1} ( g(v_{i}, u_{j}) / g(u_{j}, u_{j}) ) · u_{j}.

(In parole povere: si "raddrizza" un vettore alla volta, togliendogli le ombre sui vettori già raddrizzati, finché sono tutti perpendicolari fra loro.)

**Correzione alla lavagna.** Nell'ultima riga il docente scrive «u_{k} = v_{n} − … − pr_{u_{n−1}}(v_{n})»: a sinistra va u_{n}, con lo stesso indice di v_{n}. (Alla lavagna anche il nome è scritto «Smidth».) Le dispense chiamano w_{i} i vettori costruiti e partono da vettori v_{1}, …, v_{k} linearmente indipendenti, che è lo stesso: sono una base dello spazio che generano.

![Il primo passo di Gram-Schmidt: a v_{2} si toglie la sua proiezione su u_{1} = v_{1}, e il vettore che resta, u_{2}, è perpendicolare a u_{1}.](figure/alg/gram_schmidt.png|9)

**Perché funziona (aggiunto).** Si ragiona passo per passo. Supponiamo che u_{1}, …, u_{i−1} siano non nulli, ortogonali a due a due e generino lo stesso spazio W di v_{1}, …, v_{i−1}. Per la Proposizione precedente, la somma che si toglie a v_{i} è pr_{W}(v_{i}), quindi u_{i} = v_{i} − pr_{W}(v_{i}) ∈ W^{⊥}: è ortogonale a u_{1}, …, u_{i−1}. Inoltre u_{i} ≠ 0, perché altrimenti v_{i} starebbe in W = Span(v_{1}, …, v_{i−1}), contro l'indipendenza dei v. Infine u_{i} differisce da v_{i} per una combinazione di u_{1}, …, u_{i−1}, quindi Span(u_{1}, …, u_{i}) = Span(v_{1}, …, v_{i}).

**Basi ortonormali.** Per avere una base **ortonormale** basta dividere ogni vettore per la sua norma (alla lavagna, registrazione 2025): si pone u_{i}′ = u_{i} / ‖u_{i}‖, e {u_{1}′, …, u_{n}′} è una base ortonormale. Dividere per un numero positivo non cambia le direzioni, quindi l'ortogonalità resta, e ora ogni vettore ha norma 1 (omogeneità della norma, cap. 70).

## Un esempio completo di Gram-Schmidt
**Esempio (Esempio 21.7 delle dispense).** In ℝ³ con il prodotto euclideo si ortogonalizzano v_{1} = (1, 1, 0), v_{2} = (0, 1, 1), v_{3} = (1, 0, 1).
1. u_{1} = v_{1} = (1, 1, 0), con ‖u_{1}‖^{2} = 2.
2. g(v_{2}, u_{1}) = 0 + 1 + 0 = 1, quindi u_{2} = (0, 1, 1) − (1/2) · (1, 1, 0) = (−1/2, 1/2, 1), con ‖u_{2}‖^{2} = 1/4 + 1/4 + 1 = 3/2.
3. g(v_{3}, u_{1}) = 1 e g(v_{3}, u_{2}) = −1/2 + 0 + 1 = 1/2, quindi i coefficienti sono 1/2 e (1/2) / (3/2) = 1/3:

u_{3} = (1, 0, 1) − (1/2) · (1, 1, 0) − (1/3) · (−1/2, 1/2, 1) = (2/3, −2/3, 2/3).

Controllo: u_{1} • u_{2} = −1/2 + 1/2 + 0 = 0, u_{1} • u_{3} = 2/3 − 2/3 + 0 = 0, u_{2} • u_{3} = −1/3 − 1/3 + 2/3 = 0. Normalizzando (aggiunto, controllato) si ottiene la base ortonormale

(1/√2) · (1, 1, 0),   (1/√6) · (−1, 1, 2),   (1/√3) · (1, −1, 1).

## Esempio alla lavagna: la proiezione su un piano di ℝ³
**Esempio (alla lavagna, registrazione 2025).** Sia U = Span(v_{1}, v_{2}) ≤ ℝ³ con v_{1} = (1, 1, 0) e v_{2} = (0, 1, 1), con il prodotto euclideo. Si vuole la proiezione ortogonale di v = (1, 1, 1) su U. Il docente procede in due passi.

**① Una base ortogonale di U con Gram-Schmidt.** Sono i primi due passi dell'esempio precedente:

u_{1} = v_{1} = (1, 1, 0),   u_{2} = v_{2} − ( g(v_{2}, u_{1}) / ‖u_{1}‖^{2} ) · u_{1} = (0, 1, 1) − (1/2) · (1, 1, 0) = (−1/2, 1/2, 1).

**② La formula della proiezione.**

pr_{U}(v) = pr_{u_{1}}(v) + pr_{u_{2}}(v) = ( g(v, u_{1}) / ‖u_{1}‖^{2} ) · u_{1} + ( g(v, u_{2}) / ‖u_{2}‖^{2} ) · u_{2}.

Il docente nota (registrazione 2025) che il prodotto euclideo di v = (1, 1, 1) con un vettore qualsiasi è la somma delle entrate di quel vettore: (1, 1, 1) • (a, b, c) = a + b + c. Quindi si ha subito g(v, u_{1}) = 2, ‖u_{1}‖^{2} = 2, g(v, u_{2}) = −1/2 + 1/2 + 1 = 1 e ‖u_{2}‖^{2} = 1/4 + 1/4 + 1 = 3/2, quindi

pr_{U}(v) = (2/2) · u_{1} + 1/(3/2) · u_{2} = (1, 1, 0) + (2/3) · (−1/2, 1/2, 1) = (1, 1, 0) + (−1/3, 1/3, 2/3) = (2/3, 4/3, 2/3).

**Controlli (aggiunti).** L'errore è v − pr_{U}(v) = (1/3, −1/3, 1/3), che è ortogonale a v_{1} e a v_{2} (1/3 − 1/3 + 0 = 0 e 0 − 1/3 + 1/3 = 0): infatti è un multiplo di (1, −1, 1), che genera U^{⊥} (cap. 73). La distanza di v dal piano U è ‖(1/3, −1/3, 1/3)‖ = √(3/9) = 1/√3.

**Trabocchetto d'esame (aggiunto).** Al punto ② i denominatori sono le norme **al quadrato** dei vettori **ortogonalizzati** u_{i}, non dei generatori di partenza v_{i}. E il passo ① non si salta: con v_{1}, v_{2} non ortogonali (g(v_{1}, v_{2}) = 1) il risultato sarebbe sbagliato, come visto sopra.

Nelle dispense la proprietà di minimo della proiezione (cap. 74) è il punto di partenza dei **minimi quadrati** (§21.E); in questa lezione non sono stati svolti né annunciati.
