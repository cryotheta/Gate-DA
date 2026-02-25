"""
topic11_figs.py — Diagonalization & the Spectral Theorem
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/11_diagonalization/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_diag_commutative():
    """Diagram: A = PDP^{-1} as change of basis → scale → change back."""
    fe = FigureEngine("Diagonalization Commutative Diagram", xlim=(0,8), ylim=(0,4))
    fe.ax.axis("off")
    
    # Boxes
    boxes = [(0.5,2,"Standard\nbasis"), (2.5,2,"Eigen-\nbasis"), 
             (4.5,2,"Eigen-\nbasis (scaled)"), (6.5,2,"Standard\nbasis")]
    import matplotlib.patches as mpa
    for x,y,label in boxes:
        fe.ax.add_patch(mpa.FancyBboxPatch((x-0.7,y-0.5),1.4,1,
                     boxstyle="round,pad=0.1",facecolor=GEO_BLUE,
                     edgecolor="white",alpha=0.85))
        fe.label([x,y], label, offset=(0,0), color="white", ha="center", va="center")
        
    # Arrows
    arrs = [(0.8,2,1.8,2,r"$P^{-1}$",0.5),(3.2,2,3.8,2,r"$D$",0.5),
            (5.2,2,5.8,2,r"$P$",0.5),(0.5,1.2,6.5,1.2,r"$A$",0.0)]
    for x1,y1,x2,y2,label,dy in arrs:
        fe.canvas.arrow([x1,y1], [x2,y2], color=ALG_RED, linewidth=1.8)
        fe.label([(x1+x2)/2, (y1+y2)/2 + 0.18 + dy], label, offset=(0,0), color=ALG_RED, ha="center")
        
    fe.label([4, 0.3], r"$A = P D P^{-1}$: Change basis $\to$ Scale by eigenvalues $\to$ Change back",
             offset=(0,0), color=NEUTRAL, ha="center")

    out = os.path.join(OUTDIR, "topic11_diag_diagram.pdf")
    fe.save(out)

def fig_spectral_symmetric():
    """Symmetric matrix: eigenvectors are orthogonal."""
    A = np.array([[2,1],[1,2]])
    eigvals, eigvecs = np.linalg.eigh(A)
    v1, v2 = eigvecs[:,0], eigvecs[:,1]
    fe = FigureEngine("Spectral Theorem: Orthogonal Eigenvectors",
                      xlim=(-2,2), ylim=(-2,2))
    fe.draw_grid(color="#EEEEEE")
    fe.draw_vector([0,0],v1,label=rf"$\mathbf{{v}}_1$, $\lambda={eigvals[0]:.1f}$",color=GEO_BLUE)
    fe.draw_vector([0,0],v2,label=rf"$\mathbf{{v}}_2$, $\lambda={eigvals[1]:.1f}$",color=ALG_RED)
    # Right angle mark
    fe.canvas._right_angle_mark(np.array([0,0]), v1, v2, size=0.1)
    fe.geo_text([0.5,-1.5], r"$\mathbf{v}_1\perp\mathbf{v}_2$ (always for symmetric $A$)",
                offset=(0,0))
    fe.save(os.path.join(OUTDIR, "topic11_spectral.pdf"))

if __name__ == "__main__":
    print("Generating Topic 11 figures...")
    fig_diag_commutative(); fig_spectral_symmetric()
    print("Topic 11 figures done.")
