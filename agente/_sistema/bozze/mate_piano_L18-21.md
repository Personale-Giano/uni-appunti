# Piano capitoli Matematica discreta dal 35 (lezioni 18-21 = Appunti Lezione 8-11 del docente)
Preparato il 10 dic 2026 (FASE 1). Trascrizioni: `fonti_testo/Matematica discreta/appunti_docente_lezione{8,9,10,11}.md`. Registrazioni Webex di Lea Terracini (26 nov, 1, 3, 4 dic 2026) in FASE 2. Capitoli nuovi in versione corta (regole in `_sistema/RIFACIMENTO.md`), numerazione dal 35.

Nota numerazione: nei PDF del docente la numerazione è per argomento («Aritmetica modulare Lezione 2», «Gruppi Lezione 1-3»); sul sito sono L18-L21. Gli appunti 1-7 (perm1-7) sono già usati (L17 = perm7 = cap. 29-32).

## Lezione 8 (appunti 18 nov 2025, 9 pp.): Aritmetica modulare, parte 2 -> L18 (video 26 nov)
Argomenti in ordine:
- p. 1-2: ripasso ℤ_N, classi, rappresentante canonico, |ℤ_N| = N; somma e prodotto ben definiti; proprietà (assoc., comm., neutri, opposto, distributiva) => ℤ_N anello; non tutti invertibili (ℤ₄ vs ℤ₅).
- p. 2-3: tavola di moltiplicazione di ℤ₄, ℤ₅; ℤ_N^× = invertibili; ℤ₄^× = {1,3}, ℤ₅^×, ℤ₆^× = {1,5}; [1], [−1] sempre invertibili, [0] mai.
- p. 4: funzione di Eulero φ(N) = |ℤ_N^×|, φ(1..8); caratterizzazione a catena: ā invertibile ⟺ ax + Ny = 1 risolubile ⟺ MCD(a, N) = 1; ℤ₇^×, ℤ₈^×, ℤ₉^×.
- p. 5-6: Teorema ā ∈ ℤ_N^× ⟺ MCD(a,N)=1; ā⁻¹ = coefficiente di a in Bézout; esercizio in ℤ₄₂ (5̄⁻¹ = 17̄, 14̄ no, 13̄⁻¹ = 13̄) con Euclide.
- p. 7-8: esercizio ℤ₅₅ (2, 3, 5, 33, 39: testo, non svolto); ℤ_p^×, φ(p) = p−1, φ(p²) = p(p−1), φ(pᵐ) = pᵐ⁻¹(p−1).
- p. 8-9: zero-divisori; Proposizione: ā ≠ 0̄ zero-divisore ⟺ MCD(a,N) ≠ 1 (dim. in entrambi i versi); ℤ_N = {0̄} ⊔ ℤ_N^× ⊔ {zero-divisori}.

Collegamento: cap. 29-32 (congruenza, classi resto, operazioni, invertibili e Bézout). Probabile sovrapposizione col cap. 32 (invertibili, MCD(a,N)=1, inverso con Bézout, def. zero-divisori, tabelle ℤ₄ ℤ₅ ℤ₆): in FASE 2 controllare cosa c'è già e aggiungere solo i blocchi nuovi. Nuovo: funzione φ di Eulero, φ(p), φ(pᵐ), esercizi ℤ₄₂ e ℤ₅₅ svolti, Proposizione zero-divisori ⟺ MCD ≠ 1 con dimostrazione, partizione di ℤ_N.
Libro Mori: cap. 7 «Il gruppo moltiplicativo» pp. 137-141 stampate (PDF 149-153; φ di Eulero Def. 7.15 a p. 139, già indicata come NON usata in `libro_Mori_congruenze_note.md`). Il libro del cap. 7 è scansionato (nessun testo): per confronto serve leggere le immagini; sovrapposizione ALTA con L8. φ(pᵐ) e la caratterizzazione degli zero-divisori probabilmente nel libro; esercizi ℤ₄₂/ℤ₅₅ no.

