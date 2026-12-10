"""Figure dei capitoli 46-53 di Algebra lineare (isometrie, prodotto vettoriale, angoli e distanze). PNG in _sistema/figure/alg/.
Uso: python figure_alg12.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from matplotlib.patches import Arc, Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: F401
from figure_math import BLU, ROSSO, VERDE, ARANCIO, GRIGIO, plt, _salva
from figure_alg10 import _fr, _pulito, _angolo_retto


def _assi(ax, xmin, xmax, ymin, ymax):
    _fr(ax, (xmin, 0), (xmax, 0), "#9aa3b0", lw=1.0, ms=9)
    _fr(ax, (0, ymin), (0, ymax), "#9aa3b0", lw=1.0, ms=9)


def rotazione_riflessione():
    """Rot_θ (colonne = immagini di e₁, e₂) e Rif_θ (specchio rispetto alla retta r a θ/2)."""
    fig, axs = plt.subplots(1, 2, figsize=(11.0, 5.0))
    # --- rotazione
    ax = axs[0]
    th = np.radians(35)
    _pulito(ax, (-1.5, 2.9), (-0.4, 1.7), "Rotazione Rot_θ: le colonne sono le immagini di e₁ ed e₂")
    _assi(ax, -1.3, 1.45, -0.25, 1.55)
    e1, e2 = np.array([1.0, 0]), np.array([0, 1.0])
    r1, r2 = np.array([np.cos(th), np.sin(th)]), np.array([-np.sin(th), np.cos(th)])
    _fr(ax, (0, 0), tuple(e1), GRIGIO, lw=2.2)
    _fr(ax, (0, 0), tuple(e2), GRIGIO, lw=2.2)
    _fr(ax, (0, 0), tuple(r1), BLU, lw=3.0)
    _fr(ax, (0, 0), tuple(r2), ROSSO, lw=3.0)
    ax.add_patch(Arc((0, 0), 0.7, 0.7, theta1=0, theta2=35, color=BLU, lw=1.4))
    ax.add_patch(Arc((0, 0), 0.7, 0.7, theta1=90, theta2=125, color=ROSSO, lw=1.4))
    ax.text(1.05, -0.12, "e₁", color=GRIGIO, fontsize=12, fontweight="bold")
    ax.text(0.06, 1.05, "e₂", color=GRIGIO, fontsize=12, fontweight="bold")
    ax.text(0.78, 0.66, "Rot_θ e₁ = (cos θ, sin θ)", color=BLU, fontsize=10.5, fontweight="bold")
    ax.text(-1.45, 1.22, "Rot_θ e₂ = (−sin θ, cos θ)", color=ROSSO, fontsize=10.5, fontweight="bold")
    ax.text(0.42, 0.12, "θ", color=BLU, fontsize=11)
    ax.text(-0.3, 0.74, "θ", color=ROSSO, fontsize=11)
    # --- riflessione
    ax = axs[1]
    th = np.radians(70)
    _pulito(ax, (-0.4, 1.9), (-0.5, 1.7), "Riflessione Rif_θ rispetto alla retta r (angolo θ/2)")
    _assi(ax, -0.3, 1.8, -0.4, 1.55)
    d = np.array([np.cos(th / 2), np.sin(th / 2)])
    t = np.array([-0.15, 1.75])
    ax.plot(t * d[0], t * d[1], color=VERDE, lw=1.8)
    ax.text(1.5, 1.2, "r", color=VERDE, fontsize=13, fontweight="bold")
    v = np.array([0.35, 1.2])
    M = np.array([[np.cos(th), np.sin(th)], [np.sin(th), -np.cos(th)]])
    w = M @ v
    foot = (v @ d) * d
    _fr(ax, (0, 0), tuple(v), BLU, lw=2.8)
    _fr(ax, (0, 0), tuple(w), ROSSO, lw=2.8)
    ax.plot([v[0], w[0]], [v[1], w[1]], color=GRIGIO, lw=1.2, ls="--")
    _angolo_retto(ax, foot, d, v - foot, s=0.1)
    ax.add_patch(Arc((0, 0), 0.8, 0.8, theta1=0, theta2=35, color=VERDE, lw=1.4))
    ax.text(0.45, 0.1, "θ/2", color=VERDE, fontsize=10.5)
    ax.text(v[0] - 0.12, v[1] + 0.08, "v", color=BLU, fontsize=12, fontweight="bold")
    ax.text(w[0] + 0.05, w[1] - 0.1, "Rif_θ v", color=ROSSO, fontsize=11, fontweight="bold")
    return _salva(fig, "alg/rotazione_riflessione")


def prodotto_vettoriale():
    """v = (1, 1, 0), w = (2, 0, 1), v × w = (1, −1, −2): ortogonale al piano e lungo quanto l'area del parallelogramma."""
    fig = plt.figure(figsize=(6.4, 5.6))
    ax = fig.add_subplot(111, projection="3d")
    v, w = np.array([1.0, 1, 0]), np.array([2.0, 0, 1])
    c = np.cross(v, w)
    pts = [np.zeros(3), v, v + w, w]
    ax.add_collection3d(Poly3DCollection([pts], facecolors=BLU, alpha=0.22, edgecolors=BLU, linewidths=1.2))
    ax.quiver(0, 0, 0, *v, color=BLU, arrow_length_ratio=0.1, lw=2.6)
    ax.quiver(0, 0, 0, *w, color=VERDE, arrow_length_ratio=0.1, lw=2.6)
    ax.quiver(0, 0, 0, *c, color=ROSSO, arrow_length_ratio=0.1, lw=2.8)
    ax.text(*(v * 1.05 + [0, 0.1, 0.1]), "v", color=BLU, fontsize=13, fontweight="bold")
    ax.text(*(w * 1.05 + [0.1, 0, 0.1]), "w", color=VERDE, fontsize=13, fontweight="bold")
    ax.text(*(c + [0, 0, -0.35]), "v × w", color=ROSSO, fontsize=13, fontweight="bold")
    ax.text(*(0.5 * (v + w) + [0, 0.1, 0.25]), "P", color=BLU, fontsize=12)
    ax.set_xlim(-0.5, 3); ax.set_ylim(-1.5, 1.8); ax.set_zlim(-2.2, 1.4)
    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.view_init(elev=-30, azim=-30)
    ax.set_title("v × w è perpendicolare al piano di v e w; ‖v × w‖ = Area(P)", fontsize=10.5)
    return _salva(fig, "alg/prodotto_vettoriale")


