# 35. La funzione φ di Eulero e il gruppo ℤ_{N}^{×}

## Gli invertibili di ℤ_{N}

Nel capitolo 32 si è visto che una classe [a] di ℤ_{N} è invertibile se e solo se MCD(a, N) = 1. L'insieme degli invertibili ha un simbolo.

**Definizione.** ℤ_{N}^{×} = { [a] ∈ ℤ_{N} : [a] è invertibile rispetto al prodotto } = { [a] ∈ ℤ_{N} : MCD(a, N) = 1 }.

(In parole povere: ℤ_{N}^{×} è la lista delle classi che si possono «dividere», cioè quelle per cui esiste l'inversa. Per N = 4 sono [1] e [3].)

La caratterizzazione si ottiene con una catena di equivalenze, una per riga:

- [a] è invertibile ⟺ esiste [b] con [a][b] = [1];
- ⟺ esiste b ∈ ℤ con ab ≡ 1 (mod N);
- ⟺ esiste b ∈ ℤ con N | 1 − ab, cioè 1 − ab = Nc per qualche c ∈ ℤ;
- ⟺ l'equazione diofantea ax + Ny = 1 ha soluzioni intere (x = b, y = c: ab + Nc = 1);
- ⟺ MCD(a, N) = 1 (capitolo 26).

Se vale, il coefficiente x di a nell'identità di Bézout è l'inverso: [a]^{−1} = [x].

**Esempi** (si guarda il MCD di ogni a = 1, …, N − 1 con N):

- ℤ_{4}^{×} = {[1], [3]};
- ℤ_{5}^{×} = {[1], [2], [3], [4]};
- ℤ_{6}^{×} = {[1], [5]};
- ℤ_{7}^{×} = {[1], …, [6]};
- ℤ_{8}^{×} = {[1], [3], [5], [7]};
- ℤ_{9}^{×} = {[1], [2], [4], [5], [7], [8]};
- ℤ_{10}^{×} = {[1], [3], [7], [9]}.

Valgono sempre due fatti. [1] e [−1] = [N − 1] stanno in ℤ_{N}^{×}, perché sono inverse di sé stesse. [0] non c'è mai, perché [0][a] = [0] per ogni [a]. Inoltre ℤ_{N}^{×} è chiuso rispetto al prodotto: se MCD(a, N) = 1 e MCD(b, N) = 1 allora MCD(ab, N) = 1 (un primo che divide N e ab divide a o b, per il lemma di Euclide del capitolo 27: contraddizione; il prodotto di due invertibili è invertibile anche perché [b]^{−1}[a]^{−1} è l'inversa di [a][b]). Con il prodotto è un gruppo abeliano (capitolo 36).

Insieme ai divisori dello zero (capitolo 32) si ha una partizione: ℤ_{N} = {[0]} ∪ ℤ_{N}^{×} ∪ {divisori dello zero}, unioni disgiunte. Per N = 10: 1 + 4 + 5 = 10 classi, con divisori dello zero [2], [4], [5], [6], [8].

Trappola d'esame: ℤ_{N}^{×} non è chiuso rispetto alla somma: [1] e [−1] sono in ℤ_{N}^{×}, ma [1] + [−1] = [0] no. Per questo (ℤ_{N}^{×}, +) non è nemmeno una struttura algebrica.

## La funzione φ di Eulero

**Definizione (funzione φ di Eulero).** φ(N) = |ℤ_{N}^{×}| = numero di r con 1 ≤ r ≤ N e MCD(r, N) = 1. Per convenzione φ(1) = 1.

(In parole povere: la funzione φ conta quanti numeri da 1 a N non hanno fattori in comune con N. Per N = 10: 1, 3, 7, 9, quindi φ(10) = 4.)

Per N piccolo si conta a mano (la tabella fino a 24 è nel libro, cap. 7, p. 139; gli appunti del docente arrivano a φ(8)):

- N = 1, …, 12: φ = 1, 1, 2, 2, 4, 2, 6, 4, 6, 4, 10, 4;
- N = 13, …, 24: φ = 12, 6, 8, 8, 16, 6, 18, 8, 12, 10, 22, 8.

La tabella non ha regolarità evidente e per N grande non si può contare: serve una formula, che dipende dalla fattorizzazione di N.

**Proposizione.** Se p è primo e m ≥ 1, allora φ(p^{m}) = p^{m} − p^{m−1} = p^{m−1}(p − 1). In particolare φ(p) = p − 1.

(In parole povere: di una potenza di un primo si tolgono solo i multipli di p.)

