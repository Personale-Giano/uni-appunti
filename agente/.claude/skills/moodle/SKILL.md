---
name: moodle
description: Controlla il Moodle di Informatica UniTo (i-learn) e il sito del tutorato MDAG (tutoratoonline) per slide e appunti nuovi, annunci, esami, registrazioni Webex dei corsi di Emanuele (canale B). Si usa con /moodle o quando chiede "ci sono slide nuove?", "annunci", "date degli esami", "scarica le slide".
---

# /moodle

**Dal 14 dic 2026: controllo automatico con lo script, senza browser, senza login e senza chiedere conferma.**
Federico ha chiesto (14 dic 2026) che negli aggiornamenti degli appunti Claude scarichi PDF e materiale dei corsi **senza chiedergli conferma e senza chiedergli il login ogni volta**. È un'autorizzazione permanente per il materiale dei corsi di Emanuele su questi due siti (slide, PDF, appunti, esercizi, registrazioni delle lezioni). Non vale per altro.

Siti: https://informatica.i-learn.unito.it (Mate 3829, Algebra 3831, Fondamenti 3747, Programmazione 3773, Tutorato individuale) e https://tutoratoonline.orientamente.unito.it (tutorato MDAG, corso 1323).

## 1. Scarica le novità (sempre per primo)
```
python -X utf8 C:/Users/admin/Desktop/UNI/agente/_sistema/scripts/sync_moodle.py
```
- Usa il token dell'app Moodle salvato in `C:/Users/admin/.uni_sync/tokens.json` (fuori dal repo pubblico: mai copiarlo altrove, mai stamparlo).
- Prende da solo tutti i corsi a cui Emanuele è iscritto, quindi anche i corsi nuovi del secondo semestre.
- Scarica i file nuovi o cambiati nello specchio `_sistema/fonti/_moodle/<sito>/<corso>/<sezione>/...`, ignorato da git.
- Stampa e scrive in `_sistema/moodle_sync_ultimo.md`: file nuovi con percorso, annunci nuovi con testo, link nuovi (registrazioni Webex).
- Lo stato dei file già visti è in `_sistema/moodle_sync_stato.json`. `--elenco` mostra le novità senza scaricare; `--verifica` controlla i token.
- **Se dice «token non valido o scaduto»** (succede ogni qualche mese):
  - i-learn: chiedi a Emanuele o Federico di accedere nel browser integrato. Poi, sulla pagina di i-learn, esegui con javascript_tool una `fetch('/admin/tool/mobile/launch.php?service=moodle_mobile_app&passport=<numero a caso>&urlscheme=moodlemobile&confirmed=1')` e prendi dal testo `moodlemobile://token=...`. Infine lancia `sync_moodle.py --salva-token ilearn "<quel testo>"`.
  - tutorato: lì l'app usa nome utente e password, quindi il token si prende solo così. Chiedi a Federico di lanciare **nel suo terminale** `python -X utf8 C:/Users/admin/Desktop/UNI/agente/_sistema/scripts/sync_moodle.py --login tutorato`: la password la scrive lui, non viene salvata. Tu non inserire mai password.
  - Finché il token del tutorato manca, il tutorato si legge dal browser integrato: lì la sessione resta aperta per giorni. Usa `fetch` same-origin come prima e scarica i PDF senza chiedere.

## 2. Sistema i file nuovi (senza chiedere)
- Per ogni file nuovo dello specchio **copialo** (non spostarlo) in `_sistema/fonti/<materia>/` con il nome della convenzione (`L<n>_...`, `slide_...`, `appunti_docente_...`). Controlla prima che non ci sia già con un altro nome: confronta dimensione e contenuto.
- Tutorato: copialo in `_sistema/fonti/<Algebra lineare|Matematica discreta>/tutorato/<Tutor>__<nome>.pdf`, con AG = Algebra e Geometria e MD = Matematica discreta. Poi:
  - trascrivilo in `_sistema/fonti_testo/<materia>/tutorato/<stesso nome>.md`;
  - fanne i capitoli «Esercizi svolti dal tutorato: …» con il flusso di /riassunto;
  - aggiungilo all'indice del tutor `tutor/stato/esercizi_tutorato.md`;
  - aggiorna `tutorato_stato.json`.
- Registrazioni Webex, cioè i link nuovi: scarica anche queste **senza chiedere** (link mp4 dall'API stream, download a pezzi paralleli, vedi la memoria), poi `/trascrivi`.
- Annunci: riassumi solo quelli che contano (date esame, cambi aula/orario, materiale nuovo) e aggiorna `tutor/stato/scadenze.md` se cambia una data.

## 3. Chiudi
Aggiorna l'elenco «Da riassumere» di `C:/Users/admin/Desktop/UNI/agente/STATO.md` (lezioni nuove con le loro fonti) e riassumi a Emanuele/Federico **solo le novità**.
