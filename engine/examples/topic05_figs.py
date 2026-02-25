"""
topic05_figs.py — Matrix Representation of Linear Maps
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/05_matrix_representation/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_column_picture():
    """Ax = columns of A weighted by x."""
    fe = FigureEngine(r"Column picture: $A\mathbf{x} = x_1\mathbf{a}_1 + x_2\mathbf{a}_2$",
                      xlim=(-1,5), ylim=(-1,5))
    fe.draw_grid(color="#EEEEEE")
    a1, a2 = np.array([2,1]), np.array([1,3])
    x1, x2 = 1.5, 0.8
    Ax = x1*a1 + x2*a2
    fe.draw_vector([0,0], a1, label=r"$\mathbf{a}_1$", color=GEO_BLUE)
    fe.draw_vector([0,0], a2, label=r"$\mathbf{a}_2$", color=ALG_RED)
    fe.draw_vector([0,0], Ax, label=r"$A\mathbf{x}$", color=HIGHLIGHT)
    fe.draw_vector([0,0], x1*a1, color=GEO_BLUE, dashed=True, alpha=0.5)
    fe.draw_vector(x1*a1, x2*a2, color=ALG_RED, dashed=True, alpha=0.5)
    fe.save(os.path.join(OUTDIR, "topic05_column_picture.pdf"))

def fig_matrix_columns():
    """Matrix whose columns are the images of basis vectors."""
    fig, axes = plt.subplots(1,2, figsize=(9,4))
    A = np.array([[1.5,0.5],[0.5,1.5]])
    for i, (ax, title) in enumerate(zip(axes, ["Domain $\\mathbb{R}^2$",
                                                "Codomain $\\mathbb{R}^2$ (image)"])):
        ax.set_xlim(-0.5,2.5); ax.set_ylim(-0.5,2.5); ax.set_aspect("equal")
        ax.axhline(0,color=NEUTRAL,lw=1); ax.axvline(0,color=NEUTRAL,lw=1)
        for sp in ax.spines.values(): sp.set_visible(False)
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(title, fontsize=10)
    # domain: e1, e2
    e1,e2 = np.array([1,0]),np.array([0,1])
    for v,lbl,c in [(e1,r"$\mathbf{e}_1$",GEO_BLUE),(e2,r"$\mathbf{e}_2$",ALG_RED)]:
        axes[0].annotate("",xy=v,xytext=[0,0],
                         arrowprops=dict(arrowstyle="->,head_width=0.15",color=c,lw=2))
        axes[0].text(v[0]+0.08,v[1]+0.08,lbl,color=c,fontsize=11)
    # codomain: Ae1, Ae2
    for v,lbl,c in [(A@e1,r"$A\mathbf{e}_1$",GEO_BLUE),(A@e2,r"$A\mathbf{e}_2$",ALG_RED)]:
        axes[1].annotate("",xy=v,xytext=[0,0],
                         arrowprops=dict(arrowstyle="->,head_width=0.15",color=c,lw=2))
        axes[1].text(v[0]+0.08,v[1]+0.08,lbl,color=c,fontsize=11)
    plt.suptitle("Matrix $A$ is completely determined by where it sends the basis",
                 fontsize=10, color=NEUTRAL)
    plt.tight_layout()
    out = os.path.join(OUTDIR, "topic05_matrix_columns.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic05] saved → {out}")

if __name__ == "__main__":
    print("Generating Topic 05 figures...")
    fig_column_picture(); fig_matrix_columns()
    print("Topic 05 figures done.")
