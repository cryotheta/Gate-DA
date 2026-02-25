"""
topic04_figs.py — Linear Transformations: Geometric View
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL, make_transformation_figure
import numpy as np

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/04_linear_transformations_geo/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_shear():
    make_transformation_figure(np.array([[1,1],[0,1]]),
                                title="Shear transformation: $A=[[1,1],[0,1]]$",
                                xlim=(-4,4), ylim=(-4,4),
                                out=os.path.join(OUTDIR, "topic04_shear.pdf"))

def fig_rotation():
    theta = np.pi/4
    R = np.array([[np.cos(theta), -np.sin(theta)],[np.sin(theta), np.cos(theta)]])
    make_transformation_figure(R,
                                title=r"Rotation by $45°$",
                                xlim=(-2,2), ylim=(-2,2),
                                out=os.path.join(OUTDIR, "topic04_rotation.pdf"))

def fig_projection_onto_line():
    """Projection onto x-axis as a linear transformation."""
    P = np.array([[1,0],[0,0]])
    make_transformation_figure(P,
                                title="Projection onto x-axis (rank-1)",
                                xlim=(-3,3), ylim=(-3,3),
                                out=os.path.join(OUTDIR, "topic04_projection_xaxis.pdf"))

def fig_stretch():
    """Anisotropic stretch."""
    S = np.array([[2,0],[0,0.5]])
    make_transformation_figure(S,
                                title="Anisotropic stretch: sigma1=2, sigma2=0.5",
                                xlim=(-4,4), ylim=(-2,2),
                                out=os.path.join(OUTDIR, "topic04_stretch.pdf"))

def fig_collapse():
    """Rank-1 map: everything collapses to a line."""
    # outer product: maps every vector to its projection onto [1,1]
    A = np.array([[0.5,0.5],[0.5,0.5]])
    fe = FigureEngine("Rank-1 map: plane → line", xlim=(-3,3), ylim=(-3,3))
    fe.draw_grid(color="#DDDDDD")
    fe.draw_grid(transform=A, color="#AACCFF", alpha=0.5)
    fe.draw_transformation(A)
    fe.geo_text([1.5, -2.5], "Entire plane collapses onto one line!", offset=(0,0))
    fe.save(os.path.join(OUTDIR, "topic04_collapse.pdf"))

if __name__ == "__main__":
    print("Generating Topic 04 figures...")
    fig_shear(); fig_rotation(); fig_projection_onto_line()
    fig_stretch(); fig_collapse()
    print("Topic 04 figures done.")
