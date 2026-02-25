"""
figengine.py — Figure Generation Engine for GATE DA Linear Algebra Curriculum
==============================================================================
Design philosophy:
  - Declarative API: describe *what* to draw, not matplotlib internals
  - Consistent visual language matching Beamer slides (colors, fonts, line widths)
  - LaTeX-ready output: PDF via pgf backend, or PNG at 300 dpi
  - Dual geometric+algebraic annotation support

Usage:
    from figengine import FigureEngine
    fig = FigureEngine(title="Column Space of A")
    fig.draw_grid()
    fig.draw_vector([0,0], [2,1], label=r"$\mathbf{a}_1$")
    fig.draw_vector([0,0], [1,3], label=r"$\mathbf{a}_2$")
    fig.draw_subspace([[2,1],[1,3]], color=GEO_BLUE, alpha=0.15)
    fig.save("figures/colspace.pdf")

Run as script to generate test figures:
    python figengine.py --test
"""

import sys
import os
import argparse
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.transforms as mtransforms
from matplotlib.patches import FancyArrowPatch, Arc, Ellipse, Polygon
from matplotlib.lines import Line2D
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.patheffects as pe

# ─── Style Constants ─────────────────────────────────────────────────────────
GEO_BLUE   = "#2E6EBF"   # geometric meaning
ALG_RED    = "#C0392B"   # algebraic form
GATE_GREEN = "#1A7A4A"   # GATE-specific callouts
HIGHLIGHT  = "#E67E22"   # highlight / emphasis
NEUTRAL    = "#555555"   # axes, grids, neutral elements
LIGHT_GRAY = "#CCCCCC"   # grid lines
BG_WHITE   = "#FFFFFF"

FONT_SIZE_LABEL  = 11
FONT_SIZE_TITLE  = 13
FONT_SIZE_TICK   = 9
LINE_AXIS        = 1.5
LINE_VECTOR      = 2.2
LINE_GRID        = 0.5
LINE_THIN        = 1.0
ARROWHEAD_SIZE   = 12
PAD_INCHES       = 0.08

# Use LaTeX-compatible font (Computer Modern via mathtext)
matplotlib.rcParams.update({
    "font.family":        "serif",
    "font.serif":         ["Computer Modern Roman", "DejaVu Serif"],
    "mathtext.fontset":   "cm",
    "axes.titlesize":     FONT_SIZE_TITLE,
    "axes.labelsize":     FONT_SIZE_LABEL,
    "xtick.labelsize":    FONT_SIZE_TICK,
    "ytick.labelsize":    FONT_SIZE_TICK,
    "figure.facecolor":   BG_WHITE,
    "axes.facecolor":     BG_WHITE,
    "axes.edgecolor":     NEUTRAL,
    "axes.linewidth":     LINE_AXIS,
    "grid.color":         LIGHT_GRAY,
    "grid.linewidth":     LINE_GRID,
    "text.usetex":        False,   # keep False for portability; mathtext handles math
    "savefig.bbox":       "tight",
    "savefig.pad_inches": PAD_INCHES,
    "savefig.dpi":        300,
})


# ─── Helpers ─────────────────────────────────────────────────────────────────

def _unit(v):
    """Return unit vector."""
    v = np.array(v, dtype=float)
    n = np.linalg.norm(v)
    return v / n if n > 1e-12 else v


def _perp2d(v):
    """2D perpendicular (CCW rotate 90°)."""
    return np.array([-v[1], v[0]])


def _auto_lim(vectors, margin=0.5):
    """Compute axis limits that fit all vectors with margin."""
    pts = np.array(vectors, dtype=float)
    lo = pts.min(axis=0) - margin
    hi = pts.max(axis=0) + margin
    return lo, hi


# ─── 2D Canvas ────────────────────────────────────────────────────────────────

