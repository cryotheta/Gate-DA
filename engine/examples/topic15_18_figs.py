"""
topic15_figs.py — Orthogonal and Unitary Matrices
topic16_figs.py — Projections & Projection Matrices
topic17_figs.py — Idempotent Matrices
topic18_figs.py — Quadratic Forms
"""
# This file generates figures for topics 15–18 in one script for efficiency.
# Each topic's figures are saved to its own figures/ directory.

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
from figengine import make_projection_figure
import numpy as np, matplotlib.pyplot as plt

BASE = os.path.join(os.path.dirname(__file__), "..","..","topics")

# ── Topic 15: Orthogonal Matrices ──────────────────────────────────────────
OUT15 = os.path.join(BASE, "15_orthogonal_matrices/figures"); os.makedirs(OUT15, exist_ok=True)

def topic15_rotation_preserves_norms():
    theta = np.pi/3
    Q = np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
    v = np.array([2.0,1.0]); Qv = Q@v
    fe = FigureEngine(r"$Q$ preserves norms and angles", xlim=(-1,3), ylim=(-1,3))
    fe.draw_grid(color="#EEEEEE")
    fe.draw_vector([0,0],v,label=r"$\mathbf{v}$",color=GEO_BLUE)
    fe.draw_vector([0,0],Qv,label=r"$Q\mathbf{v}$",color=ALG_RED)
    fe.alg_text([1.5,0.2],rf"$\|Q\mathbf{{v}}\|={np.linalg.norm(Qv):.2f}=\|\mathbf{{v}}\|$")
    fe.save(os.path.join(OUT15,"topic15_rotation.pdf"))

def topic15_columns_orthonormal():
    """Show the columns of Q form an orthonormal set."""
    import matplotlib.patches as mpa
    theta = np.pi/4
    Q = np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
    fe = FigureEngine(r"Columns of $Q$: orthonormal", xlim=(-1.5,1.5), ylim=(-1.5,1.5))
    fe.draw_grid(color="#EEEEEE")
    fe.draw_vector([0,0],Q[:,0],label=r"$\mathbf{q}_1$",color=GEO_BLUE)
    fe.draw_vector([0,0],Q[:,1],label=r"$\mathbf{q}_2$",color=ALG_RED)
    fe.canvas._right_angle_mark(np.array([0,0]),Q[:,0],Q[:,1],size=0.12)
    fe.geo_text([0.5,-1.3],r"$\|\mathbf{q}_i\|=1$, $\mathbf{q}_1\perp\mathbf{q}_2$",offset=(0,0))
    fe.save(os.path.join(OUT15,"topic15_columns.pdf"))

# ── Topic 16: Projection Matrices ─────────────────────────────────────────
OUT16 = os.path.join(BASE, "16_projections/figures"); os.makedirs(OUT16, exist_ok=True)

def topic16_projection():
    make_projection_figure([3,2],[3,0.5],
                            title=r"Projection onto $\mathrm{span}\{\mathbf{a}\}$",
                            xlim=(-0.5,4.5),ylim=(-0.5,3.5),
                            out=os.path.join(OUT16,"topic16_projection.pdf"))

def topic16_projection_matrix():
    """Show P^2 = P geometrically."""
    a = np.array([1.0,0.5])
    P = np.outer(a,a)/np.dot(a,a)
    v = np.array([1.5,2.0])
    Pv = P@v; PPv = P@Pv
    fe = FigureEngine(r"$P^2=P$: projecting twice = projecting once", xlim=(-0.5,3),ylim=(-0.5,3))
    fe.draw_grid(color="#EEEEEE")
    fe.canvas.draw_subspace_1d(a,color=GEO_BLUE,alpha=0.3)
    fe.draw_vector([0,0],v,label=r"$\mathbf{v}$",color=NEUTRAL)
    fe.draw_vector([0,0],Pv,label=r"$P\mathbf{v}$",color=GEO_BLUE)
    fe.draw_vector(Pv,PPv-Pv,label=r"$P^2\mathbf{v}=P\mathbf{v}$!",color=ALG_RED,dashed=True)
    fe.save(os.path.join(OUT16,"topic16_idempotent_geo.pdf"))

# ── Topic 17: Idempotent Matrices ─────────────────────────────────────────
OUT17 = os.path.join(BASE, "17_idempotent/figures"); os.makedirs(OUT17, exist_ok=True)

