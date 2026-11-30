# -*- coding: utf-8 -*-
"""Ripasso: le relazioni (Matematica discreta, cap. 8-9). Formato (b), 16:9.

Fonte: quaderno-privato/contenuti/matematica-discreta.json, cap. 8 e 9 (stessa notazione: R ⊆ S × S,
x R y, le quattro proprieta', trabocchetto della divisibilita' in N e in Z, classe [x], rappresentante,
teorema fondamentale, insieme quoziente S/R, viceversa partizione -> equivalenza).
L'esempio «stesso resto nella divisione per tre» su {0,...,8} e' scelto per avere tre classi.
    python fai_video.py copioni/matematica-discreta_ripasso_relazioni.py [--prova]
"""
from videolib import *


class Griglia(VGroup):
    """S × S come scacchiera: colonna = primo elemento della coppia, riga = secondo (dal basso)."""

    def __init__(self, elementi, lato=1.3):
        super().__init__()
        self.el = list(elementi)
        self.celle = {}
        q = VGroup()
        for i, x in enumerate(self.el):
            for j, y in enumerate(self.el):
                c = Square(lato, stroke_color=TENUE, stroke_width=2, fill_color=PANNELLO, fill_opacity=1)
                c.move_to(RIGHT * i * lato + UP * j * lato)
                self.celle[(x, y)] = c
                q.add(c)
        self.quadri = q
        self.et_x = VGroup(*[formula(str(x), 6.5, TENUE).next_to(self.celle[(x, self.el[0])], DOWN, buff=0.22)
                             for x in self.el])
        self.et_y = VGroup(*[formula(str(y), 6.5, TENUE).next_to(self.celle[(self.el[0], y)], LEFT, buff=0.28)
                             for y in self.el])
        self.add(q, self.et_x, self.et_y)

    def segno(self, x, y, colore=ACCENTO):
        c = self.celle[(x, y)]
        return Dot(c.get_center(), radius=c.width * 0.2, color=colore).set_z_index(2)  # sopra le celle anche quando si animano

    def segni(self, coppie, colore=ACCENTO):
        return VGroup(*[self.segno(x, y, colore) for x, y in coppie])

    def diagonale(self, colore=VERDE):
        a, b = self.celle[(self.el[0], self.el[0])], self.celle[(self.el[-1], self.el[-1])]
        return Line(a.get_corner(DL), b.get_corner(UR), color=colore, stroke_width=5)


MINUGUALE = [(1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)]
PARITA = [(1, 1), (2, 2), (3, 3), (1, 3), (3, 1)]
VERIFICA = [(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)]
COLORI_CLASSI = [AZZURRO, VERDE, VIOLA]


