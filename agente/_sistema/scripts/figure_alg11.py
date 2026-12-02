"""Figure dei capitoli 72-75 di Algebra lineare (prodotti scalari III). PNG in _sistema/figure/alg/.
Uso: python figure_alg11.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from figure_math import BLU, ROSSO, VERDE, ARANCIO, GRIGIO, plt, FancyArrowPatch, _salva
from figure_alg10 import _fr, _pulito, _angolo_retto


def _assi(ax, xmin, xmax, ymin, ymax):
    _fr(ax, (xmin, 0), (xmax, 0), "#9aa3b0", lw=1.0, ms=9)
    _fr(ax, (0, ymin), (0, ymax), "#9aa3b0", lw=1.0, ms=9)


def complemento_r2():
    """U = Span(2, 1) e U⊥ = Span(−1, 2) in ℝ² con il prodotto euclideo."""
    fig, ax = plt.subplots(figsize=(5.6, 5.0))
    _pulito(ax, (-3.2, 3.6), (-2.6, 3.3), "Complemento ortogonale in ℝ²")
    _assi(ax, -3.0, 3.4, -2.4, 3.1)
    t = np.linspace(-1.6, 1.6, 2)
    ax.plot(2 * t, t, color=BLU, lw=1.6)
    s = np.linspace(-1.2, 1.5, 2)
    ax.plot(-s, 2 * s, color=ROSSO, lw=1.6)
    _fr(ax, (0, 0), (2, 1), BLU, lw=2.8)
    _fr(ax, (0, 0), (-1, 2), ROSSO, lw=2.8)
    _angolo_retto(ax, (0, 0), (2, 1), (-1, 2), s=0.32)
    ax.text(2.05, 0.65, "(a, b) = (2, 1)", color=BLU, fontsize=11, fontweight="bold")
    ax.text(-1.1, 2.15, "(−b, a) = (−1, 2)", color=ROSSO, fontsize=11, fontweight="bold", ha="right")
    ax.text(3.0, 1.75, "U", color=BLU, fontsize=14, fontweight="bold")
    ax.text(-0.95, 3.0, "U⊥", color=ROSSO, fontsize=14, fontweight="bold")
    ax.text(0.2, -2.2, "U⊥ = { (x, y) | 2x + y = 0 }", fontsize=10.5, color="black")
    return _salva(fig, "alg/complemento_r2")


def proiezione_minima():
    """Proiezione di v = (3, 1) su U = Span(u), u = (1, 2): errore v − pr ortogonale a U, distanza minima."""
    fig, ax = plt.subplots(figsize=(6.4, 5.4))
    _pulito(ax, (-0.8, 4.2), (-0.7, 4.6), "La proiezione ortogonale è il punto di U più vicino a v")
    _assi(ax, -0.6, 4.0, -0.5, 4.4)
    t = np.linspace(-0.25, 2.1, 2)
    ax.plot(t, 2 * t, color=BLU, lw=1.6)
    ax.text(2.0, 4.15, "U = Span(u)", color=BLU, fontsize=11, fontweight="bold", ha="right")
    v, p = np.array([3.0, 1.0]), np.array([1.0, 2.0])
    _fr(ax, (0, 0), tuple(v), "black", lw=2.6)
    _fr(ax, (0, 0), (0.5, 1.0), BLU, lw=3.2)
    ax.text(0.62, 0.62, "u", color=BLU, fontsize=12, fontweight="bold")
    ax.plot(*p, "o", color=VERDE, ms=8)
    ax.plot([p[0], v[0]], [p[1], v[1]], color=ROSSO, lw=2.6)
    _angolo_retto(ax, p, (1, 2), v - p, s=0.22)
    ax.text(3.08, 0.85, "v = (3, 1)", fontsize=11, fontweight="bold")
    ax.text(0.85, 2.25, r"$\mathrm{pr}_U(v)$ = (1, 2)", color=VERDE, fontsize=11, fontweight="bold", ha="right")
    ax.text(2.15, 1.75, "errore\n" + r"$v - \mathrm{pr}_U(v)$" + " = (2, −1)", color=ROSSO, fontsize=10, fontweight="bold")
    for q in (np.array([1.6, 3.2]),):
        ax.plot(*q, "o", color=GRIGIO, ms=6)
        ax.plot([q[0], v[0]], [q[1], v[1]], color=GRIGIO, lw=1.2, ls="--")
    ax.text(1.62, 3.4, "un altro punto di U:\npiù lontano da v", color=GRIGIO, fontsize=9.5, ha="left")
    return _salva(fig, "alg/proiezione_minima")


def gram_schmidt():
    """Primo passo di Gram–Schmidt: u₂ = v₂ − pr_{u₁}(v₂)."""
    fig, ax = plt.subplots(figsize=(6.0, 4.2))
    _pulito(ax, (-0.6, 4.4), (-0.7, 2.9), "Gram–Schmidt: a v₂ si toglie la sua proiezione su u₁")
    u1, v2 = np.array([3.0, 0.0]), np.array([2.0, 2.2])
    p = np.array([2.0, 0.0])
    _fr(ax, (0, 0), tuple(u1), BLU, lw=2.8)
    _fr(ax, (0, 0), tuple(v2), "black", lw=2.6)
    _fr(ax, (0, 0), tuple(p), VERDE, lw=3.6)
    ax.plot([p[0], v2[0]], [p[1], v2[1]], color=GRIGIO, lw=1.2, ls="--")
    _fr(ax, (0, 0), (0, 2.2), ROSSO, lw=2.8)
    _angolo_retto(ax, (0, 0), (1, 0), (0, 1), s=0.22)
    ax.text(3.05, -0.1, "v₁ = u₁", color=BLU, fontsize=12, fontweight="bold")
    ax.text(2.1, 2.25, "v₂", fontsize=12, fontweight="bold")
    ax.text(1.0, -0.4, r"$\mathrm{pr}_{u_1}(v_2)$", color=VERDE, fontsize=11, fontweight="bold", ha="center")
    ax.text(-0.1, 2.35, r"$u_2 = v_2 - \mathrm{pr}_{u_1}(v_2)$", color=ROSSO, fontsize=11, fontweight="bold")
    return _salva(fig, "alg/gram_schmidt")


if __name__ == "__main__":
    for f in (complemento_r2, proiezione_minima, gram_schmidt):
        print(f())
