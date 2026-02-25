"""
topic19_24_figs.py — Figures for Topics 19–24
(Positive Definite, Block Matrices, SVD ×2, Change of Basis, Capstone)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
from figengine import make_svd_figure
import numpy as np, matplotlib.pyplot as plt

BASE = os.path.join(os.path.dirname(__file__), "..","..","topics")

# ── Topic 19: Positive Definite ───────────────────────────────────────────
OUT19 = os.path.join(BASE, "19_positive_definite/figures"); os.makedirs(OUT19, exist_ok=True)

def topic19_pd_test():
    """Cholesky: PD matrix = R^T R where R upper triangular."""
    fig, ax = plt.subplots(figsize=(7,2.5)); ax.axis("off")
    for x,lbl,c in [(0.5,"$A$ (PD)",GEO_BLUE),(2.0,"$=$",NEUTRAL),(2.7,"$R^T$",ALG_RED),
                    (3.6,"$R$",ALG_RED),(4.4,"(Cholesky)",NEUTRAL)]:
        ax.text(x,0.5,lbl,ha="center",va="center",fontsize=13,color=c,fontweight="bold" if c!=NEUTRAL else "normal")
    ax.set_title("Cholesky Decomposition: $A = R^\\top R$ (iff A is positive definite)",
                 fontsize=10,color=NEUTRAL)
    out = os.path.join(OUT19,"topic19_cholesky.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close(); print(f"  [topic19] → {out}")

def topic19_ellipse():
    """PD matrix defines an ellipsoid ‖x‖_A² = 1."""
    A = np.array([[3,1],[1,2]])
    make_svd_figure(A, title=r"Unit ellipsoid of $A$ (PD): $\mathbf{x}^T A\mathbf{x}=1$",
                    xlim=(-3,3), ylim=(-3,3),
                    out=os.path.join(OUT19,"topic19_ellipse.pdf"))

# ── Topic 20: Block Matrices ──────────────────────────────────────────────
OUT20 = os.path.join(BASE, "20_block_matrices/figures"); os.makedirs(OUT20, exist_ok=True)

def topic20_block_visual():
    """Visual partition of a matrix into blocks."""
    fig, ax = plt.subplots(figsize=(5,4)); ax.axis("off")
    ax.set_xlim(0,4); ax.set_ylim(0,3.5)
    # draw 4x3 grid of cells
    for i in range(4):
        for j in range(3):
            color = GEO_BLUE if (i<2 and j<2) else (ALG_RED if (i<2 and j>=2) else
                    GATE_GREEN if (i>=2 and j<2) else HIGHLIGHT)
            ax.add_patch(plt.Rectangle((j,2.5-i),1,1,facecolor=color,alpha=0.25,
                          edgecolor="white",lw=2))
            ax.text(j+0.5,3.0-i,"$m_{%d%d}$"%(i+1,j+1),ha="center",va="center",
                    fontsize=10,color=color,fontweight="bold")
    # Block labels
    for x,y,lbl,c in [(1,3.3,"$A$",GEO_BLUE),(2.5,3.3,"$B$",ALG_RED),
                       (1,0.7,"$C$",GATE_GREEN),(2.5,0.7,"$D$",HIGHLIGHT)]:
        ax.text(x,y,lbl,ha="center",va="center",fontsize=14,color=c,fontweight="bold")
    ax.set_title("Block (Partition) Matrix structure",fontsize=10,color=NEUTRAL)
    out = os.path.join(OUT20,"topic20_block_visual.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close(); print(f"  [topic20] → {out}")

# ── Topic 21: SVD Theory ──────────────────────────────────────────────────
OUT21 = os.path.join(BASE, "21_svd_theory/figures"); os.makedirs(OUT21, exist_ok=True)

def topic21_svd_diagram():
    """A = U Σ V^T decomposition diagram."""
    fig, ax = plt.subplots(figsize=(9,2.5)); ax.axis("off")
    items=[("$A$","any $m\\times n$",NEUTRAL),("$=$","",NEUTRAL),
           ("$U$","orthogonal $m\\times m$",GEO_BLUE),
           ("$\\Sigma$","diagonal $m\\times n$",GATE_GREEN),
           ("$V^T$","orthogonal $n\\times n$",ALG_RED)]
    x=0.5
    for sym,desc,c in items:
        ax.text(x,0.7,sym,ha="center",va="center",fontsize=14,color=c,fontweight="bold")
        ax.text(x,0.25,desc,ha="center",va="center",fontsize=7.5,color=NEUTRAL)
        if sym!="$V^T$": x+=1.7
    ax.set_title("SVD: $A = U\\Sigma V^T$ — the universal factorisation",fontsize=10,color=NEUTRAL)
    out=os.path.join(OUT21,"topic21_svd_diagram.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close(); print(f"  [topic21] → {out}")

# ── Topic 22: SVD Geometry ────────────────────────────────────────────────
OUT22 = os.path.join(BASE, "22_svd_geometry/figures"); os.makedirs(OUT22, exist_ok=True)

def topic22_svd_ellipse():
    A = np.array([[2,0.5],[0.3,1.5]])
    make_svd_figure(A, title="SVD: unit circle maps to ellipse under $A$",
                    xlim=(-3,3), ylim=(-3,3),
                    out=os.path.join(OUT22,"topic22_svd_ellipse.pdf"))

def topic22_low_rank_approx():
    """Show rank-1 approximation vs original."""
    np.random.seed(42); A = np.random.randn(5,5)
    U,S,Vt = np.linalg.svd(A)
    A1 = S[0]*np.outer(U[:,0],Vt[0])
    fig,axes = plt.subplots(1,2,figsize=(8,3.5))
    for ax,M,title,vmax in [(axes[0],A,"Original $A$",None),(axes[1],A1,"Rank-1 approx $\\sigma_1 u_1 v_1^T$",None)]:
        im=ax.imshow(M,cmap="RdBu",vmin=-2,vmax=2)
        ax.set_title(title,fontsize=9); ax.set_xticks([]); ax.set_yticks([])
        plt.colorbar(im,ax=ax,shrink=0.8)
    plt.suptitle("Low-rank Approximation via SVD",fontsize=10,color=NEUTRAL,fontweight="bold",y=1.04)
    plt.tight_layout()
    out=os.path.join(OUT22,"topic22_low_rank.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close(); print(f"  [topic22] → {out}")

# ── Topic 23: Change of Basis ─────────────────────────────────────────────
OUT23 = os.path.join(BASE, "23_change_of_basis/figures"); os.makedirs(OUT23, exist_ok=True)

def topic23_change_basis():
    """Same vector, two coordinate systems."""
    b1, b2 = np.array([1.5,0.5]), np.array([0.3,1.2])
    v_std = np.array([2.0,1.5])
    P = np.column_stack([b1,b2])
    v_basis = np.linalg.solve(P, v_std)
    fe = FigureEngine("Same vector, different coordinates", xlim=(-0.5,3.5), ylim=(-0.5,3))
    fe.draw_grid(color="#EEEEEE")
    fe.draw_vector([0,0],b1,label=r"$\mathbf{b}_1$",color=GEO_BLUE)
    fe.draw_vector([0,0],b2,label=r"$\mathbf{b}_2$",color=ALG_RED)
    fe.draw_vector([0,0],v_std,label=r"$\mathbf{v}$",color=HIGHLIGHT)
    fe.geo_text([2.5,2.0],
                rf"$\mathbf{{v}}=[{v_std[0]},{v_std[1]}]^T$ in std\newline"
                rf"$=[{v_basis[0]:.2f},{v_basis[1]:.2f}]^T$ in $\mathcal{{B}}$",
                offset=(0,0))
    fe.save(os.path.join(OUT23,"topic23_change_basis.pdf"))

# ── Topic 24: Capstone ─────────────────────────────────────────────────────
OUT24 = os.path.join(BASE, "24_capstone/figures"); os.makedirs(OUT24, exist_ok=True)

def topic24_concept_map():
    """Concept map connecting all major topics."""
    fig, ax = plt.subplots(figsize=(10,7)); ax.axis("off")
    ax.set_xlim(0,10); ax.set_ylim(0,7)
    nodes = {
        "Vector\nSpaces":  (5,6.2, GEO_BLUE),
        "Subspaces\nBasis":(2.5,4.8, GEO_BLUE),
        "Lin.\nIndep.":    (7.5,4.8, GEO_BLUE),
        "Lin. Maps\n(Matrices)":(5,3.5, ALG_RED),
        "Rank\nNullity":   (1.5,2, GATE_GREEN),
        "Determinant":     (3.5,2, GATE_GREEN),
        "Eigenvalues":     (6.5,2, GATE_GREEN),
        "SVD":             (8.8,2, HIGHLIGHT),
        "Inner\nProduct":  (5,0.8, ALG_RED),
        "Projections":     (2.5,0.8, GEO_BLUE),
        "Quadratic\nForms":(7.5,0.8, ALG_RED),
    }
    edges = [("Vector\nSpaces","Subspaces\nBasis"),("Vector\nSpaces","Lin.\nIndep."),
             ("Subspaces\nBasis","Lin. Maps\n(Matrices)"),("Lin.\nIndep.","Lin. Maps\n(Matrices)"),
             ("Lin. Maps\n(Matrices)","Rank\nNullity"),("Lin. Maps\n(Matrices)","Determinant"),
             ("Lin. Maps\n(Matrices)","Eigenvalues"),("Eigenvalues","SVD"),
             ("Inner\nProduct","Projections"),("Inner\nProduct","Quadratic\nForms"),
             ("Lin. Maps\n(Matrices)","Inner\nProduct")]
    for n1,n2 in edges:
        x1,y1,_ = nodes[n1]; x2,y2,_ = nodes[n2]
        ax.annotate("",xy=(x2,y2+0.25),xytext=(x1,y1-0.25),
                    arrowprops=dict(arrowstyle="->",color=NEUTRAL,lw=1.2,alpha=0.5))
    import matplotlib.patches as mpa
    for name,(x,y,c) in nodes.items():
        ax.add_patch(mpa.FancyBboxPatch((x-0.8,y-0.35),1.6,0.7,
                      boxstyle="round,pad=0.07",facecolor=c,alpha=0.18,edgecolor=c))
        ax.text(x,y,name,ha="center",va="center",fontsize=7.5,color=c,fontweight="bold")
    ax.set_title("Linear Algebra — Concept Map (Capstone)",fontsize=12,color=NEUTRAL,fontweight="bold")
    out=os.path.join(OUT24,"topic24_concept_map.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close(); print(f"  [topic24] → {out}")

if __name__ == "__main__":
    print("Generating Topics 19–24 figures...")
    topic19_pd_test(); topic19_ellipse()
    topic20_block_visual()
    topic21_svd_diagram()
    topic22_svd_ellipse(); topic22_low_rank_approx()
    topic23_change_basis()
    topic24_concept_map()
    print("Topics 19–24 figures done.")