class Canvas2D:
    """
    A 2-D drawing canvas. All FigureEngine methods delegate here for 2D figures.
    """

    def __init__(self, ax, xlim=(-4, 4), ylim=(-4, 4), aspect="equal"):
        self.ax = ax
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        if aspect:
            ax.set_aspect(aspect)
        ax.axhline(0, color=NEUTRAL, linewidth=LINE_AXIS, zorder=1)
        ax.axvline(0, color=NEUTRAL, linewidth=LINE_AXIS, zorder=1)
        # Spine styling
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(length=3, width=0.8, color=NEUTRAL, labelcolor=NEUTRAL)

    # ── Grid ─────────────────────────────────────────────────────────────────
    def draw_grid(self, transform=None, color=LIGHT_GRAY, alpha=1.0):
        """
        Draw a grid. If transform (2x2 ndarray) is given, draw the *transformed* grid
        (i.e., image of the integer lattice under the linear map).
        """
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        xs = np.arange(np.floor(xlim[0]), np.ceil(xlim[1]) + 1)
        ys = np.arange(np.floor(ylim[0]), np.ceil(ylim[1]) + 1)

        if transform is None:
            for x in xs:
                self.ax.axvline(x, color=color, linewidth=LINE_GRID, alpha=alpha, zorder=0)
            for y in ys:
                self.ax.axhline(y, color=color, linewidth=LINE_GRID, alpha=alpha, zorder=0)
        else:
            A = np.array(transform, dtype=float)
            # Draw vertical lines of original grid mapped through A
            for x in xs:
                p1 = A @ np.array([x, ylim[0]])
                p2 = A @ np.array([x, ylim[1]])
                self.ax.plot([p1[0], p2[0]], [p1[1], p2[1]],
                             color=color, linewidth=LINE_GRID, alpha=alpha, zorder=0)
            for y in ys:
                p1 = A @ np.array([xlim[0], y])
                p2 = A @ np.array([xlim[1], y])
                self.ax.plot([p1[0], p2[0]], [p1[1], p2[1]],
                             color=color, linewidth=LINE_GRID, alpha=alpha, zorder=0)

    # ── Vector ────────────────────────────────────────────────────────────────
    def draw_vector(self, origin, direction, color=GEO_BLUE, label=None,
                    label_offset=None, linewidth=LINE_VECTOR, zorder=3,
                    dashed=False, alpha=1.0):
        """
        Draw an arrow from origin to origin+direction.
        label_offset: (dx, dy) in data coords. Auto-computed if None.
        """
        origin = np.array(origin, dtype=float)
        direction = np.array(direction, dtype=float)
        tip = origin + direction

        ls = "--" if dashed else "-"
        self.ax.annotate(
            "", xy=tip, xytext=origin,
            arrowprops=dict(
                arrowstyle=f"->,head_width=0.18,head_length=0.18",
                color=color, linewidth=linewidth, linestyle=ls,
                connectionstyle="arc3,rad=0.0"
            ),
            zorder=zorder, alpha=alpha
        )

        if label:
            if label_offset is None:
                perp = _perp2d(_unit(direction)) * 0.25
                label_offset = perp
            mid = origin + direction + label_offset
            self.ax.text(mid[0], mid[1], label, color=color,
                         fontsize=FONT_SIZE_LABEL, ha="center", va="center",
                         zorder=zorder + 1)

    # ── Subspace (line through origin) ───────────────────────────────────────
    def draw_subspace_1d(self, direction, color=GEO_BLUE, alpha=0.7,
                          label=None, label_side="right"):
        """Draw the span of a single vector as a line through origin."""
        ax = self.ax
        d = np.array(direction, dtype=float)
        xlim = ax.get_xlim()
        ylim = ax.get_ylim()
        t_max = max(abs(xlim[0]), abs(xlim[1]), abs(ylim[0]), abs(ylim[1])) * 2
        p1 = -t_max * _unit(d)
        p2 =  t_max * _unit(d)
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]],
                color=color, linewidth=LINE_THIN * 1.5, alpha=alpha, zorder=1)
        if label:
            pos = p2 * 0.7 if label_side == "right" else p1 * 0.7
            ax.text(pos[0] + 0.15, pos[1] + 0.15, label, color=color,
                    fontsize=FONT_SIZE_LABEL, zorder=5)

    # ── Subspace (filled plane / parallelogram) ───────────────────────────────
    def draw_subspace_2d(self, basis_vectors, color=GEO_BLUE, alpha=0.15,
                          label=None):
        """
        Shade the span of two 2D basis vectors as a parallelogram region.
        (Use for visualising 2D subspaces = the whole plane, or column space.)
        """
        ax = self.ax
        xl = ax.get_xlim()
        yl = ax.get_ylim()
        # Fill full axes with color to represent spanning R^2
        rect = plt.Rectangle((xl[0], yl[0]), xl[1]-xl[0], yl[1]-yl[0],
                              color=color, alpha=alpha, zorder=0)
        ax.add_patch(rect)
        if label:
            ax.text(xl[1]*0.6, yl[1]*0.8, label, color=color,
                    fontsize=FONT_SIZE_LABEL, zorder=5, style="italic")

    # ── Projection ────────────────────────────────────────────────────────────
    def draw_projection(self, v, onto, color_v=GEO_BLUE, color_proj=ALG_RED,
                         color_error=HIGHLIGHT, show_right_angle=True,
                         label_v=None, label_proj=None, label_error=None):
        """
        Draw vector v, its projection onto `onto`, and the error vector.
        """
        v    = np.array(v,    dtype=float)
        onto = np.array(onto, dtype=float)
        proj = (np.dot(v, onto) / np.dot(onto, onto)) * onto
        err  = v - proj

        self.draw_vector([0,0], v,    color=color_v,    label=label_v)
        self.draw_vector([0,0], proj, color=color_proj, label=label_proj)
        self.draw_vector(proj,  err,  color=color_error, dashed=True, label=label_error)

        if show_right_angle:
            self._right_angle_mark(proj, onto, err)

    def _right_angle_mark(self, corner, dir1, dir2, size=0.15):
        d1 = _unit(dir1) * size
        d2 = _unit(dir2) * size
        pts = [corner + d1, corner + d1 + d2, corner + d2]
        sq = plt.Polygon(pts, fill=False, edgecolor=NEUTRAL,
                          linewidth=0.8, zorder=4)
        self.ax.add_patch(sq)

    # ── Transformation (before/after on same axes) ────────────────────────────
    def draw_transformation(self, A, show_unit_square=True,
                             color_before=GEO_BLUE, color_after=ALG_RED):
        """
        Show how the linear map A: R²→R² transforms the standard basis vectors
        and optionally the unit square.
        """
        A = np.array(A, dtype=float)
        e1 = np.array([1.0, 0.0])
        e2 = np.array([0.0, 1.0])

        # Original basis (dashed)
        self.draw_vector([0,0], e1, color=color_before, dashed=True,
                          label=r"$\mathbf{e}_1$", alpha=0.5)
        self.draw_vector([0,0], e2, color=color_before, dashed=True,
                          label=r"$\mathbf{e}_2$", alpha=0.5)

        # Transformed basis (solid)
        self.draw_vector([0,0], A @ e1, color=color_after,
                          label=r"$A\mathbf{e}_1$")
        self.draw_vector([0,0], A @ e2, color=color_after,
                          label=r"$A\mathbf{e}_2$")

        if show_unit_square:
            corners_orig = np.array([[0,0],[1,0],[1,1],[0,1],[0,0]], dtype=float)
            corners_tran = np.array([A @ c for c in corners_orig])
            self.ax.plot(corners_orig[:,0], corners_orig[:,1],
                         color=color_before, linewidth=LINE_THIN, alpha=0.4,
                         linestyle="--", zorder=1)
            self.ax.fill(corners_tran[:-1,0], corners_tran[:-1,1],
                         color=color_after, alpha=0.10, zorder=0)
            self.ax.plot(corners_tran[:,0], corners_tran[:,1],
                         color=color_after, linewidth=LINE_THIN, alpha=0.6, zorder=1)

    # ── Eigenspace ────────────────────────────────────────────────────────────
    def draw_eigenspace(self, A, color=GATE_GREEN, label_fmt=r"$\lambda={:.1f}$"):
        """
        Compute real eigenvectors of A and draw their spans.
        """
        A = np.array(A, dtype=float)
        eigvals, eigvecs = np.linalg.eig(A)
        for i, (lam, v) in enumerate(zip(eigvals, eigvecs.T)):
            if np.isreal(lam):
                lam_r = lam.real
                v_r   = v.real
                lbl = label_fmt.format(lam_r)
                self.draw_subspace_1d(v_r, color=color, label=lbl, alpha=0.8)
                self.draw_vector([0,0], v_r, color=color)

    # ── SVD Ellipse ───────────────────────────────────────────────────────────
    def draw_svd_ellipse(self, A, n_pts=200,
                          color_circle=GEO_BLUE, color_ellipse=ALG_RED,
                          draw_singular_vectors=True):
        """
        Draw unit circle and its image under A (an ellipse), showing singular values.
        """
        A = np.array(A, dtype=float)
        theta = np.linspace(0, 2*np.pi, n_pts)
        circle = np.array([np.cos(theta), np.sin(theta)])
        image  = A @ circle

        self.ax.plot(circle[0], circle[1],
                     color=color_circle, linewidth=LINE_THIN,
                     linestyle="--", alpha=0.6, label="Unit circle", zorder=2)
        self.ax.plot(image[0], image[1],
                     color=color_ellipse, linewidth=LINE_VECTOR, zorder=3,
                     label=r"Image $A(\mathbf{x})$ for $\|\mathbf{x}\|=1$")

        if draw_singular_vectors:
            U, S, Vt = np.linalg.svd(A)
            for i in range(min(2, len(S))):
                v = Vt[i]
                u = U[:, i] * S[i]
                self.draw_vector([0,0], v, color=color_circle, dashed=True,
                                  label=rf"$\mathbf{{v}}_{i+1}$")
                self.draw_vector([0,0], u, color=color_ellipse,
                                  label=rf"$\sigma_{i+1}\mathbf{{u}}_{i+1}$")

    # ── Span (1D or 2D shaded region from vectors list) ──────────────────────
    def draw_span(self, vectors, color=GEO_BLUE, alpha=0.12, label=None):
        """Shade the span of the given list of 2D vectors."""
        vectors = [np.array(v, dtype=float) for v in vectors]
        if len(vectors) == 1:
            self.draw_subspace_1d(vectors[0], color=color, label=label)
        else:
            self.draw_subspace_2d(vectors, color=color, alpha=alpha, label=label)

    # ── Annotations ──────────────────────────────────────────────────────────
    def label(self, point, text, offset=(0.15, 0.15), color=NEUTRAL,
               fontsize=FONT_SIZE_LABEL, ha="center", va="center"):
        """Place a text label near a point."""
        p = np.array(point, dtype=float)
        self.ax.text(p[0] + offset[0], p[1] + offset[1], text,
                     color=color, fontsize=fontsize, ha=ha, va=va, zorder=10)

    def arrow(self, start, end, color=NEUTRAL, style="->",
               linewidth=LINE_THIN, label=None):
        """Draw a plain arrow (annotation-style)."""
        self.ax.annotate(
            label or "", xy=np.array(end), xytext=np.array(start),
            arrowprops=dict(arrowstyle=style, color=color, linewidth=linewidth),
            color=color, fontsize=FONT_SIZE_LABEL, zorder=5
        )

    def geo_text(self, point, text, offset=(0.1, 0.1)):
        """Blue geometric annotation."""
        self.label(point, text, offset=offset, color=GEO_BLUE)

    def alg_text(self, point, text, offset=(0.1, 0.1)):
        """Red algebraic annotation."""
        self.label(point, text, offset=offset, color=ALG_RED)


