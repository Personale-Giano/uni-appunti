# 53. Distanze fra punti, rette e piani

Due sottospazi affini incidenti hanno distanza 0 (gli angoli sono nel capitolo 52). Se invece sono disgiunti, la distanza è positiva e si definisce caso per caso. In generale la **distanza fra due sottospazi affini** S e S′ di ℝ³ è (registrazione 2024)

dist(S, S′) = min { ‖X − Y‖ | X ∈ S, Y ∈ S′ }.

Per non confonderla con il termine noto d delle equazioni dei piani, qui la distanza si scrive dist; è la funzione d del capitolo 41. Il prodotto scalare è quello euclideo.

## Distanza fra punti e fra punto e retta

La distanza fra due punti è dist(P, Q) = ‖Q − P‖ (capitolo 41).

**Definizione.** La **distanza fra un punto P e una retta r** è dist(P, Q), dove Q è il punto di r tale che il segmento PQ è perpendicolare a r (il piede della perpendicolare condotta da P).

(In parole povere: è la lunghezza del tratto più corto che congiunge il punto alla retta, cioè quello che arriva «dritto».)

Se r = P₀ + Span(v₀) è in forma parametrica, la distanza si calcola con il prodotto vettoriale.

**Proposizione.** Sia v₁ = P − P₀. Allora

dist(P, r) = ‖v₀ × v₁‖ / ‖v₀‖.

(In parole povere: si calcola l'area del parallelogramma con lati v₀ e P − P₀ e la si divide per la base ‖v₀‖: resta l'altezza, che è la distanza.)

~Dimostrazione.~ Il parallelogramma di lati v₀ e v₁ ha area ‖v₀ × v₁‖ (capitolo 49). Presa v₀ come base, l'altezza è proprio dist(P, Q) = dist(P, r), perché PQ è perpendicolare a r. Quindi area = base · altezza, cioè ‖v₀ × v₁‖ = ‖v₀‖ · dist(P, r). ∎

