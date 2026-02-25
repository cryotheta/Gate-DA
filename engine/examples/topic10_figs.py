"""
topic10_figs.py — Eigenvalues & Eigenvectors: Geometric View
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/10_eigenvalues/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_eigenvector_def():
    """Show a vector v and Av: Av is parallel to v (eigenvector)."""
    A = np.array([[3,1],[0,2]])
    eigvals, eigvecs = np.linalg.eig(A)
    v = eigvecs[:,0].real
    Av = A @ v
    lam = eigvals[0].real

    fe = FigureEngine(r"Eigenvalue: $A\mathbf{v}=\lambda\mathbf{v}$",
                      xlim=(-1,4), ylim=(-1,4))
    fe.draw_grid(color="#EEEEEE")
    fe.canvas.draw_subspace_1d(v, color=GEO_BLUE, alpha=0.3)
    fe.draw_vector([0,0], v, label=r"$\mathbf{v}$", color=GEO_BLUE)
    fe.draw_vector([0,0], Av, label=rf"$A\mathbf{{v}}={lam:.1f}\mathbf{{v}}$", color=ALG_RED)
    fe.geo_text([1.5,2.8], r"$A$ just \textit{scales} $\mathbf{v}$!", offset=(0,0))
    fe.save(os.path.join(OUTDIR, "topic10_eigenvector_def.pdf"))

def fig_eigenspaces():
    """Show both eigenspaces of a 2x2 matrix."""
    A = np.array([[3,1],[0,2]])
    fe = FigureEngine("Eigenspaces of A", xlim=(-4,4), ylim=(-4,4))
    fe.draw_grid(color="#EEEEEE")
    fe.draw_eigenspace(A, color=GATE_GREEN, label_fmt=r"$\lambda={:.0f}$")
    fe.save(os.path.join(OUTDIR, "topic10_eigenspaces.pdf"))

def fig_non_eigenvector():
    """A generic vector vs an eigenvector under the same A."""
    A = np.array([[3,1],[0,2]])
    v_eig = np.array([1,0])
    v_gen = np.array([1,1])
    fe = FigureEngine("Eigenvector vs. Generic Vector", xlim=(-1,5), ylim=(-1,5))
    fe.draw_grid(color="#EEEEEE")
    # Generic
    fe.draw_vector([0,0], v_gen, label=r"$\mathbf{u}$", color=NEUTRAL, dashed=True)
    fe.draw_vector([0,0], A@v_gen, label=r"$A\mathbf{u}$", color=HIGHLIGHT)
    # Eigenvector
    fe.draw_vector([0,0], v_eig, label=r"$\mathbf{v}$ (eigen)", color=GEO_BLUE)
    fe.draw_vector([0,0], A@v_eig, label=r"$A\mathbf{v}=3\mathbf{v}$", color=ALG_RED)
    fe.geo_text([2.5,4.2], r"$A\mathbf{u}$ changes direction; $A\mathbf{v}$ does not", offset=(0,0))
    fe.save(os.path.join(OUTDIR, "topic10_eig_vs_generic.pdf"))

if __name__ == "__main__":
    print("Generating Topic 10 figures...")
    fig_eigenvector_def(); fig_eigenspaces(); fig_non_eigenvector()
    print("Topic 10 figures done.")