## Lezione 9 (appunti 20 nov 2025, 9 pp.): Gruppi, lezione 1 -> L19 (video 1 dic)
- p. 1: struttura algebrica (X, *₁,…,*_k); semigruppo, monoide, gruppo; (ℤ_N,+,·), (S_n,∘).
- p. 2-3: gruppo ⇒ monoide ⇒ semigruppo; commutativo/abeliano; esempi: (ℕ,+) monoide comm., (ℤ,+) gruppo abeliano, (ℕ∖{0},+) semigruppo; ATTENZIONE alla chiusura ((ℤ∖{0},+) non è struttura: 1+(−1)=0); (ℤ,·) monoide, non gruppo; (ℤ_N,+); (ℚ,ℝ,ℂ con ·) non gruppi.
- p. 4-5: ℚ^×, ℝ^×, ℂ^× gruppi; ℤ_N^× gruppo abeliano (chiuso: MCD(a,N)=MCD(b,N)=1 ⇒ MCD(ab,N)=1); (ℤ_N^×,+) non è struttura; convenzioni di scrittura; monoide delle parole (libero), giustapposizione, non commutativo, non gruppo.
- p. 6: monoide di funzioni (ℱ(X),∘); gruppo simmetrico 𝒮(X), S_n (non comm. se n ≥ 3).
- p. 7: esercizio (classificare (𝒫(X),∩) e (𝒫(X),∪); testo, non svolto); gruppo banale; notazione moltiplicativa e additiva (potenze, multipli).
- p. 8-9: Proposizione sui gruppi: unicità del neutro, unicità dell'inverso, (x*y)⁻¹ = y⁻¹*x⁻¹, leggi di cancellazione; dim. di a) e d) (b e c lasciate vuote nel PDF).

Collegamento: cap. 16-21 (S_n, cicli, parità) come esempio; cap. 29-32 per ℤ_N e ℤ_N^×; cap. 1-2 per 𝒫(X), cap. 9 per composizione e inverse. Nessun capitolo esistente tratta le strutture algebriche.
Libro Mori: cap. 6 «Gruppi», «Definizione ed esempi» pp. 107-110 stampate (PDF 119-122): sovrapposizione ALTA (stesse definizioni ed esempi; probabilmente il libro ha anche le dimostrazioni di b e c).

## Lezione 10 (appunti 21 nov 2025, 9 pp.): Gruppi, lezione 2 -> L20 (video 3 dic)
- p. 1-4: gruppo prodotto diretto G₁×G₂ (operazione componente per componente): associativo, neutro (e₁,e₂), inverso (a⁻¹,b⁻¹); esempio ℤ₂×ℤ₃ (tavola solo parziale); Osservazione: G₁×G₂ abeliano ⟺ G₁, G₂ abeliani; S₃×ℤ₂ (ordine 12, esempio di prodotto e inverso); prodotto di n gruppi, Gⁿ, ℤ⁵ con somma.
- p. 5-6: sottogruppi: esempi (ℤ≤ℚ≤ℝ; ℚ^× non è sottogruppo di ℚ, ℤ_N^× non è sottogruppo di ℤ_N: operazioni diverse); definizione H ≤ G; (ℤ,+): ℕ no, 2ℤ sì, dispari no.
- p. 6-7: Proposizione: neutro e inverso di H coincidono con quelli di G; Proposizione: H ≤ G ⟺ A) chiuso, B) e ∈ H, C) x ∈ H ⇒ x⁻¹ ∈ H (dim. dei due versi).
- p. 8-9: Criterio dei sottogruppi (H ≠ ∅ e x*y⁻¹ ∈ H); esempio A_n ≤ S_n (dim. con scambi pari, |A_n| = n!/2); le permutazioni dispari non sono sottogruppo.

Collegamento: cap. 20-21 (parità, pari/dispari, scambi) per A_n; cap. 3 (induzione) no; L9 per gruppi. Libro Mori: cap. 6, «Sottogruppi» pp. 111-113 (PDF 123-125): sovrapposizione ALTA; il gruppo prodotto probabilmente negli esempi/esercizi.

