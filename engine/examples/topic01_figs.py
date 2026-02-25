"""
topic01_figs.py — Figure scripts for Topic 01: Vector Spaces
Saves all figures to topics/01_vector_spaces/figures/
Run from project root: python engine/examples/topic01_figs.py
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np

OUTDIR = os.path.join(os.path.dirname(__file__),
                      "../../topics/01_vector_spaces/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_arrows():
    """Vector addition (tip-to-tail) and scalar multiplication."""
    fig, (ax1, ax2) = __import__("matplotlib.pyplot", fromlist=["subplots"]).subplots(
        1, 2, figsize=(9, 4))
    import matplotlib.pyplot as plt

    for ax in (ax1, ax2):
        ax.set_xlim(-0.5, 4.5); ax.set_ylim(-0.5, 3.5)
        ax.set_aspect("equal"); ax.axhline(0, color=NEUTRAL, lw=1.2)
        ax.axvline(0, color=NEUTRAL, lw=1.2)
        for sp in ax.spines.values(): sp.set_visible(False)

    # Panel 1: tip-to-tail addition
    u = [2, 1]; v = [1, 2]
    ax1.annotate("", xy=[u[0],u[1]], xytext=[0,0],
                 arrowprops=dict(arrowstyle="->,head_width=0.18,head_length=0.18",
                                 color=GEO_BLUE, lw=2.0))
    ax1.text(u[0]+0.12, u[1]+0.12, r"$\mathbf{u}$", color=GEO_BLUE, fontsize=12)

    ax1.annotate("", xy=[u[0]+v[0], u[1]+v[1]], xytext=[u[0],u[1]],
                 arrowprops=dict(arrowstyle="->,head_width=0.18,head_length=0.18",
                                 color=ALG_RED, lw=2.0))
    ax1.text(u[0]+v[0]/2+0.15, u[1]+v[1]/2, r"$\mathbf{v}$", color=ALG_RED, fontsize=12)

    ax1.annotate("", xy=[u[0]+v[0], u[1]+v[1]], xytext=[0,0],
                 arrowprops=dict(arrowstyle="->,head_width=0.18,head_length=0.18",
                                 color=HIGHLIGHT, lw=2.2, linestyle="--"))
    ax1.text(1.3, 2.2, r"$\mathbf{u}+\mathbf{v}$", color=HIGHLIGHT, fontsize=12)
    ax1.set_title("Vector Addition (tip-to-tail)", fontsize=11, color=NEUTRAL)
    ax1.set_xticks([]); ax1.set_yticks([])

    # Panel 2: scalar multiplication
    v2 = [1.5, 1]
    for scale, color, lbl in [(1, GEO_BLUE, r"$\mathbf{v}$"),
                               (2, ALG_RED,  r"$2\mathbf{v}$"),
                               (-1, HIGHLIGHT, r"$-\mathbf{v}$")]:
        tip = [scale*v2[0], scale*v2[1]]
        ax2.annotate("", xy=tip, xytext=[0,0],
                     arrowprops=dict(arrowstyle="->,head_width=0.18,head_length=0.18",
                                     color=color, lw=2.0))
        ax2.text(tip[0]+0.12, tip[1]+0.1, lbl, color=color, fontsize=12)
    ax2.set_xlim(-2.5, 3.5); ax2.set_ylim(-1.5, 2.5)
    ax2.set_aspect("equal"); ax2.axhline(0, color=NEUTRAL, lw=1.2)
    ax2.axvline(0, color=NEUTRAL, lw=1.2)
    for sp in ax2.spines.values(): sp.set_visible(False)
    ax2.set_title("Scalar Multiplication (stretch/flip)", fontsize=11, color=NEUTRAL)
    ax2.set_xticks([]); ax2.set_yticks([])

    import matplotlib
    plt.tight_layout(pad=1.0)
    out = os.path.join(OUTDIR, "topic01_arrows.pdf")
    plt.savefig(out, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"  [topic01] saved → {out}")

def fig_axioms_grid():
    """Grid of 6 small panels showing each axiom geometrically."""
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(2, 3, figsize=(10, 6))
    titles = [
        r"A1: Commutativity $\mathbf{u}+\mathbf{v}=\mathbf{v}+\mathbf{u}$",
        r"A3: Zero vector $\mathbf{v}+\mathbf{0}=\mathbf{v}$",
        r"A4: Additive inverse $\mathbf{v}+(-\mathbf{v})=\mathbf{0}$",
        r"S1: Distribution $a(\mathbf{u}+\mathbf{v})=a\mathbf{u}+a\mathbf{v}$",
        r"S3: Compatibility $a(b\mathbf{v})=(ab)\mathbf{v}$",
        r"S4: Identity $1\cdot\mathbf{v}=\mathbf{v}$",
    ]
    demos = [
        ([2,1],[1,2]),   # commutativity
        ([2,1],[0,0]),   # zero
        ([2,1],[-2,-1]), # inverse
        ([1,0.5],[0.5,1.5]), # distrib
        ([1,0.5],[0,0]),  # compat
        ([1.5,1],[0,0]),  # identity
    ]
    for ax, title, (u, v) in zip(axes.flat, titles, demos):
        ax.set_xlim(-3, 4); ax.set_ylim(-2, 3)
        ax.set_aspect("equal")
        ax.axhline(0, color=NEUTRAL, lw=0.8); ax.axvline(0, color=NEUTRAL, lw=0.8)
        for sp in ax.spines.values(): sp.set_visible(False)
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(title, fontsize=7.5, color=NEUTRAL, pad=3)
        # draw u
        ax.annotate("", xy=u, xytext=[0,0],
                    arrowprops=dict(arrowstyle="->,head_width=0.14,head_length=0.14",
                                    color=GEO_BLUE, lw=1.8))
        if v != [0,0]:
            ax.annotate("", xy=[u[0]+v[0],u[1]+v[1]], xytext=[0,0],
                        arrowprops=dict(arrowstyle="->,head_width=0.14,head_length=0.14",
                                        color=ALG_RED, lw=1.8))
    plt.suptitle("Vector Space Axioms — Geometric View", fontsize=12,
                 color=NEUTRAL, fontweight="bold", y=1.01)
    plt.tight_layout(pad=0.8)
    out = os.path.join(OUTDIR, "topic01_axioms.pdf")
    plt.savefig(out, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"  [topic01] saved → {out}")

def fig_not_a_vs():
    """Show why the right half-plane fails to be a vector space."""
    fe = FigureEngine("Not a Vector Space: right half-plane",
                      xlim=(-3, 3), ylim=(-3, 3))
    import matplotlib.patches as patches
    import matplotlib.pyplot as plt
    # shade right half
    fe.ax.fill_betweenx([-3, 3], 0, 3, color=GEO_BLUE, alpha=0.10)
    fe.ax.axvline(0, color=GEO_BLUE, lw=1.5, alpha=0.6)
    # show vector v and -v
    fe.draw_vector([0,0], [1.5, 1.2], label=r"$\mathbf{v}\in V$", color=GEO_BLUE)
    fe.draw_vector([0,0], [-1.5,-1.2], label=r"$-\mathbf{v}\notin V$", color=ALG_RED)
    fe.label([0, -2.5], r"Axiom A4 fails! ($-\mathbf{v}$ leaves the space)",
             offset=(0, 0), color=ALG_RED, fontsize=10)
    fe.save(os.path.join(OUTDIR, "topic01_not_vs.pdf"))

if __name__ == "__main__":
    print("Generating Topic 01 figures...")
    fig_arrows()
    fig_axioms_grid()
    fig_not_a_vs()
    print("Topic 01 figures done.")
