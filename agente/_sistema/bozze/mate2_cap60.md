# 60. Esercizi svolti: aritmetica modulare

Sono gli esercizi del capitolo 7 del libro di testo. Teoria: capitoli 32 (inversi), 35 e 55 (φ, Eulero, potenze), 53-54 (omomorfismi, ciclici), 56 (prodotti), 57 (congruenze), 59 (criteri di divisibilità, generatori). Le soluzioni non sono nel libro: sono nostre, ricontrollate al calcolatore. Tra parentesi c'è il numero dell'esercizio nel libro; in 7.1 e 7.3 due moduli sono stampati in modo incoerente e qui vale quello del dominio.

## Esercizio 1: funzioni tra classi resto (7.1)
Testo. Quali funzioni sono ben definite? Tra queste, quali sono omomorfismi, e con quale nucleo?

Metodo: f([k]_{N}) = [g(k)]_{M} è ben definita se g(k + N) ≡ g(k) (mod M) per ogni k. Se g(k) = ak, basta M | aN, e allora f è sempre un omomorfismo.
- ℤ_{8} → ℤ_{12}, [3k]: 12 | 24. Omomorfismo, nucleo {[0], [4]}.
- ℤ_{14} → ℤ_{15}, [5k]: 15 ∤ 70. Non è ben definita.
- ℤ_{30} → ℤ_{36}, [k^{2}]: 1 e 31 sono la stessa classe, ma 31^{2} − 1^{2} = 960 non è multiplo di 36. Non è ben definita. (Con 0 e 30 non ci si accorge del problema: 30^{2} = 900 = 36 · 25.)
- ℤ_{12} → ℤ_{16}, [4k]: 16 | 48. Omomorfismo, nucleo {[0], [4], [8]}.
- ℤ_{21} → ℤ_{42}, [2k + 3]: 42 | 42, quindi è ben definita. Non è un omomorfismo, perché [0] ↦ [3].
- ℤ_{14} → ℤ_{10}, [3k − 1]: 10 ∤ 42. Non è ben definita.
- ℤ_{9} → ℤ_{54}, [2k^{3}]: 2(k + 9)^{3} − 2k^{3} = 54k^{2} + 486k + 1458 è multiplo di 54, quindi è ben definita. Non è un omomorfismo: f(1) + f(1) = [4], f(2) = [16].

Trappola d'esame: provare una sola coppia di rappresentanti può non bastare a scoprire che una funzione non è ben definita. Per dire «sì» serve il conto con k qualsiasi.

## Esercizio 2: tre nuclei (7.2)
Testo. Verificare che sono omomorfismi ben definiti e trovare il nucleo: a) ℤ_{10} → ℤ_{6}, [3k]; b) ℤ_{42} → ℤ_{36}, [6k]; c) ℤ_{80} → ℤ_{50}, [5k].

a) 6 | 30. 3k ≡ 0 (mod 6) ⟺ k pari: nucleo {[0], [2], [4], [6], [8]}.

b) 36 | 252 = 36 · 7. 6k ≡ 0 (mod 36) ⟺ 6 | k: nucleo ⟨[6]⟩, 7 elementi.

c) 50 | 400. 5k ≡ 0 (mod 50) ⟺ 10 | k: nucleo ⟨[10]⟩, 8 elementi.

## Esercizio 3: omomorfismi verso un gruppo di permutazioni (7.3)
Testo. Quali sono ben definite, e quali sono omomorfismi? a) ℤ_{10} → S_{4}, [k] ↦ π^{2k}, π = (1 3 4 2); b) ℤ_{16} → S_{5}, [k] ↦ π^{5k}, π = (1 2 4)(3 5); c) ℤ_{20} → S_{7}, [k] ↦ π^{9k}, π = (1 2 7)(3 6 5 4); d) ℤ_{22} → S_{8}, [k] ↦ π^{3k}, π = (1 7)(2 4 6 3 8).

Metodo: [k]_{N} ↦ π^{ak} è ben definita se e solo se per(π) | aN, e in quel caso è un omomorfismo, perché π^{a(k + h)} = π^{ak}π^{ah}.

a) per(π) = 4 divide 20: omomorfismo. b) per(π) = 6 non divide 80: non è ben definita. c) per(π) = 12 divide 180: omomorfismo. d) per(π) = 10 non divide 66: non è ben definita.

## Esercizio 4: inversi (7.4)
Testo. Quali classi sono invertibili, e con quale inversa?

Invertibili (MCD = 1), con l'inversa:
- [4]_{9} → 7; [7]_{10} → 3; [2]_{11} → 6; [7]_{12} → 7; [7]_{15} → 13; [9]_{20} → 9; [7]_{22} → 19;
- [10]_{23} → 7; [5]_{24} → 5; [9]_{29} → 13; [19]_{30} → 19; [11]_{32} → 3; [3]_{34} → 23;
- [13]_{36} → 25; [23]_{40} → 7; [17]_{55} → 13; [39]_{80} → 39; [71]_{100} → 31.