def angolo_retta_piano():
    """Sezione verticale: piano π (orizzontale), retta r con direzione v₁, proiezione, normale n: θ + φ = π/2."""
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    _pulito(ax, (-0.9, 3.6), (-0.5, 3.1), "Angolo fra retta e piano: ϑ + φ = π/2")
    ax.plot([-0.8, 3.5], [0, 0], color=GRIGIO, lw=2.2)
    ax.text(3.0, -0.35, "piano π", color=GRIGIO, fontsize=11)
    a = np.radians(52)
    v1 = 2.6 * np.array([np.cos(a), np.sin(a)])
    p = np.array([v1[0], 0])
    _fr(ax, (0, 0), tuple(v1), BLU, lw=3.0)
    _fr(ax, (0, 0), tuple(p), VERDE, lw=3.0)
    _fr(ax, (0, 0), (0, 2.5), ROSSO, lw=3.0)
    ax.plot([v1[0], p[0]], [v1[1], p[1]], color=GRIGIO, lw=1.2, ls="--")
    _angolo_retto(ax, (0, 0), (1, 0), (0, 1), s=0.2)
    ax.add_patch(Arc((0, 0), 1.1, 1.1, theta1=0, theta2=52, color=VERDE, lw=1.6))
    ax.add_patch(Arc((0, 0), 1.5, 1.5, theta1=52, theta2=90, color=ROSSO, lw=1.6))
    ax.text(0.62, 0.17, "ϑ", color=VERDE, fontsize=12, fontweight="bold")
    ax.text(0.18, 0.95, "φ", color=ROSSO, fontsize=12, fontweight="bold")
    ax.text(v1[0] + 0.08, v1[1] + 0.02, "v", color=BLU, fontsize=12, fontweight="bold")
    ax.text(p[0] - 0.55, -0.4, r"$\mathrm{pr}_W(v)$", color=VERDE, fontsize=11, fontweight="bold")
    ax.text(-0.35, 2.55, "n", color=ROSSO, fontsize=13, fontweight="bold")
    return _salva(fig, "alg/angolo_retta_piano")


