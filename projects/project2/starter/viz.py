"""
viz.py -- pictures and animations for Project 2.

PROVIDED.  You do not need to read or edit this file; runproject2.py and
play.py call it for you.  (You are welcome to read it -- it is ordinary
matplotlib.)
"""

import numpy as np
import matplotlib
import matplotlib.pyplot as plt

SIDE = 64


def _interactive():
    """True when figures appear on screen (False when they are only saved)."""
    return matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps",
                                                    "cairo", "template")


def _finish(fig, filename):
    if filename is not None:
        fig.savefig(filename, dpi=130, bbox_inches="tight")
    if not _interactive():
        plt.close(fig)


def _dollars(ax, which="y"):
    fmt = matplotlib.ticker.FuncFormatter(
        lambda v, _: f"{'-' if v < 0 else ''}${abs(v) / 1000:,.0f}k")
    (ax.yaxis if which == "y" else ax.xaxis).set_major_formatter(fmt)


# --------------------------------------------------------------------------
# Choice 1 -- predicting house prices
# --------------------------------------------------------------------------

def plot_fit_line(x, y, coef, title="", filename=None, xlabel="feature",
                  ylabel="sale price"):
    """The data as dots and the fitted line y = c_0 + c_1 x through them."""
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    ax.scatter(x, y, s=6, alpha=0.35, color="tab:blue", label="houses")
    xs = np.linspace(x.min(), x.max(), 2)
    ax.plot(xs, coef[0] + coef[1] * xs, color="tab:red", lw=2,
            label=f"y = {coef[0]:,.0f} + {coef[1]:,.2f} x")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    _dollars(ax)
    ax.set_title(title)
    ax.legend(loc="upper left")
    _finish(fig, filename)


def plot_predicted_vs_actual(y, y_hat, title="", filename=None):
    """Each house as a dot at (actual price, predicted price).  A perfect
    model would put every dot on the diagonal line."""
    fig, ax = plt.subplots(figsize=(5.2, 5.2))
    lo, hi = min(y.min(), y_hat.min()), max(y.max(), y_hat.max())
    ax.plot([lo, hi], [lo, hi], color="gray", lw=1, ls="--",
            label="predicted = actual")
    ax.scatter(y, y_hat, s=8, alpha=0.5, color="tab:blue")
    ax.set_xlabel("actual sale price")
    ax.set_ylabel("predicted sale price")
    _dollars(ax, "x")
    _dollars(ax, "y")
    ax.set_title(title)
    ax.legend(loc="upper left")
    _finish(fig, filename)


def plot_residuals(y_hat, residuals, title="", filename=None):
    """Residual (actual - predicted) against the predicted price."""
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.axhline(0, color="gray", lw=1, ls="--")
    ax.scatter(y_hat, residuals, s=8, alpha=0.5, color="tab:purple")
    ax.set_xlabel("predicted sale price")
    ax.set_ylabel("residual = actual - predicted")
    _dollars(ax, "x")
    _dollars(ax, "y")
    ax.set_title(title)
    _finish(fig, filename)


def show_plane(X2, y, coef, names, title=""):
    """The houses as dots in 3-D -- two features and the price -- with the
    least-squares plane  price = c_0 + c_1 x_1 + c_2 x_2  through them.
    Drag the picture to turn it."""
    fig = plt.figure(figsize=(8, 6.5))
    ax = fig.add_subplot(projection="3d")
    ax.scatter(X2[:, 0], X2[:, 1], y, s=4, alpha=0.4, color="tab:blue")
    g1 = np.linspace(X2[:, 0].min(), X2[:, 0].max(), 12)
    g2 = np.linspace(X2[:, 1].min(), X2[:, 1].max(), 12)
    G1, G2 = np.meshgrid(g1, g2)
    ax.plot_surface(G1, G2, coef[0] + coef[1] * G1 + coef[2] * G2,
                    color="tab:red", alpha=0.35)
    ax.set_xlabel(names[0])
    ax.set_ylabel(names[1])
    ax.set_zlabel("price")
    ax.set_title(title)
    return fig


# --------------------------------------------------------------------------
# Choice 2 -- eigencats
# --------------------------------------------------------------------------

def _as_picture(v):
    return np.asarray(v, dtype=float).reshape(SIDE, SIDE)


