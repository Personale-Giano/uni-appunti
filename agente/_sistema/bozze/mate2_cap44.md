# 44. Il teorema di Lagrange negli esempi: ℤ_{p}, S_{3} e S_{4}

Il teorema di Lagrange (capitolo 43) dice quali ordini **possono** avere i sottogruppi di un gruppo finito. Negli esercizi si usa in due modi: per escludere certi ordini e per restringere la ricerca dei sottogruppi.

**Definizione.** Se G è un gruppo finito, il numero dei suoi elementi |G| si chiama **ordine** di G.

(In parole povere: l'ordine di un gruppo è quanti elementi ha.)

## I sottogruppi di ℤ_{p} con p primo

ℤ_{7} ha ordine 7 e i divisori di 7 sono solo 1 e 7. Per Lagrange un sottogruppo H ≤ ℤ_{7} ha quindi ordine 1 o 7.

- Se |H| = 1, H contiene solo l'elemento neutro: H = {[0]}.
- Se |H| = 7, H è un sottoinsieme di ℤ_{7} con 7 elementi, quindi è tutto ℤ_{7}.

Lo stesso ragionamento vale per ogni primo p.

**Proposizione.** Se p è primo, gli unici sottogruppi di (ℤ_{p}, +) sono i sottogruppi banali {[0]} e ℤ_{p}.

(In parole povere: un gruppo con un numero primo di elementi non ha sottogruppi «intermedi».)

Trappola d'esame: Lagrange dà una condizione **necessaria**, non sufficiente. In ℤ_{6} l'insieme H = {[1], [2]} ha 2 elementi, e 2 divide 6, ma H non è un sottogruppo: non contiene [0] e non è chiuso, perché [1] + [1] = [2] va bene ma [1] + [2] = [3] ∉ H.

## Tutti i sottogruppi di S_{3}

|S_{3}| = 6, quindi un sottogruppo può avere ordine 1, 2, 3 o 6 (capitolo 43). Vediamo quali ci sono davvero.

- **Ordine 1**: solo {id}.
- **Ordine 2**: H = {id, σ}. Perché H sia chiuso e contenga gli inversi serve σ ∘ σ = id, cioè σ deve essere l'inverso di sé stesso: una trasposizione. Ci sono quindi **tre** sottogruppi di ordine 2: {id, (1 2)}, {id, (1 3)}, {id, (2 3)}.
- **Ordine 3**: H = {id, σ, τ}. H non può contenere una trasposizione t, altrimenti {id, t} sarebbe un sottogruppo di ordine 2 dentro H, e 2 non divide 3 (Lagrange applicato a H). Restano i 3-cicli: un 3-ciclo non è l'inverso di sé stesso, quindi deve stare in H insieme al suo inverso. L'unica possibilità è A_{3} = {id, (1 2 3), (1 3 2)}.
- **Ordine 6**: solo S_{3}.

## Esempi in S_{4}

|S_{4}| = 4! = 24, con divisori 1, 2, 3, 4, 6, 8, 12, 24. Quindi S_{4} non ha sottogruppi di ordine 5 (5 ∤ 24). Alcuni sottogruppi di S_{4}:

- ordine 1: {id};
- ordine 2: {id, (1 2)};
- ordine 3: {id, (1 2 3), (1 3 2)}. Con a = id, b = (1 2 3), c = (1 3 2) la tavola è: b ∘ b = c, b ∘ c = c ∘ b = a, c ∘ c = b;
- ordine 4: {id, (1 2 3 4), (1 3)(2 4), (1 4 3 2)}. Infatti (1 2 3 4) ∘ (1 2 3 4) = (1 3)(2 4), e il quadrato di (1 3)(2 4) è id;
- ordine 12: il gruppo alterno A_{4}, perché |A_{n}| = n!/2 (capitolo 40).

Gli esempi di ordine 2, 3 e 4 seguono una regola generale.

**Proposizione.** Se σ è un k-ciclo in S_{n}, allora {id, σ, σ^{2}, …, σ^{k−1}} è un sottogruppo di S_{n} con k elementi.

(In parole povere: le potenze di un ciclo di lunghezza k formano un sottogruppo, perché dopo k passi si torna all'identità: σ^{k} = id, cioè il periodo di un k-ciclo è k, capitolo 18.)

## Lagrange non si inverte

Se d divide |G| **non** è detto che G abbia un sottogruppo di ordine d. L'esempio classico, già visto nel capitolo 43, è A_{4}: ha ordine 12 ma nessun sottogruppo di ordine 6 (la dimostrazione è lunga e non si fa).

Per i **gruppi abeliani** invece il teorema si inverte: se G è abeliano finito e d divide |G|, allora G ha un sottogruppo di ordine d. Anche questo si enuncia senza dimostrazione.

Trappola d'esame: per un gruppo **non abeliano** come S_{n} o A_{n}, da «d divide |G|» non si può concludere che esista un sottogruppo di ordine d; per un gruppo abeliano sì.
