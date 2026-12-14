# 49. Grammatiche regolari e automi: automi non deterministici

(Libro §12.4, dalla registrazione 2025 della stessa lezione e dalle risposte agli esercizi di ripasso del libro. Nel 2026 l'argomento è in programma il 17 e 18 dic.)

## L'idea

Grammatiche regolari e automi a stati finiti sono legati strettamente. Da un automa si ottiene una grammatica regolare; da una grammatica regolare si ottiene un automa, in generale **non deterministico** (il passaggio a un automa deterministico è il §12.5). I non terminali della grammatica diventano gli stati, le produzioni A → aB diventano frecce. Il passaggio che interessa di più è il secondo: nella registrazione 2025 il docente dice che all'esame si chiede, data una grammatica regolare, come scrivere l'automa.

## Dall'automa alla grammatica

**Teorema.** Sia A = (I, S, f, 𝒜, σ) un automa a stati finiti. Sia G la grammatica regolare con non terminali N = S, terminali T = I, simbolo iniziale σ e produzioni:
- S → xS′ per ogni freccia etichettata x da S a S′;
- S → λ per ogni stato di accettazione S.

Allora l'insieme delle stringhe accettate da A è L(G).

(In parole povere: ogni freccia «da S leggo x e vado in S′» diventa la regola «S produce x e poi passa il compito a S′»; la regola S → λ dice «se sei in uno stato di accettazione puoi fermarti qui».)

**Esempio (svolto a lezione nel 2025).** L'automa delle a in numero dispari (capitolo 46, stati E e O, E iniziale, O di accettazione) diventa:

```
E → aO     E → bE     O → aE     O → bO     O → λ
```

Senza O → λ nessuna derivazione finirebbe mai, perché ogni produzione aggiunge un simbolo e lascia un compito: la regola O → λ è lo stato di accettazione. Per esempio bab: E ⇒ bE ⇒ baO ⇒ babO ⇒ bab.

## Gli automi non deterministici

Se si fa il passaggio al contrario, una grammatica regolare non dà in generale un automa: da un non terminale A con la lettera a possono esserci **nessuna** produzione A → aB oppure **due o più** (A → aB e A → aC). Si ottiene una versione più larga di automa.

**Definizione.** Un **automa a stati finiti non deterministico** A = (I, S, f, 𝒜, σ) è formato da un insieme finito I di simboli di ingresso, un insieme finito S di stati, una funzione di stato prossimo f : S × I → 𝒫(S), un sottoinsieme 𝒜 ⊆ S di stati di accettazione e uno stato iniziale σ ∈ S.

(In parole povere: come un automa, ma da uno stato con un simbolo si può andare in nessuno stato (ci si blocca), in uno solo o in più stati (la strada si biforca). f restituisce un insieme di stati, anche vuoto.)

**Definizione.** Una stringa α è **accettata** da un automa non deterministico A se nel diagramma di A esiste **almeno un** cammino che rappresenta α, parte dallo stato iniziale e finisce in uno stato di accettazione. Due automi non deterministici sono **equivalenti** se accettano esattamente le stesse stringhe.

(In parole povere: si provano tutte le strade possibili. Basta che una sola arrivi in un doppio cerchio perché la stringa sia accettata; è rifiutata solo se tutte si bloccano o finiscono fuori dai doppi cerchi.)

Un tentativo che si blocca o finisce in uno stato di rifiuto **non** vuol dire che la stringa sia rifiutata: vuol dire solo che quel tentativo è fallito. I tentativi possono essere moltissimi (in genere crescono in modo esponenziale con la lunghezza), quindi decidere a mano è faticoso.

Il docente presenta l'automa non deterministico come un **progetto incompleto** di algoritmo: in certi casi non si sa che cosa fare (nessuna freccia), in altri c'è da scegliere tra più strade. Da lì si ricava poi un automa deterministico, traducibile in un programma o in un circuito.

## Dalla grammatica all'automa non deterministico

**Teorema.** Sia G = (N, T, P, σ) una grammatica regolare. Si costruisce l'automa non deterministico A con:
- simboli di ingresso T;
- stati N più uno stato nuovo F (F ∉ N ∪ T);
- stato iniziale σ;
- f(S, x) = {S′ | S → xS′ ∈ P} ∪ {F | S → x ∈ P};
- stati di accettazione: F e tutti gli S per cui S → λ è una produzione.

Allora A accetta esattamente le stringhe di L(G).

(In parole povere: ogni regola S → xS′ diventa una freccia x da S a S′; ogni regola S → x, che chiude la stringa, diventa una freccia x verso lo stato finale F; i non terminali che possono sparire (S → λ) diventano stati di accettazione. F non ha frecce uscenti.)

Il docente nota che le produzioni A → a non sono indispensabili: si possono sostituire con A → aF e F → λ, ed è proprio quello che fa lo stato F della costruzione.

**Esempio (la grammatica dell'Esempio 12.3.4).** σ → bσ, σ → aS, S → bS, S → b. La costruzione dà lo stesso automa che il docente mostra come primo esempio di automa non deterministico (Figura 12.4.2, dove lo stato S si chiama C). Gli stati sono σ, S e F (l'unico di accettazione, perché non ci sono produzioni con λ):
- σ → bσ: cappio b su σ;
- σ → aS: freccia a da σ a S;
- S → bS: cappio b su S;
- S → b: freccia b da S a F.

![L'automa non deterministico ottenuto dalla grammatica σ → bσ | aS, S → bS | b: da S con b si può restare in S o andare in F.](figure/fond/nfa_grammatica_12_3_4.png|10)

Non è un automa deterministico: da S con b ci sono due possibilità (S e F), mentre da S con a e da F con qualunque simbolo non c'è nessuna freccia e ci si blocca.

**Esempio (svolto a lezione).** La stringa abb dà tre tentativi:
- σ →a S →b F, poi la seconda b blocca F: fallito;
- σ →a S →b S →b S: finisce in S, non di accettazione: fallito;
- σ →a S →b S →b F: finisce in F, di accettazione.

Uno dei tre riesce, quindi **abb è accettata**. Invece bba è rifiutata: l'unico cammino è σ →b σ →b σ →a S e S non è di accettazione. In generale l'automa accetta b^{n}ab^{m} con n ≥ 0, m ≥ 1: lo stesso linguaggio della grammatica (capitolo 47), come garantisce il teorema.

Il passo successivo (§12.5, lezione del 18 dic 2026 secondo il programma) trasforma un automa non deterministico in uno deterministico equivalente seguendo tutte le strade in parallelo.

## Domande tipo quiz (svolte a lezione nel 2025)

- «Ogni grammatica regolare è context-free»: vero.
- «Tutte le produzioni context-free sono produzioni di una grammatica regolare»: falso (per esempio σ → aσb).
- «Un automa deterministico riconosce solo linguaggi regolari» e «il linguaggio accettato da un automa finito può essere generato da una grammatica regolare»: veri, per il primo teorema.
- Le espressioni regolari (una notazione usata un tempo per descrivere gli stessi linguaggi nelle ricerche) servono solo come motivazione: il docente ha detto nel 2025 che non si chiedono all'esame.

Trappola d'esame: con un automa non deterministico **non** basta seguire una strada. Se la prima strada provata fallisce bisogna provare le altre; la stringa è rifiutata solo quando tutte falliscono.
