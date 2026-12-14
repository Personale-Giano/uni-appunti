"""Figure dei capitoli 45-49 di Fondamenti (automi a stati finiti e grammatiche, L31-L32 del 11 e 14 dic 2026):
diagrammi di transizione degli automi del libro (Fig. 12.2.2, 12.2.3, 12.2.6, 12.2.7, 12.2.8) e dell'automa non
deterministico ottenuto dalla grammatica dell'Esempio 12.3.4. PNG in _sistema/figure/fond/.  Uso: python figure_fond10.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure_math import BLU, ROSSO, VERDE, GRIGIO, plt, Circle, _salva
from matplotlib.patches import FancyArrowPatch

R = 0.42  # raggio degli stati
W = "#222"


def vuoto(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(*yl)
    return fig, ax


def stato(ax, x, y, nome, accetta=False, iniziale=None, col=BLU):
    ax.add_patch(Circle((x, y), R, fc="white", ec=col, lw=1.6, zorder=3))
    if accetta:
        ax.add_patch(Circle((x, y), R * 0.78, fc="white", ec=col, lw=1.4, zorder=4))
    ax.text(x, y, nome, ha="center", va="center", fontsize=12, zorder=5)
    if iniziale:  # direzione da cui arriva la freccia "dal nulla": (dx, dy)
        dx, dy = iniziale
        ax.annotate("", xy=(x - dx * R, y - dy * R), xytext=(x - dx * (R + 0.75), y - dy * (R + 0.75)),
                    arrowprops=dict(arrowstyle="-|>", color=W, lw=1.5, mutation_scale=14), zorder=2)


def arco(ax, p, q, lab, rad=0.0, col=W, off=(0, 0.18), fs=12):
    """Freccia da p a q (centri), che parte e arriva sul bordo dei cerchi; etichetta vicino al punto medio."""
    p = np.array(p, float); q = np.array(q, float); d = (q - p) / np.linalg.norm(q - p)
    a = FancyArrowPatch(tuple(p), tuple(q), connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>", mutation_scale=14,
                        color=col, lw=1.4, shrinkA=13, shrinkB=13, zorder=2)
    ax.add_patch(a)
    m = (p + q) / 2; n = np.array([-d[1], d[0]])
    pos = m - n * rad * np.linalg.norm(q - p) * 0.5 + np.array(off)
    ax.text(pos[0], pos[1], lab, ha="center", va="center", fontsize=fs, color=col,
            bbox=dict(fc="white", ec="none", pad=0.5), zorder=6)


def cappio(ax, x, y, lab, verso="su", col=W, fs=12):
    ang = {"su": 90, "giu": 270, "dx": 0, "sx": 180}[verso]
    t = np.radians(ang)
    a1, a2 = t + 0.5, t - 0.5
    p1 = (x + R * np.cos(a1), y + R * np.sin(a1)); p2 = (x + R * np.cos(a2), y + R * np.sin(a2))
    a = FancyArrowPatch(p1, p2, connectionstyle="arc3,rad=-1.9" if verso in ("su", "dx", "giu", "sx") else "arc3",
                        arrowstyle="-|>", mutation_scale=12, color=col, lw=1.3, zorder=2)
    ax.add_patch(a)
    lx, ly = x + 1.15 * np.cos(t) * 1.05, y + 1.15 * np.sin(t) * 1.05
    ax.text(lx, ly, lab, ha="center", va="center", fontsize=fs, color=col, bbox=dict(fc="white", ec="none", pad=0.4), zorder=6)


def termina_per_a():
    """Fig. 12.2.2 del libro (tre stati) e la versione a due stati del docente."""
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.3), gridspec_kw={"width_ratios": [1.45, 1]})
    ax = axs[0]; ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.4, 7.0); ax.set_ylim(-1.9, 1.6)
    s0, s1, s2 = (0, 0), (3, 0), (6, 0)
    stato(ax, *s0, "σ₀", iniziale=(1, 0)); stato(ax, *s1, "σ₁", accetta=True); stato(ax, *s2, "σ₂", accetta=True)
    arco(ax, s0, s1, "a", rad=-0.3, off=(0, 0.05)); arco(ax, s1, s0, "b", rad=-0.3, off=(0, -0.05))
    arco(ax, s1, s2, "a", off=(0, 0.25)); arco(ax, s2, s0, "b", rad=-0.45, off=(0, -0.1))
    cappio(ax, *s0, "b", "su"); cappio(ax, *s2, "a", "su")
    ax.set_title("(a) Figura 12.2.2 del libro", fontsize=11)
    ax = axs[1]; ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.4, 4.2); ax.set_ylim(-1.9, 1.6)
    q0, q1 = (0, 0), (3, 0)
    stato(ax, *q0, "σ₀", iniziale=(1, 0)); stato(ax, *q1, "σ₁", accetta=True)
    arco(ax, q0, q1, "a", rad=-0.3, off=(0, 0.05)); arco(ax, q1, q0, "b", rad=-0.3, off=(0, -0.05))
    cappio(ax, *q0, "b", "su"); cappio(ax, *q1, "a", "su")
    ax.set_title("(b) la versione a due stati", fontsize=11)
    return _salva(fig, "fond/automa_termina_a")


def figura_12_2_3():
    fig, ax = vuoto(5.2, 4.2, (-1.6, 5.2), (-3.4, 1.9))
    s0, s1, s2 = (0, 0), (3.6, 0), (1.8, -2.6)
    stato(ax, *s0, "σ₀", iniziale=(1, 0)); stato(ax, *s1, "σ₁"); stato(ax, *s2, "σ₂", accetta=True)
    arco(ax, s0, s1, "a", off=(0, 0.25))
    arco(ax, s0, s2, "b", rad=0.18, off=(-0.15, 0)); arco(ax, s2, s0, "b", rad=0.18, off=(0.15, 0))
    arco(ax, s1, s2, "a", rad=0.18, off=(0.15, 0)); arco(ax, s2, s1, "a", rad=0.18, off=(-0.15, 0))
    cappio(ax, *s1, "b", "su")
    return _salva(fig, "fond/automa_12_2_3")


def nessuna_a():
    """Fig. 12.2.6 (due stati) e Fig. 12.2.8 (tre stati): automi equivalenti."""
    fig, axs = plt.subplots(1, 2, figsize=(11, 2.8), gridspec_kw={"width_ratios": [1, 1.5]})
    ax = axs[0]; ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.4, 4.2); ax.set_ylim(-1.0, 1.7)
    stato(ax, 0, 0, "NA", accetta=True, iniziale=(1, 0)); stato(ax, 3, 0, "A")
    arco(ax, (0, 0), (3, 0), "a", off=(0, 0.25)); cappio(ax, 0, 0, "b", "su"); cappio(ax, 3, 0, "a, b", "su")
    ax.set_title("(a) Figura 12.2.6", fontsize=11)
    ax = axs[1]; ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.4, 7.2); ax.set_ylim(-1.0, 1.7)
    stato(ax, 0, 0, "σ₀", accetta=True, iniziale=(1, 0)); stato(ax, 3, 0, "σ₁"); stato(ax, 6, 0, "σ₂")
    arco(ax, (0, 0), (3, 0), "a", off=(0, 0.25)); arco(ax, (3, 0), (6, 0), "a", off=(0, 0.25))
    cappio(ax, 0, 0, "b", "su"); cappio(ax, 3, 0, "b", "su"); cappio(ax, 6, 0, "a, b", "su")
    ax.set_title("(b) Figura 12.2.8", fontsize=11)
    return _salva(fig, "fond/automi_nessuna_a")


def dispari_a():
    fig, ax = vuoto(4.4, 2.4, (-1.4, 4.2), (-1.3, 1.6))
    stato(ax, 0, 0, "E", iniziale=(1, 0)); stato(ax, 3, 0, "O", accetta=True)
    arco(ax, (0, 0), (3, 0), "a", rad=-0.3, off=(0, 0.05)); arco(ax, (3, 0), (0, 0), "a", rad=-0.3, off=(0, -0.05))
    cappio(ax, 0, 0, "b", "su"); cappio(ax, 3, 0, "b", "su")
    return _salva(fig, "fond/automa_dispari_a")


def nfa_12_3_4():
    """Automa non deterministico della grammatica σ → bσ | aS, S → bS | b (stato aggiunto F)."""
    fig, ax = vuoto(6.4, 2.6, (-1.4, 7.2), (-1.3, 1.7))
    stato(ax, 0, 0, "σ", iniziale=(1, 0)); stato(ax, 3, 0, "S"); stato(ax, 6, 0, "F", accetta=True)
    arco(ax, (0, 0), (3, 0), "a", off=(0, 0.25)); arco(ax, (3, 0), (6, 0), "b", off=(0, 0.25))
    cappio(ax, 0, 0, "b", "su"); cappio(ax, 3, 0, "b", "su")
    return _salva(fig, "fond/nfa_grammatica_12_3_4")


if __name__ == "__main__":
    for fn in (termina_per_a, figura_12_2_3, nessuna_a, dispari_a, nfa_12_3_4):
        print(fn())
