# 52. Esercizi d'esame: le domande aperte e l'appello di settembre 2026

Le prime sono le domande della **seconda parte** degli esami dal 2024 al 2026 e delle simulazioni (una breve dimostrazione in 30 minuti), più due esercizi aperti della lezione 16. In fondo ci sono le domande chiuse dell'appello del 21 settembre 2026. Le soluzioni sono nostre: il sito degli esami non le riporta.

## Come si scrive una dimostrazione breve
1. Si scrive **che cosa si assume** e **che cosa si deve provare**.
2. Si **espandono le definizioni**: ⊆, ∩, ∪, complemento, simmetrica, transitiva.
3. Per provare un «per ogni» si prende un elemento **generico** («sia x ∈ …»), mai un esempio.
4. Ogni passo ha il suo perché: «per ipotesi», «per definizione di ∩».
5. Si chiude dicendo che cosa si è dimostrato.

Schemi ricorrenti:
- **X ⊆ Y**: si prende x ∈ X e si arriva a x ∈ Y.
- **X = Y**: doppia inclusione, oppure una catena di «se e solo se».
- **se e solo se**: due direzioni, provate separatamente.
- **per ogni n ∈ ℕ**, quando il caso n + 1 si ricava dal caso n: induzione, con base e passo dichiarati.

B^{c} indica il complemento U − B, che nei testi d'esame è scritto come B con una barra sopra.

Trappola d'esame: un disegno o un esempio aiutano a capire, ma non dimostrano un «per ogni». Un controesempio, invece, basta per confutarlo (capitolo 17).

## Inclusioni tra insiemi
**Settembre 2025.** Se C ⊆ A e C ⊆ B, allora C ⊆ A ∩ B.

Sia x ∈ C. Per la prima ipotesi x ∈ A, per la seconda x ∈ B. Quindi x ∈ A ∩ B per definizione di intersezione. ∎

**Giugno 2024.** Se A ⊆ A′ e B ⊆ B′, allora A ∩ B ⊆ A′ ∩ B′.

Sia x ∈ A ∩ B, cioè x ∈ A e x ∈ B. Per le ipotesi x ∈ A′ e x ∈ B′, quindi x ∈ A′ ∩ B′. ∎

**Giugno 2024.** Se A ⊆ B, allora P(A) ⊆ P(B).

Sia Z ∈ P(A), cioè Z ⊆ A. Se x ∈ Z allora x ∈ A, e per ipotesi x ∈ B: quindi Z ⊆ B, cioè Z ∈ P(B). ∎

**Gennaio 2024.** Con A, B ⊆ U: A ⊆ B se e solo se il complemento di B è contenuto nel complemento di A.

(⇒) Sia A ⊆ B e sia x ∈ U con x ∉ B. Se fosse x ∈ A, per ipotesi sarebbe x ∈ B: contraddizione. Quindi x ∉ A.

(⇐) Si applica il verso appena dimostrato agli insiemi B^{c} ⊆ A^{c}: si ottiene (A^{c})^{c} ⊆ (B^{c})^{c}, cioè A ⊆ B, perché il complemento del complemento è l'insieme di partenza. ∎

**Luglio 2024.** Se A ⊆ B ⊆ U, allora P(B^{c}) ⊆ P(A^{c}).

Da A ⊆ B segue B^{c} ⊆ A^{c} (proprietà che il testo permette di usare). Sia Z ∈ P(B^{c}), cioè Z ⊆ B^{c}. Allora Z ⊆ A^{c}, cioè Z ∈ P(A^{c}). ∎

**Simulazione 1.** Con A, B ⊆ U: A ∩ B = ∅ se e solo se A ⊆ B^{c}.

(⇒) Sia A ∩ B = ∅ e sia x ∈ A. Se fosse x ∈ B, sarebbe x ∈ A ∩ B, che è vuoto: contraddizione. Quindi x ∉ B, cioè x ∈ B^{c}.

(⇐) Sia A ⊆ B^{c}. Se esistesse x ∈ A ∩ B, da x ∈ A seguirebbe x ∉ B, contro x ∈ B. Quindi A ∩ B = ∅. ∎

## Uguaglianze tra insiemi
**Febbraio 2026.** A × (B ∪ C) = (A × B) ∪ (A × C).

