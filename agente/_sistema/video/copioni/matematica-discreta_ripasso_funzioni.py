# -*- coding: utf-8 -*-
"""Ripasso: le funzioni (Matematica discreta, cap. 9-15). Formato (b), 16:9.

Fonte: quaderno-privato/contenuti/matematica-discreta.json, cap. 9-15 (stessa notazione: f : A → B,
grafico Γ ⊆ A × B con ∀ a ∈ A ∃! b ∈ B, esempio A = {a,b,c,d}, B = {1,2,3}; f = 3x² − 1 e g = x³ + 2x − 1
uguali su {0,1,2}; restrizione f|_S; id_A, costante, proiezioni, quoziente; F([x]) = [2x] sulle classi
per numero di cifre e G([x]) = (−1)^x; immagine f(S), controimmagine f^(-1)(T); iniettiva, suriettiva,
biettiva; x² con domini e codomini diversi; g ∘ f da destra a sinistra; invertibile ⟺ biettiva;
inversa del cubo; f^(-1)(T) non e' l'inversa). Verifica finale: |x| da Z a N (il valore assoluto e' nel cap. 13).
    python fai_video.py copioni/matematica-discreta_ripasso_funzioni.py [--prova]
"""
from videolib import *


class Griglia(VGroup):
    """A × B come scacchiera: colonna = elemento di A, riga = elemento di B (dal basso)."""

    def __init__(self, xs, ys, lato=1.15):
        super().__init__()
        self.celle = {}
        q = VGroup()
        for i, x in enumerate(xs):
            for j, y in enumerate(ys):
                c = Square(lato, stroke_color=TENUE, stroke_width=2, fill_color=PANNELLO, fill_opacity=1)
                c.move_to(RIGHT * i * lato + UP * j * lato)
                self.celle[(x, y)] = c
                q.add(c)
        self.et_x = VGroup(*[formula(str(x), 6.5, TENUE).next_to(self.celle[(x, ys[0])], DOWN, buff=0.22)
                             for x in xs])
        self.et_y = VGroup(*[formula(str(y), 6.5, TENUE).next_to(self.celle[(xs[0], y)], LEFT, buff=0.28)
                             for y in ys])
        self.add(q, self.et_x, self.et_y)

    def segno(self, x, y, colore=ACCENTO):
        c = self.celle[(x, y)]
        return Dot(c.get_center(), radius=c.width * 0.2, color=colore)


class Diagramma(VGroup):
    """Due ovali (dominio a sinistra, codominio a destra) con gli elementi e le frecce."""

    def __init__(self, sx, dx, coppie=(), nome_sx="A", nome_dx="B", pct=6.5, dist=5.0, testi=False, gap=0.42,
                 colore=AZZURRO):
        super().__init__()
        mk = (lambda t: etichetta(str(t), pct)) if testi else (lambda t: formula(str(t), pct))
        self.sx = {a: mk(a) for a in sx}
        self.dx = {b: mk(b) for b in dx}
        cs = VGroup(*self.sx.values()).arrange(DOWN, buff=gap)
        cd = VGroup(*self.dx.values()).arrange(DOWN, buff=gap)
        cd.move_to(cs.get_center() + RIGHT * dist)
        h = max(cs.height, cd.height) + 1.0
        self.e_sx = Ellipse(width=cs.width + 1.3, height=h, color=TENUE, stroke_width=3).move_to(cs)
        self.e_dx = Ellipse(width=cd.width + 1.3, height=h, color=TENUE, stroke_width=3).move_to(cd)
        self.e_dx.set_y(self.e_sx.get_y())
        cd.set_y(self.e_sx.get_y())
        self.n_sx = formula(nome_sx, pct, TENUE).next_to(self.e_sx, UP, buff=0.15)
        self.n_dx = formula(nome_dx, pct, TENUE).next_to(self.e_dx, UP, buff=0.15)
        self.base = VGroup(self.e_sx, self.e_dx, cs, cd, self.n_sx, self.n_dx)
        self.add(self.base)
        self.frecce = {}
        self.gfrecce = VGroup(*[self.freccia(a, b, colore) for a, b in coppie])
        self.add(self.gfrecce)

    def freccia(self, a, b, colore=AZZURRO):
        p, q = self.sx[a], self.dx[b]
        f = Arrow(p.get_right(), q.get_left(), buff=0.18, stroke_width=4, color=colore,
                  max_tip_length_to_length_ratio=0.07)
        self.frecce[(a, b)] = f
        return f


QUADRATO = [(-2, 4), (-1, 1), (0, 0), (1, 1), (2, 4)]