class Relazioni(ScenaBase):
    META = dict(materia="matematica-discreta", slug="ripasso_relazioni", titolo="Ripasso: le relazioni",
                formato="16:9", voce="it-IT-GiuseppeMultilingualNeural", velocita=0,
                fonte="quaderno-privato/contenuti/matematica-discreta.json (cap. 8-9)",
                rivedi="Matematica discreta, cap. 8-9")

    SEGMENTI = [
        Seg("aggancio", "La domanda",
            "Come si scrive una relazione in matematica? "
            "Avere lo stesso compleanno. Essere più alto di. Dividere un numero. "
            "Sono tutte relazioni. "
            "E perché alcune dividono un insieme in squadre? "
            "In questo ripasso lo rivedi con esempi piccoli."),
        Seg("coppie", "Una relazione è un elenco di coppie",
            "Prendi l'insieme esse, fatto da uno, due e tre. "
            "Tutte le coppie possibili formano esse per esse: nove caselle, come una scacchiera. "
            "In ogni casella il primo numero è la colonna, il secondo è la riga. "
            "Ora scegli la relazione minore o uguale, e segna le coppie collegate. "
            "Uno e due sì. Due e uno no. "
            "Ecco la definizione: una relazione su esse è un sottoinsieme di esse per esse. "
            "Cioè, la lista delle coppie collegate. "
            "Se la coppia ics ipsilon sta nella lista, scrivi ics erre ipsilon.", velocita=-5),
        Seg("rifl_simm", "Riflessiva e simmetrica",
            "Prima proprietà: riflessiva. Ogni elemento è collegato a sé stesso. "
            "Sulla scacchiera vuol dire che la diagonale è tutta segnata. "
            "Il minore o uguale è riflessivo. "
            "Seconda proprietà: simmetrica. Se ics è collegato a ipsilon, anche ipsilon è collegato a ics. "
            "Sulla scacchiera, le caselle segnate si specchiano rispetto alla diagonale. "
            "Il minore o uguale non è simmetrico: la coppia uno due c'è, la coppia due uno no. "
            "Invece, su questo insieme, avere la stessa parità è simmetrica: c'è la coppia uno tre, e c'è anche la coppia tre uno.", velocita=-4),
        Seg("anti_trans", "Antisimmetrica e transitiva",
            "Terza proprietà: antisimmetrica. "
            "Due elementi collegati nei due sensi devono essere lo stesso elemento. "
            "Sulla scacchiera: fuori dalla diagonale, due caselle specchiate non sono mai segnate tutte e due. "
            "Il minore o uguale è antisimmetrico. "
            "Attenzione: antisimmetrica non è il contrario di simmetrica. L'uguaglianza, per esempio, è sia simmetrica sia antisimmetrica. "
            "Quarta proprietà: transitiva. I collegamenti si concatenano. "
            "Se Anna è più alta di Bea, e Bea è più alta di Carla, "
            "allora Anna è più alta di Carla.", velocita=-4),
        Seg("trappola", "La trappola: conta l'insieme",
            "Ora una trappola che esce agli esami. Le proprietà dipendono anche dall'insieme. "
            "Prendi la divisibilità. "
            "Nei naturali è antisimmetrica: se a divide bi, e bi divide a, allora sono uguali. "
            "Negli interi invece no. "
            "Uno divide meno uno, e meno uno divide uno. Ma uno e meno uno sono diversi. "
            "Stessa regola, insieme diverso, risposta diversa.", velocita=-6),
        Seg("equivalenza", "Le relazioni di equivalenza",
            "Una relazione è di equivalenza quando è riflessiva, simmetrica e transitiva, tutte e tre insieme. "
            "L'idea è: essere uguali sotto un certo aspetto. "
            "Avere lo stesso compleanno è un'equivalenza. Anche avere la stessa parità. "
            "Il minore o uguale invece no, perché non è simmetrico. "
            "E nemmeno la divisibilità, per lo stesso motivo."),
        Seg("classi", "Le classi di equivalenza",
            "Con un'equivalenza puoi formare delle squadre. "
            "Prendi i numeri da zero a otto, con la relazione: stesso resto nella divisione per tre. "
            "Chi sta con lo zero? Il tre e il sei: hanno resto zero. "
            "Questa è la classe di zero. "
            "Poi la classe di uno: uno, quattro, sette. E la classe di due: due, cinque, otto. "
            "In generale, la classe di ics è l'insieme di tutti gli elementi collegati a ics. "
            "Nota una cosa: la classe di zero è anche la classe di tre, e la classe di sei. "
            "Puoi usare uno qualsiasi dei suoi elementi per nominarla: quell'elemento si chiama rappresentante.", velocita=-4),
        Seg("teorema", "Classi e partizioni",
            "Guarda le tre classi. Nessuna è vuota, non si sovrappongono, e insieme coprono tutto. "
            "Ti ricorda qualcosa? [pausa 1.5] È una partizione. "
            "Lo dice il teorema fondamentale: due classi o sono uguali, o non hanno elementi in comune. "
            "E grazie alla riflessiva ogni elemento sta nella sua classe. Quindi le classi formano sempre una partizione. "
            "L'insieme delle classi si chiama insieme quoziente, e si scrive esse fratto erre. Qui ha tre elementi. "
            "Vale anche il contrario: da una partizione ottieni un'equivalenza, cioè stare nello stesso blocco.",
            velocita=-4),
        Seg("errore", "L'errore tipico",
            "L'errore tipico è contare male il quoziente. "
            "Riprendi i numeri da zero a otto. Esse ha nove elementi, ma il quoziente ne ha tre. "
            "I suoi elementi non sono numeri: sono le classi, cioè scatole intere. "
            "Quindi zero non è un elemento del quoziente. Lo è la classe di zero."),
        Seg("riepilogo", "Riepilogo",
            "Riassumendo, in tre punti. "
            "Uno: una relazione è un insieme di coppie, cioè un sottoinsieme di esse per esse. "
            "Due: è di equivalenza se è riflessiva, simmetrica e transitiva. "
            "Tre: le classi di equivalenza formano una partizione, e l'insieme delle classi è il quoziente."),
        Seg("verifica", "Tocca a te",
            "Ora tocca a te. Su uno, due e tre, la relazione ha queste cinque coppie. "
            "È di equivalenza? E quali sono le classi? [pausa 3] "
            "Sì, è di equivalenza. La diagonale è piena, le caselle si specchiano, e la transitiva regge. "
            "Le classi sono due: uno insieme a due, e tre da solo. "
            "Quindi il quoziente ha due elementi.", pausa_dopo=1.5),
    ]

    # ------------------------------------------------------------------
    def seg_aggancio(self, s):
        # voce: tre esempi di relazione -> le tre frasi grandi; «squadre» -> tre scatole con i numeri
        frasi = [self.testo("avere lo stesso compleanno", 7), self.testo("essere più alto di", 7),
                 self.testo("dividere", 7)]
        g = self.impagina(*frasi, larg=0.7, alt=0.6, fy=0.55)
        for f, quando in zip(frasi, ["Avere lo stesso", "Essere più alto", "Dividere"]):
            self.alla(quando, FadeIn(f, shift=UP * 0.2), run_time=0.4)
        self.alla("Sono tutte relazioni", g.animate.set_color(ACCENTO), run_time=0.4)
        self.fino_a("dividono un insieme", anticipo=0.3)
        self.play(FadeOut(g), run_time=0.3)
        scat = VGroup()
        for r in range(3):
            nums = VGroup(*[formula(str(r + 3 * k), 8) for k in range(3)]).arrange(RIGHT, buff=0.5)
            box = riquadro(nums, COLORI_CLASSI[r], margine=0.35)
            scat.add(VGroup(box, nums))
        scat.arrange(RIGHT, buff=0.7)
        self.poni(scat, 0.5, 0.5, larg=0.92)
        self.alla("squadre", LaggedStart(*[FadeIn(x, shift=UP * 0.2) for x in scat], lag_ratio=0.3), run_time=1.2)

    # ------------------------------------------------------------------
    def seg_coppie(self, s):
        # voce: S × S come scacchiera -> griglia 3x3 grande a sinistra; definizione R ⊆ S × S a destra
        self.pulisci()
        S = formula("S = {1, 2, 3}", 7)
        self.poni(S, 0.73, 0.84)
        self.alla("Prendi l'insieme", FadeIn(S), run_time=0.4)
        gr = Griglia([1, 2, 3])
        self.poni(gr, 0.25, 0.47, alt=0.95)
        sxs = formula("S × S", 7, TENUE)
        self.poni(sxs, 0.73, 0.62)
        self.alla("Tutte le coppie", FadeIn(gr.quadri), FadeIn(gr.et_x), FadeIn(gr.et_y), FadeIn(sxs), run_time=0.8)
        self.alla("primo numero è la colonna", Indicate(gr.et_x, color=ACCENTO), run_time=0.7)
        self.alla("il secondo è la riga", Indicate(gr.et_y, color=ACCENTO), run_time=0.7)
        nome = self.testo("relazione  ≤", colore=ACCENTO, peso=BOLD)
        self.poni(nome, 0.73, 0.62)
        self.alla("minore o uguale", FadeOut(sxs), FadeIn(nome), run_time=0.4)
        segni = gr.segni(MINUGUALE)
        self.alla("segna le coppie", LaggedStart(*[GrowFromCenter(d) for d in segni], lag_ratio=0.15), run_time=1.2)
        self.alla("Uno e due sì", Indicate(gr.celle[(1, 2)], color=VERDE), run_time=0.6)
        x21 = self.croce(gr.celle[(2, 1)]).move_to(gr.celle[(2, 1)])
        self.alla("Due e uno no", Create(x21), run_time=0.4)
        df = formula("R ⊆ S × S", 9, ACCENTO)
        self.poni(df, 0.73, 0.4)
        self.alla("Ecco la definizione", FadeOut(S), Write(df), run_time=1.0)
        no = formula("(x, y) ∈ R  ⟺  x R y", 7)
        self.poni(no, 0.73, 0.16)
        self.alla("Se la coppia", FadeIn(no, shift=UP * 0.2), run_time=0.5)
        self.gr, self.segni_le, self.x21, self.nome, self.df, self.no = gr, segni, x21, nome, df, no

    # ------------------------------------------------------------------
    def seg_rifl_simm(self, s):
        # voce: riflessiva = diagonale piena; simmetrica = caselle specchiate -> diagonale e coppie colorate
        gr = self.gr
        self.play(FadeOut(self.df), FadeOut(self.no), FadeOut(self.x21), run_time=0.3)
        p1 = self.testo("riflessiva", 7, peso=BOLD)
        p2 = self.testo("simmetrica", 7, peso=BOLD)
        self.poni(p1, 0.68, 0.42)
        self.poni(p2, 0.68, 0.18)
        self.alla("riflessiva", FadeIn(p1, shift=RIGHT * 0.2), run_time=0.4)
        dg = gr.diagonale()
        self.alla("la diagonale", Create(dg), *[gr.celle[(k, k)].animate.set_stroke(VERDE, 5) for k in (1, 2, 3)],
                  run_time=0.8)
        v1 = self.spunta(p1)
        self.alla("è riflessivo", Create(v1), run_time=0.4)
        self.alla("Seconda proprietà", FadeIn(p2, shift=RIGHT * 0.2), run_time=0.4)
        dg2 = DashedLine(dg.get_start(), dg.get_end(), color=AZZURRO, stroke_width=4)
        self.alla("si specchiano", ReplacementTransform(dg, dg2), run_time=0.6)
        c12, c21 = gr.celle[(1, 2)], gr.celle[(2, 1)]
        self.alla("coppia uno due", c12.animate.set_stroke(VERDE, 6), run_time=0.4)
        x2 = self.croce(c21).move_to(c21)
        self.alla("coppia due uno", c21.animate.set_stroke(ROSSO, 6), Create(x2), run_time=0.4)
        x_p2 = self.croce(p2)
        self.play(Create(x_p2), run_time=0.3)
        # stessa parita'
        nome2 = self.testo("stessa parità", colore=ACCENTO, peso=BOLD).move_to(self.nome)
        nuovi = gr.segni(PARITA)
        self.alla("stessa parità", FadeOut(self.segni_le), FadeOut(x2), FadeOut(x_p2), FadeOut(v1),
                  ReplacementTransform(self.nome, nome2), c12.animate.set_stroke(TENUE, 2),
                  c21.animate.set_stroke(TENUE, 2), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in nuovi], lag_ratio=0.15), run_time=0.8)
        self.alla("coppia uno tre", gr.celle[(1, 3)].animate.set_stroke(VERDE, 6), run_time=0.4)
        v2 = self.spunta(p2)
        self.alla("coppia tre uno", gr.celle[(3, 1)].animate.set_stroke(VERDE, 6), Create(v2), run_time=0.4)
        self.extra = VGroup(p1, p2, v2, dg2, nuovi, nome2)

    # ------------------------------------------------------------------
    def seg_anti_trans(self, s):
        # voce: antisimmetrica sulla scacchiera del ≤; transitiva -> Anna, Bea, Carla con le frecce
        gr = self.gr
        for k in [(1, 3), (3, 1)] + [(i, i) for i in (1, 2, 3)]:
            gr.celle[k].set_stroke(TENUE, 2)
        self.play(FadeOut(self.extra), run_time=0.3)
        nome = self.testo("relazione  ≤", colore=ACCENTO, peso=BOLD)
        self.poni(nome, 0.73, 0.62)
        p3 = self.testo("antisimmetrica", 7, peso=BOLD)
        self.poni(p3, 0.71, 0.3)
        segni = gr.segni(MINUGUALE)
        self.alla("antisimmetrica", FadeIn(p3, shift=RIGHT * 0.2), FadeIn(nome), FadeIn(segni), run_time=0.5)
        coppie = [((1, 2), (2, 1)), ((1, 3), (3, 1)), ((2, 3), (3, 2))]
        self.alla("due caselle specchiate", LaggedStart(*[
            AnimationGroup(gr.celle[a].animate.set_stroke(AZZURRO, 6), gr.celle[b].animate.set_stroke(AZZURRO, 6))
            for a, b in coppie], lag_ratio=0.4), run_time=1.5)
        v3 = self.spunta(p3)
        self.alla("è antisimmetrico", Create(v3), run_time=0.4)
        att = self.testo("non è il contrario di simmetrica", colore=ROSSO)
        self.poni(att, 0.71, 0.1, larg=0.5)
        self.alla("non è il contrario", FadeIn(att, shift=UP * 0.15), run_time=0.4)
        # transitiva
        self.fino_a("Quarta proprietà", anticipo=0.4)
        self.pulisci(run_time=0.3)
        p4 = self.testo("transitiva", 7, peso=BOLD)
        self.poni(p4, 0.5, 0.9)
        self.play(FadeIn(p4), run_time=0.3)
        nomi = ["Anna", "Bea", "Carla"]
        nodi = VGroup()
        for n in nomi:
            t = self.testo(n, 7)
            c = Circle(radius=max(t.width, t.height) / 2 + 0.3, color=AZZURRO, stroke_width=4).move_to(t)
            nodi.add(VGroup(c, t))
        nodi.arrange(RIGHT, buff=2.6)
        self.poni(nodi, 0.5, 0.4, larg=0.9)
        f1 = Arrow(nodi[0].get_right(), nodi[1].get_left(), color=TESTO, stroke_width=6, buff=0.15)
        f2 = Arrow(nodi[1].get_right(), nodi[2].get_left(), color=TESTO, stroke_width=6, buff=0.15)
        f3 = CurvedArrow(nodi[0].get_bottom() + DOWN * 0.1, nodi[2].get_bottom() + DOWN * 0.1, angle=0.9,
                         color=ACCENTO, stroke_width=6)
        et = etichetta("più alta di", F["corpo"], TENUE).next_to(f1, UP, buff=0.25)
        self.alla("Se Anna", FadeIn(nodi[0]), FadeIn(nodi[1]), GrowArrow(f1), FadeIn(et), run_time=0.6)
        self.alla("e Bea è più alta", FadeIn(nodi[2]), GrowArrow(f2), run_time=0.6)
        self.alla("allora Anna", Create(f3), run_time=0.8)

    # ------------------------------------------------------------------
    def seg_trappola(self, s):
        # voce: divisibilità in N (sì) e in Z (no) -> due colonne con formule, spunta e croce
        self.pulisci()
        tn = formula("\"in\" ℕ", 7.5, VERDE)
        tz = formula("\"in\" ℤ", 7.5, ROSSO)
        fn = formula("a ∣ b,  b ∣ a  ⟹  a = b", 7)
        fz1 = formula("1 ∣ -1,  -1 ∣ 1", 7)
        fz2 = formula("1 ≠ -1", 7, ROSSO)
        self.poni(tn, 0.25, 0.82)
        self.poni(tz, 0.75, 0.82)
        self.poni(fn, 0.25, 0.5, larg=0.46)
        self.poni(fz1, 0.75, 0.55, larg=0.46)
        self.poni(fz2, 0.75, 0.3)
        sep = Line(self.punto(0.5, 0.14), self.punto(0.5, 0.95), color=TENUE, stroke_width=2)
        dv = self.testo("divisibilità", colore=ACCENTO, peso=BOLD)
        self.poni(dv, 0.5, 0.06)
        self.alla("Prendi la divisibilità", FadeIn(dv), Create(sep), run_time=0.5)
        self.alla("Nei naturali", FadeIn(tn), run_time=0.4)
        self.alla("se a divide", Write(fn), run_time=1.2)
        vn = self.spunta(fn).scale(1.3).next_to(fn, DOWN, buff=0.35)
        self.alla("allora sono uguali", Create(vn), run_time=0.4)
        self.alla("Negli interi", FadeIn(tz), run_time=0.4)
        self.alla("Uno divide meno uno", Write(fz1), run_time=1.0)
        self.alla("Ma uno e meno uno", Write(fz2), run_time=0.6)
        xz = self.croce(fz2).scale(1.3)
        self.play(Create(xz), run_time=0.3)
        self.fino_a("Stessa regola", anticipo=0.15)
        self.evidenzia(tn, tz, fn, fz2, vn, xz)

    # ------------------------------------------------------------------
    def seg_equivalenza(self, s):
        # voce: R + S + T = equivalenza; esempi sì / no -> due colonne con spunte e croci
        self.pulisci()
        props = VGroup(*[self.testo(p, 6.5) for p in ("riflessiva", "simmetrica", "transitiva")])
        props.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        gr = Brace(props, RIGHT, color=ACCENTO)
        eq = self.testo("equivalenza", 7.5, ACCENTO, BOLD).next_to(gr, RIGHT, buff=0.3)
        sx = VGroup(props, gr, eq)
        self.poni(sx, 0.27, 0.55, larg=0.5)
        self.alla("riflessiva, simmetrica", LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in props],
                                                        lag_ratio=0.4), run_time=1.4)
        self.alla("tutte e tre insieme", GrowFromCenter(gr), FadeIn(eq), run_time=0.5)
        es = [("stesso compleanno", True, "stesso compleanno"), ("stessa parità", True, "stessa parità"),
              ("≤", False, "minore o uguale"), ("divisibilità", False, "nemmeno la divisibilità")]
        righe = VGroup()
        for t, ok, _ in es:
            m = formula(t, 7) if t == "≤" else self.testo(t, 6.5)
            righe.add(m)
        righe.arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        self.poni(righe, 0.72, 0.5, alt=0.85)
        for m, (t, ok, quando) in zip(righe, es):
            segno = self.spunta(m) if ok else self.croce(m)
            self.alla(quando, FadeIn(m, shift=LEFT * 0.2), run_time=0.4)
            self.play(Create(segno), run_time=0.3)

    # ------------------------------------------------------------------
    def seg_classi(self, s):
        # voce: numeri da 0 a 8 che si raggruppano per resto -> tre scatole colorate; [0] = [3] = [6]
        self.pulisci()
        nums = VGroup(*[formula(str(k), 8) for k in range(9)]).arrange(RIGHT, buff=0.55)
        self.poni(nums, 0.5, 0.86, larg=0.9)
        nums.set_z_index(3)  # sopra le scatole (piene)
        self.alla("da zero a otto", LaggedStart(*[FadeIn(n, shift=DOWN * 0.15) for n in nums], lag_ratio=0.1),
                  run_time=1.0)
        reg = self.testo("stesso resto nella divisione per 3", colore=TENUE)
        self.poni(reg, 0.5, 0.66)
        self.alla("stesso resto", FadeIn(reg), run_time=0.4)
        caselle = VGroup()
        for r in range(3):
            box = RoundedRectangle(corner_radius=0.15, width=3.4, height=1.5, stroke_color=COLORI_CLASSI[r],
                                   stroke_width=4, fill_color=PANNELLO, fill_opacity=1)
            caselle.add(box)
        caselle.arrange(RIGHT, buff=0.6)
        self.poni(caselle, 0.5, 0.46, larg=0.92)
        nomi = VGroup(*[formula(f"[{r}]", 7, COLORI_CLASSI[r]).next_to(caselle[r], DOWN, buff=0.25)
                        for r in range(3)])

        def entra(r):
            membri = VGroup(*[nums[r + 3 * k] for k in range(3)])
            dest = membri.copy().arrange(RIGHT, buff=0.5).move_to(caselle[r])
            return [m.animate.move_to(d).set_color(COLORI_CLASSI[r]) for m, d in zip(membri, dest)]

        self.alla("Chi sta con lo zero", Create(caselle[0]), run_time=0.4)
        self.alla("Il tre e il sei", *entra(0), run_time=0.8)
        self.alla("classe di zero", FadeIn(nomi[0], shift=UP * 0.15), run_time=0.4)
        self.alla("classe di uno", Create(caselle[1]), FadeIn(nomi[1]), *entra(1), run_time=0.8)
        self.alla("classe di due", Create(caselle[2]), FadeIn(nomi[2]), *entra(2), run_time=0.8)
        df = formula("[x] = {y ∈ S | x R y}", 7.5, ACCENTO)
        self.poni(df, 0.5, 0.11)
        self.alla("In generale", FadeOut(reg), Write(df), run_time=1.2)
        rp = formula(f"{col('[0]', AZZURRO)} = [3] = [6]", 8)
        rp.move_to(df)
        self.fino_a("Nota una cosa", anticipo=0.2)
        self.play(FadeOut(df), FadeIn(rp, shift=UP * 0.15), run_time=0.5)
        nr = self.testo("rappresentante", 7, ACCENTO, BOLD)
        self.poni(nr, 0.5, 0.66)
        self.alla("si chiama rappresentante", FadeIn(nr, shift=UP * 0.15), run_time=0.4)
        self.caselle, self.nomi, self.membri = caselle, nomi, nums
        self.resto_classi = VGroup(rp, nr)

    # ------------------------------------------------------------------
    def seg_teorema(self, s):
        # voce: non vuote, disgiunte, coprono tutto -> spunte sotto le scatole; poi S/R = {[0],[1],[2]}
        self.play(FadeOut(self.resto_classi), run_time=0.3)
        scatole = VGroup(self.caselle, self.nomi, self.membri)
        self.play(scatole.animate.move_to(self.punto(0.5, 0.66)), run_time=0.4)
        cond = VGroup(*[self.testo(t, 6) for t in ("non vuote", "disgiunte", "coprono tutto")])
        cond.arrange(RIGHT, buff=1.0)
        self.poni(cond, 0.5, 0.32, larg=0.9)
        for c, q in zip(cond, ["Nessuna è vuota", "non si sovrappongono", "coprono tutto"]):
            self.alla(q, FadeIn(c, shift=UP * 0.15), Create(self.spunta(c)), run_time=0.4)
        pt = self.testo("partizione", 8, ACCENTO, BOLD)
        self.poni(pt, 0.5, 0.08)
        self.alla("È una partizione", FadeIn(pt, shift=UP * 0.15), run_time=0.4)
        self.fino_a("Lo dice il teorema", anticipo=0.3)
        self.pulisci(scatole, run_time=0.3)
        th = formula("[x] = [y]  quad \"oppure\" quad  [x] ∩ [y] = ∅", 7.5, ACCENTO)
        self.poni(th, 0.5, 0.28, larg=0.92)
        self.alla("due classi o sono uguali", Write(th), run_time=1.6)
        q = formula("S \\/ R = {[0], [1], [2]}", 9, ACCENTO)
        self.poni(q, 0.5, 0.42)
        nq = self.testo("insieme quoziente", 7, TESTO, BOLD)
        self.poni(nq, 0.5, 0.12)
        self.fino_a("L'insieme delle classi", anticipo=0.3)
        self.play(FadeOut(th), scatole.animate.scale(0.75).move_to(self.punto(0.5, 0.78)), run_time=0.4)
        self.alla("insieme quoziente", Write(q), FadeIn(nq), run_time=1.0)
        tre = formula("|S \\/ R| = 3", 7)
        self.poni(tre, 0.83, 0.12)
        self.alla("Qui ha tre elementi", FadeIn(tre), run_time=0.4)
        vv = self.testo("partizione  →  equivalenza", 6.5, VERDE)
        self.poni(vv, 0.5, 0.12)
        self.alla("Vale anche il contrario", FadeOut(nq), FadeOut(tre), FadeIn(vv, shift=UP * 0.15), run_time=0.5)

    # ------------------------------------------------------------------
    def seg_errore(self, s):
        # voce: |S| = 9, |S/R| = 3; 0 non sta nel quoziente, [0] sì -> quattro formule in due colonne
        self.pulisci()
        a = formula("|S| = 9", 9)
        b = formula("|S \\/ R| = 3", 9, ACCENTO)
        c = formula("0 ∉ S \\/ R", 9, ROSSO)
        d = formula("[0] ∈ S \\/ R", 9, VERDE)
        for m, fx, fy in ((a, 0.27, 0.68), (b, 0.73, 0.68), (c, 0.27, 0.28), (d, 0.73, 0.28)):
            self.poni(m, fx, fy, larg=0.44)
        self.alla("Esse ha nove", FadeIn(a, shift=UP * 0.15), run_time=0.4)
        self.alla("il quoziente ne ha tre", FadeIn(b, shift=UP * 0.15), run_time=0.4)
        self.alla("scatole intere", Indicate(b, color=ACCENTO), run_time=0.6)
        self.alla("zero non è un elemento", FadeIn(c, shift=UP * 0.15), run_time=0.4)
        self.alla("Lo è la classe", FadeIn(d, shift=UP * 0.15), run_time=0.4)

    # ------------------------------------------------------------------
    def seg_riepilogo(self, s):
        # voce: tre punti -> tre righe numerate con la formula di ciascuno
        self.pulisci()
        r1 = formula("1. quad R ⊆ S × S", 7.5)
        r2 = formula("2. quad \"equivalenza = riflessiva + simmetrica + transitiva\"", 6.5)
        r3 = formula("3. quad \"le classi formano una partizione,\" quad S \\/ R = \"insieme delle classi\"", 6.5)
        g = self.impagina(r1, r2, r3, larg=0.92, alt=0.7)
        for m in g:
            m.align_to(g, LEFT)
        for m, q in zip(g, ["Uno", "Due", "Tre"]):
            self.alla(q, FadeIn(m, shift=RIGHT * 0.2), run_time=0.5)

    # ------------------------------------------------------------------
    def seg_verifica(self, s):
        # voce: la relazione con cinque coppie -> griglia; risposta: spunte e classi {1,2}, {3}
        self.pulisci()
        gr = Griglia([1, 2, 3])
        self.poni(gr, 0.25, 0.47, alt=0.95)
        segni = gr.segni(VERIFICA)
        R = formula("R = {(1,1), (2,2), (3,3), (1,2), (2,1)}", 6)
        self.poni(R, 0.72, 0.88, larg=0.52)
        self.alla("Su uno, due e tre", FadeIn(gr), run_time=0.5)
        self.alla("queste cinque coppie", LaggedStart(*[GrowFromCenter(d) for d in segni], lag_ratio=0.15),
                  FadeIn(R), run_time=1.0)
        dom = self.testo("equivalenza? classi?", 7, ACCENTO, BOLD)
        self.poni(dom, 0.72, 0.6)
        self.alla("È di equivalenza?", FadeIn(dom), run_time=0.4)
        self.fino_a("Sì, è di equivalenza", anticipo=0.15)
        self.play(FadeOut(dom), run_time=0.2)
        props = VGroup(*[self.testo(p, 6) for p in ("riflessiva", "simmetrica", "transitiva")])
        props.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        self.poni(props, 0.68, 0.55)
        dg = gr.diagonale()
        self.alla("La diagonale è piena", Create(dg), FadeIn(props[0]), Create(self.spunta(props[0])), run_time=0.5)
        self.alla("si specchiano", FadeIn(props[1]), Create(self.spunta(props[1])), run_time=0.4)
        self.alla("la transitiva regge", FadeIn(props[2]), Create(self.spunta(props[2])), run_time=0.4)
        cl = formula(f"{col('{1, 2}', AZZURRO)}, quad {col('{3}', VERDE)}", 9)
        self.poni(cl, 0.72, 0.18)
        self.alla("Le classi sono due", Write(cl), run_time=0.8)
        q2 = formula("|S \\/ R| = 2", 6.5, TENUE).next_to(cl, DOWN, buff=0.3)
        self.alla("il quoziente ha due", FadeIn(q2), run_time=0.4)