Gli elementi dei due lati sono coppie. Per ogni coppia (x, y):
- (x, y) ∈ A × (B ∪ C)
- ⟺ x ∈ A e (y ∈ B oppure y ∈ C), per definizione di × e ∪
- ⟺ (x ∈ A e y ∈ B) oppure (x ∈ A e y ∈ C), per la distributività di «e» su «oppure»
- ⟺ (x, y) ∈ A × B oppure (x, y) ∈ A × C
- ⟺ (x, y) ∈ (A × B) ∪ (A × C). ∎

**Gennaio 2024.** (A ∪ B) − (A ∩ B) = (A − B) ∪ (B − A): è svolta nel capitolo 17, per doppia inclusione.

## Relazioni
**Luglio 2026.** Se R e S sono simmetriche su U, anche R ∩ S è simmetrica.

Sia (x, y) ∈ R ∩ S. Allora (x, y) ∈ R e, per la simmetria di R, (y, x) ∈ R. Allo stesso modo (y, x) ∈ S. Quindi (y, x) ∈ R ∩ S. ∎

**Gennaio 2025.** Se R e S sono transitive su U, anche R ∩ S è transitiva.

Siano (x, y) e (y, z) in R ∩ S. Stanno entrambe in R, che è transitiva: (x, z) ∈ R. Stanno entrambe in S: (x, z) ∈ S. Quindi (x, z) ∈ R ∩ S. ∎

Trappola d'esame: con l'**unione** la simmetria si conserva, la transitività no. Per esempio R = {(1, 2)} e S = {(2, 3)} sono transitive, ma R ∪ S non contiene (1, 3).

**Simulazione 2.** Se R su X è simmetrica, transitiva e «totale come funzione», cioè per ogni x esiste y con x R y, allora R è riflessiva.

Sia x ∈ X. Per ipotesi esiste y con x R y. Per simmetria y R x. Da x R y e y R x, per transitività, x R x. ∎

Senza l'ipotesi «per ogni x esiste y» è falso: la relazione vuota su un insieme non vuoto è simmetrica e transitiva, ma non riflessiva.

**Gennaio 2026.** Siano R^{1} = R e R^{n+1} = R^{n} ∘ R, dove (x, z) ∈ R ∘ S se (x, y) ∈ R e (y, z) ∈ S per qualche y. Dimostrare che l'unione T di tutte le R^{n}, con n ≥ 1, è transitiva. Il testo permette di usare l'associatività di ∘.

Attenzione: qui R ∘ S si legge «prima R, poi S», al contrario di g ∘ f tra funzioni (capitolo 29).

Lemma: R^{i} ∘ R^{j} = R^{i+j} per ogni i, j ≥ 1. Per induzione su j.
- Base, j = 1: R^{i} ∘ R = R^{i+1} per definizione.
- Passo: se vale per j, allora R^{i} ∘ R^{j+1} = R^{i} ∘ (R^{j} ∘ R) = (R^{i} ∘ R^{j}) ∘ R = R^{i+j} ∘ R = R^{i+j+1}. Si sono usate, nell'ordine, la definizione, l'associatività, l'ipotesi induttiva e la definizione.

Conclusione: siano (x, y) e (y, z) in T. Allora (x, y) ∈ R^{i} e (y, z) ∈ R^{j} per qualche i e j, quindi (x, z) ∈ R^{i} ∘ R^{j} = R^{i+j} ⊆ T. ∎

## Numeri, induzione e invarianti
**Giugno 2025.** Se n è un intero pari, anche n·n + n è pari.

Per ipotesi n = 2k con k intero. Allora n·n + n = 2k·n + 2k = 2(k·n + k), e k·n + k è intero: il numero è pari. ∎

**Febbraio 2024.** Con f(0) = 0 e f(n) = f(n − 1) + n per n > 0, dimostrare che f(k) = 1 + … + k per ogni k ≥ 0.

- Base, k = 0: f(0) = 0, che è la somma vuota.
- Passo: si suppone f(k) = 1 + … + k. Poiché k + 1 > 0, f(k + 1) = f(k) + (k + 1) = 1 + … + k + (k + 1). ∎

**Febbraio 2024.** Dimostrare che e = 2^{i} è un invariante del ciclo.

```
int i = 0;
int e = 1;
while (i < n) {
    e = 2 * e;
    i = i + 1;
}
```