## Lezione 11 (appunti 25 nov 2025, 8 pp.): Gruppi, lezione 3 -> L21 (video 4 dic)
- p. 1: ripasso sottogruppi, proposizione A,B,C e criterio; sottogruppi banali {e}, G.
- p. 2-3: H₁,H₂ ≤ G ⇒ H₁∩H₂ ≤ G (dim.); Nℤ ≤ ℤ; 2ℤ∩3ℤ = 6ℤ, 6ℤ∩4ℤ = 12ℤ, Nℤ∩Mℤ = mℤ con m = mcm(N,M); l'unione di sottogruppi in generale no (controesempio 2ℤ∪3ℤ).
- p. 3-4: Proposizione: tutti i sottogruppi di ℤ sono Nℤ (dim. con principio del minimo e divisione euclidea).
- p. 4-7: Esercizio: (ℚ×ℚ,*) con (a,b)*(c,d) = (ac+7bd, ad+bc): associativo (calcolo esplicito), commutativo, neutro (1,0), (0,0) senza inverso ⇒ non gruppo; X = (ℚ×ℚ)∖{(0,0)} chiuso (a²−7b² ≠ 0 perché √7 ∉ ℚ), invertibile via determinante ⇒ gruppo.
- p. 7-8: laterali: ∼₁ (x y⁻¹ ∈ H) e ∼₂ (y⁻¹ x ∈ H) relazioni di equivalenza (dim. di riflessiva, simmetrica, transitiva per ∼₁); classi = laterali destri / sinistri. Il PDF finisce qui (niente esempi di laterali, niente Lagrange: sono nella lezione successiva, non disponibile).

Collegamento: cap. 4 e 5 (partizioni, relazioni d'equivalenza), cap. 23 (divisione euclidea, mcm) e cap. 25 (Bézout, p.es. Nℤ = MCD), L10 per sottogruppi. Libro Mori: cap. 6, «Sottogruppi» pp. 111-113 e inizio «Il teorema di Lagrange» p. 114 (PDF 126): sovrapposizione ALTA; sottogruppi di ℤ e laterali nel libro (nota 7.2 di `libro_Mori_congruenze_note.md`: [r]_N = Nℤ + r). Gli esercizi su ℚ×ℚ e A_n del docente sono suoi (non nel libro).

## Proposta di capitoli nuovi (versione corta, 1.200-2.500 parole l'uno)
L18 (appunti 8 + video 26 nov), 3 capitoli:
- 35. La funzione φ di Eulero e il gruppo ℤ_N^× (tavole ℤ₄, ℤ₅, ℤ₆, φ(1..8), φ(p), φ(pᵐ); eventuale riassunto dei cap. 32 senza ripetizioni)
- 36. Invertibili e Bézout: esercizi svolti in ℤ₄₂ e ℤ₅₅ (se cap. 32 non li ha già)
- 37. Zero-divisori in ℤ_N (proposizione ⟺ MCD ≠ 1, partizione di ℤ_N)
L19 (appunti 9 + video 1 dic), 3 capitoli:
- 38. Strutture algebriche: semigruppi, monoidi, gruppi (definizioni, chiusura, esempi numerici)
- 39. Altri esempi di gruppi e monoidi (ℤ_N^×, parole, ℱ(X), gruppo simmetrico, 𝒫(X) con ∩ e ∪; notazioni)
- 40. Proprietà fondamentali dei gruppi (unicità neutro e inverso, (xy)⁻¹, cancellazione)
L20 (appunti 10 + video 3 dic), 2-3 capitoli:
- 41. Gruppo prodotto (ℤ₂×ℤ₃, S₃×ℤ₂, Gⁿ)
- 42. Sottogruppi e criterio (definizione, proposizione A,B,C, criterio x*y⁻¹)
- 43. Il sottogruppo alterno A_n (può essere unito al 42 se corto)
L21 (appunti 11 + video 4 dic), 3 capitoli:
- 44. Intersezione di sottogruppi e sottogruppi di ℤ (Nℤ, mcm)
- 45. Esercizio svolto: il gruppo (ℚ×ℚ,*) con 7bd
- 46. Laterali destri e sinistri (∼₁, ∼₂ di equivalenza; il resto dopo la registrazione/lezione 22)
Totale 11-12 capitoli (35-46). Se Emanuele vuole meno capitoli: unire 35+36, 38+39, 42+43, e 44 col 46.

## Cose aperte / avvertenze per la FASE 2
- Il libro (Mori, PDF scansionato senza testo): per i confronti leggere pp. 107-114 (PDF 119-126) e 137-141 (PDF 149-153) come immagini.
- Gli appunti sono scarni: spiegazioni, controesempi parlati e le dimostrazioni lasciate vuote (b, c della Prop. sui gruppi) vanno dalla registrazione.
- Tutorato 2 / esercizi del docente: non presenti qui.
- Esercizi lasciati senza soluzione: ℤ₅₅ (L8), 𝒫(X) con ∩, ∪ (L9): da risolvere (𝒫(X),∩) e (𝒫(X),∪) sono monoidi commutativi, non gruppi se X ≠ ∅; neutri X e ∅.
