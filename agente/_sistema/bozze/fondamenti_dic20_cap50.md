# 50. Dall'automa non deterministico all'automa deterministico
(Libro §12.5 e lezione del 18 dic 2026.)

## Il problema
Da una grammatica regolare si ottiene subito un automa **non deterministico** (capitolo 49), che però è un algoritmo incompleto: in certi stati, con certi simboli, non dice che cosa fare, e in altri lascia la scelta tra più strade. Per avere un programma o un circuito serve un automa deterministico che accetti le stesse stringhe.

L'idea ha due passi: prima si simula il non determinismo con il **parallelismo** (si seguono tutte le strade insieme), poi il parallelismo con un calcolo **sequenziale** (l'insieme delle strade aperte diventa un unico stato).

## Gli stati attivi
In ogni momento l'automa non deterministico ha un **insieme di stati attivi**. All'arrivo di un simbolo ogni stato attivo applica le proprie regole e si spegne: può accendere zero, uno, due o più stati, anche se stesso. Il nuovo insieme raccoglie tutti gli stati accesi.
- Uno stato che non ha frecce con quel simbolo non accende niente: quel tentativo muore.
- Uno stato con due frecce con quel simbolo ne accende due: il tentativo si sdoppia.
- Se l'insieme diventa vuoto, resta vuoto per sempre, perché non c'è più nessuno che possa accendere uno stato.

Formalmente, leggendo x uno stato y sta nel nuovo insieme Y se e solo se **esiste** uno stato z del vecchio insieme X con y ∈ f(z, x). Il risultato è uno solo per ogni coppia (X, x): la regola sugli insiemi è deterministica.

## La costruzione
**Definizione.** Dato un automa non deterministico A = (I, S, f, 𝒜, σ), l'**automa deterministico associato** A′ = (I, S′, f′, 𝒜′, σ′) è così fatto:
- S′ = 𝒫(S): gli stati sono tutti i sottoinsiemi di S;
- i simboli di ingresso sono gli stessi I;
- lo stato iniziale è σ′ = {σ};
- 𝒜′ = {X ⊆ S | X ∩ 𝒜 ≠ ∅}: gli insiemi che contengono **almeno uno** stato di accettazione;
- f′(X, x) = ⋃_{z ∈ X} f(z, x), e f′(∅, x) = ∅.