# ─── 3D Canvas ────────────────────────────────────────────────────────────────

class Canvas3D:
    """
    A 3-D drawing canvas using mpl_toolkits.mplot3d.
    """

    def __init__(self, ax):
        self.ax = ax
        ax.set_xlabel("x", labelpad=2)
        ax.set_ylabel("y", labelpad=2)
        ax.set_zlabel("z", labelpad=2)
        ax.xaxis.pane.fill = False
        ax.yaxis.pane.fill = False
        ax.zaxis.pane.fill = False
        ax.tick_params(labelsize=FONT_SIZE_TICK)

    def draw_vector(self, origin, direction, color=GEO_BLUE, label=None, linewidth=2.0):
        o = np.array(origin, dtype=float)
        d = np.array(direction, dtype=float)
        tip = o + d
        self.ax.quiver(*o, *d, color=color, linewidth=linewidth,
                       arrow_length_ratio=0.15, zorder=3)
        if label:
            self.ax.text(*(tip + 0.1), label, color=color, fontsize=FONT_SIZE_LABEL)

    def draw_plane(self, normal, d=0, color=GEO_BLUE, alpha=0.25,
                    xlim=(-3,3), ylim=(-3,3), label=None):
        """Draw a plane nx*x + ny*y + nz*z = d."""
        n = np.array(normal, dtype=float)
        xx, yy = np.meshgrid(np.linspace(*xlim, 10), np.linspace(*ylim, 10))
        if abs(n[2]) > 1e-6:
            zz = (d - n[0]*xx - n[1]*yy) / n[2]
        else:
            zz = np.zeros_like(xx)
        self.ax.plot_surface(xx, yy, zz, color=color, alpha=alpha, zorder=0)
        if label:
            cx, cy = (xlim[0]+xlim[1])/2, (ylim[0]+ylim[1])/2
            cz = (d - n[0]*cx - n[1]*cy) / (n[2] if abs(n[2]) > 1e-6 else 1)
            self.ax.text(cx, cy, cz, label, color=color, fontsize=FONT_SIZE_LABEL)

    def draw_span_line(self, direction, color=GEO_BLUE, t_max=3.0, label=None):
        """Draw the 1D span of a vector (line through origin)."""
        d = np.array(direction, dtype=float)
        t = np.linspace(-t_max, t_max, 100)
        pts = np.outer(t, _unit(d))
        self.ax.plot(pts[:,0], pts[:,1], pts[:,2],
                     color=color, linewidth=LINE_THIN*1.5, alpha=0.8)
        if label:
            tip = _unit(d) * t_max
            self.ax.text(*tip, label, color=color, fontsize=FONT_SIZE_LABEL)


