"""Figure del capitolo 50 di Fondamenti (§12.5, lezione del 18 dic 2026): l'automa non deterministico a tre stati
svolto a lezione e l'automa deterministico equivalente (solo gli stati raggiungibili). PNG in _sistema/figure/fond/.
Uso: python figure_fond11.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import figure_fond10 as f10
from figure_fond10 import cappio, stato, vuoto
from figure_math import _salva


def arco(ax, p, q, lab, off=(0, 0.2)):
    """Freccia dritta che parte e arriva sul bordo dei cerchi (la punta resta visibile anche con R grande)."""
    import numpy as np
    from matplotlib.patches import FancyArrowPatch
    p = np.array(p, float); q = np.array(q, float); d = (q - p) / np.linalg.norm(q - p)
    a, b = p + d * f10.R, q - d * (f10.R + 0.02)
    ax.add_patch(FancyArrowPatch(tuple(a), tuple(b), arrowstyle="-|>", mutation_scale=14, color="#222", lw=1.4,
                                 shrinkA=0, shrinkB=0, zorder=2))
    pos = (p + q) / 2 + np.array(off)
    ax.text(pos[0], pos[1], lab, ha="center", va="center", fontsize=12, zorder=6)


def nfa():
    f10.R = 0.42
    fig, ax = vuoto(5.6, 3.6, (-1.5, 5.0), (-2.2, 2.2))
    s, c, d = (0, 0), (3.6, 1.2), (3.6, -1.2)
    stato(ax, *s, "σ", iniziale=(1, 0)); stato(ax, *c, "C", accetta=True); stato(ax, *d, "D", accetta=True)
    arco(ax, s, c, "a", off=(-0.1, 0.22)); arco(ax, s, d, "b", off=(-0.1, -0.22))
    arco(ax, d, c, "a", off=(0.25, 0))
    cappio(ax, *s, "a", "su"); cappio(ax, *c, "b", "su"); cappio(ax, *d, "a", "giu")
    return _salva(fig, "fond/nfa_12_5")


def dfa():
    f10.R = 0.56
    fig, ax = vuoto(9.6, 4.4, (-1.7, 10.4), (-1.9, 3.6))
    s, sc, d, cd, c, v = (0, 0.6), (2.8, 2.0), (2.8, -0.8), (5.8, 2.0), (8.8, 2.0), (8.8, -0.8)
    stato(ax, *s, "{σ}", iniziale=(1, 0)); stato(ax, *sc, "{σ,C}", accetta=True); stato(ax, *d, "{D}", accetta=True)
    stato(ax, *cd, "{C,D}", accetta=True); stato(ax, *c, "{C}", accetta=True); stato(ax, *v, "∅")
    arco(ax, s, sc, "a", off=(-0.1, 0.22)); arco(ax, s, d, "b", off=(-0.1, -0.25))
    arco(ax, sc, cd, "b", off=(0, 0.25)); arco(ax, d, cd, "a", off=(0.2, -0.15))
    arco(ax, d, v, "b", off=(0, 0.25)); arco(ax, cd, c, "b", off=(0, 0.25)); arco(ax, c, v, "a", off=(0.25, 0))
    _cappio(ax, sc, "a", 90); _cappio(ax, cd, "a", 90); _cappio(ax, c, "b", 90); _cappio(ax, v, "a, b", 0)
    return _salva(fig, "fond/dfa_12_5")


def _cappio(ax, centro, lab, gradi):
    """Cappio per i cerchi più grandi (R = 0.56)."""
    import numpy as np
    from matplotlib.patches import FancyArrowPatch
    x, y = centro; R = f10.R; t = np.radians(gradi)
    p1 = (x + R * np.cos(t + 0.45), y + R * np.sin(t + 0.45)); p2 = (x + R * np.cos(t - 0.45), y + R * np.sin(t - 0.45))
    ax.add_patch(FancyArrowPatch(p1, p2, connectionstyle="arc3,rad=-1.9", arrowstyle="-|>", mutation_scale=12,
                                 color="#222", lw=1.3, zorder=2))
    ax.text(x + 1.35 * np.cos(t), y + 1.35 * np.sin(t), lab, ha="center", va="center", fontsize=12, zorder=6)


if __name__ == "__main__":
    print(nfa())
    print(dfa())