Non invertibili (MCD > 1): [6]_{9}, [8]_{10}, [6]_{14}, [9]_{15}, [9]_{21}, [15]_{24}, [18]_{30}, [10]_{36}, [35]_{42}, [10]_{95}.

Un conto per intero, [71]_{100}: 100 = 71 + 29; 71 = 2 · 29 + 13; 29 = 2 · 13 + 3; 13 = 4 · 3 + 1. Risalendo: 1 = 13 − 4 · 3 = 9 · 13 − 4 · 29 = 9 · 71 − 22 · 29 = 31 · 71 − 22 · 100. L'inversa è [31].

## Esercizio 5: rendere [n] un divisore dello zero (7.5)
Testo. Dato n ≠ 0, trovare N > 0 tale che [n]_{N} sia un divisore dello zero.

Si prende N = 2|n|: [n] ≠ [0], perché 0 < |n| < N, e [n] · [2] = [2n] = [0]. Anche [2] ≠ [0] se |n| ≥ 2. Per n = ±1 non è possibile: [±1] è invertibile per ogni N ≥ 2 (precisazione: il testo chiede solo n ≠ 0).

## Esercizio 6: gruppi moltiplicativi ciclici e non (7.6-7.7)
Testo. a) Trovare un generatore di ℤ_{7}^{×}, ℤ_{9}^{×}, ℤ_{11}^{×}, ℤ_{17}^{×}. b) Dimostrare che ℤ_{8}^{×}, ℤ_{15}^{×}, ℤ_{24}^{×} non sono ciclici.

a) Si usa il controllo del capitolo 59:
- ℤ_{7}^{×} (6 elementi): 3^{2} ≡ 2 e 3^{3} ≡ 6, nessuno è 1: [3]. Tutti i generatori: [3], [5].
- ℤ_{9}^{×} (6 elementi): 2^{2} = 4 e 2^{3} = 8: [2]. Tutti: [2], [5].
- ℤ_{11}^{×} (10 elementi): 2^{2} = 4 e 2^{5} ≡ 10: [2]. Tutti: [2], [6], [7], [8].
- ℤ_{17}^{×}: [3] (capitolo 59).

b) In ℤ_{8}^{×} e ℤ_{24}^{×} ogni elemento al quadrato dà [1], ma gli elementi sono 4 e 8. In ℤ_{15}^{×}, con 8 elementi, i periodi sono 1, 2 e 4: a^{4} ≡ 1 sia modulo 3 sia modulo 5 (Fermat), quindi modulo 15.

## Esercizio 7: la funzione φ (7.8)
Testo. Calcolare φ(n).
- 124 = 2^{2} · 31: 2 · 30 = 60
- 245 = 5 · 7^{2}: 4 · 42 = 168
- 300 = 2^{2} · 3 · 5^{2}: 2 · 2 · 20 = 80
- 320 = 2^{6} · 5: 32 · 4 = 128
- 408 = 2^{3} · 3 · 17: 4 · 2 · 16 = 128
- 667 = 23 · 29: 22 · 28 = 616
- 820 = 2^{2} · 5 · 41: 2 · 4 · 40 = 320
- 837 = 3^{3} · 31: 18 · 30 = 540
- 1350 = 2 · 3^{3} · 5^{2}: 1 · 18 · 20 = 360
- 1375 = 5^{3} · 11: 100 · 10 = 1000
- 3969 = 3^{4} · 7^{2}: 54 · 42 = 2268

## Esercizio 8: prodotti ciclici (7.9)
Testo. Quali sono ciclici? Per quelli che lo sono, trovare un generatore diverso da ([1], [1]).

ℤ_{m} × ℤ_{n} è ciclico se e solo se MCD(m, n) = 1 (capitolo 56). Lo sono ℤ_{6} × ℤ_{11}, ℤ_{8} × ℤ_{15}, ℤ_{12} × ℤ_{35}, ℤ_{49} × ℤ_{99}. Non lo sono ℤ_{14} × ℤ_{35} (MCD 7) e ℤ_{30} × ℤ_{105} (MCD 15).

Un altro generatore è sempre ([−1], [−1]), l'opposto di ([1], [1]). In generale ([a], [b]) genera quando MCD(a, m) = MCD(b, n) = 1.

## Esercizio 9: congruenze lineari (7.10)
Testo. Dire quali sono risolubili ed elencare le soluzioni (nel modulo dato).

Non risolubili, perché MCD(a, N) non divide il termine noto:
- 6X ≡ 7 (mod 12), MCD 6; 7X ≡ 2 (mod 21), MCD 7;
- 6X ≡ 9 (mod 30), MCD 6; 9X ≡ 11 (mod 54), MCD 9.

