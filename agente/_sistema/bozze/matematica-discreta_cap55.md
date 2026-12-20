# 55. Teorema di Eulero, teorema di Fermat e potenze modulo N

## I due teoremi
Il gruppo ℤ_{N}^{×} ha φ(N) elementi (capitolo 35). In un gruppo finito ogni elemento elevato all'ordine del gruppo dà il neutro (capitolo 54): quindi [a]^{φ(N)} = [1] per ogni [a] ∈ ℤ_{N}^{×}.

**Teorema (Eulero).** Per ogni a ∈ ℤ con MCD(a, N) = 1 si ha a^{φ(N)} ≡ 1 (mod N).

**Teorema (piccolo teorema di Fermat).** Se p è primo e p non divide a, allora a^{p−1} ≡ 1 (mod p).

**Dimostrazione.** Fermat è il caso N = p di Eulero, perché φ(p) = p − 1 e MCD(a, p) = 1 quando p non divide a. ∎

(In parole povere: se la base non ha fattori in comune con il modulo, le sue potenze tornano a 1 dopo φ(N) passi, e il giro ricomincia.)

Esempi: φ(10) = 4 e 3^{4} = 81 ≡ 1 (mod 10); con p = 7, 2^{6} = 64 ≡ 1 (mod 7).

**Attenzione:** φ(N) è un esponente che funziona sempre, non per forza il più piccolo. Il più piccolo è il periodo di [a], che divide φ(N): modulo 7, [2] ha periodo 3 (2^{3} = 8 ≡ 1), e 3 divide 6.

Trappola d'esame: Eulero vale **solo** se MCD(a, N) = 1. Per esempio φ(4) = 2, ma 2^{2} ≡ 0 (mod 4), non 1.

## Il metodo per le potenze
Per calcolare il resto di a^{B} diviso N con B enorme e MCD(a, N) = 1:
1. si calcola φ(N);
2. si divide l'esponente per φ(N): B = q · φ(N) + r;
3. a^{B} = (a^{φ(N)})^{q} · a^{r} ≡ a^{r} (mod N);
4. si calcola a^{r} con pochi conti, riducendo modulo N a ogni passo e usando, se serve, numeri negativi piccoli.

Trappola d'esame: l'esponente si riduce modulo **φ(N)**, non modulo N.

## Esempio: 3^{12007} diviso 29
Si cerca il rappresentante tra 0 e 28 di [3]^{12007} in ℤ_{29}.
- MCD(3, 29) = 1 e φ(29) = 28.
- 12007 = 28 · 428 + 23, quindi 3^{12007} ≡ 3^{23} (mod 29).
- Si nota che 3^{3} = 27 ≡ −2. Allora 3^{23} = (3^{3})^{7} · 3^{2} ≡ (−2)^{7} · 9 = −128 · 9.
- −128 ≡ −12, e −12 · 9 = −108 ≡ 8 (mod 29).

**Il resto è 8.**

## Quando la base non è coprima con il modulo
Eulero non si può usare. Le potenze si ripetono comunque, perché le classi sono in numero finito: si scrivono le prime potenze, si trova il giro e da dove comincia.

Esempio: il resto di 2^{141232} + 7^{6536779} diviso 30. Si lavora in ℤ_{30}, calcolando i due addendi separatamente.

**Il termine con 7** (coprimo con 30):
- 30 = 2 · 3 · 5, quindi φ(30) = 1 · 2 · 4 = 8;
- 6536779 ≡ 3 (mod 8);
- [7]^{6536779} = [7]^{3} = [343] = [13].

**Il termine con 2** (non coprimo con 30). Le potenze di [2] sono 2, 4, 8, 16, e poi di nuovo 2, 4, 8, 16. Quindi per s ≥ 1:
- [2]^{s} = [2] se s ≡ 1 (mod 4);
- [2]^{s} = [4] se s ≡ 2 (mod 4);
- [2]^{s} = [8] se s ≡ 3 (mod 4);
- [2]^{s} = [16] se s ≡ 0 (mod 4).

Poiché 141232 ≡ 0 (mod 4), è [2]^{141232} = [16].

Somma: [16] + [13] = [29]. **Il resto è 29.**

Trappola d'esame: la potenza [2]^{0} = [1] non fa parte del giro. La successione è periodica solo da s = 1 in poi, perciò con esponente multiplo di 4 il risultato è [16] e non [1].

## Due usi frequenti
**L'inverso come potenza.** Se MCD(a, N) = 1, da a · a^{φ(N)−1} ≡ 1 segue [a]^{−1} = [a]^{φ(N)−1}. Esempio: in ℤ_{10}, [3]^{−1} = [3]^{3} = [27] = [7].

**L'ultima cifra.** È il resto modulo 10. Per 7^{222}: φ(10) = 4 e 222 ≡ 2 (mod 4), quindi l'ultima cifra è quella di 7^{2} = 49, cioè 9.
