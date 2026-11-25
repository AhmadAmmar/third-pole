"""Figures and numbers for the azadi.asia post on Bangladesh's land and water (posts/2026-12-bangladesh), zoomed on
each place at the data's native resolution. Data: commons-city src/dhaka/02_bangladesh.py (Planetary Computer).

    python build/post_bangladesh_figures.py          (eo environment)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from pyproj import Transformer

DEV = Path.home() / "dev"; D = DEV / "commons-city/data/bangladesh"
POST = DEV / "third-pole/web/brand/azadi/posts/2026-12-bangladesh"; POST.mkdir(parents=True, exist_ok=True)
PAPER, INK, MADDER, INDIGO, MARIGOLD = "#f7f7f4", "#211d1a", "#9a3b32", "#24324a", "#d39b3a"
LAND, WATER, GREEN, NEW = "#e9e3d6", "#5f8fb3", "#3f6b4a", "#8fbf6a"
TR = Transformer.from_crs(4326, 32646, always_xy=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3.2, foreground="white")]
PLACES = {
    "erosion": {"Aricha": (89.83, 23.88), "Goalundo": (89.76, 23.74), "Mawa": (90.25, 23.46), "Manikganj": (90.00, 23.86), "Faridpur": (89.84, 23.61),
                "Padma Bridge": (90.26, 23.44), "Rajbari": (89.65, 23.76)},
    "jamuna": {"Sirajganj": (89.70, 24.45), "Bangabandhu Bridge": (89.79, 24.40), "Tangail": (89.92, 24.25), "Kazipur": (89.65, 24.64)},
    "sundarbans": {"Rampal power plant": (89.5575, 22.5927), "Mongla port": (89.60, 22.48), "Khulna": (89.56, 22.82), "Karamjal": (89.59, 22.43)},
    "camps": {"Kutupalong": (92.1646, 21.2169), "Balukhali": (92.155, 21.18), "Ukhia": (92.10, 21.28)},
    "shrimp": {"Shyamnagar": (89.10, 22.33), "Paikgacha": (89.33, 22.59), "Koyra": (89.30, 22.34), "Ashashuni": (89.17, 22.55)},
    "surge": {"Mongla": (89.60, 22.48), "Khepupara": (90.23, 21.99), "Patuakhali": (90.35, 22.36), "Bagerhat": (89.79, 22.65), "Barguna": (90.12, 22.15)},
}


def load(name):
    d = np.load(D / f"{name}.npz", allow_pickle=True); t = d["transform"]
    ext = lambda a: (t[2], t[2] + a.shape[1] * t[0], t[5] + a.shape[0] * t[4], t[5])
    return d, ext, abs(t[0])


def frame(a, ext, figsize=(10, 9)):
    fig, ax = plt.subplots(figsize=figsize)
    e = ext(a); ax.set_xlim(e[0], e[1]); ax.set_ylim(e[2], e[3]); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(plt.Rectangle((e[0], e[2]), e[1] - e[0], e[3] - e[2], color=LAND, zorder=-2))
    return fig, ax, e


def layer(ax, mask, e, col, z=2):
    ax.imshow(np.where(mask, 1, np.nan), extent=e, cmap=ListedColormap([col]), zorder=z, interpolation="nearest")


def finish(ax, e, job, legend):
    for n, (lo, la) in PLACES[job].items():
        x, y = TR.transform(lo, la)
        if e[0] < x < e[1] and e[2] < y < e[3]:
            ax.plot(x, y, "o", ms=7, mfc=PAPER, mec=INK, mew=1.4, zorder=10)
            ax.text(x + (e[1] - e[0]) * .012, y + (e[3] - e[2]) * .006, n, fontsize=14, path_effects=HALO, zorder=11)
    w = e[1] - e[0]; km = next(k for k in (20, 10, 5, 2, 1, .5) if k * 1000 <= w / 5)
    sx, sy = e[0] + .04 * w, e[2] + .04 * (e[3] - e[2])
    ax.plot([sx, sx + km * 1000], [sy, sy], color=INK, lw=3, solid_capstyle="butt", zorder=12)
    ax.text(sx + km * 500, sy + .012 * (e[3] - e[2]), f"{km:g} km", ha="center", fontsize=13, path_effects=HALO, zorder=12)
    for c, t in legend:
        ax.scatter([], [], marker="s", s=140, color=c, label=t)
    ax.legend(loc="upper right", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=12.5).set_zorder(14)


def save(fig, name):
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(POST / name, dpi=240); plt.close(fig)


def rivers(nb):
    for job in ("erosion", "jamuna"):
        d, ext, res = load(job); a, b = d["then"] > 0, d["now"] > 0; px = res * res / 1e4
        fig, ax, e = frame(a, ext, (10, 9) if job == "erosion" else (10, 11))
        layer(ax, a & ~b, e, NEW, 2); layer(ax, a & b, e, WATER, 3); layer(ax, ~a & b, e, MADDER, 4)
        finish(ax, e, job, ((MADDER, "land in 1988–92, river by 2021–25"), (NEW, "river in 1988–92, land (char) by 2021–25"),
                            (WATER, "river in both")))
        save(fig, f"fig_{job}.png")
        nb[f"{job}_lost_ha"] = f"{(~a & b).sum() * px:,.0f}"; nb[f"{job}_gained_ha"] = f"{(a & ~b).sum() * px:,.0f}"


def sundarbans(nb):
    d, ext, res = load("sundarbans"); a, b = d["then"] > .35, d["now"] > .35
    w = np.load(D / "sundarbans_wc.npz"); t = w["transform"]; wc = w["wc"]
    wext = (t[2], t[2] + wc.shape[1] * t[0], t[5] + wc.shape[0] * t[4], t[5])
    fig, ax, e = frame(a, ext, (10, 12))
    ax.imshow(np.where(wc == 95, 1, np.nan), extent=wext, cmap=ListedColormap([GREEN]), zorder=1, interpolation="nearest")
    ax.imshow(np.where(wc == 80, 1, np.nan), extent=wext, cmap=ListedColormap([WATER]), zorder=1, interpolation="nearest")
    layer(ax, a & ~b, e, MADDER, 3)
    finish(ax, e, "sundarbans", ((GREEN, "mangrove forest, 2021 (WorldCover)"), (MADDER, "dense vegetation in 1989–93, gone by 2021–25"),
                                 (WATER, "rivers and creeks")))
    save(fig, "fig_sundarbans.png")
    px = res * res / 1e4; nb["sb_mangrove_km2"] = f"{(wc == 95).sum() * 1e-4:,.0f}"; nb["sb_lost_ha"] = f"{(a & ~b).sum() * px:,.0f}"


def camps(nb):
    d, ext, res = load("camps"); a, b = d["then"] > .45, d["now"] > .45
    fig, ax, e = frame(a, ext, (10, 10))
    layer(ax, a & b, e, GREEN, 2); layer(ax, a & ~b, e, MADDER, 3); layer(ax, ~a & b, e, NEW, 3)
    finish(ax, e, "camps", ((GREEN, "vegetation in 2016 and 2025"), (MADDER, "vegetation in early 2016, cleared by 2025"),
                            (NEW, "new vegetation")))
    save(fig, "fig_camps.png")
    px = res * res / 1e4; nb["camps_lost_ha"] = f"{(a & ~b).sum() * px:,.0f}"


def shrimp(nb):
    d, ext, res = load("shrimp"); a, b = d["then"] > 0, d["now"] > 0
    fig, ax, e = frame(a, ext, (10, 13))
    layer(ax, a & b, e, WATER, 2); layer(ax, ~a & b, e, MARIGOLD, 3)
    finish(ax, e, "shrimp", ((MARIGOLD, "dry land in 1989–93, open water by 2021–25 (ponds)"), (WATER, "water in both")))
    save(fig, "fig_shrimp.png")
    px = res * res / 1e4; nb["shrimp_new_ha"] = f"{(~a & b).sum() * px:,.0f}"; nb["shrimp_water_then_ha"] = f"{a.sum() * px:,.0f}"
    nb["shrimp_water_now_ha"] = f"{b.sum() * px:,.0f}"


def surge(nb):
    d, ext, res = load("surge"); f = d["flood"].astype(bool); ref = d["ref"]; perm = ref < -18
    fig, ax, e = frame(f, ext, (10, 7.2))
    layer(ax, perm, e, "#a9c4d4", 1); layer(ax, f & ~perm, e, INDIGO, 3)
    finish(ax, e, "surge", ((INDIGO, "flooded after Cyclone Remal, 27 May–3 June 2024"), ("#a9c4d4", "water before, April 2024")))
    save(fig, "fig_surge.png")
    nb["surge_km2"] = f"{(f & ~perm).sum() * res * res / 1e6:,.0f}"; nb["surge_passes"] = str(int(d["n_event"]))


if __name__ == "__main__":
    nb = {}
    for fn in (rivers, sundarbans, camps, shrimp, surge):
        try:
            fn(nb); print("done", fn.__name__, flush=True)
        except FileNotFoundError as e:
            print("missing", fn.__name__, e)
    (POST / "numbers.json").write_text(json.dumps(nb, indent=1), encoding="utf-8"); print(json.dumps(nb, indent=1))
