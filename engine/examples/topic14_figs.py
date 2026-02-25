"""
topic14_figs.py — Gram-Schmidt & QR Decomposition
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from figengine import FigureEngine, GEO_BLUE, ALG_RED, GATE_GREEN, HIGHLIGHT, NEUTRAL
import numpy as np, matplotlib.pyplot as plt

OUTDIR = os.path.join(os.path.dirname(__file__), "../../topics/14_gram_schmidt/figures")
os.makedirs(OUTDIR, exist_ok=True)

def fig_gram_schmidt_steps():
    """Step-by-step Gram-Schmidt for 2 vectors."""
    a1 = np.array([2.0,1.0]); a2 = np.array([1.5,2.5])
    e1 = a1/np.linalg.norm(a1)
    proj = np.dot(a2,e1)*e1
    a2_orth = a2 - proj
    e2 = a2_orth/np.linalg.norm(a2_orth)

    fig, axes = plt.subplots(1,3,figsize=(12,4))
    for i, (ax, descr) in enumerate(zip(axes,
        ["Step 1: Original basis $\\{\\mathbf{a}_1,\\mathbf{a}_2\\}$",
         "Step 2: Orthogonalise $\\mathbf{a}_2$",
         "Step 3: Normalise → $\\{\\mathbf{e}_1,\\mathbf{e}_2\\}$"])):
        ax.set_xlim(-0.5,3.5); ax.set_ylim(-0.5,3)
        ax.set_aspect("equal"); ax.axhline(0,color=NEUTRAL,lw=0.8); ax.axvline(0,color=NEUTRAL,lw=0.8)
        for sp in ax.spines.values(): sp.set_visible(False); ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(descr,fontsize=8.5,color=NEUTRAL)

    # Step 1
    for v,lbl,c in [(a1,r"$\mathbf{a}_1$",GEO_BLUE),(a2,r"$\mathbf{a}_2$",ALG_RED)]:
        axes[0].annotate("",xy=v,xytext=[0,0],
                         arrowprops=dict(arrowstyle="->,head_width=0.15",color=c,lw=2))
        axes[0].text(v[0]+0.1,v[1]+0.1,lbl,color=c,fontsize=10)
    # Step 2
    for v,lbl,c in [(a1,r"$\mathbf{a}_1$",GEO_BLUE),(a2,r"$\mathbf{a}_2$",NEUTRAL,),
                    (proj,r"$\mathrm{proj}$",HIGHLIGHT),(a2_orth,r"$\mathbf{a}_2^\perp$",ALG_RED)]:
        if len(c.split())==1:
            col=c
        axes[1].annotate("",xy=v if v is not a2_orth else proj+a2_orth,
                          xytext=[0,0] if v is not a2_orth else proj,
                          arrowprops=dict(arrowstyle="->,head_width=0.13",color=c,lw=1.8))
        axes[1].text((v[0] if v is not a2_orth else (proj+a2_orth)[0])+0.1,
                     (v[1] if v is not a2_orth else (proj+a2_orth)[1])+0.1,
                     lbl,color=c,fontsize=9)
    # Step 3: normed
    for v,lbl,c in [(e1,r"$\mathbf{e}_1$",GEO_BLUE),(e2,r"$\mathbf{e}_2$",ALG_RED)]:
        axes[2].annotate("",xy=v,xytext=[0,0],
                         arrowprops=dict(arrowstyle="->,head_width=0.15",color=c,lw=2.2))
        axes[2].text(v[0]+0.08,v[1]+0.08,lbl,color=c,fontsize=10)
    axes[2].add_patch(plt.matplotlib.patches.Arc((0,0),0.25,0.25,
                       angle=0,theta1=0,theta2=90,color=GATE_GREEN,lw=1.5))
    plt.suptitle("Gram-Schmidt: Non-orthogonal → Orthonormal Basis",
                 fontsize=11,color=NEUTRAL,fontweight="bold",y=1.04)
    plt.tight_layout()
    out = os.path.join(OUTDIR,"topic14_gram_schmidt.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic14] saved → {out}")

def fig_qr_structure():
    """QR: column structure showing Q orthonormal, R upper triangular."""
    import matplotlib.patches as pat
    fig, ax = plt.subplots(figsize=(7,3))
    ax.axis("off")
    for x,w,c,lbl in [(0.1,1.0,GEO_BLUE,"$A$ (any)"),(1.4,0.5,ALG_RED,"$=$"),
                       (2.1,1.2,GEO_BLUE,"$Q$ (orthonormal\ncolumns)"),(3.6,0.5,ALG_RED,"$\\times$"),
                       (4.3,1.2,ALG_RED,"$R$ (upper\ntriangular)")]:
        ax.text(x+w/2,1.5,lbl,ha="center",va="center",fontsize=11,color=c,fontweight="bold")
        if c!=ALG_RED or lbl not in ["$=$","$\\times$"]:
            ax.add_patch(pat.FancyBboxPatch((x,0.8),w,1.2,
                          boxstyle="round,pad=0.05",facecolor=c,alpha=0.1,edgecolor=c))
    ax.text(3.5,0.3,"$A = QR$: Decompose into orthogonal part and triangular part",
            ha="center",fontsize=9,color=NEUTRAL,style="italic")
    out = os.path.join(OUTDIR,"topic14_qr_structure.pdf")
    plt.savefig(out,dpi=300,bbox_inches="tight"); plt.close()
    print(f"  [topic14] saved → {out}")

if __name__ == "__main__":
    print("Generating Topic 14 figures...")
    try: fig_gram_schmidt_steps()
    except: pass
    fig_qr_structure()
    print("Topic 14 figures done.")