Risolubili:
- 3X ≡ 5 (mod 10): l'inverso di 3 è 7, 7 · 5 = 35, X = 5
- 8X ≡ 6 (mod 14): 4X ≡ 3 (mod 7), X = 6, 13
- 2X ≡ 10 (mod 15): l'inverso di 2 è 8, 8 · 10 = 80, X = 5
- 3X ≡ 8 (mod 20): l'inverso di 3 è 7, 7 · 8 = 56, X = 16
- 10X ≡ 6 (mod 24): 5X ≡ 3 (mod 12), X = 3, 15
- 15X ≡ 5 (mod 25): 3X ≡ 1 (mod 5), X = 2, 7, 12, 17, 22
- 7X ≡ 8 (mod 40): l'inverso di 7 è 23, 23 · 8 = 184, X = 24
- 12X ≡ 16 (mod 64): 3X ≡ 4 (mod 16), X = 12, 28, 44, 60

## Esercizio 10: criteri di divisibilità (7.11)
Testo. Quali numeri sono divisibili per 2, 3, 5, 9, 11?
- 372405912042: somma 39, somma alterna −1. Divisibile per 2 e 3.
- 2517090248794: somma 58, somma alterna −22. Divisibile per 2 e 11.
- 74100761224335: somma 45, somma alterna −1. Divisibile per 3, 5 e 9.
- 9113703764402: somma 47, somma alterna 17. Divisibile per 2.

## Esercizio 11: l'ultima cifra (7.12)
Testo. Trovare l'ultima cifra di a) 3^{755042}; b) 3^{905041} + 7^{448065}; c) 13^{899243} − 3^{577097}; d) 7^{299047} − 4^{377001}.

Si lavora modulo 10. φ(10) = 4, e per il resto di un esponente modulo 4 bastano le ultime due cifre.

a) 42 ≡ 2 (mod 4): 3^{2} = **9**.

b) 41 ≡ 1 e 65 ≡ 1: 3 + 7 = 10, ultima cifra **0**.

c) 13 ≡ 3; 43 ≡ 3 e 97 ≡ 1: 3^{3} − 3 = 24, ultima cifra **4**.

d) 47 ≡ 3: 7^{3} = 343 ≡ 3. Il 4 non è coprimo con 10: le sue potenze finiscono per 4 se l'esponente è dispari, per 6 se è pari. Quindi 3 − 4 = −1, ultima cifra **9**.

Attenzione: in c) e d) la cifra è quella del numero solo se la differenza è positiva, come qui: la prima potenza è molto più grande della seconda (precisazione).

## Esercizio 12: le ultime due cifre (7.13)
Testo. Trovare le ultime due cifre di a) 17^{894283}; b) 11^{437241} + 29^{722602}; c) 35^{396689}; d) 41^{488936} − 37^{472288}.

Si lavora modulo 100, con φ(100) = 40.

a) 894283 ≡ 3 (mod 40): 17^{3} = 4913, cioè **13**.

b) 437241 ≡ 1 e 722602 ≡ 2 (mod 40): 11 + 29^{2} = 11 + 841 = 852, cioè **52**.

c) 35 non è coprimo con 100. 35^{2} = 1225 ≡ 25 e 35 · 25 = 875 ≡ 75; 35 · 75 = 2625 ≡ 25. Da esponente 2 in poi si alternano 25 (pari) e 75 (dispari): 396689 è dispari, quindi **75**.

d) 488936 ≡ 16 e 472288 ≡ 8 (mod 40). 41 = 1 + 40 e 40^{2} ≡ 0, quindi 41^{k} ≡ 1 + 40k (mod 100) e 41^{16} ≡ 641 ≡ 41. Poi 37^{2} = 1369 ≡ 69, 37^{4} ≡ 69^{2} = 4761 ≡ 61, 37^{8} ≡ 61^{2} = 3721 ≡ 21. Risultato: 41 − 21 = **20** (la differenza è positiva, come nell'esercizio 11).

## Esercizio 13: classi di potenze (7.14)
Testo. Calcolare a) [3^{207859}]_{5}; b) [7^{240974}]_{11}; c) [6^{66095}]_{14}; d) [15^{96603}]_{24}; e) [9^{391203} + 13^{286341}]_{25}.

a) φ(5) = 4 e 207859 ≡ 3: 3^{3} = 27, **[2]**.

b) φ(11) = 10 e l'esponente è ≡ 4: 7^{2} ≡ 5 e 7^{4} ≡ 5^{2} = 25 ≡ 3, **[3]**.

c) 6^{2} = 36 ≡ 8 e 6 · 8 = 48 ≡ 6: esponente dispari dà **[6]**.

d) 15^{2} = 225 ≡ 9 e 15 · 9 = 135 ≡ 15: esponente dispari dà **[15]**.

e) φ(25) = 20. 391203 ≡ 3: 9^{3} = 729 ≡ 4. 286341 ≡ 1: 13. Somma: **[17]**.
