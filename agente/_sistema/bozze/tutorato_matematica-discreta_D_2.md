# 49. Esercizi svolti dal tutorato: permutazioni

## Gli esercizi

Sono gli esercizi sulle permutazioni del secondo tutorato (canali A e B), con i metodi dei capitoli 16-21. Al tutorato si usa la stessa convenzione del corso: il prodotto di cicli si legge **da destra a sinistra** (si applica prima il ciclo più a destra) e si scrive senza ∘, come fa il docente. I risultati sono controllati al calcolatore.

## Esercizio 1: un prodotto di tre cicli in S₈

**Testo.** σ = (1 3 5)(2 4 6 8)(1 2 7) ∈ S₈. a) Immagine di ogni elemento e tabella a due righe. b) Cicli disgiunti. c) Tipo, periodo, parità.

Idea: si segue ogni numero attraverso i tre cicli, partendo da (1 2 7) (capitolo 17).

Per esempio 1: (1 2 7) lo manda in 2, (2 4 6 8) manda 2 in 4, (1 3 5) lascia fermo 4; quindi σ(1) = 4. Allo stesso modo:

- 2 → 7 → 7 → 7, quindi σ(2) = 7; 3 → 3 → 3 → 5, quindi σ(3) = 5;

- 4 → 4 → 6 → 6, quindi σ(4) = 6; 5 → 5 → 5 → 1, quindi σ(5) = 1;

- 6 → 6 → 8 → 8, quindi σ(6) = 8; 7 → 1 → 1 → 3, quindi σ(7) = 3; 8 → 8 → 2 → 2, quindi σ(8) = 2.

La seconda riga della tabella è **4 7 5 6 1 8 3 2**. Seguendo le frecce da 1: 1 → 4 → 6 → 8 → 2 → 7 → 3 → 5 → 1, un solo ciclo:

σ = **(1 4 6 8 2 7 3 5)**, tipo **(8)**, periodo **8**.

Un 8-ciclo si scrive con 7 scambi: σ è **dispari** (capitolo 21). Controllo senza cicli disgiunti: i fattori hanno lunghezze 3, 4, 3, cioè 2 + 3 + 2 = 7 scambi, dispari.

Trappola d'esame: partire dal ciclo a sinistra dà la composizione nell'ordine opposto, un'altra permutazione.

## Esercizio 2: dalla tabella ai cicli, e l'inversa

**Testo.** τ ∈ S₇ con tabella a due righe (1 2 3 4 5 6 7 / 4 6 1 7 3 2 5). a) Cicli disgiunti e tipo. b) Periodo e parità. c) τ^{-1} in cicli disgiunti.

Seguendo le frecce: 1 → 4 → 7 → 5 → 3 → 1 e 2 → 6 → 2. Quindi

τ = **(1 4 7 5 3)(2 6)**, tipo **(5, 2)**, periodo mcm(5, 2) = **10** (capitolo 18).

Scambi: 4 + 1 = 5, quindi τ è **dispari**. L'inversa si ottiene percorrendo ogni ciclo al contrario: (3 5 7 4 1), che partendo da 1 si scrive (1 3 5 7 4). Quindi

τ^{-1} = **(1 3 5 7 4)(2 6)**.

Trappola d'esame: invertire un ciclo non vuol dire invertire solo i primi due numeri; si legge tutto il ciclo a rovescio. Lo scambio (2 6) è inverso di sé stesso.

## Esercizio 3: potenze e un elemento che arriva dove deve

**Testo.** ρ = (1 4 6 8)(2 5 9)(3 7) ∈ S₉. a) ρ² e ρ⁶ in cicli disgiunti. b) Il minimo k > 0 con ρ^{k} = id. c) Gli interi k con 0 ≤ k < 12 tali che ρ^{k}(1) = 6 e ρ^{k}(2) = 9.

Idea: i cicli sono disgiunti, quindi ogni potenza si calcola ciclo per ciclo (capitolo 18).

a) Nel quadrato di un ciclo ogni elemento salta di due posti:

- (1 4 6 8)² = (1 6)(4 8); (2 5 9)² = (2 9 5); (3 7)² = id.

Quindi ρ² = **(1 6)(4 8)(2 9 5)**, con elementi fissi 3 e 7. Per la sesta potenza: (1 4 6 8)⁶ = (1 4 6 8)², perché la quarta potenza è id; (2 5 9)⁶ = id e (3 7)⁶ = id. Quindi ρ⁶ = **(1 6)(4 8)**, con elementi fissi 2, 3, 5, 7, 9.

b) Il periodo è mcm(4, 3, 2) = **12**.

c) Nel ciclo (1 4 6 8) l'elemento 1 arriva in 6 dopo 2 passi, e poi ogni 4 passi: ρ^{k}(1) = 6 se e solo se k = 2, 6, 10 (nell'intervallo). Nel ciclo (2 5 9) l'elemento 2 arriva in 9 dopo 2 passi, e poi ogni 3: k = 2, 5, 8, 11. L'unico valore comune è **k = 2**.

Negli appunti del tutorato «nella seconda potenza sono fissi 2, 3, 5, 7, 9» si riferisce a ρ⁶, la seconda potenza calcolata. In ρ² invece sono fissi solo 3 e 7.

## Esercizio 4: quante permutazioni hanno un certo tipo