def topic17_idempotent_spectrum():
    """Eigenvalues of an idempotent matrix are 0 or 1."""
    fig, ax = plt.subplots(figsize=(6,2.5))
    ax.set_xlim(-0.5,2); ax.set_ylim(-0.8,0.8)
    ax.axhline(0,color=NEUTRAL,lw=1.5); ax.axis("off")
    ax.set_title(r"Eigenvalues of idempotent matrix: only 0 or 1", fontsize=10, color=NEUTRAL)
    for x,lbl,c in [(0,r"$\lambda=0$",ALG_RED),(1,r"$\lambda=1$",GEO_BLUE)]:
        ax.plot(x,0,'o',color=c,ms=12,zorder=5)
        ax.text(x,0.35,lbl,ha="center",color=c,fontsize=12,fontweight="bold")
        ax.text(x,-0.5,"(vectors in Null)" if x==0 else "(vectors in Col)",
                ha="center",color=NEUTRAL,fontsize=8)
    out = os.path.join(OUT17,"topic17_spectrum.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic17] saved → {out}")

# ── Topic 18: Quadratic Forms ─────────────────────────────────────────────
OUT18 = os.path.join(BASE, "18_quadratic_forms/figures"); os.makedirs(OUT18, exist_ok=True)

def topic18_level_curves():
    """Level curves of a positive definite vs indefinite quadratic form."""
    fig, axes = plt.subplots(1,2,figsize=(9,4))
    x = np.linspace(-2,2,300); y = np.linspace(-2,2,300)
    X,Y = np.meshgrid(x,y)
    for ax, (A, title, cmap) in zip(axes,[
        (np.array([[2,1],[1,2]]), "PD: $2x^2+2xy+2y^2$", "Blues"),
        (np.array([[2,0],[0,-1]]), "Indefinite: $2x^2-y^2$", "RdBu")]):
        Z = A[0,0]*X**2 + (A[0,1]+A[1,0])*X*Y + A[1,1]*Y**2
        cf = ax.contourf(X,Y,Z,levels=15,cmap=cmap,alpha=0.7)
        ax.contour(X,Y,Z,levels=15,colors='gray',linewidths=0.5,alpha=0.4)
        ax.axhline(0,color=NEUTRAL,lw=0.8); ax.axvline(0,color=NEUTRAL,lw=0.8)
        ax.set_title(title,fontsize=9); ax.set_aspect("equal")
        plt.colorbar(cf,ax=ax,shrink=0.8)
    plt.suptitle("Quadratic Forms — Level Curves",fontsize=11,color=NEUTRAL,
                 fontweight="bold",y=1.04)
    plt.tight_layout()
    out = os.path.join(OUT18,"topic18_level_curves.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic18] saved → {out}")

def topic18_ellipse_vs_saddle():
    """PD = ellipse contours; indefinite = saddle."""
    fig, axes = plt.subplots(1,2,figsize=(9,4))
    x = np.linspace(-2,2,200); y = np.linspace(-2,2,200)
    X,Y = np.meshgrid(x,y)
    for ax,(A,title) in zip(axes,[
        (np.array([[3,0],[0,1]]),"Pos. Def.: elliptic contours"),
        (np.array([[1,0],[0,-1]]),"Indefinite: saddle surface")]):
        Z = A[0,0]*X**2 + A[1,1]*Y**2
        ax.contourf(X,Y,Z,levels=15,cmap="coolwarm",alpha=0.6)
        ax.contour(X,Y,Z,levels=[0],colors=NEUTRAL,linewidths=1.5)
        ax.set_title(title,fontsize=9); ax.set_aspect("equal")
        ax.set_xticks([]); ax.set_yticks([])
    plt.suptitle("Quadratic Form Geometry",fontsize=11,color=NEUTRAL,fontweight="bold",y=1.04)
    plt.tight_layout()
    out = os.path.join(OUT18,"topic18_saddle.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic18] saved → {out}")

if __name__ == "__main__":
    print("Generating Topics 15–18 figures...")
    topic15_rotation_preserves_norms(); topic15_columns_orthonormal()
    topic16_projection(); topic16_projection_matrix()
    topic17_idempotent_spectrum()
    topic18_level_curves(); topic18_ellipse_vs_saddle()
    print("Topics 15–18 figures done.")
