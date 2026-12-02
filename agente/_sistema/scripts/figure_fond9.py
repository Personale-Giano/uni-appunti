"""Figure dei capitoli 53-59 di Fondamenti (circuiti combinatori e algebre di Boole, L25-L27 del 26, 27, 30 nov 2026):
composizione di circuiti (libro, Fig. 11.1.7), circuito con un ciclo (Esercizi 11.1.7-9), XOR con 5 e con 4 porte
(libro, Fig. 11.4.1 e 11.5.6). PNG in _sistema/figure/fond/.  Uso: python figure_fond9.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure_math import BLU, ROSSO, VERDE, ARANCIO, GRIGIO, plt, Circle, Rectangle, _salva
from figure_info import _gate, vuoto

W = "#333"


def filo(ax, punti, col=W, lw=1.4):
    xs = [p[0] for p in punti]; ys = [p[1] for p in punti]
    ax.plot(xs, ys, color=col, lw=lw, zorder=2, solid_capstyle="round")


def nodo(ax, x, y):
    ax.add_patch(Circle((x, y), 0.07, fc=W, ec=W, zorder=5))


def zona(ax, x, y, w, h, col, nome):
    ax.add_patch(Rectangle((x, y), w, h, fc=col, ec=col, alpha=0.10, lw=1.2, zorder=0))
    ax.add_patch(Rectangle((x, y), w, h, fill=False, ec=col, lw=1.2, ls="--", zorder=0))
    ax.text(x + 0.12, y + h - 0.12, nome, color=col, fontsize=12, fontweight="bold", ha="left", va="top")


def composizione():
    """C = composizione di C1 = ¬(x1∧x2), C2 = ¬x3∨x4 dentro C3 = ¬((x5∧x6)∨x5)."""
    fig, ax = vuoto(9.6, 4.9, (-0.9, 13.6), (0.7, 7.0))
    zona(ax, 0.6, 4.55, 4.5, 1.9, ROSSO, "C1")
    zona(ax, 0.6, 1.5, 4.9, 2.1, VERDE, "C2")
    zona(ax, 5.6, 3.55, 6.9, 2.9, BLU, "C3")
    # C1
    ax.text(-0.2, 5.75, "x₁", fontsize=12, ha="right", va="center"); filo(ax, [(-0.1, 5.75), (1.05, 5.75)])
    ax.text(-0.2, 5.25, "x₂", fontsize=12, ha="right", va="center"); filo(ax, [(-0.1, 5.25), (1.05, 5.25)])
    _gate(ax, 1.5, 5.0, "AND"); filo(ax, [(3.05, 5.5), (2.85, 5.5)])
    _gate(ax, 3.3, 5.0, "NOT")
    ax.text(5.2, 5.95, "y₁ → x₅", fontsize=10, color=ROSSO, ha="center")
    # C2
    ax.text(-0.2, 3.0, "x₃", fontsize=12, ha="right", va="center"); filo(ax, [(-0.1, 3.0), (1.05, 3.0)])
    ax.text(-0.2, 2.0, "x₄", fontsize=12, ha="right", va="center"); filo(ax, [(-0.1, 2.0), (3.15, 2.0)])
    _gate(ax, 1.5, 2.5, "NOT"); filo(ax, [(3.01, 3.0), (3.1, 3.0), (3.1, 2.5), (3.15, 2.5)])
    _gate(ax, 3.6, 1.75, "OR")
    ax.text(5.2, 1.85, "y₂ → x₆", fontsize=10, color=VERDE, ha="left")
    # C3: fan out su x5
    filo(ax, [(4.81, 5.5), (6.15, 5.5)]); nodo(ax, 5.9, 5.5)
    filo(ax, [(5.9, 5.5), (5.9, 4.75), (6.15, 4.75)])
    filo(ax, [(5.15, 2.25), (6.05, 2.25), (6.05, 4.25), (6.15, 4.25)])
    _gate(ax, 6.6, 4.0, "AND")
    filo(ax, [(6.15, 5.5), (7.95, 5.5), (7.95, 5.0), (8.15, 5.0)])
    _gate(ax, 8.6, 4.25, "OR")
    _gate(ax, 10.6, 4.25, "NOT")
    ax.text(12.25, 4.75, "y₃", fontsize=12, ha="left", va="center")
    ax.text(6.4, 6.65, "fan out: x₅ usato due volte", fontsize=9, color=GRIGIO, ha="center")
    ax.text(6.4, 1.0, "C = ¬((¬(x₁∧x₂) ∧ (¬x₃∨x₄)) ∨ ¬(x₁∧x₂))", fontsize=11, ha="center", color=BLU)
    return _salva(fig, "fond/composizione_circuiti")


def ciclo():
    """y = ¬(x ∧ y): la porta AND riceve la propria uscita negata (Esercizi 11.1.7-9 del libro)."""
    fig, ax = vuoto(5.2, 2.4, (-0.8, 6.6), (-1.0, 1.6))
    ax.text(-0.3, 0.75, "x", fontsize=13, ha="right", va="center"); filo(ax, [(-0.2, 0.75), (1.05, 0.75)])
    _gate(ax, 1.5, 0.0, "AND"); filo(ax, [(3.05, 0.5), (2.85, 0.5)])
    _gate(ax, 3.3, 0.0, "NOT")
    filo(ax, [(4.81, 0.5), (5.6, 0.5)]); nodo(ax, 5.2, 0.5)
    ax.text(5.75, 0.5, "y", fontsize=13, ha="left", va="center")
    filo(ax, [(5.2, 0.5), (5.2, -0.6), (0.7, -0.6), (0.7, 0.25), (1.05, 0.25)], col=ROSSO)
    ax.text(2.9, -0.88, "ciclo: l'uscita torna in ingresso", fontsize=9, color=ROSSO, ha="center")
    return _salva(fig, "fond/circuito_ciclo")


def xor_due():
    """XOR in forma normale disgiuntiva (5 porte) e come (x ∨ y) ∧ ¬(x ∧ y) (4 porte)."""
    fig, axs = plt.subplots(1, 2, figsize=(10.2, 3.4))
    # sinistra: (x ∧ ¬y) ∨ (¬x ∧ y)
    ax = axs[0]; ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.9, 9.4); ax.set_ylim(-0.6, 4.4)
    ax.text(-0.3, 3.5, "x", fontsize=13, ha="right", va="center"); ax.text(-0.3, 0.5, "y", fontsize=13, ha="right", va="center")
    filo(ax, [(-0.2, 3.5), (0.8, 3.5)]); filo(ax, [(-0.2, 0.5), (0.8, 0.5)])
    nodo(ax, 0.4, 3.5); nodo(ax, 0.4, 0.5)
    _gate(ax, 1.25, 3.0, "NOT")      # ¬x, uscita a (2.76, 3.5)
    _gate(ax, 1.25, 0.0, "NOT")      # ¬y, uscita a (2.76, 0.5)
    # AND alto: x e ¬y ; AND basso: ¬x e y
    _gate(ax, 4.0, 2.5, "AND")       # ingressi 2.75 e 3.25
    _gate(ax, 4.0, 0.75, "AND")      # ingressi 1.0 e 1.5
    filo(ax, [(0.4, 3.5), (0.4, 4.1), (3.3, 4.1), (3.3, 3.25), (3.55, 3.25)])            # x -> AND alto
    filo(ax, [(2.76, 0.5), (3.1, 0.5), (3.1, 2.75), (3.55, 2.75)])                       # ¬y -> AND alto
    filo(ax, [(2.76, 3.5), (2.95, 3.5), (2.95, 1.5), (3.55, 1.5)])                       # ¬x -> AND basso
    filo(ax, [(0.4, 0.5), (0.4, -0.2), (3.4, -0.2), (3.4, 1.0), (3.55, 1.0)])            # y -> AND basso
    _gate(ax, 6.3, 1.6, "OR")        # ingressi 1.85 e 2.35
    filo(ax, [(5.55, 3.0), (5.7, 3.0), (5.7, 2.35), (5.85, 2.35)])
    filo(ax, [(5.55, 1.25), (5.7, 1.25), (5.7, 1.85), (5.85, 1.85)])
    ax.text(7.95, 2.1, "x ⊕ y", fontsize=12, ha="left", va="center")
    ax.set_title("(x ∧ ¬y) ∨ (¬x ∧ y): 5 porte", fontsize=11)
    # destra: (x ∨ y) ∧ ¬(x ∧ y)
    ax = axs[1]; ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.9, 9.4); ax.set_ylim(-0.6, 4.4)
    ax.text(-0.3, 3.25, "x", fontsize=13, ha="right", va="center"); ax.text(-0.3, 0.75, "y", fontsize=13, ha="right", va="center")
    _gate(ax, 1.9, 2.75, "OR")       # ingressi 3.0 e 3.5, uscita (3.45, 3.25)
    _gate(ax, 1.9, 0.25, "AND")      # ingressi 0.5 e 1.0, uscita (3.45, 0.75)
    filo(ax, [(-0.2, 3.25), (0.6, 3.25)]); nodo(ax, 0.6, 3.25)
    filo(ax, [(0.6, 3.25), (0.6, 3.5), (1.45, 3.5)]); filo(ax, [(0.6, 3.25), (0.6, 1.0), (1.45, 1.0)])
    filo(ax, [(-0.2, 0.75), (1.0, 0.75)]); nodo(ax, 1.0, 0.75)
    filo(ax, [(1.0, 0.75), (1.0, 0.5), (1.45, 0.5)]); filo(ax, [(1.0, 0.75), (1.0, 3.0), (1.45, 3.0)])
    _gate(ax, 3.9, 0.25, "NOT")      # uscita (5.41, 0.75)
    _gate(ax, 6.3, 1.75, "AND")      # ingressi 2.0 e 2.5
    filo(ax, [(3.45, 3.25), (5.6, 3.25), (5.6, 2.5), (5.85, 2.5)])
    filo(ax, [(5.41, 0.75), (5.6, 0.75), (5.6, 2.0), (5.85, 2.0)])
    ax.text(7.95, 2.25, "x ⊕ y", fontsize=12, ha="left", va="center")
    ax.set_title("(x ∨ y) ∧ ¬(x ∧ y): 4 porte", fontsize=11)
    fig.subplots_adjust(wspace=0.08)
    return _salva(fig, "fond/xor_cinque_quattro")


if __name__ == "__main__":
    for f in (composizione, ciclo, xor_due):
        print(f())
