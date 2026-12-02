# 74. Somma Diretta e Proiezione Ortogonale
## Somma diretta di due sottospazi
La somma diretta è già comparsa con gli autospazi (cap. 62), definita con le scritture del vettore nullo. Alla lavagna (registrazione 2025) il docente la dà per due sottospazi, nella forma con l'unicità della scrittura (è la Definizione 18.4 delle dispense, ricordata nel cap. 62), e dice che si generalizza a un numero qualsiasi di sottospazi; per due vale un criterio più semplice.

**Definizione.** Siano U_{1}, U_{2} ≤ V sottospazi. Si dice che V è **somma diretta** di U_{1} e U_{2}, e si scrive

V = U_{1} ⊕ U_{2},

se per ogni v ∈ V esistono e sono **unici** u_{1} ∈ U_{1} e u_{2} ∈ U_{2} tali che v = u_{1} + u_{2}.

(In parole povere: ogni vettore di V si spezza in un pezzo di U_{1} più un pezzo di U_{2}, e in un modo solo. È come scrivere un vettore del piano come "parte orizzontale + parte verticale": la scomposizione esiste sempre ed è una sola.)

**Osservazione (alla lavagna, registrazione 2025).** La definizione si generalizza a k sottospazi U_{1}, …, U_{k} (come nel cap. 62), ma nel caso di **due** sottospazi c'è un criterio comodo:

V = U_{1} ⊕ U_{2}   ⟺   ogni v ∈ V si scrive come u_{1} + u_{2} con u_{i} ∈ U_{i}   e   U_{1} ∩ U_{2} = {0}.

Alla lavagna è solo enunciata. Il motivo (verifica aggiunta, non presente in lezione) è breve.
- Se U_{1} ∩ U_{2} = {0} e v = u_{1} + u_{2} = u_{1}′ + u_{2}′ sono due scritture, allora u_{1} − u_{1}′ = u_{2}′ − u_{2}: il primo membro sta in U_{1}, il secondo in U_{2}, quindi entrambi stanno nell'intersezione e sono 0. Le due scritture coincidono.
- Viceversa, se c'è w ≠ 0 in U_{1} ∩ U_{2}, il vettore 0 ha due scritture diverse, 0 = 0 + 0 = w + (−w), e l'unicità salta.