class Funzioni(ScenaBase):
    META = dict(materia="matematica-discreta", slug="ripasso_funzioni", titolo="Ripasso: le funzioni",
                formato="16:9", voce="it-IT-GiuseppeMultilingualNeural", velocita=0,
                fonte="quaderno-privato/contenuti/matematica-discreta.json (cap. 9-15)",
                rivedi="Matematica discreta, cap. 9-15")

    SEGMENTI = [
        Seg("aggancio", "La domanda",
            "Che cos'è davvero una funzione? A scuola era una formula, come ics al quadrato. "
            "Ma una funzione può collegare persone, parole, classi, senza nessuna formula. "
            "Pensa a un distributore: ogni tasto dà un solo prodotto. "
            "Due tasti possono dare lo stesso prodotto. Un solo prodotto per tasto: è questa l'idea."),
        Seg("tre_oggetti", "Dominio, codominio, grafico",
            "Una funzione si dà con tre oggetti. Il dominio, cioè l'insieme di partenza. "
            "Il codominio, l'insieme di arrivo. E il grafico, gamma: un insieme di coppie. "
            "Prendi come dominio quattro lettere, e come codominio i numeri uno, due, tre. "
            "Il grafico sceglie alcune caselle della scacchiera. "
            "Sopra ogni lettera c'è esattamente una casella segnata. "
            "Questa è la condizione: per ogni elemento del dominio esiste uno e un solo valore. "
            "Il due compare due volte, e va bene: non si chiede che i valori siano tutti diversi.",
            velocita=-5),
        Seg("non_funzioni", "Quando non è una funzione",
            "Una regola può sbagliare in tre modi. "
            "Primo: un elemento con due frecce. Più o meno radice di enne, sui naturali positivi, dà due valori. "
            "Secondo: un elemento senza frecce. Radice di ics, da erre in erre, sui negativi non dà nessun valore. "
            "Terzo: un valore fuori dal codominio. Ics mezzi, da uno, due, tre verso gli interi, manda uno in un mezzo. "
            "In tutti e tre i casi non è una funzione."),
        Seg("uguaglianza", "Uguali o no? La restrizione",
            "Prendi due espressioni diverse: tre ics al quadrato meno uno, e ics al cubo più due ics meno uno. "
            "Sull'insieme zero, uno, due, con codominio erre, calcola i valori. "
            "In zero: meno uno e meno uno. In uno: due e due. In due? [pausa 1.5] Undici e undici. "
            "Stesso dominio, stesso codominio, stesso grafico: sono la stessa funzione. "
            "Su tutti i reali invece sono diverse. "
            "Usare una funzione solo su una parte del dominio si chiama restrizione. "
            "La regola resta, ma il dominio cambia: quindi è una funzione diversa.", velocita=-4),
        Seg("notevoli", "Le funzioni che tornano sempre",
            "Alcune funzioni tornano sempre. L'identità lascia ogni elemento com'è. "
            "La costante manda tutto nello stesso valore. "
            "Le proiezioni prendono una coppia e ne danno una componente: da tre e sette, la prima dà tre. "
            "E la funzione quoziente manda ogni elemento nella sua classe."),
        Seg("ben_definita", "Funzioni sul quoziente",
            "Ora il punto più delicato. Dividi i naturali per numero di cifre. "
            "Prova questa regola: la classe di ics va nella classe di due ics. "
            "Tre e otto hanno una cifra, quindi stanno nella stessa classe. "
            "Ma il doppio di tre è sei, una cifra. Il doppio di otto è sedici, due cifre. "
            "Stessa classe, due risultati: non è una funzione. "
            "Una regola sulle classi è ben definita se il risultato non dipende dal rappresentante. "
            "Con pari e dispari, meno uno elevato a ics funziona: dà uno sui pari e meno uno sui dispari.",
            velocita=-5),
        Seg("immagine", "Immagine e controimmagine",
            "Prendi la funzione quadrato, dagli interi da meno due a due, verso gli interi da zero a quattro. "
            "L'immagine di un elemento è dove va: l'immagine di due è quattro. "
            "L'immagine di un sottoinsieme raccoglie tutti i risultati: uno e due vanno in uno e quattro. "
            "La controimmagine fa il viaggio al contrario. Chi finisce in quattro? Meno due e due. "
            "E chi finisce in tre? Nessuno: la controimmagine è vuota. "
            "Ricorda: la controimmagine è sempre un insieme, ed esiste per ogni funzione.", velocita=-4),
        Seg("iniettiva", "Iniettiva, suriettiva, biettiva",
            "Con lo stesso disegno guardi tre proprietà. "
            "Iniettiva: elementi diversi vanno in elementi diversi. Qui no: meno due e due vanno tutti e due in quattro. "
            "Suriettiva: ogni elemento del codominio è raggiunto. Qui no: due e tre non ricevono frecce. "
            "Biettiva vuol dire iniettiva e suriettiva insieme: ogni elemento di arrivo riceve esattamente una freccia. "
            "E per dire che non è iniettiva basta un controesempio.", velocita=-3),
        Seg("dominio", "Dominio e codominio contano",
            "La stessa espressione può cambiare proprietà. "
            "Ics al quadrato, da erre in erre, non è iniettiva e non è suriettiva: i negativi non sono quadrati. "
            "Se il codominio diventa da zero a più infinito, diventa suriettiva. "
            "Se anche il dominio diventa da zero a più infinito, diventa biettiva. "
            "Hai cambiato codominio, poi anche dominio: sono funzioni diverse."),
        Seg("composizione", "Composizione e inversa",
            "Comporre vuol dire mettere due funzioni in fila. "
            "Gi composto effe significa: prima effe, poi gi. Si legge da destra a sinistra. "
            "Con effe uguale a ics al quadrato e gi uguale a ics più uno, prova a comporre. Gi composto effe dà ics al quadrato più uno. "
            "Nell'altro ordine dà ics più uno, tutto al quadrato: un'altra funzione. "
            "Una funzione è invertibile se e solo se è biettiva. "
            "L'inversa fa il viaggio di ritorno: l'inversa del cubo, da erre in erre, è la radice cubica.", velocita=-5),
        Seg("errore", "L'errore tipico",
            "L'errore tipico è confondere due cose scritte con lo stesso simbolo. "
            "La controimmagine di un insieme esiste per ogni funzione. "
            "La funzione inversa esiste solo se la funzione è biettiva. "
            "Con il quadrato, la controimmagine di quattro c'è: meno due e due. Ma la funzione inversa non esiste."),
        Seg("riepilogo", "Riepilogo",
            "Riassumendo, in tre punti. "
            "Uno: una funzione è dominio, codominio e grafico, con un solo valore per ogni elemento. "
            "Due: iniettiva e suriettiva dipendono anche da dominio e codominio. "
            "Tre: invertibile vuol dire biettiva, e la controimmagine non è l'inversa."),
        Seg("verifica", "Tocca a te",
            "Ora tocca a te. Il valore assoluto, dagli interi ai naturali. "
            "È iniettiva? È suriettiva? [pausa 3] "
            "Non è iniettiva: meno tre e tre vanno tutti e due in tre. "
            "È suriettiva: ogni naturale è il valore assoluto di sé stesso. "
            "Quindi non è biettiva, e non è invertibile.", pausa_dopo=1.5),
    ]

    # ------------------------------------------------------------------
    def seg_aggancio(self, s):
        # voce: la formula di scuola -> poi il distributore come diagramma a frecce (tasti -> prodotti)
        f = formula("f(x) = x^2", 10)
        self.poni(f, 0.5, 0.55)
        self.alla("A scuola", Write(f), run_time=0.8)
        self.fino_a("senza nessuna formula", anticipo=0.2)
        self.play(FadeOut(f), run_time=0.3)
        d = Diagramma(["tasto 1", "tasto 2", "tasto 3"], ["acqua", "succo"], testi=True, pct=6.5,
                      nome_sx="\"tasti\"", nome_dx="\"prodotti\"", dist=6.0)
        self.poni(d, 0.5, 0.45, alt=0.92, larg=0.8)
        self.alla("distributore", FadeIn(d.base), run_time=0.5)
        f1, f2, f3 = (d.freccia(*c) for c in [("tasto 1", "acqua"), ("tasto 2", "acqua"), ("tasto 3", "succo")])
        self.alla("ogni tasto", GrowArrow(f1), GrowArrow(f3), run_time=0.6)
        self.alla("lo stesso prodotto", GrowArrow(f2), Indicate(d.dx["acqua"], color=ACCENTO), run_time=0.7)

    # ------------------------------------------------------------------
    def seg_tre_oggetti(self, s):
        # voce: (A, B, Γ) -> griglia A × B con una casella per colonna; condizione ∀ ∃! a destra
        self.pulisci()
        tre = formula("f = (A, B, Gamma)", 8, ACCENTO)
        self.poni(tre, 0.73, 0.85)
        self.alla("tre oggetti", Write(tre), run_time=0.8)
        nomi = VGroup(etichetta("dominio", F["corpo"]), etichetta("codominio", F["corpo"]),
                      etichetta("grafico", F["corpo"]))
        nomi.arrange(RIGHT, buff=0.6)
        self.poni(nomi, 0.73, 0.68)
        for n, q in zip(nomi, ["Il dominio", "Il codominio", "il grafico"]):
            self.alla(q, FadeIn(n, shift=UP * 0.15), run_time=0.4)
        gr = Griglia(["a", "b", "c", "d"], [1, 2, 3])
        self.poni(gr, 0.24, 0.45, alt=0.92, larg=0.45)
        self.alla("quattro lettere", FadeIn(gr), run_time=0.6)
        coppie = [("a", 2), ("b", 2), ("c", 3), ("d", 1)]
        segni = VGroup(*[gr.segno(x, y) for x, y in coppie])
        self.alla("sceglie alcune caselle", LaggedStart(*[GrowFromCenter(p) for p in segni], lag_ratio=0.25),
                  run_time=1.2)
        self.alla("Sopra ogni lettera", Indicate(gr.et_x, color=VERDE), run_time=0.7)
        cond = formula("forall a ∈ A quad exists! b ∈ B : (a, b) ∈ Gamma", 6.5)
        self.poni(cond, 0.73, 0.42, larg=0.5)
        self.alla("Questa è la condizione", Write(cond), run_time=1.4)
        val = formula("f(a) = 2, quad f(b) = 2", 7, AZZURRO)
        self.poni(val, 0.73, 0.15)
        self.alla("Il due compare due volte", FadeIn(val, shift=UP * 0.15), segni[0].animate.set_color(AZZURRO),
                  segni[1].animate.set_color(AZZURRO), run_time=0.5)

    # ------------------------------------------------------------------
    def seg_non_funzioni(self, s):
        # voce: due frecce da un elemento / nessuna freccia -> due diagrammi affiancati con il difetto in rosso
        self.pulisci()
        d1 = Diagramma([4], [-2, 2], nome_sx="ℕ", nome_dx="ℝ", dist=3.6)
        d2 = Diagramma([-1, 4], [2], nome_sx="ℝ", nome_dx="ℝ", dist=3.6)
        self.poni(d1, 0.24, 0.5, larg=0.42, alt=0.62)
        self.poni(d2, 0.76, 0.5, larg=0.42, alt=0.62)
        r1 = formula("n |-> plus.minus sqrt(n)", 7)
        r2 = formula("x |-> sqrt(x)", 7)
        self.poni(r1, 0.24, 0.92)
        self.poni(r2, 0.76, 0.92)
        e1 = self.testo("due valori", colore=ROSSO)
        e2 = self.testo("nessun valore", colore=ROSSO)
        self.poni(e1, 0.24, 0.08)
        self.poni(e2, 0.76, 0.08)
        self.alla("Primo", FadeIn(d1.base), FadeIn(r1), run_time=0.5)
        fa, fb = d1.freccia(4, -2, ROSSO), d1.freccia(4, 2, ROSSO)
        self.alla("dà due valori", GrowArrow(fa), GrowArrow(fb), FadeIn(e1), run_time=0.6)
        self.alla("Secondo", FadeIn(d2.base), FadeIn(r2), run_time=0.5)
        ok = d2.freccia(4, 2)
        self.play(GrowArrow(ok), run_time=0.4)
        q = formula("?", 8, ROSSO).next_to(d2.sx[-1], RIGHT, buff=0.5)
        self.alla("sui negativi", FadeIn(q), FadeIn(e2), Indicate(d2.sx[-1], color=ROSSO), run_time=0.6)
        self.play(Create(self.croce(r1)), Create(self.croce(r2)), run_time=0.4)
        self.fino_a("Terzo", anticipo=0.3)
        self.pulisci(run_time=0.3)
        t3 = formula("x |-> x/2 : quad {1, 2, 3} -> ℤ", 8)
        u3 = formula("1 |-> 1/2 ∉ ℤ", 9, ROSSO)
        e3 = self.testo("valore fuori dal codominio", colore=ROSSO)
        self.impagina(t3, u3, e3, alt=0.75)
        self.alla("un valore fuori", FadeIn(e3), run_time=0.4)
        self.alla("Ics mezzi", Write(t3), run_time=0.8)
        self.alla("manda uno in un mezzo", Write(u3), run_time=0.7)
        self.alla("non è una funzione", Create(self.croce(u3)), run_time=0.4)

    # ------------------------------------------------------------------
    def seg_uguaglianza(self, s):
        # voce: valori di f e g su {0,1,2} -> tabella che si riempie; poi f|_S = g|_S e f ≠ g su R
        self.pulisci()
        fe = formula("f(x) = 3x^2 - 1", 7, AZZURRO)
        ge = formula("g(x) = x^3 + 2x - 1", 7, VIOLA)
        testa = VGroup(fe, ge).arrange(RIGHT, buff=1.2)
        self.poni(testa, 0.5, 0.9, larg=0.9)
        self.alla("tre ics al quadrato", FadeIn(fe), run_time=0.4)
        self.alla("ics al cubo", FadeIn(ge), run_time=0.4)
        xs, fv, gv = [0, 1, 2], [-1, 2, 11], [-1, 2, 11]
        cols = [0.3, 0.5, 0.7]
        intest = [formula("x", 7, TENUE), formula("f(x)", 7, AZZURRO), formula("g(x)", 7, VIOLA)]
        for m, cx in zip(intest, cols):
            m.move_to(self.punto(cx, 0.68))
        righe = []
        for i, x in enumerate(xs):
            y = 0.5 - i * 0.16
            r = [formula(str(x), 7), formula(str(fv[i]), 7), formula(str(gv[i]), 7)]
            for m, cx in zip(r, cols):
                m.move_to(self.punto(cx, y))
            righe.append(r)
        lin = Line(self.punto(0.2, 0.6), self.punto(0.8, 0.6), color=TENUE, stroke_width=2)
        self.alla("calcola i valori", FadeIn(VGroup(*intest)), Create(lin), *[FadeIn(r[0]) for r in righe],
                  run_time=0.6)
        self.alla("In zero", FadeIn(righe[0][1]), FadeIn(righe[0][2]), run_time=0.4)
        self.alla("In uno", FadeIn(righe[1][1]), FadeIn(righe[1][2]), run_time=0.4)
        self.alla("Undici e undici", FadeIn(righe[2][1]), FadeIn(righe[2][2]), run_time=0.4)
        uq = formula("f = g \"su\" {0, 1, 2}", 7.5, VERDE)
        self.poni(uq, 0.5, 0.08)
        self.alla("sono la stessa funzione", Write(uq), run_time=0.8)
        dv = formula("f != g \"su\" ℝ", 7.5, ROSSO).move_to(uq)
        self.fino_a("Su tutti i reali", anticipo=0.15)
        self.trasforma(uq, dv, run_time=0.5, corrispondenze=False)
        rs = formula("f|_S = g|_S, quad S = {0, 1, 2}", 7.5, ACCENTO).move_to(dv)
        nr = self.testo("restrizione", 7, ACCENTO, BOLD)
        self.alla("si chiama restrizione", FadeOut(VGroup(*intest, lin, *[m for r in righe for m in r])),
                  run_time=0.3)
        self.poni(nr, 0.5, 0.5)
        self.play(FadeIn(nr), ReplacementTransform(dv, rs), run_time=0.6)
        self.alla("il dominio cambia", Indicate(rs, color=ACCENTO), run_time=0.6)

    # ------------------------------------------------------------------
    def seg_notevoli(self, s):
        # voce: identità, costante, proiezioni, quoziente -> quattro schede 2x2 con la formula di ciascuna
        self.pulisci()
        dati = [("identità", "\"id\"_A (a) = a", "L'identità"),
                ("costante", "f_beta (a) = beta", "La costante"),
                ("proiezione", "p_1 (3, 7) = 3", "Le proiezioni"),
                ("quoziente", "q(x) = [x]", "funzione quoziente")]
        schede = VGroup()
        for nome, fo, _ in dati:
            t = self.testo(nome, 6, TENUE)
            f = formula(fo, 8)
            g = VGroup(t, f).arrange(DOWN, buff=0.35)
            r = riquadro(g, TENUE, margine=0.35)
            r.stretch_to_fit_width(5.2)
            schede.add(VGroup(r, g))
        schede.arrange_in_grid(2, 2, buff=0.45)
        self.poni(schede, 0.5, 0.48, larg=0.92, alt=0.95)
        for sc, (_, _, q) in zip(schede, dati):
            self.alla(q, FadeIn(sc, shift=UP * 0.15), run_time=0.4)
        self.alla("la prima dà tre", Indicate(schede[2][1][1], color=ACCENTO), run_time=0.6)

    # ------------------------------------------------------------------
    def seg_ben_definita(self, s):
        # voce: [3] = [8] ma [6] ≠ [16] -> formule in colonna con il ≠ rosso; poi «ben definita» e la parità
        self.pulisci()
        cl = self.testo("classi: stesso numero di cifre", colore=TENUE)
        self.poni(cl, 0.5, 0.92)
        self.alla("per numero di cifre", FadeIn(cl), run_time=0.4)
        reg = formula("F([x]) = [2x]", 8, ACCENTO)
        self.poni(reg, 0.5, 0.74)
        self.alla("Prova questa regola", Write(reg), run_time=0.8)
        ug = formula("[3] = [8]", 8)
        self.poni(ug, 0.5, 0.54)
        self.alla("Tre e otto", FadeIn(ug, shift=UP * 0.15), run_time=0.4)
        a = formula("F([3]) = [6]", 8, VERDE)
        b = formula("F([8]) = [16]", 8, ROSSO)
        self.poni(a, 0.27, 0.3)
        self.poni(b, 0.73, 0.3)
        self.alla("il doppio di tre", FadeIn(a, shift=UP * 0.15), run_time=0.4)
        self.alla("Il doppio di otto", FadeIn(b, shift=UP * 0.15), run_time=0.4)
        ne = formula("[6] != [16]", 8, ROSSO)
        self.poni(ne, 0.5, 0.08)
        self.alla("Stessa classe, due risultati", Write(ne), run_time=0.6)
        self.fino_a("ben definita", anticipo=0.3)
        self.pulisci(run_time=0.3)
        bd = self.testo("ben definita", 8, ACCENTO, BOLD)
        sp = self.testo("non dipende dal rappresentante", 6.5)
        g = formula("G([x]) = (-1)^x", 9, VERDE)
        vals = formula("\"pari\" |-> 1, quad \"dispari\" |-> -1", 7)
        blocco = self.impagina(bd, sp, g, vals, alt=0.85)
        self.play(FadeIn(bd), run_time=0.3)
        self.alla("non dipende dal rappresentante", FadeIn(sp), run_time=0.4)
        self.alla("meno uno elevato", Write(g), run_time=0.8)
        self.alla("dà uno sui pari", FadeIn(vals, shift=UP * 0.15), run_time=0.5)

    # ------------------------------------------------------------------
    def _quadrato(self):
        d = Diagramma([-2, -1, 0, 1, 2], [0, 1, 2, 3, 4], nome_sx="A", nome_dx="B", dist=5.2)
        self.poni(d, 0.3, 0.47, alt=0.95, larg=0.55)
        for a, b in QUADRATO:
            d.freccia(a, b)
        return d

    def seg_immagine(self, s):
        # voce: f(x) = x² da {-2..2} a {0..4} -> diagramma grande a sinistra; formule a destra
        self.pulisci()
        d = self._quadrato()
        fr = VGroup(*d.frecce.values())
        tit = formula("f(x) = x^2", 7.5)
        self.poni(tit, 0.78, 0.9)
        self.alla("la funzione quadrato", FadeIn(d.base), FadeIn(tit), run_time=0.6)
        self.play(LaggedStart(*[GrowArrow(f) for f in fr], lag_ratio=0.15), run_time=1.0)
        i1 = formula("f(2) = 4", 7.5)
        self.poni(i1, 0.78, 0.7)
        self.alla("l'immagine di due", FadeIn(i1), Indicate(d.frecce[(2, 4)], color=ACCENTO), run_time=0.6)
        i2 = formula("f({1, 2}) = {1, 4}", 7.5)
        self.poni(i2, 0.78, 0.52)
        self.alla("uno e due vanno", FadeIn(i2), d.frecce[(1, 1)].animate.set_color(ACCENTO),
                  d.frecce[(2, 4)].animate.set_color(ACCENTO), run_time=0.5)
        c1 = formula("f^(-1)({4}) = {-2, 2}", 7.5, VERDE)
        self.poni(c1, 0.78, 0.32)
        self.alla("Chi finisce in quattro", fr.animate.set_color(AZZURRO), run_time=0.3)
        self.alla("Meno due e due", FadeIn(c1), d.frecce[(-2, 4)].animate.set_color(VERDE),
                  d.frecce[(2, 4)].animate.set_color(VERDE), run_time=0.5)
        c2 = formula("f^(-1)({3}) = ∅", 7.5, ROSSO)
        self.poni(c2, 0.78, 0.13)
        self.alla("chi finisce in tre", Indicate(d.dx[3], color=ROSSO), run_time=0.6)
        self.alla("la controimmagine è vuota", FadeIn(c2), run_time=0.4)
        self.diag, self.diag_fr = d, fr

    # ------------------------------------------------------------------
    def seg_iniettiva(self, s):
        # voce: due frecce in 4 (non iniettiva), 2 e 3 senza frecce (non suriettiva) -> stesso diagramma
        d = self.diag
        self.pulisci(d, d.base, self.diag_fr, *d.frecce.values())
        for f in d.frecce.values():
            f.set_color(AZZURRO)
        p1 = self.testo("iniettiva", 7, peso=BOLD)
        p2 = self.testo("suriettiva", 7, peso=BOLD)
        p3 = self.testo("biettiva", 7, peso=BOLD)
        self.poni(p1, 0.78, 0.8)
        self.poni(p2, 0.78, 0.55)
        self.poni(p3, 0.78, 0.3)
        self.alla("Iniettiva", FadeIn(p1, shift=RIGHT * 0.2), run_time=0.4)
        self.alla("vanno tutti e due in quattro", d.frecce[(-2, 4)].animate.set_color(ROSSO),
                  d.frecce[(2, 4)].animate.set_color(ROSSO), run_time=0.5)
        x1 = self.croce(p1)
        self.play(Create(x1), run_time=0.3)
        self.alla("Suriettiva", FadeIn(p2, shift=RIGHT * 0.2), run_time=0.4)
        cerchi = VGroup(*[Circle(radius=0.38, color=ROSSO, stroke_width=4).move_to(d.dx[k]) for k in (2, 3)])
        self.alla("due e tre non ricevono", Create(cerchi), run_time=0.5)
        x2 = self.croce(p2)
        self.play(Create(x2), run_time=0.3)
        self.alla("Biettiva", FadeIn(p3, shift=RIGHT * 0.2), run_time=0.4)
        un = self.testo("una freccia per ogni arrivo", colore=TENUE)
        self.poni(un, 0.78, 0.17, larg=0.42)
        self.alla("esattamente una freccia", FadeIn(un), run_time=0.4)
        ce = self.testo("basta un controesempio", colore=ACCENTO)
        self.poni(ce, 0.78, 0.05, larg=0.42)
        self.alla("basta un controesempio", FadeIn(ce), run_time=0.4)

    # ------------------------------------------------------------------
    def seg_dominio(self, s):
        # voce: x² con tre coppie dominio/codominio -> tabella con spunte e croci
        self.pulisci()
        hi = self.testo("iniettiva", 6, TENUE)
        hs = self.testo("suriettiva", 6, TENUE)
        hi.move_to(self.punto(0.68, 0.85))
        hs.move_to(self.punto(0.88, 0.85))
        self.play(FadeIn(hi), FadeIn(hs), run_time=0.3)
        righe = [("x^2 : ℝ -> ℝ", False, False, "da erre in erre"),
                 ("x^2 : ℝ -> [0, +infinity)", False, True, "Se il codominio"),
                 ("x^2 : [0, +infinity) -> [0, +infinity)", True, True, "Se anche il dominio")]
        for i, (fo, inj, sur, q) in enumerate(righe):
            y = 0.66 - i * 0.22
            f = formula(fo, 7)
            f.move_to(self.punto(0.03, y), aligned_edge=LEFT)
            adatta(f, larg=self.larg * 0.55)
            f.move_to(self.punto(0.03, y), aligned_edge=LEFT)
            a = (self.spunta if inj else self.croce)(f).move_to(self.punto(0.68, y))
            b = (self.spunta if sur else self.croce)(f).move_to(self.punto(0.88, y))
            self.alla(q, FadeIn(f, shift=RIGHT * 0.2), run_time=0.5)
            self.play(Create(a), Create(b), run_time=0.4)
        alt = self.testo("cambi dominio o codominio: funzioni diverse", colore=ACCENTO)
        self.poni(alt, 0.5, 0.05)
        self.alla("Hai cambiato", FadeIn(alt, shift=UP * 0.15), run_time=0.4)

    # ------------------------------------------------------------------
    def seg_composizione(self, s):
        # voce: catena A -> B -> C, g ∘ f; esempio con x² e x + 1; poi invertibile ⟺ biettiva
        self.pulisci()
        ch = formula("A arrow.r^f B arrow.r^g C", 8)
        self.poni(ch, 0.5, 0.88)
        self.alla("in fila", Write(ch), run_time=0.8)
        df = formula("(g ∘ f)(x) = g(f(x))", 8, ACCENTO)
        self.poni(df, 0.5, 0.68)
        self.alla("prima effe, poi gi", Write(df), run_time=1.0)
        dx = self.testo("da destra a sinistra", colore=TENUE)
        self.poni(dx, 0.5, 0.53)
        self.alla("da destra a sinistra", FadeIn(dx), run_time=0.4)
        fg = formula("f(x) = x^2, quad g(x) = x + 1", 7, TENUE).move_to(dx)
        self.alla("Con effe uguale", ReplacementTransform(dx, fg), run_time=0.5)
        e1 = formula("(g ∘ f)(x) = x^2 + 1", 7.5, VERDE)
        e2 = formula("(f ∘ g)(x) = (x + 1)^2", 7.5, VIOLA)
        self.poni(e1, 0.27, 0.32)
        self.poni(e2, 0.73, 0.32)
        self.alla("dà ics al quadrato più uno", FadeIn(e1, shift=UP * 0.15), run_time=0.5)
        self.alla("Nell'altro ordine", FadeIn(e2, shift=UP * 0.15), run_time=0.5)
        ne = formula("\"in generale\" g ∘ f != f ∘ g", 7, ROSSO)
        self.poni(ne, 0.5, 0.1)
        self.alla("un'altra funzione", FadeIn(ne), run_time=0.4)
        self.fino_a("invertibile se e solo se", anticipo=0.3)
        self.pulisci(run_time=0.3)
        th = formula("f \"invertibile\" <==> f \"biettiva\"", 8.5, ACCENTO)
        inv = formula("k : ℝ -> ℝ, quad k(x) = x^3, quad k^(-1)(x) = root(3, x)", 7.5)
        self.impagina(th, inv, alt=0.6)
        self.play(Write(th), run_time=1.0)
        self.alla("l'inversa del cubo", FadeIn(inv, shift=UP * 0.15), run_time=0.5)

    # ------------------------------------------------------------------
    def seg_errore(self, s):
        # voce: controimmagine (sempre) vs inversa (solo se biettiva) -> due colonne
        self.pulisci()
        t1 = self.testo("controimmagine", 7, VERDE, BOLD)
        f1 = formula("f^(-1)(T) ⊆ A", 8)
        n1 = self.testo("esiste sempre", colore=VERDE)
        t2 = self.testo("funzione inversa", 7, ROSSO, BOLD)
        f2 = formula("f^(-1) : B -> A", 8)
        n2 = self.testo("solo se biettiva", colore=ROSSO)
        c1 = VGroup(t1, f1, n1).arrange(DOWN, buff=0.5)
        c2 = VGroup(t2, f2, n2).arrange(DOWN, buff=0.5)
        self.poni(c1, 0.25, 0.6)
        self.poni(c2, 0.75, 0.6)
        self.alla("La controimmagine", FadeIn(c1, shift=UP * 0.15), run_time=0.5)
        self.alla("La funzione inversa", FadeIn(c2, shift=UP * 0.15), run_time=0.5)
        es = formula("f(x) = x^2: quad f^(-1)({4}) = {-2, 2}, quad \"ma niente inversa\"", 6.5, TENUE)
        self.poni(es, 0.5, 0.1, larg=0.95)
        self.alla("Con il quadrato", FadeIn(es, shift=UP * 0.15), run_time=0.5)

    # ------------------------------------------------------------------
    def seg_riepilogo(self, s):
        # voce: tre punti -> tre righe numerate
        self.pulisci()
        r1 = formula("1. quad f = (A, B, Gamma), \"un solo valore per ogni elemento\"", 6.5)
        r2 = formula("2. quad \"iniettiva, suriettiva: dipendono da\" A \"e\" B", 6.5)
        r3 = formula("3. quad \"invertibile\" <==> \"biettiva\"; quad f^(-1)(T) \"non è l'inversa\"", 6.5)
        g = self.impagina(r1, r2, r3, larg=0.94, alt=0.7)
        for m in g:
            m.align_to(g, LEFT)
        for m, q in zip(g, ["Uno", "Due", "Tre"]):
            self.alla(q, FadeIn(m, shift=RIGHT * 0.2), run_time=0.5)

    # ------------------------------------------------------------------
    def seg_verifica(self, s):
        # voce: |x| da Z a N -> domanda grande; risposta con -3, 3 -> 3 e le due righe con croce/spunta
        self.pulisci()
        f = formula("f : ℤ -> ℕ, quad f(x) = |x|", 9, ACCENTO)
        self.poni(f, 0.5, 0.8)
        self.alla("Il valore assoluto", Write(f), run_time=1.0)
        dom = self.testo("iniettiva?  suriettiva?", 7, peso=BOLD)
        self.poni(dom, 0.5, 0.58)
        self.alla("È iniettiva?", FadeIn(dom), run_time=0.4)
        self.fino_a("Non è iniettiva", anticipo=0.15)
        self.play(FadeOut(dom), run_time=0.2)
        a = formula("f(-3) = f(3) = 3", 8, ROSSO)
        b = formula("f(n) = n quad \"per ogni\" n ∈ ℕ", 8, VERDE)
        self.poni(a, 0.5, 0.52)
        self.poni(b, 0.5, 0.3)
        self.play(FadeIn(a, shift=UP * 0.15), run_time=0.4)
        self.play(Create(self.croce(a)), run_time=0.3)
        self.alla("È suriettiva", FadeIn(b, shift=UP * 0.15), run_time=0.4)
        self.play(Create(self.spunta(b)), run_time=0.3)
        fin = self.testo("non biettiva, non invertibile", colore=TENUE)
        self.poni(fin, 0.5, 0.08)
        self.alla("Quindi non è biettiva", FadeIn(fin), run_time=0.4)
