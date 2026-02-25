"""
topic06_figs.py — Systems of Linear Equations & Gaussian Elimination
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/06_gaussian_elimination/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_solution_types():
    """2 equations, 3 geometric solution types."""
    fig, axes = plt.subplots(1,3, figsize=(12,4))
    configs = [
        ("Unique Solution\n(lines intersect)", [[1,1],[1,-1]], [2,0]),
        ("No Solution\n(parallel lines)", [[1,1],[1,1]], [2,3]),
        ("Infinite Solutions\n(same line)", [[1,1],[2,2]], [2,4]),
    ]
    for ax, (title, A, b) in zip(axes, configs):
        ax.set_xlim(-2,4); ax.set_ylim(-2,4); ax.set_aspect("equal")
        ax.axhline(0,color=NEUTRAL,lw=0.8); ax.axvline(0,color=NEUTRAL,lw=0.8)
        for sp in ax.spines.values(): sp.set_visible(False)
        ax.set_title(title, fontsize=9)
        x = np.linspace(-2,4,100)
        for i,(row,bi) in enumerate(zip(A,b)):
            a1,a2 = row
            color = GEO_BLUE if i==0 else ALG_RED
            if abs(a2)>1e-10:
                y = (bi-a1*x)/a2
                ax.plot(x,y,color=color,lw=2)
            else:
                ax.axvline(bi/a1,color=color,lw=2)
        # mark intersection for unique
        if title.startswith("Unique"):
            try:
                sol = np.linalg.solve(np.array(A),np.array(b,float))
                ax.plot(*sol, 'o', color=HIGHLIGHT, ms=7, zorder=5)
                ax.text(sol[0]+0.1,sol[1]+0.15, f"({sol[0]:.0f},{sol[1]:.0f})",
                        color=HIGHLIGHT, fontsize=9)
            except: pass
    plt.suptitle("Three Solution Types for $A\\mathbf{x}=\\mathbf{b}$",
                 fontsize=11, color=NEUTRAL, y=1.04)
    plt.tight_layout()
    out = os.path.join(OUTDIR, "topic06_solution_types.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic06] saved → {out}")

def fig_row_reduction_steps():
    """Visualise successive row operations as pivoting."""
    fig, axes = plt.subplots(1,3, figsize=(12,4))
    A0 = np.array([[2.,1.,5.],[4.,4.,14.],[2.,3.,11.]])
    A1 = A0.copy(); A1[1] -= 2*A1[0]; A1[2] -= A1[0]   # elim col 1
    A2 = A1.copy(); A2[2] -= A2[1]                       # elim col 2

    titles = ["Original $[A|\\mathbf{b}]$",
              "After eliminating column 1",
              "After eliminating column 2 (REF)"]
    mats = [A0, A1, A2]
    for ax, title, M in zip(axes, titles, mats):
        ax.axis("off")
        ax.set_title(title, fontsize=9, color=NEUTRAL)
        rows, cols = M.shape
        for r in range(rows):
            for c in range(cols):
                color = GEO_BLUE if (r==c and abs(M[r,c])>1e-10) else \
                        ALG_RED  if r>c else NEUTRAL
                ax.text(c*0.3+0.05, 0.75-r*0.3, f"{M[r,c]:.0f}",
                        fontsize=14, color=color,
                        ha="center", va="center",
                        fontweight="bold" if r==c else "normal")
        # bracket
        for x,s in [(0.0,"["), (0.9+0.3*(cols-1),"]")]:
            ax.text(x,0.45,s,fontsize=28,color=NEUTRAL,va="center")
    plt.suptitle("Gaussian Elimination: Row Operations", fontsize=11, color=NEUTRAL, y=1.04)
    plt.tight_layout()
    out = os.path.join(OUTDIR, "topic06_row_reduction.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic06] saved → {out}")

if __name__ == "__main__":
    print("Generating Topic 06 figures...")
    fig_solution_types(); fig_row_reduction_steps()
    print("Topic 06 figures done.")