def show_pictures(pictures, titles=None, ncols=8, filename=None, title="",
                  centred=None):
    """A grid of pictures.  Each picture may be a 64 x 64 array or a vector
    of 4096 numbers.

    centred   a list of True/False, one per picture.  A centred picture (an
              eigencat, or a difference from the mean) is drawn with mid-gray
              at 0, black for its most negative entry and white for its most
              positive.  Other pictures are drawn on the scale 0 = black,
              1 = white.
    """
    n = len(pictures)
    nrows = int(np.ceil(n / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(1.45 * ncols,
                                                    1.6 * nrows + 0.3))
    axes = np.atleast_1d(axes).ravel()
    for i, ax in enumerate(axes):
        ax.axis("off")
        if i >= n:
            continue
        p = _as_picture(pictures[i])
        if centred is not None and centred[i]:
            m = np.abs(p).max() or 1.0
            ax.imshow(p, cmap="gray", vmin=-m, vmax=m)
        else:
            ax.imshow(p, cmap="gray", vmin=0, vmax=1)
        if titles is not None:
            ax.set_title(titles[i], fontsize=8)
    if title:
        fig.suptitle(title)
    fig.tight_layout()
    _finish(fig, filename)


def plot_curves(xs, curves, xlabel="", ylabel="", title="", filename=None,
                hlines=(), logx=False):
    """Several curves against the same xs.  curves maps a label to its ys."""
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    for label, ys in curves.items():
        ax.plot(xs, ys, lw=2, label=label)
    for h in hlines:
        ax.axhline(h, color="gray", lw=0.8, ls=":")
    if logx:
        ax.set_xscale("log")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(alpha=0.3)
    if len(curves) > 1:
        ax.legend()
    _finish(fig, filename)


def plot_histograms(groups, threshold=None, xlabel="", title="",
                    filename=None):
    """Overlaid histograms, one per group.  groups maps a label to values."""
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    allv = np.concatenate(list(groups.values()))
    bins = np.linspace(allv.min(), allv.max(), 30)
    for label, v in groups.items():
        ax.hist(v, bins=bins, alpha=0.5, label=label)
    if threshold is not None:
        ax.axvline(threshold, color="black", ls="--", lw=1.2,
                   label="cut-off")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("number of pictures")
    ax.set_title(title)
    ax.legend()
    _finish(fig, filename)


def watch_build(x, mu, E, coords, title="", pause=0.03, ks=None):
    """Rebuild one picture by adding eigencats one at a time.

    coords   the picture's coordinates along the eigencats (from project)
    """
    if ks is None:
        ks = list(range(0, 30)) + list(range(30, 100, 3)) + \
             list(range(100, E.shape[1] + 1, 10))
    fig, (a0, a1, a2) = plt.subplots(1, 3, figsize=(9, 3.4))
    for a in (a0, a1, a2):
        a.axis("off")
    a0.imshow(_as_picture(x), cmap="gray", vmin=0, vmax=1)
    a0.set_title("the picture")
    im = a1.imshow(_as_picture(mu), cmap="gray", vmin=0, vmax=1)
    a1.set_title("rebuilt from 0 eigencats")
    last = a2.imshow(np.zeros((SIDE, SIDE)), cmap="gray", vmin=-1, vmax=1)
    a2.set_title("the eigencat just added")
    fig.suptitle(title)
    for k in ks:
        im.set_data(_as_picture(mu + E[:, :k] @ coords[:k]))
        a1.set_title(f"rebuilt from {k} eigencats")
        if k > 0:
            e = E[:, k - 1]
            last.set_data(_as_picture(e / np.abs(e).max()))
            a2.set_title(f"eigencat {k}")
        if _interactive():
            plt.pause(pause)
        else:
            fig.canvas.draw()
    return fig


def watch_walk(mu, E, lam, which=(0, 1, 2, 3), pause=0.04):
    """Walk the mean cat back and forth along eigencats, one at a time:
    mu + s * sqrt(lam_i) * e_i  for s from -3 to 3."""
    fig, ax = plt.subplots(figsize=(4, 4.3))
    ax.axis("off")
    im = ax.imshow(_as_picture(mu), cmap="gray", vmin=0, vmax=1)
    path = np.concatenate([np.linspace(0, 3, 25), np.linspace(3, -3, 50),
                           np.linspace(-3, 0, 25)])
    for i in which:
        for s in path:
            im.set_data(_as_picture(mu + s * np.sqrt(lam[i]) * E[:, i]))
            ax.set_title(f"mean cat  {'+' if s >= 0 else '-'}  "
                         f"{abs(s):.1f} x (spread) x eigencat {i + 1}")
            if _interactive():
                plt.pause(pause)
            else:
                fig.canvas.draw()
    return fig