**Testo.** Quante permutazioni di S₈ hanno a) tipo (3, 2, 2) (con un elemento fisso); b) tipo (4, 4)?

L'argomento non è ancora nei riassunti: nel capitolo 17 si contano solo i cicli di una data lunghezza. Il metodo è lo stesso, ripetuto per ogni ciclo.

Idea: si scelgono gli elementi di ogni ciclo, si conta in quanti modi formano un ciclo, e si divide per i modi di riordinare tra loro i cicli della stessa lunghezza.

**a) Tipo (3, 2, 2): 1680.**

- Elementi del 3-ciclo: (8 su 3) = 56. Con 3 elementi fissati si formano 2 cicli diversi (per esempio (1 2 3) e (1 3 2)), perché ogni ciclo si scrive in 3 modi cambiando il punto di partenza: 3!/3 = 2.

- Primo scambio: (5 su 2) = 10 modi; secondo scambio: (3 su 2) = 3 modi; l'ultimo elemento resta fisso.

- I due scambi sono stati scelti in ordine, ma (1 2)(3 4) e (3 4)(1 2) sono la stessa permutazione: si divide per 2.

Totale 56 · 2 · 10 · 3/2 = **1680**.

**b) Tipo (4, 4): 1260.** Elementi del primo 4-ciclo: (8 su 4) = 70; su 4 elementi si formano 4!/4 = 6 cicli; gli altri 4 formano il secondo ciclo, ancora in 6 modi; si divide per 2 perché i due cicli si possono scambiare. Totale 70 · 6 · 6/2 = **1260**.

**Proposizione.** Se il tipo ha m_{j} cicli di lunghezza j (contando come cicli di lunghezza 1 gli elementi fissi), le permutazioni di quel tipo in S_{n} sono:

n! / (1^{m_{1}} m_{1}! · 2^{m_{2}} m_{2}! · 3^{m_{3}} m_{3}! · …).

(In parole povere: si mettono gli n elementi in fila in tutti i modi, poi si divide per le file che danno la stessa permutazione: ogni ciclo di lunghezza j si può far partire da j punti diversi, e i cicli della stessa lunghezza si possono riordinare tra loro. Formula vista al tutorato, non ancora nei riassunti.)

Per a): 8!/(1 · 1! · 2² · 2! · 3 · 1!) = 40 320/24 = 1680. Per b): 8!/(4² · 2!) = 40 320/32 = 1260.

Trappola d'esame: dimenticare la divisione per 2 (due cicli della stessa lunghezza) dà il doppio; tra cicli di lunghezze diverse invece non si divide.

## Esercizio 5: scambi e parità di potenze e inversa

**Testo.** π = (1 5 3 2)(2 6 4)(1 7) ∈ S₇. a) Cicli disgiunti. b) π come prodotto di scambi; π è pari o dispari? c) Parità di π^{-1} e di π⁵.

a) Da destra a sinistra: 1 → 7 (poi fermo), 7 → 1 → 1 → 5, 5 → 3, 3 → 2, 2 → 6 (poi fermo), 6 → 4 (poi fermo), 4 → 2 → 1. Quindi π = **(1 7 5 3 2 6 4)**, un 7-ciclo.

b) Con la variante del docente (scambi sul primo elemento, capitolo 19):

π = (1 4)(1 6)(1 2)(1 3)(1 5)(1 7),

sei scambi: π è **pari**. Controllo: i fattori di partenza hanno lunghezze 4, 3, 2, cioè 3 + 2 + 1 = 6 scambi.

c) π^{-1} ha la stessa parità di π (capitolo 20): **pari**. π⁵ è prodotto di cinque permutazioni pari: **pari** (capitolo 21).

Trappola d'esame: un 7-ciclo ha lunghezza dispari ma è pari; si contano gli scambi (6), non gli elementi.

## Esercizio 6: tipo, periodo, potenze e loro parità

**Testo.** ω = (1 2 3 4 5)(6 7 8)(9 10) ∈ S₁₀. a) Tipo, periodo, parità. b) ω², ω³, ω⁵ in cicli disgiunti. c) Elementi fissi di ciascuna. d) Per quali k la permutazione ω^{k} è pari?

a) Tipo **(5, 3, 2)**, periodo mcm(5, 3, 2) = **30**. Scambi: 4 + 2 + 1 = 7, quindi ω è **dispari**.

b) e c) Si eleva ogni ciclo separatamente; un ciclo di lunghezza ℓ elevato a un multiplo di ℓ è id.

- ω² = (1 3 5 2 4)(6 8 7), perché (9 10)² = id: fissi **9 e 10**.

- ω³ = (1 4 2 5 3)(9 10), perché (6 7 8)³ = id: fissi **6, 7, 8**.

- ω⁵ = (6 8 7)(9 10), perché (1 2 3 4 5)⁵ = id; (6 7 8)⁵ = (6 7 8)² = (6 8 7) e (9 10)⁵ = (9 10): fissi **1, 2, 3, 4, 5**.

d) ω^{k} è la composizione di k copie di ω, ciascuna dispari: è pari se e solo se **k è pari** (dispari ∘ dispari = pari, capitolo 21).

Trappola d'esame: la parità di ω^{k} si ottiene senza calcolare la potenza. Calcolarla e poi contare gli scambi porta allo stesso risultato, con molti più conti.