![A sinistra: la distanza punto-retta è l'altezza del parallelogramma di lati v₀ (direzione della retta) e v₁ = P − P₀. A destra: la distanza punto-piano è la proiezione di P − Q sulla normale n.](figure/alg/distanze_punto.png|15)

**Esempio.** P = (1, −2, 3) e r = (−1, 0, 1) + t(3, 2, 1). Qui v₀ = (3, 2, 1) e v₁ = P − P₀ = (2, −2, 2), e

v₀ × v₁ = (2·2 − 1·(−2), 1·2 − 3·2, 3·(−2) − 2·2) = (6, −4, −10),

con ‖v₀ × v₁‖ = √152 = 2√38 e ‖v₀‖ = √14. Quindi dist(P, r) = 2√38/√14 = 2√133/7 ≈ 3,295. Controllo: minimizzando ‖P − (P₀ + t v₀)‖² in t si trova il minimo per t = 2/7, con distanza 2√133/7.

## Distanza fra due rette

Se r e r′ sono disgiunte, sono parallele oppure sghembe (disgiunte e con direzioni non multiple). In entrambi i casi c'è una retta s perpendicolare a tutte e due.

**Definizione.** La **distanza fra due rette disgiunte** r e r′ è dist(P, P′), dove P = r ∩ s e P′ = r′ ∩ s, con s perpendicolare a entrambe (la perpendicolare comune).

(In parole povere: è la lunghezza del ponte più corto che collega le due rette.)

Siano r = P₀ + Span(v) e r′ = P₀′ + Span(v′).

**Rette parallele.** La distanza fra r e r′ è uguale a dist(P₀, r′), che si calcola con la proposizione precedente. Esempio (nostro): r = t(1, 1, 1) e r′ = (1, 2, 0) + u(1, 1, 1): dist = ‖(1, 2, 0) × (1, 1, 1)‖ / ‖(1, 1, 1)‖ = ‖(2, −1, −1)‖ / √3 = √6/√3 = √2.

**Rette sghembe.** Vale la formula seguente.

**Proposizione.** Se r e r′ sono sghembe, con v″ = P₀′ − P₀,

dist(r, r′) = | det( v | v′ | v″ ) | / ‖v × v′‖.

(In parole povere: si calcola il volume del parallelepipedo costruito su v, v′ e sul vettore che congiunge i due punti e lo si divide per l'area della base: resta l'altezza, cioè la distanza.)

~Dimostrazione.~ Il parallelepipedo con spigoli v, v′, v″ ha volume |det( v | v′ | v″ )| (capitolo 14). La sua base è il parallelogramma di lati v e v′, di area ‖v × v′‖, e giace nel piano P₀ + Span(v, v′), che contiene r; la faccia opposta sta nel piano parallelo per P₀′, che contiene r′. L'altezza è la distanza fra questi due piani, cioè la lunghezza del segmento perpendicolare a entrambi che congiunge un punto di r a uno di r′: è dist(r, r′). Allora volume = area della base · altezza dà |det| = ‖v × v′‖ · dist(r, r′). ∎

Il denominatore è non nullo perché r e r′ sono sghembe (v e v′ indipendenti). Se le rette fossero parallele il numeratore e il denominatore sarebbero entrambi 0: il caso parallelo si fa con il punto-retta.

**Esempio.** r = (2, −5, 1) + t(2, 0, 1) e r′ = (1, 1, 0) + u(−1, −2, 3). Qui v = (2, 0, 1), v′ = (−1, −2, 3) e v″ = (1, 1, 0) − (2, −5, 1) = (−1, 6, −1).

- det( v | v′ | v″ ) = det ( 2 −1 −1 ; 0 −2 6 ; 1 3 −1 ) = −40 (sviluppo di Laplace sulla prima colonna: 2(2 − 18) + 1(−6 − 2) = −32 − 8);
- v × v′ = (2, −7, −4), con ‖v × v′‖ = √(4 + 49 + 16) = √69.

Quindi dist(r, r′) = 40/√69 = 40√69/69 ≈ 4,815.

**Esempio (registrazione 2024).** r = (0, 1, 0) + t(1, 0, 1) e r′ = (0, 1, 1) + u(1, 1, 0). Allora P₀ − P₀′ = (0, 0, −1) (il segno del vettore non conta, perché c'è il valore assoluto), v × v′ = (−1, 1, 1) con norma √3, e det ( 1 1 0 ; 0 1 0 ; 1 0 −1 ) = −1 (sviluppo sull'ultima colonna: −1 · (1·1 − 1·0) = −1). Quindi

dist(r, r′) = |−1| / √3 = 1/√3.

Controllo: minimizzando ‖(P₀ + sv) − (P₀′ + uv′)‖² si trova s = 2/3, u = 1/3 e distanza √3/3 = 1/√3 ✓. Il vettore v × v′ = (−1, 1, 1) dà la direzione della perpendicolare comune.

## Distanza fra punto e piano

**Definizione.** La **distanza fra un punto P e un piano π** è dist(P, F), dove F è il punto di π tale che il segmento PF è perpendicolare a π (il piede della perpendicolare).

(In parole povere: è l'altezza a cui il punto si trova sopra il piano, misurata «a piombo».)

**Proposizione.** Se π = { ax + by + cz = d } e P = (x₀, y₀, z₀), allora

dist(P, π) = |a x₀ + b y₀ + c z₀ − d| / √(a² + b² + c²).

(In parole povere: si sostituisce il punto nell'equazione del piano, si prende il valore assoluto e si divide per la lunghezza del vettore dei coefficienti.)

~Dimostrazione.~ Sia n = (a, b, c), perpendicolare al piano (capitolo 50), e sia Q un punto qualsiasi di π, quindi ⟨Q, n⟩ = d. Si scrive P − Q = (P − F) + (F − Q): il secondo pezzo sta nella giacitura di π, quindi è perpendicolare a n, mentre P − F è parallelo a n. Dunque P − F è la proiezione di P − Q sulla retta Span(n) (capitolo 43) e la distanza è

dist(P, π) = ‖P − F‖ = |⟨P − Q, n⟩| / ‖n‖ = ‖P − Q‖ |cos φ|,

dove φ è l'angolo fra P − Q e n. Infine ⟨P − Q, n⟩ = ⟨P, n⟩ − ⟨Q, n⟩ = a x₀ + b y₀ + c z₀ − d, e ‖n‖ = √(a² + b² + c²). ∎

Il passaggio ⟨Q, n⟩ = d (perché Q ∈ π) spiega il «−d» (registrazione 2024: alla lavagna non era scritto).

**Esempio.** π = { 2x − y + z = 4 } e P = (2, 1, −2): dist(P, π) = |4 − 1 − 2 − 4| / √6 = 3/√6 = √6/2 ≈ 1,225. Il piede della perpendicolare è F = P − t n con n = (2, −1, 1) e t = −1/2 (da ⟨n, P − t n⟩ = 4): F = (3, 1/2, −3/2), e ‖P − F‖ = ‖(−1, 1/2, −1/2)‖ = √(3/2) = √6/2 ✓.

Trappola d'esame: nella formula serve il valore assoluto, perché P può stare dalla parte opposta alla normale; e l'equazione deve essere scritta nella forma ax + by + cz = d con i coefficienti di x, y, z che compaiono in n e nel denominatore.

## Quale formula usare

- punto-retta: ‖v₀ × (P − P₀)‖ / ‖v₀‖;
- rette parallele: si riduce al punto-retta con un punto qualsiasi di una delle due;
- rette sghembe: |det( v | v′ | P₀′ − P₀ )| / ‖v × v′‖;
- punto-piano: |ax₀ + by₀ + cz₀ − d| / ‖(a, b, c)‖;
- retta parallela a un piano, o due piani paralleli (conseguenza delle formule precedenti): si prende un punto della retta (o di uno dei piani) e si usa il punto-piano; se i due spazi sono incidenti, la distanza è 0.

Trappola d'esame: per le rette conta prima di tutto il tipo. Se v × v′ = 0 le rette sono parallele e la formula delle sghembe darebbe 0/0 (numeratore e denominatore nulli): si usa il punto-retta. Il valore assoluto del determinante serve perché il suo segno dipende dall'ordine dei vettori e dal verso di v″.