Dimostrazione. L'unico fattore primo di p^{m} è p, quindi MCD(r, p^{m}) ≠ 1 se e solo se p | r. Tra 1 e p^{m} i multipli di p sono p, 2p, 3p, …, p^{m−1}·p, cioè p^{m−1}. Si tolgono dal totale p^{m}. ∎

Per m = 1: tutti i j con 1 ≤ j ≤ p − 1 sono coprimi con p, quindi ℤ_{p}^{×} = {[1], …, [p − 1]} e φ(p) = p − 1. Per m = 2: in ℤ_{p²} si tolgono [0], [p], [2p], …, [(p − 1)p], quindi φ(p²) = p² − p = p(p − 1).

**Esempi.** φ(7) = 6; φ(8) = 2^{2}·1 = 4; φ(9) = 3·2 = 6; φ(125) = 5^{2}·4 = 100; φ(2^{5}) = 2^{4} = 16.

Per un numero qualsiasi serve il passo che segue.

**Proposizione (φ moltiplicativa).** Se a, b ≥ 1 e MCD(a, b) = 1, allora φ(ab) = φ(a)φ(b).

(In parole povere: per i numeri coprimi si può calcolare φ un pezzo alla volta.)

(Enunciato e dimostrazione vengono dal libro, cap. 7, prop. 7.17; non sono negli appunti del docente. La dimostrazione è qui riscritta senza omomorfismi.)

