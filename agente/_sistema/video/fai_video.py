# -*- coding: utf-8 -*-
"""fai_video.py <copione.py> [--verticale] [--prova] [--solo id1,id2] [--voce NOME] [--tieni-media]

Fa tutto: voce (edge-tts, in cache) -> controllo del copione -> render Manim -> controllo dello
schermo -> audio a -14 LUFS, sottotitoli, MP4 -> fotogrammi e report in qa/<slug>/ -> pulizia.

  --prova      render veloce a bassa risoluzione; il risultato resta in qa/<slug>/prova.mp4
  --verticale  forza il formato 9:16 (altrimenti vale META["formato"] del copione)
  --solo       rende solo i segmenti indicati (per correggere una scena); implica --prova
  --voce       prova un'altra voce (es. it-IT-GiuseppeMultilingualNeural)
  --solo-voce  sintetizza e controlla il copione, senza render
  --senza-pronuncia  salta il controllo della pronuncia con Whisper (subito con --solo-voce, in parallelo al render con --prova e nel finale)

Voce: VIDEO_VOCE=online (default; ritenta, mai voce offline di nascosto) | auto (online, se no offline) | offline (Windows).
La voce online non puo' piu' bloccarsi: timeout 25 s per pezzo, 8 tentativi; se non risponde per 2 min si ferma.

Python: C:/Users/admin/AppData/Local/Programs/Python/Python312/python.exe, con PYTHONUTF8=1.
"""
import argparse
import importlib.util
import os
import shutil
import sys
import time
from pathlib import Path

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("copione")
    ap.add_argument("--verticale", action="store_true")
    ap.add_argument("--prova", action="store_true")
    ap.add_argument("--solo", default="")
    ap.add_argument("--voce", default=None)
    ap.add_argument("--solo-voce", action="store_true")
    ap.add_argument("--tieni-media", action="store_true")
    ap.add_argument("--senza-pronuncia", action="store_true")
    a = ap.parse_args()
    if a.solo:
        a.prova = True
    T_INIZIO = time.time()

    import videolib as vl

    # default «online» dal 1 dic 2026: Emanuele ha trovato la voce offline di Windows «inascoltabile,
    # robotica». Con la rete che perde pacchetti la voce online funziona lo stesso ritentando (timeout 25 s
    # per pezzo, 8 tentativi, pezzi fatti in cache). Se proprio non risponde per 2 minuti ci si FERMA con un
    # messaggio chiaro: niente voce offline di nascosto. VIDEO_VOCE=auto (ripiega) o offline restano possibili.
    modo_voce = os.environ.get("VIDEO_VOCE", "online").lower()
    if modo_voce in ("online", "auto"):
        t_prova = time.time()
        ok = vl.voce_online_ok()
        while not ok and modo_voce == "online" and time.time() - t_prova < 120:
            print("  la voce online non risponde: riprovo...")
            time.sleep(5)
            ok = vl.voce_online_ok()
        if ok:
            vl.VOCE_OFFLINE = False
        elif modo_voce == "online":
            sys.exit("La voce online non risponde da 2 minuti (rete). Riprova piu' tardi, oppure "
                     "VIDEO_VOCE=offline per la voce di Windows (molto peggiore).")
        else:
            vl.VOCE_OFFLINE = True
            print("  la voce online non risponde (rete): uso la voce offline")

    percorso = Path(a.copione).resolve()
    spec = importlib.util.spec_from_file_location("copione_video", percorso)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    classi = [c for c in vars(mod).values() if isinstance(c, type) and issubclass(c, vl.ScenaBase)
              and c is not vl.ScenaBase and c.__module__ == "copione_video"]
    if len(classi) != 1:
        sys.exit("Il copione deve definire una sola classe che eredita da ScenaBase.")
    Classe = classi[0]
    meta = dict(Classe.META)
    formato = "9:16" if a.verticale else meta.get("formato", "16:9")
    slug = meta["slug"]
    nome_qa = slug + ("_prova" if a.prova else "")
    cartella_qa = vl.QA_DIR / nome_qa
    media = vl.MEDIA / nome_qa
    if cartella_qa.exists():
        shutil.rmtree(cartella_qa, ignore_errors=True)
    cartella_qa.mkdir(parents=True, exist_ok=True)
    tempi = []
    vl.imposta_formato(formato, prova=a.prova, media_dir=media)
    F = vl.F
    report = [f"VIDEO {slug}  formato {formato}  {'PROVA' if a.prova else 'FINALE'}  {time.strftime('%Y-%m-%d %H:%M')}", ""]

    # 1. voce ---------------------------------------------------------------
    print("1/4 voce")
    t0 = time.time()
    segmenti = Classe.SEGMENTI
    mancanti = [s.id for s in segmenti if not hasattr(Classe, "seg_" + s.id)]
    if mancanti:
        sys.exit(f"Mancano i metodi seg_<id> per: {', '.join(mancanti)}")
    try:
        vl.sintetizza(segmenti, voce=a.voce or meta.get("voce", vl.VOCE), velocita=meta.get("velocita", 0))
    except RuntimeError as e:
        if vl.VOCE_OFFLINE or modo_voce == "online":
            raise
        # la rete e' caduta a meta': si rifa' TUTTA la voce offline (mai due voci nello stesso video)
        print(f"  voce online interrotta ({str(e)[:80]}): rifaccio tutta la voce offline")
        vl.VOCE_OFFLINE = True
        vl.sintetizza(segmenti, voce=a.voce or meta.get("voce", vl.VOCE), velocita=meta.get("velocita", 0))
    voce_usata = "offline (Windows)" if vl.VOCE_OFFLINE else f"online ({a.voce or meta.get('voce', vl.VOCE)})"
    print(f"  voce usata: {voce_usata}")
    report.append(f"VOCE {voce_usata}")
    tot = sum(s.durata + s.pausa_dopo for s in segmenti)
    parole = sum(s.n_parole for s in segmenti)
    print(f"  totale {tot:.0f} s, {parole} parole  ({time.time() - t0:.0f} s)")
    tempi.append(("voce", time.time() - t0))
    report += ["COPIONE", f"  durata prevista {tot:.0f} s, {parole} parole, {len(segmenti)} segmenti"]
    for s in segmenti:
        report.append(f"  {s.id:<16} {s.durata:5.1f} s  {s.n_parole:3d} parole  "
                      f"{60 * s.n_parole / max(s.durata_voce, .1):4.0f} parole/min")
    problemi = vl.controlla_copione(segmenti)
    for g, m in problemi:
        print(f"  {g.upper()}: {m}")
        report.append(f"  {g.upper()}: {m}")
    if not problemi:
        report.append("  nessun problema")
    # pronuncia: Whisper riascolta la voce. Con --solo-voce subito; con --prova e nel finale IN PARALLELO
    # al render (Whisper e Manim usano parti diverse della CPU: costa quasi zero). In cache per audio.
    pron = {}

    def _pronuncia():
        t1 = time.time()
        try:
            pron["sospetti"] = vl.controlla_voce(segmenti, log=None)
        except Exception as e:                       # il controllo non deve mai fermare il video
            pron["errore"] = str(e)
        pron["t"] = time.time() - t1

    def _scrivi_pronuncia():
        tempi.append(("pronuncia" + (" (in parallelo)" if not a.solo_voce else ""), pron.get("t", 0)))
        report.extend(["", "PRONUNCIA (Whisper riascolta la voce: tratti diversi dal copione, da ascoltare;",
                       "           le parole davvero storpiate vanno in pronuncia.json)"])
        if "errore" in pron:
            report.append(f"  controllo non riuscito: {pron['errore']}")
        for sid, t, att, sen in pron.get("sospetti", []):
            riga = f"  [{sid} a {t:.1f} s] atteso «{att}» -> sentito «{sen}»"
            print(riga)
            report.append(riga)
        if not pron.get("sospetti") and "errore" not in pron:
            report.append("  nessuna differenza")

    filo_pron = None
    if not a.senza_pronuncia and not a.solo:
        if a.solo_voce:
            print("  pronuncia: Whisper riascolta la voce...")
            _pronuncia()
            _scrivi_pronuncia()
        else:
            import threading
            filo_pron = threading.Thread(target=_pronuncia, daemon=True)
            filo_pron.start()
    if a.solo_voce:
        vl.scrivi_report(cartella_qa / "report.txt", report)
        return

    # 2. render -------------------------------------------------------------
    print(f"2/4 render {vl.config.pixel_width}x{vl.config.pixel_height} a {vl.config.frame_rate} fps")
    t0 = time.time()
    # (provato il 30 nov 2026: dividere il render in piu' processi non accelera su questo PC a 4 core:
    #  il tempo va nelle copie degli oggetti fatte dalle animazioni, che ogni processo dovrebbe rifare)
    scena = Classe()
    scena.cartella_qa = cartella_qa
    scena.solo_segmenti = [x for x in a.solo.split(",") if x] or None
    scena.render()
    video_muto = Path(scena.renderer.file_writer.movie_file_path)
    durata = scena.time
    qa = scena.qa
    t_render = time.time() - t0
    tempi.append(("render", t_render))
    print(f"  {durata:.1f} s di video in {t_render:.0f} s")
    if filo_pron is not None:
        if filo_pron.is_alive():
            print("  aspetto la fine del controllo della pronuncia...")
        filo_pron.join(timeout=15 * 60)
        _scrivi_pronuncia()

    # 3. controllo dello schermo ---------------------------------------------
    print("3/4 controllo")
    report += ["", f"SCHERMO (render {t_render:.0f} s per {durata:.0f} s di video)"]
    errori = [q for q in qa if q[0] == "errore"]
    for g, sid, t, msg, *_ in qa:
        riga = f"  {g.upper()} [{sid} a {t:.1f} s] {msg}"
        print(riga)
        report.append(riga)
    if not qa:
        report.append("  nessun problema rilevato in automatico")

    # 4. finalizzazione -------------------------------------------------------
    print("4/4 audio, sottotitoli, MP4")
    t0 = time.time()
    fatti = [s for s in segmenti if s.t0 is not None]
    wav = cartella_qa / "traccia.wav"
    vl.traccia_audio(fatti, durata, wav)
    if a.prova:
        dest_dir, base = cartella_qa, "prova"
    else:
        dest_dir, base = vl.USCITA / meta["materia"], slug
        dest_dir.mkdir(parents=True, exist_ok=True)
    mp4 = dest_dir / f"{base}.mp4"
    ass = None
    if formato == "9:16":
        ass = cartella_qa / "sottotitoli.ass"
        vl.scrivi_ass(fatti, ass, vl.config.pixel_width, vl.config.pixel_height)
    vl.finalizza(video_muto, wav, mp4, ass=ass)
    n_srt = vl.scrivi_srt(fatti, dest_dir / f"{base}.srt")
    capitoli = vl.scrivi_capitoli(fatti, dest_dir / f"{base}_capitoli.txt")
    if not a.prova:
        shutil.copyfile(percorso, dest_dir / f"{base}_copione.py")
    info = vl.info_mp4(mp4)
    lufs, tp, _ = vl.misura_loudness(mp4)
    wav.unlink(missing_ok=True)
    report += ["", "FILE", f"  {mp4}",
               f"  {info['larghezza']}x{info['altezza']} a {info['fps']:.0f} fps, {info['mb']:.1f} MB",
               f"  durata video {info['durata_video']:.2f} s, audio {info.get('durata_audio') or 0:.2f} s, traccia audio: {'si' if info['audio'] else 'NO'}",
               f"  volume {lufs:.1f} LUFS, picco {tp:.1f} dBTP, sottotitoli: {n_srt} blocchi"]
    if not info["audio"] or abs(info["durata_video"] - (info.get("durata_audio") or 0)) > 0.25:
        report.append("  ERRORE: durata audio e video diverse o audio assente")
        errori.append("audio")
    if abs(lufs + 14) > 1.0 or tp > -1.0:
        report.append("  AVVISO: volume fuori da -14 LUFS ±1 o picco sopra -1 dBTP")
    fr = vl.estrai_fotogrammi(mp4, cartella_qa / "fotogrammi", ogni=5.0 if formato == "16:9" else 3.0, segmenti=fatti)
    report += ["", "FOTOGRAMMI (da guardare con Read, uno per uno)",
               f"  fine di ogni segmento: {cartella_qa}\\NN_<id>.png",
               *[f"  {f}" for f in fr["fogli"]],
               f"  schermo fermo al massimo {fr['fermo'][0]:.1f} s (da {fr['fermo'][1]:.0f} a {fr['fermo'][2]:.0f} s)"]
    if fr["fermo"][0] > F["fermo_max"]:
        report.append(f"  AVVISO: schermo fermo oltre {F['fermo_max']:.0f} s")
    for x0, x1 in fr.get("vuoti", []):
        report.append(f"  AVVISO: schermo quasi vuoto da {x0:.0f} a {x1:.0f} s ({x1 - x0:.0f} s): riempi o accorcia")
    report += ["", "CAPITOLI", *[f"  {c}" for c in capitoli]]
    tempi.append(("audio, MP4, fotogrammi", time.time() - t0))
    tot_min = (time.time() - T_INIZIO) / 60
    report += ["", f"TEMPI (totale {tot_min:.1f} min)", *[f"  {n:<24} {x:6.0f} s" for n, x in tempi]]
    vl.scrivi_report(cartella_qa / "report.txt", report)
    if not a.tieni_media:
        vl.pulisci_media(media)
        if vl.MEDIA.exists() and not any(vl.MEDIA.iterdir()):
            vl.MEDIA.rmdir()
    print(f"\n{mp4}\n  {info['larghezza']}x{info['altezza']}, {info['durata_video']:.1f} s, {info['mb']:.1f} MB, "
          f"{lufs:.1f} LUFS\n  report: {cartella_qa / 'report.txt'}")
    print(f"  problemi automatici: {len(errori)} errori, {len(qa) - len(errori)} avvisi, "
          f"{len(problemi)} sul copione.  ORA GUARDA I FOTOGRAMMI.")
    print(f"  tempo totale {tot_min:.1f} min: " + ", ".join(f"{n} {x:.0f} s" for n, x in tempi))


if __name__ == "__main__":
    main()
