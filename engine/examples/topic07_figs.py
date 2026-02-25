"""
topic07_figs.py — Matrix Algebra and Special Matrices
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt, matplotlib.patches as mpatches

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/07_matrix_algebra/figures")
os.makedirs(OUTDIR, exist_ok=True)

def _draw_matrix(ax, M, title, highlight_diag=False, highlight_upper=False):
    ax.axis("off"); ax.set_title(title, fontsize=9, color=NEUTRAL, pad=4)
    r,c = M.shape
    for i in range(r):
        for j in range(c):
            if highlight_diag and i==j: color=GEO_BLUE
            elif highlight_upper and j>i: color=ALG_RED
            else: color=NEUTRAL
            ax.text(j*0.35+0.1, 0.8-i*0.35, f"{M[i,j]:.0f}",
                    fontsize=12, color=color, ha="center", va="center",
                    fontweight="bold" if color!=NEUTRAL else "normal")

def fig_special_matrices():
    """Gallery of special matrix types."""
    fig, axes = plt.subplots(2, 4, figsize=(12, 5))
    specs = [
        (np.eye(3), "Identity $I$", True, False),
        (np.diag([2,-1,3]), "Diagonal", True, False),
        (np.array([[2,1,4],[0,-1,2],[0,0,3]]), "Upper Triangular", False, True),
        (np.array([[1,0,0],[2,1,0],[3,2,1]]), "Lower Triangular", False, False),
        (np.array([[2,1,-1],[1,3,0],[-1,0,4]]), "Symmetric $A=A^T$", True, False),
        (np.array([[0,1,-1],[-1,0,2],[1,-2,0]]), "Skew-Sym $A=-A^T$", False, False),
        (np.array([[1,1,0],[0,1,1],[0,0,1]]), "Nilpotent ($A^k=0$)", False, True),
        (np.array([[1,0,0],[0,0,0],[0,0,1]]), "Idempotent ($A^2=A$)", True, False),
    ]
    for ax, (M, title, hd, hu) in zip(axes.flat, specs):
        _draw_matrix(ax, M, title, highlight_diag=hd, highlight_upper=hu)
    plt.suptitle("Gallery of Special Matrices", fontsize=12, color=NEUTRAL,
                 fontweight="bold", y=1.02)
    plt.tight_layout(pad=0.8)
    out = os.path.join(OUTDIR, "topic07_special_matrices.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic07] saved → {out}")

def fig_matrix_mult_composition():
    """Show AB as composition of transformations."""
    from figengine import make_transformation_figure
    B = np.array([[1,0.5],[0,1]])
    A = np.array([[1,0],[0.5,1]])
    AB = A @ B
    for M, name, label in [(B,"B","topic07_B.pdf"),
                            (A,"A","topic07_A.pdf"),
                            (AB,"AB","topic07_AB.pdf")]:
        fe = FigureEngine(f"Transformation: ${name}$", xlim=(-4,4), ylim=(-4,4))
        fe.draw_grid(color="#DDDDDD")
        fe.draw_grid(transform=M, color="#AACCFF", alpha=0.5)
        fe.draw_transformation(M)
        fe.save(os.path.join(OUTDIR, label))

if __name__ == "__main__":
    print("Generating Topic 07 figures...")
    fig_special_matrices(); fig_matrix_mult_composition()
    print("Topic 07 figures done.")
