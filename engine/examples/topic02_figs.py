"""
topic02_figs.py — Subspaces, Span, and Basis
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL, make_two_vectors_figure
import numpy as np

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/02_subspaces/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_subspace_line():
    """A 1D subspace (line through origin) in R2."""
    fe = FigureEngine("Subspace: line through origin", xlim=(-4,4), ylim=(-4,4))
    fe.draw_grid()
    fe.canvas.draw_subspace_1d([2,1], color=GEO_BLUE, label=r"$W = \mathrm{Span}\{\mathbf{v}\}$")
    fe.draw_vector([0,0],[2,1], label=r"$\mathbf{v}$", color=GEO_BLUE)
    fe.draw_vector([0,0],[4,2], label=r"$2\mathbf{v}$", color=ALG_RED)
    fe.geo_text([1.2,-1.8], r"$W$ is closed under $+$ and $\cdot$")
    fe.save(os.path.join(OUTDIR, "topic02_subspace_line.pdf"))

def fig_subspace_plane():
    """A 2D subspace (plane through origin) in R3."""
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d import Axes3D
    fe = FigureEngine("Subspace: plane through origin in R³", dim=3, figsize=(5,5))
    fe.canvas.draw_plane([1,1,1], d=0, color=GEO_BLUE, alpha=0.25, label=r"$W$: plane $x+y+z=0$")
    fe.draw_vector([0,0,0],[1,-1,0], label=r"$\mathbf{v}_1$", color=GEO_BLUE)
    fe.draw_vector([0,0,0],[1,0,-1], label=r"$\mathbf{v}_2$", color=ALG_RED)
    fe.save(os.path.join(OUTDIR, "topic02_subspace_plane.pdf"))

def fig_span():
    """Span of 1 and 2 vectors."""
    make_two_vectors_figure([2,1],[1,2],
                             labels=[r"$\mathbf{v}_1$", r"$\mathbf{v}_2$"],
                             title=r"$\mathrm{Span}\{\mathbf{v}_1,\mathbf{v}_2\}=\mathbb{R}^2$",
                             xlim=(-1,4), ylim=(-1,4),
                             out=os.path.join(OUTDIR, "topic02_span_2d.pdf"))

def fig_basis():
    """Standard basis vs custom basis."""
    # Standard basis
    fe_std = FigureEngine("Standard basis of $\\mathbb{R}^2$", xlim=(-0.5, 3.5), ylim=(-0.5, 3))
    fe_std.draw_vector([0,0], [1,0], label=r"$\mathbf{e}_1$", color=GEO_BLUE)
    fe_std.draw_vector([0,0], [0,1], label=r"$\mathbf{e}_2$", color=ALG_RED)
    out_std = os.path.join(OUTDIR, "topic02_basis_std.pdf")
    fe_std.save(out_std)
    
    # Custom basis
    fe_cust = FigureEngine("Custom basis of $\\mathbb{R}^2$", xlim=(-0.5, 3.5), ylim=(-0.5, 3))
    fe_cust.draw_vector([0,0], [2,1], label=r"$\mathbf{b}_1$", color=GEO_BLUE)
    fe_cust.draw_vector([0,0], [0.5,2], label=r"$\mathbf{b}_2$", color=ALG_RED)
    out_cust = os.path.join(OUTDIR, "topic02_basis_custom.pdf")
    fe_cust.save(out_cust)

if __name__ == "__main__":
    print("Generating Topic 02 figures...")
    fig_subspace_line(); fig_subspace_plane(); fig_span(); fig_basis()
    print("Topic 02 figures done.")