# ─── FigureEngine (main public API) ──────────────────────────────────────────

class FigureEngine:
    """
    High-level figure engine. Example:

        fe = FigureEngine("My Figure", dim=2, xlim=(-3,3), ylim=(-3,3))
        fe.draw_grid()
        fe.draw_vector([0,0],[2,1], label=r"$\\mathbf{v}$")
        fe.save("out/fig.pdf")
    """

    def __init__(self, title=None, dim=2, figsize=None,
                 xlim=(-4,4), ylim=(-4,4), aspect="equal"):
        """
        Args:
            title:   Figure title (appears above plot).
            dim:     2 or 3.
            figsize: (w, h) in inches. Defaults: (5,5) for 2D, (6,5) for 3D.
            xlim, ylim: axis limits for 2D.
            aspect:  'equal' (default) or None.
        """
        self.dim = dim
        if figsize is None:
            figsize = (5, 5) if dim == 2 else (6, 5)

        if dim == 2:
            self.fig, ax = plt.subplots(figsize=figsize)
            self.canvas = Canvas2D(ax, xlim=xlim, ylim=ylim, aspect=aspect)
            self.ax = ax
        elif dim == 3:
            self.fig = plt.figure(figsize=figsize)
            ax = self.fig.add_subplot(111, projection="3d")
            self.canvas = Canvas3D(ax)
            self.ax = ax
        else:
            raise ValueError("dim must be 2 or 3")

        if title:
            self.fig.suptitle(title, fontsize=FONT_SIZE_TITLE, y=1.01,
                               color=NEUTRAL, fontweight="bold")

    # ── Delegate common methods to canvas ─────────────────────────────────────
    def draw_grid(self, transform=None, **kw):
        if self.dim == 2:
            self.canvas.draw_grid(transform=transform, **kw)

    def draw_vector(self, origin, direction, **kw):
        self.canvas.draw_vector(origin, direction, **kw)

    def draw_span(self, vectors, **kw):
        if self.dim == 2:
            self.canvas.draw_span(vectors, **kw)

    def draw_projection(self, v, onto, **kw):
        if self.dim == 2:
            self.canvas.draw_projection(v, onto, **kw)

    def draw_transformation(self, A, **kw):
        if self.dim == 2:
            self.canvas.draw_transformation(A, **kw)

    def draw_eigenspace(self, A, **kw):
        if self.dim == 2:
            self.canvas.draw_eigenspace(A, **kw)

    def draw_svd_ellipse(self, A, **kw):
        if self.dim == 2:
            self.canvas.draw_svd_ellipse(A, **kw)

    def draw_plane(self, normal, **kw):
        if self.dim == 3:
            self.canvas.draw_plane(normal, **kw)

    def label(self, point, text, **kw):
        self.canvas.label(point, text, **kw)

    def geo_text(self, point, text, **kw):
        if self.dim == 2:
            self.canvas.geo_text(point, text, **kw)

    def alg_text(self, point, text, **kw):
        if self.dim == 2:
            self.canvas.alg_text(point, text, **kw)

    def legend(self, **kw):
        self.ax.legend(fontsize=FONT_SIZE_TICK, framealpha=0.9, **kw)

    # ── Export ────────────────────────────────────────────────────────────────
    def save(self, path, dpi=300):
        """Save figure to path. Extension determines format (.pdf or .png)."""
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        self.fig.savefig(path, dpi=dpi, bbox_inches="tight",
                          pad_inches=PAD_INCHES, facecolor=BG_WHITE)
        print(f"  [figengine] saved → {path}")
        plt.close(self.fig)

    def save_png(self, path, dpi=300):
        self.save(path if path.endswith(".png") else path + ".png", dpi=dpi)

    def save_pdf(self, path):
        self.save(path if path.endswith(".pdf") else path + ".pdf")


