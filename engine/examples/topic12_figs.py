"""
topic12_figs.py — LU Decomposition
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/12_lu_decomposition/figures")
os.makedirs(OUTDIR, exist_ok=True)

def _show_matrix(ax, M, title, L_mask=False, U_mask=False):
    ax.axis("off"); ax.set_title(title, fontsize=9, color=NEUTRAL, pad=4)
    r,c = M.shape
    for i in range(r):
        for j in range(c):
            if L_mask: color = GEO_BLUE if j<=i else NEUTRAL
            elif U_mask: color = ALG_RED if j>=i else NEUTRAL
            else: color = NEUTRAL
            val = M[i,j]
            ax.text(j*0.4+0.1, 0.85-i*0.4,
                    f"{val:.1f}" if val!=int(val) else f"{int(val)}",
                    fontsize=11, color=color, ha="center", va="center",
                    fontweight="bold" if color!=NEUTRAL else "normal")

def fig_lu_structure():
    A = np.array([[2.,1.,1.],[4.,3.,3.],[8.,7.,9.]])
    from scipy.linalg import lu
    P,L,U = lu(A)
    fig, axes = plt.subplots(1,3, figsize=(11,4))
    _show_matrix(axes[0], L, "Lower triangular $L$", L_mask=True)
    _show_matrix(axes[1], U, "Upper triangular $U$", U_mask=True)
    _show_matrix(axes[2], L@U, "Product $LU = PA$")
    plt.suptitle("LU Decomposition: $PA = LU$", fontsize=11, color=NEUTRAL,
                 fontweight="bold", y=1.04)
    plt.tight_layout()
    out = os.path.join(OUTDIR, "topic12_lu_structure.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic12] saved → {out}")

def fig_lu_solving():
    """Two-step solve Ly=b, Ux=y drawn as flowchart."""
    fig, ax = plt.subplots(figsize=(8,3))
    ax.axis("off")
    steps = [(0.5,"$Ax=b$","Original"),
             (2.5,"$LUx=b$","Factored"),
             (4.5,"$Ly=b$\n(Forward)","Step 1"),
             (6.5,"$Ux=y$\n(Back)","Step 2")]
    colors = [NEUTRAL, NEUTRAL, GEO_BLUE, ALG_RED]
    import matplotlib.patches as mpa
    for (x,eq,label),c in zip(steps,colors):
        ax.add_patch(mpa.FancyBboxPatch((x-0.8,0.2),1.6,0.6,
                     boxstyle="round,pad=0.1",facecolor=c,alpha=0.15,edgecolor=c))
        ax.text(x,0.5,eq,ha="center",va="center",fontsize=9,color=c,fontweight="bold")
        ax.text(x,0.15,label,ha="center",va="center",fontsize=7.5,color=NEUTRAL)
        if x<6.5:
            ax.annotate("",xy=(x+0.85,0.5),xytext=(x+0.8,0.5),
                        arrowprops=dict(arrowstyle="->",color=NEUTRAL,lw=1.5))
    out = os.path.join(OUTDIR, "topic12_lu_solve.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic12] saved → {out}")

if __name__ == "__main__":
    print("Generating Topic 12 figures...")
    fig_lu_structure(); fig_lu_solving()
    print("Topic 12 figures done.")
