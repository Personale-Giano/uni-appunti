# Brief comune per i subagenti del controllo settimanale (14 dic 2026)

Lavori per lo studio universitario di Emanuele (Informatica UniTo, canale B, 1° anno). Scrivi tutto in italiano. Sei autorizzato a scrivere bozze, inserirle nel sito (JSON locale) e trascrivere fonti SENZA chiedere conferme: nessuno risponderà. NON pubblicare (niente `pubblica_quaderno.py`, niente git): lo fa l'agente principale alla fine.

## Da leggere prima
- `C:/Users/admin/Desktop/UNI/agente/CLAUDE.md`, `STILE.md`, `_sistema/RIFACIMENTO.md` (versione corta: i capitoli nuovi si scrivono già corti), `STATO.md` (riga della tua materia ed eccezioni permanenti).
- `C:/Users/admin/.claude/skills/riassunto/SKILL.md` (flusso dei capitoli; il checkpoint «attendi l'ok» NON vale: procedi).
- Gli ultimi 2 capitoli della materia nel JSON `C:/Users/admin/Documents/GitHub/quaderno-privato/contenuti/<materia>.json` per imitare tono e lunghezza.

## Regole
- Python: `C:/Users/admin/AppData/Local/Programs/Python/Python312/python.exe` (usa `-X utf8`). Bozze in `C:/Users/admin/Desktop/UNI/agente/_sistema/bozze/<materia>_cap<N>.md`, scritte SOLO con lo strumento Write (mai heredoc o `python -c` per testo con backslash).
- Fonti in ordine di fiducia: dispense/libro > slide > appunti del docente > trascrizioni audio. Se si contraddicono, dillo nel testo o nel resoconto. Non inventare: ciò che non è nelle fonti va segnato «da verificare» o tolto.
- Ogni capitolo: (1) `lint_bozza.py <materia> <bozza>` e correggi tutti gli ERRORI; (2) anteprima `aggiungi_capitolo_sito.py <materia> <bozza> --anteprima`; (3) revisore: subagente `revisore-riassunti` con la bozza, le fonti usate, STILE.md e l'anteprima (non dirgli cosa pensi sia giusto); applica le correzioni confermate; (4) inserimento `aggiungi_capitolo_sito.py <materia> <bozza>`. Script in `C:/Users/admin/Desktop/UNI/agente/_sistema/scripts/`.
- Il numero del capitolo nuovo: verificalo sul JSON (ultimo capitolo + 1) subito prima di inserire.
- Lezione già riassunta: non riscrivere il capitolo; aggiungi blocchi nuovi segnati «(lezione 2026)» o «(registrazione 2025)» con `inserisci_blocchi_sito.py` (sintassi nel suo docstring: sezioni `@@ dopo capN.K`). Anche questi passano da lint (se applicabile) e dal revisore.
- Mai toccare le evidenziazioni; mai cambiare testo dentro o prima di un paragrafo evidenziato (oggi `_sistema/evid_export.json` non ne ha, ma controlla).
- Esercizi: conti rifatti in Python/SymPy. Dove il tutor o la soluzione sbaglia: versione corretta più la riga «Attenzione: …». Mai i nomi dei tutor nel testo dei capitoli.
- Codice C: il compilatore non c'è; controlla a mano e simulando in Python. Le soluzioni dei lab sono dedotte e verificate (eccezione permanente).
- Non modificare: skill, `tutor/TUTOR.md`, `agente/CLAUDE.md`, `STATO.md` (lo aggiorna l'agente principale).

## Resoconto finale (la tua ultima risposta)
Breve, in italiano: capitoli inseriti (numero e titolo), blocchi inseriti (dove), file di bozza e di fonti_testo creati, correzioni del revisore applicate, errori trovati nelle fonti, cose non fatte e perché.