Dimostrazione. Sia N = ab. Si considera la funzione F: ℤ_{N} → ℤ_{a} × ℤ_{b}, [n]_{N} ↦ ([n]_{a}, [n]_{b}). È ben definita, perché a | N e b | N (se n ≡ n' mod N allora anche mod a e mod b).

1. Iniettiva. Se [n]_{a} = [n']_{a} e [n]_{b} = [n']_{b}, allora a | n − n' e b | n − n'; con MCD(a, b) = 1 anche ab | n − n'. Infatti n − n' = ak e b | ak con MCD(b, a) = 1, quindi b | k (capitolo 27) e ab | ak = n − n'. Dunque [n]_{N} = [n']_{N}.
2. Suriettiva. ℤ_{N} e ℤ_{a} × ℤ_{b} hanno lo stesso numero di elementi, ab; una funzione iniettiva tra insiemi finiti con la stessa cardinalità è suriettiva.
3. Rispetta il prodotto: F([m][n]) = ([mn]_{a}, [mn]_{b}) = ([m]_{a}[n]_{a}, [m]_{b}[n]_{b}). Quindi [n]_{N} è invertibile se e solo se [n]_{a} e [n]_{b} lo sono: se [n][n'] = [1] allora le componenti danno [1] ciascuna; viceversa, se [n]_{a}[x]_{a} = [1] e [n]_{b}[y]_{b} = [1], la F suriettiva fornisce [n'] con F([n']) = ([x]_{a}, [y]_{b}), e F([n][n']) = ([1], [1]) = F([1]) implica [n][n'] = [1] per l'iniettività.

Dunque F porta ℤ_{N}^{×} in biezione con ℤ_{a}^{×} × ℤ_{b}^{×}, e φ(ab) = φ(a)φ(b). ∎

Trappola d'esame: l'ipotesi MCD(a, b) = 1 è essenziale. 24 = 4 · 6 con MCD(4, 6) = 2, e φ(24) = 8 ≠ φ(4)φ(6) = 2 · 2 = 4. Invece 24 = 8 · 3 con MCD(8, 3) = 1 dà φ(8)φ(3) = 4 · 2 = 8.

**Metodo.** Per calcolare φ(N): si fattorizza N = p_{1}^{e_{1}} ⋯ p_{t}^{e_{t}}, e φ(N) = φ(p_{1}^{e_{1}}) ⋯ φ(p_{t}^{e_{t}}) = p_{1}^{e_{1}−1}(p_{1} − 1) ⋯ p_{t}^{e_{t}−1}(p_{t} − 1).

- φ(36) = φ(4)φ(9) = 2 · 6 = 12;
- φ(60) = φ(4)φ(3)φ(5) = 2 · 2 · 4 = 16;
- φ(360) = φ(8)φ(9)φ(5) = 4 · 6 · 4 = 96;
- φ(1000) = φ(8)φ(125) = 4 · 100 = 400;
- φ(42) = φ(2)φ(3)φ(7) = 1 · 2 · 6 = 12; φ(55) = φ(5)φ(11) = 4 · 10 = 40.


## Esercizio: invertibili e inversi in ℤ_{42}

**Testo.** In ℤ_{42} dire quali tra [5], [14], [13] sono invertibili e, se lo sono, calcolarne l'inverso.

- MCD(5, 42) = 1 e MCD(13, 42) = 1, quindi [5] e [13] sono invertibili; MCD(14, 42) = 14 ≠ 1, quindi [14] non lo è (è un divisore dello zero: [14][3] = [42] = [0]).
- Inverso di [5]. Euclide: 42 = 5 · 8 + 2; 5 = 2 · 2 + 1. Risalendo: 1 = 5 − 2 · 2 = 5 − 2(42 − 5 · 8) = 17 · 5 − 2 · 42. Quindi [5]^{−1} = [17]. Prova: 17 · 5 = 85 = 2 · 42 + 1.
- Inverso di [13]. Euclide: 42 = 13 · 3 + 3; 13 = 3 · 4 + 1. Risalendo: 1 = 13 − 3 · 4 = 13 − 4(42 − 13 · 3) = 13 · 13 − 4 · 42. Quindi [13]^{−1} = [13]: la classe è inversa di sé stessa. Prova: 13 · 13 = 169 = 4 · 42 + 1.

Le classi invertibili di ℤ_{42} sono φ(42) = 12: [1], [5], [11], [13], [17], [19], [23], [25], [29], [31], [37], [41].

## Esercizio: ℤ_{55}

**Testo.** In ℤ_{55} dire quali tra [2], [3], [5], [33], [39] sono invertibili e calcolarne gli inversi. (Il testo è dagli appunti del docente; lo svolgimento è nostro.)

- MCD(2, 55) = MCD(3, 55) = MCD(39, 55) = 1: invertibili. MCD(5, 55) = 5 e MCD(33, 55) = 11: non invertibili (divisori dello zero: [5][11] = [0], [33][5] = [165] = [0]).
- [2]: 55 = 27 · 2 + 1, quindi 1 = 55 − 27 · 2 e [2]^{−1} = [−27] = [28]. Prova: 2 · 28 = 56 = 55 + 1.
- [3]: 55 = 18 · 3 + 1, quindi [3]^{−1} = [−18] = [37]. Prova: 3 · 37 = 111 = 2 · 55 + 1.
- [39]: 55 = 39 + 16; 39 = 2 · 16 + 7; 16 = 2 · 7 + 2; 7 = 3 · 2 + 1. Risalendo: 1 = 7 − 3 · 2 = 7 − 3(16 − 2 · 7) = 7 · 7 − 3 · 16 = 7(39 − 2 · 16) − 3 · 16 = 7 · 39 − 17 · 16 = 7 · 39 − 17(55 − 39) = 24 · 39 − 17 · 55. Quindi [39]^{−1} = [24]. Prova: 39 · 24 = 936 = 17 · 55 + 1.

ℤ_{55}^{×} ha φ(55) = 40 elementi.

## Tipo esame: divisori dello zero e inverso in ℤ_{125}

Il testo seguente è una prova d'esame (4 febbraio 2025): ℤ_{N}, invertibili e φ escono spesso nei problemi d'esame.

**Testo.** a) Trovare tre coppie distinte di classi non nulle di ℤ_{125} con prodotto nullo. b) Provare che [3] ∈ ℤ_{125}^{×} e calcolarne l'inverso.

- a) [x][y] = [0] in ℤ_{125} se e solo se 5^{3} | xy. Esempi: [5][25] = [125] = [0]; [10][25] = [250] = [0]; [15][25] = [375] = [0]. Sono divisori dello zero tutti i multipli non nulli di 5: sono 24, e 24 + 100 invertibili + [0] = 125.
- b) MCD(3, 125) = 1. Bézout: 1 = 42 · 3 − 125, quindi [3]^{−1} = [42]. Prova: 3 · 42 = 126 = 125 + 1.

Altro esempio dello stesso tipo (esame 8 settembre 2025): 352 è invertibile modulo 533? Euclide dà MCD(352, 533) = 1 (533 = 352 + 181; 352 = 181 + 171; 181 = 171 + 10; 171 = 17 · 10 + 1) e l'inverso è [53]: 352 · 53 = 18656 = 35 · 533 + 1.

Trappola d'esame: per dire «non invertibile» basta un fattore comune tra a e N; per dire «invertibile» si deve mostrare MCD(a, N) = 1 e, se richiesto, scrivere Bézout e riportare il coefficiente di a come classe, con la prova finale a · inverso ≡ 1.
