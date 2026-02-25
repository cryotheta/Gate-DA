"""
topic09_figs.py — Rank, Nullity & the Fundamental Theorem
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/09_rank_nullity/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_four_subspaces():
    """The four fundamental subspaces of a matrix."""
    fig, axes = plt.subplots(1,2, figsize=(10,5))
    # Domain R^n: Null(A) + Row(A)
    ax = axes[0]; ax.set_xlim(-3,3); ax.set_ylim(-3,3); ax.set_aspect("equal")
    ax.axhline(0,color=NEUTRAL,lw=0.8); ax.axvline(0,color=NEUTRAL,lw=0.8)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(r"Domain $\mathbb{R}^n$ = $\mathrm{Null}(A)\ \perp\ \mathrm{Row}(A)$", fontsize=9)
    # Null space (y-axis, vertical)
    ax.fill_betweenx([-3,3], -3, 0, color=ALG_RED, alpha=0.08, label=r"$\mathrm{Null}(A)$")
    ax.axvline(0, color=ALG_RED, lw=2.5, alpha=0.6)
    ax.text(-1.5, 2.5, r"$\mathrm{Null}(A)$", color=ALG_RED, fontsize=10)
    # Row space (x-axis)
    ax.fill_betweenx([-0.15,0.15], 0, 3, color=GEO_BLUE, alpha=0.6)
    ax.annotate("",xy=[3,0],xytext=[0,0],
                arrowprops=dict(arrowstyle="->,head_width=0.15",color=GEO_BLUE,lw=2))
    ax.text(1.5, 0.3, r"$\mathrm{Row}(A)$", color=GEO_BLUE, fontsize=10)

    # Codomain R^m: Col(A) + Null(A^T)
    ax2 = axes[1]; ax2.set_xlim(-3,3); ax2.set_ylim(-3,3); ax2.set_aspect("equal")
    ax2.axhline(0,color=NEUTRAL,lw=0.8); ax2.axvline(0,color=NEUTRAL,lw=0.8)
    for sp in ax2.spines.values(): sp.set_visible(False)
    ax2.set_xticks([]); ax2.set_yticks([])
    ax2.set_title(r"Codomain $\mathbb{R}^m$ = $\mathrm{Col}(A)\ \perp\ \mathrm{Null}(A^T)$", fontsize=9)
    ax2.fill_betweenx([-3,3], 0, 3, color=GATE_GREEN, alpha=0.08)
    ax2.annotate("",xy=[3,1.5],xytext=[0,0],
                 arrowprops=dict(arrowstyle="->,head_width=0.15",color=GATE_GREEN,lw=2))
    ax2.text(1.5, 2.0, r"$\mathrm{Col}(A)$", color=GATE_GREEN, fontsize=10)
    ax2.fill_betweenx([-3,3], -3, 0, color=HIGHLIGHT, alpha=0.08)
    ax2.axvline(0, color=HIGHLIGHT, lw=2.5, alpha=0.6)
    ax2.text(-2.5, 2.5, r"$\mathrm{Null}(A^T)$", color=HIGHLIGHT, fontsize=10)

    plt.suptitle("The Four Fundamental Subspaces", fontsize=12, color=NEUTRAL,
                 fontweight="bold", y=1.02)
    plt.tight_layout()
    out = os.path.join(OUTDIR, "topic09_four_subspaces.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic09] saved → {out}")

def fig_rank_nullity():
    """Bar chart: rank + nullity = n."""
    fig, ax = plt.subplots(figsize=(6,3))
    ax.axis("off")
    n = 5; rank = 3; nullity = n - rank
    # Visual bar
    ax.barh([0],[rank], color=GEO_BLUE, height=0.4, label=f"rank = {rank}")
    ax.barh([0],[nullity], left=[rank], color=ALG_RED, height=0.4, label=f"nullity = {nullity}")
    ax.text(rank/2, 0, f"rank={rank}", ha="center", va="center", color="white",
            fontsize=13, fontweight="bold")
    ax.text(rank+nullity/2, 0, f"nullity={nullity}", ha="center", va="center",
            color="white", fontsize=13, fontweight="bold")
    ax.set_xlim(0, n+0.5); ax.set_ylim(-1,1)
    ax.text(n/2, -0.6, f"rank + nullity = n = {n}", ha="center",
            fontsize=12, color=NEUTRAL, style="italic")
    ax.set_title("Rank-Nullity Theorem: rank + nullity = n", fontsize=11, color=NEUTRAL)
    out = os.path.join(OUTDIR, "topic09_rank_nullity_bar.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic09] saved → {out}")

if __name__ == "__main__":
    print("Generating Topic 09 figures...")
    fig_four_subspaces(); fig_rank_nullity()
    print("Topic 09 figures done.")
