"""
topic08_figs.py — Determinants: Definition, Properties & Geometry
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt, matplotlib.patches as mpatches

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/08_determinants/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_det_area():
    """Determinant = signed area of parallelogram spanned by columns."""
    fig, axes = plt.subplots(1,3, figsize=(12,4))
    cases = [
        (np.array([[2,1],[1,2]]), "det > 0\n(CCW orientation)"),
        (np.array([[2,1],[-1,-2]]), "det < 0\n(CW / flipped orientation)"),
        (np.array([[2,1],[4,2]]), "det = 0\n(vectors collinear, area = 0)"),
    ]
    for ax, (A, title) in zip(axes, cases):
        d = np.linalg.det(A)
        u,v = A[:,0], A[:,1]
        ax.set_xlim(-3,4); ax.set_ylim(-3,4); ax.set_aspect("equal")
        ax.axhline(0,color=NEUTRAL,lw=0.8); ax.axvline(0,color=NEUTRAL,lw=0.8)
        for sp in ax.spines.values(): sp.set_visible(False)
        # parallelogram
        pts = np.array([[0,0],u,u+v,v,[0,0]])
        color = GEO_BLUE if d>0 else (ALG_RED if d<0 else NEUTRAL)
        ax.fill(pts[:-1,0], pts[:-1,1], color=color, alpha=0.2)
        ax.plot(pts[:,0], pts[:,1], color=color, lw=1.5)
        # vectors
        ax.annotate("",xy=u,xytext=[0,0],
                    arrowprops=dict(arrowstyle="->,head_width=0.18",color=GEO_BLUE,lw=2))
        ax.text(u[0]+0.1,u[1]+0.1,r"$\mathbf{a}_1$",color=GEO_BLUE,fontsize=11)
        ax.annotate("",xy=v,xytext=[0,0],
                    arrowprops=dict(arrowstyle="->,head_width=0.18",color=ALG_RED,lw=2))
        ax.text(v[0]+0.1,v[1]+0.1,r"$\mathbf{a}_2$",color=ALG_RED,fontsize=11)
        ax.set_title(f"{title}\ndet(A) = {d:.1f}", fontsize=9, color=NEUTRAL)
        ax.set_xticks([]); ax.set_yticks([])
    plt.suptitle("Determinant = Signed Area of Parallelogram", fontsize=11,
                 color=NEUTRAL, fontweight="bold", y=1.04)
    plt.tight_layout()
    out = os.path.join(OUTDIR, "topic08_det_area.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic08] saved → {out}")

def fig_det_volume():
    """3D: determinant = signed volume of parallelepiped."""
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fe = FigureEngine("det(A) = Signed Volume", dim=3, figsize=(5,5))
    A = np.array([[2,0,0],[0,1.5,0],[0,0,1]])
    a1,a2,a3 = A[:,0],A[:,1],A[:,2]
    verts = [[a1,a1+a2,a1+a2+a3,a1+a3],
             [np.zeros(3),a2,a2+a3,a3],
             [np.zeros(3),a1,a1+a3,a3],
             [np.zeros(3),a1,a1+a2,a2],
             [a1+a2,a1+a2+a3,a2+a3,a2],
             [a1+a3,a1+a2+a3,a2+a3,a3]]
    poly = Poly3DCollection(verts, alpha=0.15, facecolor=GEO_BLUE, edgecolor=NEUTRAL, lw=0.5)
    fe.ax.add_collection3d(poly)
    for v,lbl,c in [(a1,r"$\mathbf{a}_1$",GEO_BLUE),(a2,r"$\mathbf{a}_2$",ALG_RED),
                    (a3,r"$\mathbf{a}_3$",GATE_GREEN)]:
        fe.canvas.draw_vector([0,0,0],v,label=lbl,color=c)
    fe.ax.set_xlim(0,2.5); fe.ax.set_ylim(0,2.5); fe.ax.set_zlim(0,2.5)
    fe.save(os.path.join(OUTDIR, "topic08_det_volume.pdf"))

if __name__ == "__main__":
    print("Generating Topic 08 figures...")
    fig_det_area(); fig_det_volume()
    print("Topic 08 figures done.")
