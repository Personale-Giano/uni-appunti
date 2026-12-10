# 40. Multiplexer e demultiplexer

## Il multiplexer a due ingressi

Il decoder accende un filo ma non lascia passare dati. Si vuole invece **copiare in uscita il contenuto** di un filo scelto, come l'assegnazione y := x_{s}. Il caso più piccolo: due ingressi x₀ e x₁ (due bit, per esempio A e B) e un solo bit di controllo S.

**Definizione.** Un **multiplexer** (o ~selettore~) con n bit di controllo ha 2^{n} ingressi di dati x₀, …, x_{2^{n}−1}, un'uscita y e n ingressi di controllo, che si leggono come un numero binario s. L'uscita è y = x_{s}: il dato scelto passa, gli altri vengono bloccati.

(In parole povere: è lo scambio ferroviario in cui arrivano più binari e ne esce uno solo. I controlli scelgono quale treno passa e gli altri restano fermi con il segnale rosso. Ciò che esce dipende dal treno: è proprio il suo contenuto, 0 o 1.)

Con il solo controllo S: se S = 0 esce A, se S = 1 esce B. Il circuito è

y = (A ∧ ¬S) ∨ (B ∧ S)

- Se S = 0: ¬S = 1, quindi A ∧ 1 = A (1 è neutro per ∧); B ∧ 0 = 0, quindi y = A ∨ 0 = A.
- Se S = 1: A ∧ 0 = 0 e B ∧ 1 = B, quindi y = 0 ∨ B = B.

Il ¬S blocca A quando S = 1 e S blocca B quando S = 0: ogni ingresso viene «spento» con una congiunzione con 0. Tutti gli ingressi arrivano all'OR finale, ma tutti tranne uno valgono 0 e non contribuiscono. Al docente questa soluzione piace poco, perché sembra un trucco e non si generalizza in modo evidente: la costruzione generale è nella sezione seguente.

La tavola di verità completa avrebbe 2^{3} = 8 righe per tre ingressi, e già con due bit di controllo e quattro dati 2^{6} = 64 righe. Per questo si scrive una **tavola abbreviata**, che dice a parole quale ingresso va in uscita:

```
 s1 s0 | y
  0  0 | x0
  0  1 | x1
  1  0 | x2
  1  1 | x3
```

(Non è una vera tavola di verità: «x0» vuol dire «il valore che c'è sul filo x0», che può essere 0 o 1. I lucidi scrivono s = s₀s₁ con s₀ cifra più significativa; qui s₁ è la più significativa.)

## Il multiplexer costruito da un decoder

**Proposizione.** Un multiplexer a n bit di controllo si ottiene da un decoder con n ingressi, congiungendo ogni uscita D_{i} con il dato x_{i} corrispondente e raccogliendo tutti i risultati con un OR:

y = (D₀ ∧ x₀) ∨ (D₁ ∧ x₁) ∨ … ∨ (D_{2^{n}−1} ∧ x_{2^{n}−1})

(In parole povere: il decoder accende il filo giusto, e l'AND con il dato lascia passare soltanto il dato di quel filo.)

Con il decoder acceso su i, tutti i D_{j} con j ≠ i valgono 0 e le loro congiunzioni valgono 0; D_{i} vale 1 e la sua congiunzione vale x_{i}. L'OR di tanti 0 e di x_{i} dà x_{i}, quindi y = x_{i}.

**Esempio (8 ingressi, controlli A, B, C).** Con ABC = 101 solo D₅ vale 1 e la congiunzione D₅ ∧ x₅ lascia passare il dato x₅. Le altre sette congiunzioni valgono 0 e l'OR finale invia x₅ in uscita: se x₅ = 1 esce 1, se x₅ = 0 esce 0 . Vale anche con 4 ingressi e 2 controlli. (I lucidi chiamano D₀, …, D₇ i dati del multiplexer e F l'uscita; qui i dati sono x_{i} e l'uscita è y, per non confonderli con le uscite D_{i} del decoder.)

(Osservazione nostra: se i dati x_{i} sono costanti 0 o 1, il multiplexer realizza una qualunque tavola di verità a n variabili; è la forma normale disgiuntiva del capitolo 37.)

Il costo è alto: si aggiunge a ogni AND del decoder un ingresso (il dato x_{i}) e si raccolgono le 2^{n} uscite con un OR grande. Il docente fa notare che le formule sono pesanti per un umano ma «hanno perfettamente senso per una macchina».

## Multiplexer su parole

Questi circuiti trattano un solo bit. Un dato vero ha 32 o 64 bit, quindi si usano 32 o 64 multiplexer in parallelo, con gli **stessi** controlli: i controlli scelgono quale parola passa e ogni multiplexer copia un bit. Un multiplexer «da 64 linee» ha, per esempio, due ingressi da 64 linee, un'uscita da 64 linee e un solo controllo, che sceglie quale delle due parole inviare in uscita.

Nell'ALU il multiplexer fa due lavori:
- **sceglie quale operazione** mandare in uscita: tutte le operazioni vengono calcolate (AND, OR, somma…) e il controllo lascia passare solo il risultato di quella richiesta;
- **sceglie quali dati** usare come ingressi, per esempio quali registri o aree di memoria contengono A e B.

## Il demultiplexer

**Definizione.** Un **demultiplexer** è il circuito duale: ha un solo dato in ingresso x, n bit di controllo che formano un numero s e 2^{n} uscite y₀, …, y_{2^{n}−1}. Il dato va sull'uscita scelta, mentre tutte le altre valgono 0: y_{s} = x e y_{j} = 0 per j ≠ s.

(In parole povere: è lo scambio visto dall'altra parte. Arriva un solo treno e il controllo decide su quale binario di uscita farlo andare.)

Per esempio con s = 2 e due bit di controllo, x passa in y₂ e le altre tre uscite sono 0. Serve nell'ALU per **scegliere dove scrivere il risultato** (per C = A − B, nell'area di memoria che rappresenta C). Il docente non ne approfondisce il circuito. (Osservazione nostra: si ottiene da un decoder con y_{i} = D_{i} ∧ x.)

## Riepilogo

```
decoder        n controlli          ->  2^n uscite, una sola a 1 (costante)
multiplexer    n controlli, 2^n dati ->  1 uscita = il dato scelto
demultiplexer  n controlli, 1 dato   ->  2^n uscite, il dato va solo in quella scelta
```

Con decoder, multiplexer e demultiplexer si traducono in logica proposizionale le tre scelte di un'istruzione: quale dato, quale operazione, dove scrivere. L'ALU mette insieme tutto questo con i circuiti numerici del capitolo 38.

Da ricordare: in un multiplexer gli ingressi non scelti devono essere bloccati, non basta lasciar passare quello giusto. È il motivo per cui ogni dato viene congiunto con il suo D_{i}.
