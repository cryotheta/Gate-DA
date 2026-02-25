"""
topic13_figs.py — Inner Products, Norms & Orthogonality
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/13_inner_products/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_inner_product_geometry():
    u, v = np.array([3.0,1.0]), np.array([1.5,2.5])
    cos_theta = np.dot(u,v)/(np.linalg.norm(u)*np.linalg.norm(v))
    theta = np.arccos(cos_theta)
    fe = FigureEngine(r"Inner product: $\langle\mathbf{u},\mathbf{v}\rangle=\|\mathbf{u}\|\|\mathbf{v}\|\cos\theta$",
                      xlim=(-0.5,4.5), ylim=(-0.5,3.5))
    fe.draw_grid(color="#EEEEEE")
    fe.draw_vector([0,0], u, label=r"$\mathbf{u}$", color=GEO_BLUE)
    fe.draw_vector([0,0], v, label=r"$\mathbf{v}$", color=ALG_RED)
    # angle arc
    import matplotlib.patches as mpatches
    theta1 = np.degrees(np.arctan2(u[1],u[0]))
    theta2 = np.degrees(np.arctan2(v[1],v[0]))
    arc = plt.matplotlib.patches.Arc((0,0),0.8,0.8,
                                      angle=0,theta1=min(theta1,theta2),theta2=max(theta1,theta2),
                                      color=GATE_GREEN, lw=2)
    fe.ax.add_patch(arc)
    fe.label([0.5,0.3], r"$\theta$", color=GATE_GREEN)
    fe.alg_text([2.0,3.0], rf"$\langle\mathbf{{u}},\mathbf{{v}}\rangle={np.dot(u,v):.1f}$")
    fe.save(os.path.join(OUTDIR, "topic13_inner_product.pdf"))

def fig_orthogonality():
    """Two orthogonal vectors with right angle mark."""
    fe = FigureEngine(r"Orthogonality: $\langle\mathbf{u},\mathbf{v}\rangle=0$",
                      xlim=(-0.5,4), ylim=(-0.5,4))
    fe.draw_grid(color="#EEEEEE")
    u, v = np.array([3,0]), np.array([0,2])
    fe.draw_vector([0,0], u, label=r"$\mathbf{u}$", color=GEO_BLUE)
    fe.draw_vector([0,0], v, label=r"$\mathbf{v}$", color=ALG_RED)
    fe.canvas._right_angle_mark(np.array([0,0]), u, v, size=0.25)
    fe.alg_text([2,0.3], r"$\mathbf{u}\perp\mathbf{v}$: $\langle\mathbf{u},\mathbf{v}\rangle=0$")
    fe.save(os.path.join(OUTDIR, "topic13_orthogonality.pdf"))

def fig_norm_ball():
    """Unit balls in L1, L2, Linf."""
    fig, axes = plt.subplots(1,3,figsize=(10,3.5))
    theta = np.linspace(0,2*np.pi,200)
    for ax, (p, pts, lbl) in zip(axes, [
        (1, None, r"$\ell^1$ ball: $\|x\|_1\leq1$"),
        (2, None, r"$\ell^2$ ball: $\|x\|_2\leq1$"),
        (np.inf, None, r"$\ell^\infty$ ball: $\|x\|_\infty\leq1$")]):
        ax.set_xlim(-1.5,1.5); ax.set_ylim(-1.5,1.5); ax.set_aspect("equal")
        ax.axhline(0,color=NEUTRAL,lw=0.8); ax.axvline(0,color=NEUTRAL,lw=0.8)
        for sp in ax.spines.values(): sp.set_visible(False)
        if p==1:
            ax.fill([1,0,-1,0],[0,1,0,-1],color=GEO_BLUE,alpha=0.2)
            ax.plot([1,0,-1,0,1],[0,1,0,-1,0],color=GEO_BLUE,lw=2)
        elif p==2:
            ax.fill(np.cos(theta),np.sin(theta),color=ALG_RED,alpha=0.2)
            ax.plot(np.cos(theta),np.sin(theta),color=ALG_RED,lw=2)
        else:
            ax.fill([1,1,-1,-1],[1,-1,-1,1],color=GATE_GREEN,alpha=0.2)
            ax.plot([1,1,-1,-1,1],[1,-1,-1,1,1],color=GATE_GREEN,lw=2)
        ax.set_title(lbl, fontsize=9)
        ax.set_xticks([-1,0,1]); ax.set_yticks([-1,0,1])
    plt.suptitle("Unit Balls for Different Norms",fontsize=11,color=NEUTRAL,fontweight="bold",y=1.05)
    plt.tight_layout()
    out = os.path.join(OUTDIR,"topic13_norm_balls.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic13] saved → {out}")

if __name__ == "__main__":
    print("Generating Topic 13 figures...")
    fig_inner_product_geometry(); fig_orthogonality(); fig_norm_ball()
    print("Topic 13 figures done.")
