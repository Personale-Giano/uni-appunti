@@ dopo cap43.9
**Quiz sul ritardo (lezione 2026).** In un quiz di ripasso del sito d'esame, svolto a lezione l'11 dic, il tempo è un intero scandito dal clock; il ritardo riceve all'istante t il bit x_{t} sul filo x e lo emette all'istante t + 1 sul filo y. Quale affermazione lo descrive? Delle quattro proposte, una prevedeva un anticipo (l'uscita uguale a un ingresso futuro), una un ritardo di due istanti, una diceva che il ritardo si realizza con un circuito combinatorio; la giusta è **y_{t+1} = x_{t}**. Un'uscita che dipende dal futuro sarebbe un salto indietro nel tempo, impossibile per un'architettura classica. Il ritardo **non** è combinatorio: si realizza facendo circolare il bit e rendendolo disponibile dopo un'unità di tempo.

(In parole povere: quello che esce adesso è quello che è entrato un istante fa.)

@@ dopo cap44.33
## Il circuito del flip-flop SR (lezione 2026)

Il circuito della Figura 12.1.8 del libro ha due OR e due NOT. S entra nel primo OR insieme all'uscita Q; il risultato, negato, va nel secondo OR insieme a R; il risultato, negato, è Q, che torna indietro al primo OR. Detto u il filo tra la prima negazione e il secondo OR:

```
u = ¬(S ∨ Q)          Q (nuovo) = ¬(R ∨ u)
```

Il docente controlla il circuito freccia per freccia (le frecce del diagramma del flip-flop sono 6) con le regole: 0 è neutro per l'OR (un OR con un ingresso 0 fa da filo e ricopia l'altro), 1 prevale nell'OR, il NOT scambia.
- **Comando 00 (mantenimento) con Q = 0.** Gli OR ricevono 0 da fuori e fanno da fili. Q = 0 arriva al primo OR, diventa u = 1, passa il secondo OR e il NOT lo riporta a 0: il ciclo si chiude e lo 0 continua a circolare. Con Q = 1 lo stesso ragionamento dà u = 0 e Q = 1. Quindi 00 mantiene entrambi i valori. Dentro il circuito non c'è lo stesso valore dappertutto (con Q = 0 sul filo u circola 1): si dice che è memorizzato 0 perché è ciò che esce.
- **Comando 01 (scrive 0).** Conviene seguire l'1, perché forza l'uscita dell'OR: R = 1 fa uscire 1 dal secondo OR e quindi Q = 0, qualunque cosa circolasse prima. Lo 0 risale, il primo OR riceve 0 e 0 e dà u = 1. Se poi si torna a 00, lo 0 si mantiene. Allo stesso modo **10** scrive 1. Il docente lascia come esercizio il controllo completo dei casi rimasti.

**Stati instabili.** Se all'accensione, per disturbi casuali, tutti i fili valgono 0 (u = 0 e Q = 0) e il comando è 00, i due NOT trasformano gli 0 in 1: tutti i fili diventano 1. Al passo dopo i NOT riportano tutto a 0, e così via: il circuito **oscilla** tra 0 e 1 alla frequenza dei suoi ritardi interni, senza fermarsi. Gli unici stati stabili con 00 sono i due «buoni» (u = 1, Q = 0 e u = 0, Q = 1). Questo circuito, semplicissimo ed economico, va quindi **inizializzato** con un comando 10 o 01 prima dell'uso. La simulazione delle due equazioni con aggiornamento simultaneo conferma: da (u, Q) = (0, 0) con 00 si passa a (1, 1), poi a (0, 0), e così via.

**Perché 11 è vietato (lezione 2026).** Con S = R = 1 entrambi gli OR danno 1 e entrambi i NOT danno 0: finché si tiene premuto 11 esce stabilmente 0, e sembra che 11 memorizzi 0. Ma quando si torna al mantenimento 00 tutti i fili valgono 0: è proprio lo stato instabile, e il flip-flop comincia a oscillare. Il comando 11 lo «fa impazzire».

**Cosa deve sapere l'informatico.** Raggiungere uno stato stabile è un problema degli ingegneri: si usa il flip-flop solo con i comandi previsti dal manuale. Per economia a volte si scelgono circuiti che non funzionano in tutti gli stati iniziali o con tutti i comandi; fuori dalle prescrizioni il risultato dipende da come è costruito.

**Riscrivere un bit con se stesso.** Il comando 10 quando c'è già 1 (o 01 quando c'è già 0) non cambia niente, ed è un caso frequentissimo: circa la metà delle scritture riscrive lo stesso valore. Non conviene controllare prima, perché il controllo costerebbe più tempo della scrittura. Controllare se un lavoro è già fatto conviene solo quando il lavoro è costoso.

@@ dopo cap44.48
## Esercizi del sito d'esame sui flip-flop (lezione 2026)

Il docente ha svolto a lezione alcuni quiz di ripasso del sito d'esame, «già più o meno del livello dell'esame». Il consiglio per i circuiti sequenziali: prima capire bene come funziona il circuito (cosa fanno 00, 01, 10), poi controllare una per una le affermazioni. All'esame si ricopia il circuito sul foglio e si scrivono sopra i valori dei fili: i fogli li danno i docenti (si possono chiedere; non si usano i propri, salvo permesso speciale).

**Un flip-flop diverso.** In uno dei quiz il circuito ha un OR, un AND e una sola negazione, e il valore che circola coincide con l'uscita. Le regole usate: 0 è neutro per l'OR e 1 prevale; dualmente 1 è neutro per l'AND e 0 prevale. Risultato dell'analisi a lezione: con 00 circola il valore che c'era (x resta x); con l'ingresso superiore a 1 e quello inferiore a 0 esce 1, qualunque fosse il valore; con 0 sopra e 1 sotto esce 0. Quindi, pur essendo fatto in modo diverso dal flip-flop SR, dal punto di vista ingresso-uscita **si comporta allo stesso modo**: 00 mantiene, 01 scrive 0, 10 scrive 1. Le affermazioni giudicate dal docente:
- «Se esce 1 e si mette 1 sopra e 0 sotto, l'uscita resta 1»: vera (il valore viene riscritto con se stesso).
- «Se esce x e si mette 00, l'uscita cambia in 1»: falsa (00 mantiene).
- «Il circuito è combinatorio»: falsa (c'è un ciclo).

**Un terzo flip-flop.** Un altro quiz ha due OR e due NOT collegati in modo diverso dal flip-flop SR. Con 00 gli OR fanno da fili e il valore passa per due negazioni: ¬¬x = x, quindi 00 mantiene. Con S = 1 l'1 prevale nell'OR e si scrive 1, con R = 1 (e S = 0) si scrive 0: «il set prevale». Il docente non ha concluso se questo circuito possa oscillare partendo da tutti zeri come il flip-flop SR (a suo parere no): l'ha lasciato come domanda per la lezione successiva. Sono curiosità da ingegneri: all'informatico interessa il comportamento con i comandi previsti.