**Esempio (aggiunto, controllato).** ℝ³ = U_{1} ⊕ U_{2} con U_{1} il piano z = 0 e U_{2} l'asse z: (x, y, z) = (x, y, 0) + (0, 0, z) e U_{1} ∩ U_{2} = {0}. Invece i piani z = 0 e y = 0 generano ℝ³ ma si intersecano nell'asse x, quindi la loro somma non è diretta (come nell'esempio del cap. 62).

## Il teorema di decomposizione ortogonale
Il caso più importante di somma diretta è quello fra un sottospazio e il suo complemento ortogonale (cap. 73).

**Teorema (decomposizione ortogonale).** Sia V uno spazio vettoriale reale di **dimensione finita**, sia g un prodotto scalare **definito positivo** su V e sia U ≤ V un sottospazio. Allora

V = U ⊕ U^{⊥}.

In altre parole, per ogni v ∈ V esistono e sono unici u_{1} ∈ U e u_{2} ∈ U^{⊥} tali che v = u_{1} + u_{2}. In particolare dim U + dim U^{⊥} = dim V.

(In parole povere: ogni vettore si spezza, in un modo solo, in un pezzo "lungo U" e un pezzo "perpendicolare a U". Nel piano, con U una retta, è la solita scomposizione di una freccia lungo due direzioni perpendicolari.)

È il Teorema 21.8 delle dispense. Il docente lo introduce osservando (registrazione 2025) che tutti i disegni fatti finora di un sottospazio U_{1} con il suo U_{1}^{⊥} sono esempi di somma diretta: i due si incontrano solo nell'origine e ogni v si spezza in un pezzo dell'uno e uno dell'altro. Il teorema dice che questo succede sempre. L'ultima affermazione sulle dimensioni è solo nelle dispense: segue dalla Proposizione del cap. 62, perché unendo una base di U e una di U^{⊥} si ottiene una base di V.

**Precisazione sulle ipotesi.** Alla lavagna (registrazione 2025) l'enunciato prima della pausa ha l'ipotesi «g definito positivo», ma il riepilogo scritto dopo la pausa la omette (a voce, però, dopo la pausa lo ridice); in nessuno dei due si dice che V ha dimensione finita, ipotesi che le dispense invece mettono. Entrambe servono alla dimostrazione: la positività per U ∩ U^{⊥} = {0}, la dimensione finita per costruire una base ortogonale di U con Gram-Schmidt.

**Come si dimostra.** Alla lavagna il teorema è solo enunciato, con un disegno: le rette U e U^{⊥}, il vettore v e i suoi due pezzi u_{1} su U e u_{2} su U^{⊥}, ottenuti tracciando le perpendicolari. Per il criterio dell'Osservazione bisogna controllare due cose.
1. **U ∩ U^{⊥} = {0}**: è l'Osservazione del cap. 73 (qui serve g definito positivo).
2. **Ogni v si scrive come u_{1} + u_{2}**: bisogna trovare u_{1} ∈ U con v − u_{1} ∈ U^{⊥}. Per una retta U = Span(u) lo si fa con una formula esplicita più sotto; per un sottospazio qualsiasi serve una base ortogonale di U, che si costruisce con Gram-Schmidt nel cap. 75, dove la dimostrazione si completa (le dispense seguono lo stesso ordine).

## La proiezione ortogonale
**Definizione.** Nella situazione del teorema, il vettore u_{1} ∈ U si chiama **proiezione ortogonale** di v su U e si scrive

pr_{U}(v) = u_{1}.

Equivalentemente, pr_{U}(v) è l'unico vettore di U tale che v − pr_{U}(v) ∈ U^{⊥}.

(In parole povere, con l'immagine del docente (registrazione 2025): si mette una lampada molto lontano, nella direzione perpendicolare a U; quando la si accende, v proietta un'ombra su U, e quell'ombra è u_{1} = pr_{U}(v). Quello che avanza, v − pr_{U}(v), è perpendicolare a U.)

L'equivalenza viene dall'unicità: se u ∈ U e v − u ∈ U^{⊥}, allora v = u + (v − u) è la scrittura del teorema, quindi u = pr_{U}(v). Le dispense (§21.B) partono proprio da questa seconda forma e scrivono p_{w}(v) per la proiezione sulla retta Span(w); alla lavagna si scrive pr_{U}(v), e pr_{u}(v) quando U = Span(u).

## La proiezione è il punto più vicino
**Proposizione (Prop. 21.9).** Nelle ipotesi del teorema, siano U ≤ V e v ∈ V. Per ogni u ∈ U

‖v − pr_{U}(v)‖ ≤ ‖v − u‖,

con l'uguaglianza solo per u = pr_{U}(v). Quindi pr_{U}(v) è il punto di U a distanza minima da v.

(In parole povere: fra tutti i punti di U, l'ombra di v è quello più vicino a v. Ogni altro punto di U è più lontano, come quando la strada più corta da un punto a una retta è il segmento perpendicolare.)

Alla lavagna (registrazione 2025) la proposizione è solo enunciata, con un disegno: in V ⊇ U, il punto v fuori da U, il piede pr_{U}(v) su U, alcuni altri punti di U più lontani e il segmento da v a pr_{U}(v) chiamato **errore**. Il nome viene dalle applicazioni: se si vuole approssimare v con un vettore di U, la proiezione è la migliore approssimazione e v − pr_{U}(v) è l'errore che si commette.

Il docente lo spiega con un esempio (registrazione 2025). Si pensi a dati raccolti in un vettore di un ℝⁿ enorme, per esempio prezzi e metri quadri di milioni di case. I dati non sono sparsi a caso: stanno vicino a un sottospazio U dei valori "sensati" (per esempio quelli in cui il prezzo è un multiplo della metratura). Correggere un dato portandolo in U nel modo più fedele possibile vuol dire minimizzare la distanza, vista come errore, cioè proiettare. Nelle sue parole, le proiezioni ortogonali «rappresentano modi di deformare un vettore minimizzando l'errore», e si usano moltissimo nel machine learning: per questo la proiezione ortogonale è «uno dei concetti più importanti».

**Dimostrazione (dalle dispense).** Serve il teorema di Pitagora per un prodotto scalare: se g(a, b) = 0, allora

‖a + b‖^{2} = g(a + b, a + b) = g(a, a) + 2g(a, b) + g(b, b) = ‖a‖^{2} + ‖b‖^{2}.

Sia u ∈ U. Si scrive v − u = (v − pr_{U}(v)) + (pr_{U}(v) − u). Il primo pezzo sta in U^{⊥}; il secondo sta in U, perché è differenza di due vettori di U. Quindi i due pezzi sono ortogonali e per Pitagora

‖v − u‖^{2} = ‖v − pr_{U}(v)‖^{2} + ‖pr_{U}(v) − u‖^{2} ≥ ‖v − pr_{U}(v)‖^{2}.

L'uguaglianza vale solo se ‖pr_{U}(v) − u‖ = 0, cioè u = pr_{U}(v) (g è definito positivo). ∎

La **distanza di v da U** è quindi ‖v − pr_{U}(v)‖, la lunghezza dell'errore.

(In parole povere: la distanza di un punto da un sottospazio si misura lungo la perpendicolare.)

## Come si calcola: la proiezione su una retta
Il docente comincia dal **caso base** U = Span(u), con u ≠ 0 (registrazione 2025). Alla lavagna c'è il disegno: il vettore u, la retta U, il vettore v che forma un angolo ϑ con u e il piede della perpendicolare pr_{u}(v).

**Il ragionamento della lavagna.** La lunghezza dell'ombra si ricava dal coseno, come in trigonometria, usando la definizione di angolo (cap. 72):

‖pr_{u}(v)‖ = ‖v‖ cos ϑ = ‖v‖ · g(u, v) / (‖u‖ · ‖v‖) = g(u, v) / ‖u‖.

La direzione è quella di u, cioè del vettore di lunghezza 1 u / ‖u‖. Quindi

pr_{u}(v) = (g(u, v) / ‖u‖) · (u / ‖u‖) = (g(u, v) / ‖u‖^{2}) · u.

**Correzione alla lavagna.** ‖pr_{u}(v)‖ = ‖v‖ cos ϑ vale solo se ϑ ≤ π/2. Se l'angolo è ottuso, cos ϑ < 0 e la lunghezza è ‖v‖ · |cos ϑ|, cioè |g(u, v)| / ‖u‖. La formula finale è comunque giusta in ogni caso: quando g(u, v) < 0 il coefficiente è negativo e pr_{u}(v) punta nel verso opposto a u, come deve.

La dimostrazione delle dispense evita il problema del segno e non usa gli angoli.

**Proposizione (Prop. 21.5).** Se u ≠ 0 e U = Span(u), per ogni v ∈ V

pr_{u}(v) = ( g(v, u) / g(u, u) ) · u = ( g(v, u) / ‖u‖^{2} ) · u.

(In parole povere: l'ombra di v sulla retta è un multiplo di u, e il numero per cui moltiplicare u si ottiene dividendo il prodotto scalare di v con u per il quadrato della lunghezza di u.)

**Dimostrazione (dalle dispense).** La proiezione sta in U, quindi è della forma ku per un k ∈ ℝ. La condizione v − ku ∈ U^{⊥} basta controllarla sul generatore u (cap. 73):

0 = g(v − ku, u) = g(v, u) − k g(u, u),   quindi   k = g(v, u) / g(u, u),

dove si può dividere perché g(u, u) > 0 (u ≠ 0 e g definito positivo). ∎

Così si ottiene anche il secondo punto della dimostrazione del teorema nel caso delle rette: ogni v si scrive v = pr_{u}(v) + (v − pr_{u}(v)), con il primo pezzo in U e il secondo in U^{⊥}. Il numero g(v, u) / g(u, u) si chiama **coefficiente di Fourier** di v rispetto a u (nome delle dispense; alla lavagna non compare).

(In parole povere: il coefficiente di Fourier dice quante volte u sta nell'ombra di v.)

**Esempio (aggiunto, controllato).** In ℝ² con il prodotto euclideo, siano u = (1, 2) e v = (3, 1).
- g(v, u) = 3 + 2 = 5 e ‖u‖^{2} = 1 + 4 = 5, quindi pr_{u}(v) = (5/5) · (1, 2) = (1, 2).
- L'errore è v − pr_{u}(v) = (2, −1), e infatti (2, −1) • (1, 2) = 2 − 2 = 0.
- La distanza di v dalla retta è ‖(2, −1)‖ = √5. Controllo della proprietà di minimo: per il punto tu della retta, ‖v − tu‖^{2} = 5t^{2} − 10t + 10, che è minimo per t = 1 e vale 5.

![Proiezione di v = (3, 1) sulla retta U = Span(1, 2): l'errore (2, −1) è perpendicolare a U e ogni altro punto di U è più lontano da v.](figure/alg/proiezione_minima.png|10)

**Esempio con angolo ottuso (aggiunto, controllato).** Con lo stesso u = (1, 2) e v = (−3, 1): g(v, u) = −3 + 2 = −1, quindi pr_{u}(v) = (−1/5) · (1, 2) = (−1/5, −2/5), che punta nel verso opposto a u. Qui l'angolo fra u e v è circa 98°, e la lunghezza della proiezione è 1/√5 = |g(u, v)| / ‖u‖, non g(u, v) / ‖u‖ = −1/√5.

**Trabocchetto d'esame (aggiunto).** Nella formula il denominatore è ‖u‖^{2} = g(u, u), **non** ‖u‖: è un errore frequente. Se u ha norma 1 il denominatore sparisce e pr_{u}(v) = g(v, u) · u.

Per proiettare su un sottospazio di dimensione maggiore non basta sommare le proiezioni sui generatori: servono generatori ortogonali fra loro. È l'argomento del cap. 75.