def distanze_punto():
    """Distanza punto-retta (parallelogramma: area = base · altezza) e punto-piano (proiezione sulla normale)."""
    fig, axs = plt.subplots(1, 2, figsize=(11.0, 4.4))
    ax = axs[0]
    _pulito(ax, (-0.8, 5.6), (-0.6, 3.2), "Punto-retta: ‖v₀ × v₁‖ = ‖v₀‖ · dist(P, r)")
    ax.plot([-0.5, 5.3], [0, 0], color=BLU, lw=1.8)
    ax.text(5.0, -0.4, "r", color=BLU, fontsize=13, fontweight="bold")
    Q, v1, P = np.array([0.4, 0]), np.array([3.0, 0]), np.array([1.4, 2.2])
    ax.add_patch(Polygon([Q, Q + v1, P + v1, P], closed=True, facecolor=BLU, alpha=0.12, edgecolor="none"))
    ax.plot([P[0], P[0] + v1[0]], [P[1], P[1] + v1[1]], color=GRIGIO, lw=1.2, ls="--")
    ax.plot([Q[0] + v1[0], P[0] + v1[0]], [0, P[1]], color=GRIGIO, lw=1.2, ls="--")
    _fr(ax, tuple(Q), tuple(Q + v1), BLU, lw=2.8)
    _fr(ax, tuple(Q), tuple(P), ARANCIO, lw=2.8)
    ax.plot([P[0], P[0]], [0, P[1]], color=ROSSO, lw=2.6)
    _angolo_retto(ax, (P[0], 0), (-1, 0), (0, 1), s=0.2)
    ax.plot(*Q, "o", color=BLU, ms=6); ax.plot(*P, "o", color=ROSSO, ms=7)
    ax.text(Q[0] - 0.25, -0.45, "P₀", color=BLU, fontsize=12, fontweight="bold")
    ax.text(P[0] - 0.1, P[1] + 0.12, "P", color=ROSSO, fontsize=12, fontweight="bold")
    ax.text(1.9, -0.45, "v₀", color=BLU, fontsize=12, fontweight="bold")
    ax.text(-0.75, 1.9, "v₁ = P − P₀", color=ARANCIO, fontsize=10.5, fontweight="bold")
    ax.text(1.5, 1.0, "dist(P, r)", color=ROSSO, fontsize=11, fontweight="bold")
    ax = axs[1]
    _pulito(ax, (-0.9, 5.2), (-0.6, 3.4), "Punto-piano: dist(P, π) = |⟨P − Q, n⟩| / ‖n‖")
    ax.plot([-0.6, 5.0], [0, 0], color=GRIGIO, lw=2.2)
    ax.text(4.3, -0.4, "piano π", color=GRIGIO, fontsize=11)
    Q, P = np.array([0.5, 0]), np.array([2.6, 2.4])
    _fr(ax, tuple(Q), (0.5, 1.2), ROSSO, lw=3.0)
    ax.text(0.15, 1.2, "n", color=ROSSO, fontsize=13, fontweight="bold")
    _fr(ax, tuple(Q), tuple(P), ARANCIO, lw=2.6)
    ax.plot([P[0], P[0]], [0, P[1]], color=VERDE, lw=2.6)
    ax.plot([Q[0], P[0]], [0, 0], color=GRIGIO, lw=1.0, ls="--")
    _angolo_retto(ax, (P[0], 0), (-1, 0), (0, 1), s=0.2)
    ax.add_patch(Arc(tuple(Q), 1.5, 1.5, theta1=np.degrees(np.arctan2(2.4, 2.1)), theta2=90, color=ARANCIO, lw=1.5))
    ax.text(0.85, 1.1, "φ", color=ARANCIO, fontsize=12, fontweight="bold")
    ax.plot(*Q, "o", color=GRIGIO, ms=6); ax.plot(*P, "o", color=VERDE, ms=7)
    ax.text(Q[0] - 0.12, -0.45, "Q", color=GRIGIO, fontsize=12, fontweight="bold")
    ax.text(P[0] + 0.08, P[1] + 0.1, "P", color=VERDE, fontsize=12, fontweight="bold")
    ax.text(1.35, 1.65, "P − Q", color=ARANCIO, fontsize=11, fontweight="bold", rotation=30)
    ax.text(2.7, 1.0, "dist(P, π)", color=VERDE, fontsize=11, fontweight="bold")
    return _salva(fig, "alg/distanze_punto")


if __name__ == "__main__":
    for f in (rotazione_riflessione, prodotto_vettoriale, angolo_retta_piano, distanze_punto):
        print(f())