# ─── Composite / Convenience Builders ────────────────────────────────────────

def make_two_vectors_figure(v1, v2, labels=None, title=None, out=None,
                             xlim=(-1,4), ylim=(-1,4)):
    """Quick helper to draw two vectors and their span."""
    fe = FigureEngine(title=title, xlim=xlim, ylim=ylim)
    fe.draw_grid()
    fe.draw_span([v1, v2])
    lbl = labels or [r"$\mathbf{v}_1$", r"$\mathbf{v}_2$"]
    fe.draw_vector([0,0], v1, label=lbl[0])
    fe.draw_vector([0,0], v2, color=ALG_RED, label=lbl[1])
    if out: fe.save(out)
    return fe


def make_transformation_figure(A, title=None, out=None, xlim=(-4,4), ylim=(-4,4)):
    """Show how matrix A transforms the plane."""
    fe = FigureEngine(title=title, xlim=xlim, ylim=ylim)
    fe.draw_grid(color="#DDDDDD")
    fe.draw_grid(transform=A, color="#AACCFF", alpha=0.6)
    fe.draw_transformation(A)
    if out: fe.save(out)
    return fe


def make_projection_figure(v, onto, title=None, out=None, xlim=(-1,5), ylim=(-1,4)):
    """Show projection of v onto span(onto)."""
    fe = FigureEngine(title=title, xlim=xlim, ylim=ylim)
    fe.draw_grid()
    fe.draw_span([onto], color=GEO_BLUE, alpha=0.08)
    fe.draw_projection(v, onto,
                        label_v=r"$\mathbf{v}$",
                        label_proj=r"$\mathrm{proj}\,\mathbf{v}$",
                        label_error=r"$\mathbf{v}-\mathrm{proj}\,\mathbf{v}$")
    if out: fe.save(out)
    return fe


