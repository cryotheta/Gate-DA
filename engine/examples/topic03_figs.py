"""
topic03_figs.py — Linear Independence and Coordinates
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/03_linear_independence/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_dependent():
    """Show linearly dependent vectors — one in span of others."""
    fe = FigureEngine("Linearly Dependent Vectors", xlim=(-1,5), ylim=(-1,4))
    fe.draw_grid()
    fe.canvas.draw_subspace_1d([2,1], color=GEO_BLUE, alpha=0.4)
    fe.draw_vector([0,0],[2,1], label=r"$\mathbf{v}_1$", color=GEO_BLUE)
    fe.draw_vector([0,0],[4,2], label=r"$\mathbf{v}_2 = 2\mathbf{v}_1$", color=ALG_RED)
    fe.geo_text([2.5,-0.7], "Both on same line → dependent!", offset=(0,0))
    fe.save(os.path.join(OUTDIR, "topic03_dependent.pdf"))

def fig_independent():
    """Show linearly independent vectors spanning R2."""
    fe = FigureEngine("Linearly Independent Vectors", xlim=(-1,4), ylim=(-1,4))
    fe.draw_grid()
    fe.draw_span([[2,1],[1,2]], color=GEO_BLUE, alpha=0.10)
    fe.draw_vector([0,0],[2,1], label=r"$\mathbf{v}_1$", color=GEO_BLUE)
    fe.draw_vector([0,0],[1,2], label=r"$\mathbf{v}_2$", color=ALG_RED)
    fe.geo_text([2.0,2.0], r"Span all of $\mathbb{R}^2$", offset=(0,0))
    fe.save(os.path.join(OUTDIR, "topic03_independent.pdf"))

def fig_coordinates():
    """Show coordinates in a non-standard basis."""
    import matplotlib.pyplot as plt
    fe = FigureEngine(r"Coordinates in basis $\{\mathbf{b}_1,\mathbf{b}_2\}$",
                      xlim=(-0.5, 4.5), ylim=(-0.5, 4))
    fe.draw_grid(color="#EEEEEE")
    b1, b2 = np.array([1.5, 0.5]), np.array([0.5, 1.5])
    w = 2*b1 + b2   # target vector
    fe.draw_vector([0,0], b1, label=r"$\mathbf{b}_1$", color=GEO_BLUE)
    fe.draw_vector([0,0], b2, label=r"$\mathbf{b}_2$", color=ALG_RED)
    fe.draw_vector([0,0], w, label=r"$\mathbf{w}$", color=HIGHLIGHT)
    fe.draw_vector([0,0], 2*b1, color=GEO_BLUE, dashed=True, alpha=0.5)
    fe.draw_vector(2*b1, b2, color=ALG_RED, dashed=True, alpha=0.5)
    fe.label(w + np.array([0.1, 0.2]),
             r"$\mathbf{w} = 2\mathbf{b}_1 + \mathbf{b}_2$", color=HIGHLIGHT)
    fe.save(os.path.join(OUTDIR, "topic03_coordinates.pdf"))

if __name__ == "__main__":
    print("Generating Topic 03 figures...")
    fig_dependent(); fig_independent(); fig_coordinates()
    print("Topic 03 figures done.")
