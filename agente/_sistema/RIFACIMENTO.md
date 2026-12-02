# Rifacimento dei riassunti in versione corta (dicembre 2026)

Emanuele (2 dic 2026): i riassunti sono troppo lunghi, è molto indietro e studierà quasi solo con il tutor. Si riscrivono TUTTI i capitoli, **sfoltendo ma senza perdere niente che serva per capire bene e arrivare all'esame preparato e sicuro**.

## Obiettivo di lunghezza
- **Circa metà delle parole** del testo vecchio (tra il 45% e il 60%). Mai sotto il 40%. Le schede di esercizi svolti e il codice possono restare più lunghi (60-75%).
- Lo si ottiene togliendo: ripetizioni, frasi di raccordo («vediamo ora…», «come abbiamo detto…»), commenti storici o di colore, esempi doppi che non insegnano niente di nuovo, note lunghe sugli errori delle slide (diventano una riga), le frasi «a lezione / nel libro / dagli appunti del docente».

## Cosa NON si toglie mai
- Ogni **definizione**, **proposizione**, **teorema**, **lemma**, **corollario**, formula e notazione, con gli enunciati precisi.
- Le **dimostrazioni** (si possono stringere i passaggi ovvi, non saltare quelli che servono).
- Almeno **un esempio svolto per ogni concetto**; due quando il secondo mostra un caso diverso (controesempio, caso limite, trappola).
- Le **trappole d'esame**, gli errori tipici, le condizioni («con a ≠ 0», «B non vuoto»), i casi particolari.
- Gli **esercizi svolti** e i metodi passo-passo (come si risolve un tipo di esercizio).
- Tutto il **codice** (Programmazione/Laboratorio), con i commenti essenziali; l'output atteso.
- Le precisazioni che correggono errori delle fonti (in una riga, con «(precisazione)»).

## Stile (per studiare con il tutor)
- Via di mezzo tra discorsivo ed elenchi: frasi brevi, elenchi per passaggi e casi.
- Dopo ogni definizione un **«(In parole povere: …)»** breve, 1-2 frasi, su una riga a sé.
- Definizioni e teoremi in blocchi che iniziano con `**Definizione.**`, `**Proposizione.**`, `**Teorema (nome).**`, `**Lemma.**`, `**Corollario.**` (da qui si generano le schede di ripasso).
- Una riga **«Trappola d'esame:»** dove serve.
- Niente «in questo capitolo vedremo», niente «questo riassunto», niente rimandi alle fonti.

## Struttura
- **2-3 capitoli nuovi per lezione / gruppo di argomenti**: unire i capitoli vecchi che trattano lo stesso tema. Un capitolo nuovo tra circa 1.200 e 2.500 parole.
- I capitoli nuovi seguono l'ordine dei vecchi; non si spostano argomenti tra gruppi.

## Formato dei file (obbligatorio)
- Un file per capitolo nuovo: `_sistema/bozze_corte/<materia>/Bxx_1.md`, `Bxx_2.md`, … (xx = numero del gruppo assegnato).
- Prima riga: `<!-- vecchi: 16,17 -->` = numeri dei capitoli vecchi che il capitolo riassume. Ogni capitolo vecchio del gruppo deve comparire in almeno un file.
- Seconda riga: `# X. Titolo` (Programmazione e Laboratorio: `# Capitolo X: Titolo`). Il numero lo assegna lo script: scrivere proprio `X`.
- Titoli brevi, normali (non Ogni Parola Maiuscola).
- **Rimandi ad altri capitoli**: sempre con il numero VECCHIO in questa forma: `capitolo {{cap:14}}`. Per il Laboratorio, rimandi ai capitoli di Programmazione: `capitolo {{prog:30}}` di Programmazione. Mai scrivere numeri di capitolo a mano.
- **Figure**: riusare quelle che ci sono, copiando la riga `![didascalia](riuso:NOME.png|cm)` del testo vecchio (si può cambiare la didascalia, scriverla sempre). Tenere solo quelle utili.
- Sintassi: `## Sottotitolo`, `- elenco` (un solo livello), `**grassetto**`, `~corsivo~` (mai `*corsivo*`), `` `codice` ``, `^{apice}`, `_{pedice}` (anche annidati), blocchi ``` per codice e matrici, `\*` e `\~` letterali. Le tabelle `[TABELLA]` del vecchio testo vanno riscritte come elenco o blocco ```.
- Scrivere i file **solo con lo strumento Write**.

## Controllo
`python C:/Users/admin/Desktop/UNI/agente/_sistema/scripts/lint_bozza.py <materia> <file>` (con PYTHONUTF8=1) segnala errori di sintassi: gli ERRORI vanno corretti; gli avvisi su «rimanda al capitolo N che non esiste» sono normali (i numeri si risolvono dopo).