(In parole povere: ogni stato nuovo è la lista dei posti in cui l'automa di partenza potrebbe trovarsi; si accetta se almeno uno di quei posti è di accettazione.)

**Teorema (equivalenza).** A′ accetta esattamente le stesse stringhe di A.
(In parole povere: la versione senza scelte dà sempre la stessa risposta di quella con le scelte.)

**Dimostrazione.** Dopo aver letto una stringa α, A′ si trova nell'insieme di tutti gli stati in cui A può arrivare da σ leggendo α. Vale per la stringa vuota, perché σ′ = {σ}; e se vale per α, vale per αx per come è definita f′. Quindi A′ accetta α se e solo se quell'insieme contiene uno stato di accettazione, cioè se esiste **almeno un** cammino di A che accetta α.

**Corollario.** Ogni automa non deterministico con n stati ha un automa deterministico equivalente con **al più 2^{n} stati**.

**Teorema (linguaggi regolari).** Un linguaggio L è regolare se e solo se esiste un automa a stati finiti che accetta esattamente le stringhe di L.
(In parole povere: ciò che si scrive con una grammatica regolare è esattamente ciò che una macchina a memoria fissa sa controllare.)

**Dimostrazione.** Se L è generato da una grammatica regolare, si costruisce l'automa non deterministico (capitolo 49) e poi quello deterministico associato. Se invece L è accettato da un automa, l'automa si traduce in una grammatica regolare (capitolo 49).

Grammatiche regolari, automi deterministici e automi non deterministici descrivono quindi **gli stessi linguaggi**.

## Esempio completo (svolto a lezione)
La grammatica, con simbolo iniziale σ, è:
```
σ → aσ     σ → aC     σ → bD
C → bC     C → λ
D → aC     D → aD     D → λ
```
L'automa non deterministico ha gli stati σ, C, D. C e D sono di accettazione, perché hanno la produzione che porta in λ. Non servono stati aggiunti: nessuna produzione ha la forma A → a.

![L'automa non deterministico: σ con a ha due scelte, D con a ha due scelte, mancano C con a e D con b.](figure/fond/nfa_12_5.png|8)

Si parte da {σ} e si calcola dove portano a e b, un insieme alla volta:
```
insieme     leggo a     leggo b     accetta?
{σ}         {σ,C}       {D}         no
{σ,C}       {σ,C}       {C,D}       sì
{D}         {C,D}       ∅           sì
{C,D}       {C,D}       {C}         sì
{C}         ∅           {C}         sì
∅           ∅           ∅           no
```
Per esempio f′({σ,C}, b) = f(σ, b) ∪ f(C, b) = {D} ∪ {C} = {C,D}. In {C,D}, leggendo a, C muore ma D si sdoppia e riaccende C: l'insieme resta {C,D}.

![L'automa deterministico equivalente, con i soli stati raggiungibili: rifiutano soltanto {σ} e ∅.](figure/fond/dfa_12_5.png|13)

I sottoinsiemi di {σ, C, D} sono 2^{3} = 8, ma nella tabella ne compaiono 6: {σ,D} e {σ,C,D} non si raggiungono con nessuna stringa. Uno **stato irraggiungibile** si può togliere: l'automa accetta le stesse stringhe, con gli stessi calcoli.

Alcune letture:
- a: {σ} → {σ,C}, accettata;
- b: {σ} → {D}, accettata;
- baba: {σ} → {D} → {C,D} → {C} → ∅, **rifiutata** (e con ∅ qualunque seguito resta rifiutato).

## Il metodo, passo per passo
- Se si parte da una grammatica, disegnare l'automa non deterministico (capitolo 49).
- Il primo stato è {σ}.
- Per ogni insieme e ogni simbolo, unire tutti gli stati raggiunti dai suoi elementi.
- Ogni insieme nuovo diventa una riga da completare; ∅ va in ∅ con ogni simbolo.
- Fermarsi quando non compaiono insiemi nuovi: gli altri sono irraggiungibili.
- Cerchiare due volte gli insiemi che contengono almeno uno stato di accettazione.
- Controllare una stringa breve e quella vuota.

## Un secondo esempio
La grammatica σ → bσ | aS, S → bS | b del capitolo 49 ha l'automa non deterministico con stati σ, S, F (solo F accetta). Gli stati raggiungibili sono quattro (su 2^{3} = 8):
```
insieme     leggo a     leggo b     accetta?
{σ}         {S}         {σ}         no
{S}         ∅           {S,F}       no
{S,F}       ∅           {S,F}       sì
∅           ∅           ∅           no
```
Accetta abb ({σ} → {S} → {S,F} → {S,F}) e rifiuta bba ({σ} → {σ} → {σ} → {S}).

Trappola d'esame: un insieme è di accettazione se **almeno uno** dei suoi stati accetta, non tutti. E {σ} è di accettazione solo se σ lo era.

Trappola d'esame: l'insieme vuoto è uno stato vero dell'automa deterministico (un pozzo di rifiuto): se è raggiungibile va disegnato, con un cappio per ogni simbolo.

## Quanto costa
Gli stati possono crescere da n a 2^{n}: 10 stati danno 1024, 20 danno 1 048 576. Nell'implementazione però non serve elencarli: basta un vettore di n booleani (n flip-flop), uno per ogni stato di partenza, acceso se lo stato è attivo. Esistono anche algoritmi che riducono gli stati, fino a un automa deterministico equivalente minimo, unico a meno dei nomi.

Il docente ha detto che implementazioni e algoritmi di riduzione **non fanno parte dell'esame**.
