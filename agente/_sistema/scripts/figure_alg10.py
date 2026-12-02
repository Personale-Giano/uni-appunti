"""Figure dei capitoli 68-71 di Algebra lineare (prodotti scalari II). PNG in _sistema/figure/alg/.
Uso: python figure_alg10.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from figure_math import BLU, ROSSO, VERDE, ARANCIO, GRIGIO, plt, FancyArrowPatch, _salva


def _fr(ax, a, b, col, lw=2.2, ls="-", ms=13):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=ms, color=col, lw=lw, linestyle=ls,
                                 shrinkA=0, shrinkB=0))


def _pulito(ax, xlim, ylim, titolo):
    ax.set_aspect("equal"); ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(titolo, fontsize=10.5)


def _angolo_retto(ax, vertice, d1, d2, s=0.18):
    d1 = np.array(d1, float) / np.linalg.norm(d1) * s
    d2 = np.array(d2, float) / np.linalg.norm(d2) * s
    v = np.array(vertice, float)
    ax.plot(*zip(v + d1, v + d1 + d2, v + d2), color=GRIGIO, lw=1.1)


def norma_pitagora():
    """La norma euclidea è la lunghezza: Pitagora in ℝ² (v = (3, 4)) e due volte in ℝ³."""
    fig, axs = plt.subplots(1, 2, figsize=(11.0, 4.6))
    # --- ℝ²
    ax = axs[0]
    _pulito(ax, (-0.6, 4.6), (-0.7, 5.6), "In ℝ²: ‖v‖ = √(x₁² + x₂²)")
    _fr(ax, (-0.4, 0), (4.4, 0), "#9aa3b0", lw=1.0, ms=9); _fr(ax, (0, -0.4), (0, 4.6), "#9aa3b0", lw=1.0, ms=9)
    ax.text(4.4, -0.35, "x₁", fontsize=10, color=GRIGIO); ax.text(-0.4, 4.45, "x₂", fontsize=10, color=GRIGIO)
    ax.plot([0, 3], [0, 0], color=VERDE, lw=3.2); ax.plot([3, 3], [0, 4], color=ARANCIO, lw=3.2)
    _angolo_retto(ax, (3, 0), (-1, 0), (0, 1), s=0.28)
    _fr(ax, (0, 0), (3, 4), BLU, lw=2.8)
    ax.text(1.5, -0.42, "x₁ = 3", color=VERDE, fontsize=11, fontweight="bold", ha="center")
    ax.text(3.15, 2.0, "x₂ = 4", color=ARANCIO, fontsize=11, fontweight="bold", va="center")
    ax.text(0.25, 4.95, "v = (3, 4)\n‖v‖ = √(9 + 16) = 5", color=BLU, fontsize=11, fontweight="bold",
            ha="left", va="center")
    # --- ℝ³ in prospettiva (proiezione obliqua)
    ax = axs[1]
    _pulito(ax, (-2.3, 4.6), (-3.3, 4.6), "In ℝ³: Pitagora due volte")
    ex, ey, ez = np.array([-0.62, -0.5]), np.array([1.0, 0.0]), np.array([0.0, 1.0])  # direzioni di x₁, x₂, x₃
    P3 = lambda a, b, c: a * ex + b * ey + c * ez
    for d, nome, L in ((ex, "x₁", 3.4), (ey, "x₂", 4.3), (ez, "x₃", 4.2)):
        _fr(ax, (0, 0), tuple(L * d), "#9aa3b0", lw=1.0, ms=9)
        ax.text(*(L * d + 0.12 * (d / np.linalg.norm(d)) + np.array([0.05, 0.05])), nome, fontsize=10, color=GRIGIO)
    x1, x2, x3 = 2.0, 3.0, 2.6
    O, R, Q, P = P3(0, 0, 0), P3(x1, 0, 0), P3(x1, x2, 0), P3(x1, x2, x3)
    ax.plot(*zip(O, R), color=VERDE, lw=3.0); ax.plot(*zip(R, Q), color=ARANCIO, lw=3.0)
    ax.plot(*zip(Q, P), color=ROSSO, lw=3.0)
    ax.plot(*zip(O, Q), color=GRIGIO, lw=1.6, ls="--")
    _angolo_retto(ax, R, O - R, Q - R, s=0.26); _angolo_retto(ax, Q, O - Q, P - Q, s=0.26)
    _fr(ax, tuple(O), tuple(P), BLU, lw=2.8)
    for pt, nome, off in ((O, "O", (-0.32, 0.05)), (R, "R", (-0.1, 0.18)), (Q, "Q", (0.12, -0.12)),
                          (P, "P", (0.1, 0.08))):
        ax.text(pt[0] + off[0], pt[1] + off[1], nome, fontsize=11, fontweight="bold")
    ax.text(*((O + R) / 2 + np.array([-0.55, -0.1])), "x₁", color=VERDE, fontsize=11, fontweight="bold")
    ax.text(*((R + Q) / 2 + np.array([0.0, -0.38])), "x₂", color=ARANCIO, fontsize=11, fontweight="bold")
    ax.text(*((Q + P) / 2 + np.array([0.12, 0.0])), "x₃", color=ROSSO, fontsize=11, fontweight="bold")
    ax.text(-2.2, -3.2, "ORQ rettangolo in R:  |OQ|² = x₁² + x₂²\nOPQ rettangolo in Q:  |OP|² = |OQ|² + x₃²\n"
            "quindi ‖v‖ = |OP| = √(x₁² + x₂² + x₃²)", fontsize=10, va="bottom")
    ax.text(P[0] - 1.25, P[1] - 0.1, "v", color=BLU, fontsize=12, fontweight="bold")
    return _salva(fig, "alg/norma_pitagora")


def triangolare_distanza():
    """Disuguaglianza triangolare e distanza d(P, Q) = ‖Q − P‖ con il prodotto euclideo."""
    fig, axs = plt.subplots(1, 2, figsize=(11.0, 4.0))
    ax = axs[0]
    _pulito(ax, (-0.4, 4.6), (-0.6, 3.4), "Disuguaglianza triangolare: ‖v + w‖ ≤ ‖v‖ + ‖w‖")
    v, w = np.array([3.0, 0.8]), np.array([0.9, 2.0])
    _fr(ax, (0, 0), tuple(v), BLU, lw=2.8); _fr(ax, tuple(v), tuple(v + w), ROSSO, lw=2.8)
    _fr(ax, (0, 0), tuple(v + w), VERDE, lw=2.8)
    ax.text(1.6, 0.05, "v", color=BLU, fontsize=13, fontweight="bold")
    ax.text(v[0] + 0.55, v[1] + 0.9, "w", color=ROSSO, fontsize=13, fontweight="bold")
    ax.text(1.35, 1.75, "v + w", color=VERDE, fontsize=13, fontweight="bold", ha="right")
    ax.text(2.1, -0.5, "un lato di un triangolo non supera la somma degli altri due", fontsize=9.5,
            ha="center", color="black")
    ax = axs[1]
    _pulito(ax, (-0.5, 5.2), (-0.7, 6.8), "Distanza: d(P, Q) = ‖Q − P‖")
    _fr(ax, (-0.3, 0), (5.0, 0), "#9aa3b0", lw=1.0, ms=9); _fr(ax, (0, -0.3), (0, 6.6), "#9aa3b0", lw=1.0, ms=9)
    P, Q = np.array([1.0, 2.0]), np.array([4.0, 6.0])
    ax.plot(*P, "o", color=BLU, ms=7); ax.plot(*Q, "o", color=ROSSO, ms=7)
    _fr(ax, tuple(P), tuple(Q), VERDE, lw=2.6)
    ax.plot([P[0], Q[0]], [P[1], P[1]], color=GRIGIO, lw=1.2, ls="--")
    ax.plot([Q[0], Q[0]], [P[1], Q[1]], color=GRIGIO, lw=1.2, ls="--")
    ax.text(P[0] - 0.15, P[1] - 0.45, "P = (1, 2)", color=BLU, fontsize=11, fontweight="bold", ha="center")
    ax.text(Q[0] - 0.1, Q[1] + 0.25, "Q = (4, 6)", color=ROSSO, fontsize=11, fontweight="bold", ha="center")
    ax.text(2.5, P[1] - 0.45, "3", color=GRIGIO, fontsize=11, ha="center")
    ax.text(Q[0] + 0.15, 4.0, "4", color=GRIGIO, fontsize=11, va="center")
    ax.text(2.7, 0.8, "PQ⃗ = Q − P = (3, 4)\nd(P, Q) = √(9 + 16) = 5", color=VERDE, fontsize=11,
            fontweight="bold", ha="center", va="center")
    return _salva(fig, "alg/triangolare_distanza")


if __name__ == "__main__":
    for f in (norma_pitagora, triangolare_distanza):
        print(f())