Per induzione sul numero di volte in cui il ciclo è stato eseguito.
- Base, 0 volte: i = 0 ed e = 1 = 2^{0}.
- Passo: prima di un giro valga e = 2^{i}. I nuovi valori sono e′ = 2·e e i′ = i + 1, quindi e′ = 2 · 2^{i} = 2^{i+1} = 2^{i′}. ∎

**Lezione 16.** In una lista di n ≥ 1 numeri reali con media A, almeno uno è ≥ A.

Per assurdo siano tutti < A. Sommando, x_{1} + … + x_{n} < n·A. Ma per definizione di media x_{1} + … + x_{n} = n·A: contraddizione. ∎

**Lezione 16.** Se p → q, q → r e r → p, e una delle tre è vera, allora sono tutte vere.

Se è vera p, per modus ponens è vera q e poi r. Se è vera q, sono vere r e poi p. Se è vera r, sono vere p e poi q. In ogni caso sono vere tutte e tre. ∎

## Appello del 21 settembre 2026: domande chiuse
**1. Multimedia.** Un'immagine vettoriale si presta alla compressione lossy? **No**: è fatta di istruzioni geometriche, e perderne un pezzo cambia il disegno. Il campionamento memorizza il suono in ogni istante? **No**, solo a intervalli regolari. Una bitmap si presta alla compressione lossless? **Sì**, per esempio PNG.

**2. Una funzione booleana.** f(x, y, z) vale 1 solo per 110, 011 e 000. Risposte corrette:
- f implica ¬x ∨ ¬y ∨ ¬z: l'unica riga che la rende falsa è 111, dove f vale 0;
- f è rappresentata da (x ∧ y ∧ ¬z) ∨ (¬x ∧ y ∧ z) ∨ (¬x ∧ ¬y ∧ ¬z).

Sbagliate: f implica ¬x ∧ y (falso in 110 e in 000); f è una **congiunzione** di 3 mintermini (è una disgiunzione); la formula con tre soli maxtermini (gli zeri di f sono cinque, quindi ne servono cinque).

**3. Formule valide.** (R → Q) ↔ (¬R ∨ ¬¬Q); ¬R ∨ (Q → R); (Q → R) ∨ (R → Q). Non è valida ¬(Q ↔ R) ↔ ¬(Q → R): con Q falsa e R vera il primo lato è vero e il secondo falso.

**4. Flip-flop.** È il flip-flop SR del capitolo 44. Si inserisce 01 (0 in alto, 1 in basso) e poi 00. 01 è il comando di reset: l'uscita diventa **0**. 00 conserva il valore, quindi l'uscita **resta 0**. L'opzione «00 dà 0 perché è la tavola dell'OR» è sbagliata: dopo 10, con 00 l'uscita resterebbe 1.

**5. Inclusione.** A ⊆ A ∪ B si scrive ∀x (x ∈ A → x ∈ A ∪ B).

**6. Binario.** 239 = 11101111, cioè 255 − 16.

**7. Grammatiche.** G1: S → aA | bA | λ, A → c. G2: S → aSb | aaSbb | c. G3: S → aSb, aSb → aaSSbb | acb. Corrette:
- G3 è context-sensitive: aSb → aaSSbb e aSb → acb sostituiscono S nel contesto a_b;
- G1 e G2 sono context-free (G1 è anche regolare);
- G2 e G3 derivano aacbb: S ⇒ aSb ⇒ aaSbb ⇒ aacbb. In G3 l'ultimo passo usa aSb → acb.

Sbagliate: «G1 non è regolare»; «c'è un automa deterministico per G1 ma non uno non deterministico» (ogni automa deterministico è anche un caso particolare di non deterministico).

**8. Automa.** Stati σ0 (iniziale), σ1, σ2, σ3; accettano σ1 e σ3. Transizioni: σ0 va in σ1 con a e in σ2 con b; σ1 va in σ2 con a e resta in σ1 con b; σ2 resta in σ2 con a e va in σ3 con b; σ3 va in σ1 con a e in σ0 con b.
- Accettate: babababa (finisce in σ1), aaabbbb (σ3), aaaaabbbba (σ1).
- Rifiutate: abbbbbbbabb (σ0), bbbaaabbbaa (σ2).

**9. Funzioni.** Da {1, 2, 3} a {a, b, c} è biunivoca solo f_{B}, con valori a, b, c. Le altre ripetono un valore, quindi non sono iniettive: f_{A} dà a, b, a; f_{C} dà c, b, b; f_{D} dà c, b, c.
