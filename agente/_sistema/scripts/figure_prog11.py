"""Figure dei capitoli 54 e 56 di Programmazione (slide 10A: ricorsione nello stack, albero delle chiamate di Fibonacci).
PNG in _sistema/figure/prog/.
Uso: python figure_prog11.py
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure_info import vuoto, BLU, ROSSO, VERDE, GRIGIO, _salva
from figure_funzioni import _cella, _freccia_indirizzi, LIBERO, CODICE


def _fatt(n):
    return 1 if n == 0 else n * _fatt(n - 1)


def stack_fattoriale():
    """Gli stati dello stack per fatt = fattoriale(2): espansione (main, f(2), f(1), f(0)) e contrazione."""
    # ogni stato: lista di (etichetta frame, testo variabili); l'ultimo è il frame attivo
    M0 = ("main", "num = 2\nfatt = ??")
    F = {2: ("fattoriale(2)", "n = 2\nresult = ??"), 1: ("fattoriale(1)", "n = 1\nresult = ??"), 0: ("fattoriale(0)", "n = 0")}
    stati = [
        ([M0], "chiamata\ninizia"),
        ([M0, F[2]], "espansione"),
        ([M0, F[2], F[1]], "espansione"),
        ([M0, F[2], F[1], F[0]], "caso base:\nritorna 1"),
        ([M0, F[2], ("fattoriale(1)", "n = 1\nresult = 1")], "ritorna\n1 · 1 = 1"),
        ([M0, ("fattoriale(2)", "n = 2\nresult = 1")], "ritorna\n2 · 1 = 2"),
        ([("main", "num = 2\nfatt = 2")], "fine"),
    ]
    assert _fatt(0) == 1 and _fatt(1) == 1 and _fatt(2) == 2
    W, H = 1.75, 1.05
    fig, ax = vuoto(11.6, 4.6, (-0.9, 17.4), (-1.9, 5.6))
    for k, (frames, nota) in enumerate(stati):
        x = k * 2.35
        _cella(ax, x, 0, W, 0.45, "codice", fc=CODICE, ec="#b8921f", fs=8)
        _cella(ax, x, 0.45, W, 4.6, "", fc=LIBERO, ec="#9db4d3")
        y = 5.05
        for i, (nome, var) in enumerate(frames):
            attivo = i == len(frames) - 1
            _cella(ax, x, y - H, W, H, "", fc="#8FA9DB" if attivo else "#D8E2F4")
            ax.text(x + W / 2, y - 0.2, nome, ha="center", va="center", fontsize=7.6, fontweight="bold")
            ax.text(x + W / 2, y - 0.62, var, ha="center", va="center", fontsize=7.2, family="monospace")
            y -= H
        ax.text(x + W / 2, -0.3, f"stato {k + 1}", ha="center", va="center", fontsize=8.5, color=GRIGIO)
        col = ROSSO if k <= 3 else VERDE
        ax.text(x + W / 2, -0.95, nota, ha="center", va="center", fontsize=8.3, color=col)
    ax.annotate("", xy=(3 * 2.35 + W, 5.35), xytext=(0.2, 5.35), arrowprops=dict(arrowstyle="-|>", color=ROSSO, lw=1.5))
    ax.text(1.6 * 2.35, 5.55, "catena di chiamate in espansione: lo stack cresce", ha="center", fontsize=9, color=ROSSO)
    ax.annotate("", xy=(6 * 2.35 + W - 0.2, 5.35), xytext=(3 * 2.35 + W + 0.3, 5.35), arrowprops=dict(arrowstyle="-|>", color=VERDE, lw=1.5))
    ax.text(5.1 * 2.35, 5.55, "catena di ritorni in contrazione", ha="center", fontsize=9, color=VERDE)
    ax.text(8.0, -1.65, "il riquadro più scuro è il frame attivo; quelli sopra sono sospesi in attesa del risultato", ha="center",
            fontsize=8.8, color=GRIGIO)
    _freccia_indirizzi(ax, 16.6, 0.2, 4.9)
    return _salva(fig, "prog/stack_fattoriale")


def albero_fib():
    """Albero delle chiamate di fib(5): 15 chiamate; in colore i sottoalberi ripetuti fib(3) e fib(2)."""
    cnt = Counter()

    def fib(n):
        cnt[n] += 1
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    assert fib(5) == 5 and sum(cnt.values()) == 15 and cnt[3] == 2 and cnt[2] == 3 and cnt[1] == 5 and cnt[0] == 3

    # costruzione dell'albero con posizioni: foglie distribuite da sinistra a destra
    nodi, archi = [], []
    foglia = [0]

    def costruisci2(n, prof):
        if n < 2:
            x = foglia[0]
            foglia[0] += 1
        else:
            c1 = costruisci2(n - 1, prof + 1)
            c2 = costruisci2(n - 2, prof + 1)
            x = (c1[0] + c2[0]) / 2
            archi.append(((x, prof), c1))
            archi.append(((x, prof), c2))
        nodi.append((x, prof, n))
        return (x, prof)

    costruisci2(5, 0)
    assert len(nodi) == 15
    DX, DY = 1.15, 1.25
    colori = {3: ("#F7E6CF", "#b07a2a"), 2: ("#E6DDF4", "#6a4fa0")}
    fig, ax = vuoto(10.0, 5.0, (-0.8, 8 * DX + 0.6), (-4 * DY - 0.75, 0.6))
    for (xa, pa), (xb, pb) in archi:
        ax.plot([xa * DX, xb * DX], [-pa * DY, -pb * DY], color="#888", lw=1.2, zorder=1)
    for x, p, n in nodi:
        fc, ec = colori.get(n, ("#DCE8F7", "#4a6fa5"))
        _cella(ax, x * DX - 0.48, -p * DY - 0.25, 0.96, 0.5, f"fib({n})", fc=fc, ec=ec, fs=8.6, bold=n >= 2)
    ax.text(8 * DX + 0.4, -4.35, "15 chiamate in tutto per calcolare fib(5) = 5", ha="right", fontsize=9.3, color=GRIGIO)
    ax.text(8 * DX + 0.4, -4.75, "fib(3) calcolato 2 volte (arancio)", ha="right", fontsize=9.3, color="#b07a2a")
    ax.text(8 * DX + 0.4, -5.15, "fib(2) calcolato 3 volte (viola)", ha="right", fontsize=9.3, color="#6a4fa0")
    ax.text(8 * DX + 0.4, -5.55, "fib(1) 5 volte, fib(0) 3 volte", ha="right", fontsize=9.3, color=BLU)
    return _salva(fig, "prog/albero_fib")


if __name__ == "__main__":
    for f in (stack_fattoriale, albero_fib):
        print(f())