def make_svd_figure(A, title=None, out=None, xlim=(-4,4), ylim=(-4,4)):
    """Unit circle → ellipse under A, with singular vectors."""
    fe = FigureEngine(title=title, xlim=xlim, ylim=ylim)
    fe.draw_grid()
    fe.draw_svd_ellipse(A)
    fe.legend(loc="upper right")
    if out: fe.save(out)
    return fe


# ─── Test Suite ──────────────────────────────────────────────────────────────

def _run_tests(outdir="test_output"):
    """Generate one figure per primitive category into outdir."""
    os.makedirs(outdir, exist_ok=True)
    print("Running figengine test suite...")

    # 1. Two vectors + span
    print(" [1] Two vectors & span")
    make_two_vectors_figure([2,1],[0,2],
                             labels=[r"$\mathbf{v}_1$", r"$\mathbf{v}_2$"],
                             title="Span of two vectors",
                             out=f"{outdir}/test_span.pdf")

    # 2. Transformation
    print(" [2] Linear transformation")
    A = np.array([[1, 1],[0, 1]])  # shear
    make_transformation_figure(A, title="Shear transformation",
                                out=f"{outdir}/test_transform.pdf")

    # 3. Projection
    print(" [3] Projection")
    make_projection_figure([3,2],[3,1], title="Projection onto a line",
                            out=f"{outdir}/test_projection.pdf")

    # 4. SVD ellipse
    print(" [4] SVD ellipse")
    B = np.array([[2,1],[0.5,1.5]])
    make_svd_figure(B, title="SVD: unit circle to ellipse",
                    out=f"{outdir}/test_svd.pdf")

    # 5. Eigenspace
    print(" [5] Eigenspaces")
    C = np.array([[3,1],[0,2]])
    fe = FigureEngine(title="Eigenspaces of A", xlim=(-4,4), ylim=(-4,4))
    fe.draw_grid()
    fe.draw_eigenspace(C)
    fe.save(f"{outdir}/test_eigenspace.pdf")

    # 6. 3D plane + vector
    print(" [6] 3D plane and vector")
    fe3 = FigureEngine(title="Plane in R³", dim=3)
    fe3.draw_plane([1,1,1], d=0, label=r"$x+y+z=0$")
    fe3.draw_vector([0,0,0],[1,1,-2], label=r"$\mathbf{n}$")
    fe3.save(f"{outdir}/test_3d_plane.pdf")

    # 7. Transformed grid
    print(" [7] Grid under transformation")
    D = np.array([[1,0.5],[0,1]])
    fe7 = FigureEngine(title="Transformed grid (shear)", xlim=(-4,4), ylim=(-4,4))
    fe7.draw_grid(color="#DDDDDD")
    fe7.draw_grid(transform=D, color=GEO_BLUE, alpha=0.5)
    fe7.save(f"{outdir}/test_grid_transform.pdf")

    print(f"\nAll test figures saved to: {os.path.abspath(outdir)}/")


# ─── CLI ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="GATE DA Figure Generation Engine")
    parser.add_argument("--test", action="store_true",
                        help="Run test suite and save figures to test_output/")
    parser.add_argument("--outdir", default="test_output",
                        help="Output directory for test figures")
    args = parser.parse_args()

    if args.test:
        _run_tests(outdir=args.outdir)
    else:
        print("Usage: python figengine.py --test")
        print("Import FigureEngine from this module to use in topic scripts.")
