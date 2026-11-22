"""Figures and numbers for the azadi.asia Dhaka post (posts/2026-12-dhaka), zoomed on where each problem is, at the
data's native resolution (10 m Sentinel, 30 m Landsat, 100 m GHSL). Layers: commons-city src/dhaka/01_layers.py.

    python build/post_dhaka_figures.py          (eo environment)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import BoundaryNorm, ListedColormap
from pyproj import Transformer

DEV = Path.home() / "dev"; D = DEV / "commons-city/data/dhaka"
POST = DEV / "third-pole/web/brand/azadi/posts/2026-12-dhaka"; POST.mkdir(parents=True, exist_ok=True)
PAPER, INK, STONE, MADDER, INDIGO, MARIGOLD = "#f2ead9", "#211d1a", "#6b6358", "#9a3b32", "#24324a", "#d39b3a"
LAND, WATERC = "#e9e3d6", "#9cb9cc"
TR = Transformer.from_crs(4326, 32646, always_xy=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3.2, foreground="white")]
CITY = (90.31, 90.55, 23.69, 23.88)          # landscape window for slides          # Dhaka North and South City Corporations and the four rivers
OLD = (90.36, 90.43, 23.70, 23.74)           # Old Dhaka, Sadarghat, Hazaribagh, the Buriganga
EAST = (90.42, 90.53, 23.72, 23.85)          # eastern fringe wetlands: Badda, Beraid, Demra, the Balu river
PLACES = {"Gulshan": (90.4125, 23.7925), "Motijheel": (90.4185, 23.7330), "Mirpur": (90.3667, 23.8223), "Uttara": (90.3984, 23.8759),
          "Old Dhaka": (90.4066, 23.7104), "Hazaribagh": (90.3583, 23.7330), "Dhanmondi": (90.3742, 23.7461), "Badda": (90.4260, 23.7805),
          "Keraniganj": (90.3800, 23.6950), "Tejgaon": (90.3926, 23.7590), "Korail": (90.4052, 23.7822),
          "Demra": (90.4900, 23.7150), "Beraid": (90.4800, 23.7850), "Sadarghat": (90.4074, 23.7066), "Mohammadpur": (90.3586, 23.7650)}


def img(name):
    d = np.load(D / f"{name}.npz"); t = d["transform"]
    return d, lambda a: (t[2], t[2] + a.shape[1] * t[0], t[5] + a.shape[0] * t[4], t[5])


def base(view, figsize=(10, 7.6)):
    (x0, y0), (x1, y1) = TR.transform(view[0], view[2]), TR.transform(view[1], view[3])
    fig, ax = plt.subplots(figsize=figsize); ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, color=LAND, zorder=-2))
    return fig, ax, (x0, y0, x1, y1)


def water_mask():
    c, e = img("cover"); return c["wc"] == 80, e(c["wc"])


def finish(ax, win, places=True, water=True, km=None):
    x0, y0, x1, y1 = win
    if water:
        w, ext = water_mask(); ax.imshow(np.where(w, 1, np.nan), extent=ext, cmap=ListedColormap([WATERC]), zorder=4, interpolation="nearest")
    if places:
        for n, (lo, la) in PLACES.items():
            x, y = TR.transform(lo, la)
            if x0 < x < x1 and y0 < y < y1:
                ax.plot(x, y, "o", ms=6, mfc=PAPER, mec=INK, mew=1.3, zorder=10)
                ax.text(x + (x1 - x0) * .012, y + (y1 - y0) * .008, n, fontsize=14, path_effects=HALO, zorder=11)
    km = km or next(k for k in (5, 2, 1, .5) if k * 1000 <= (x1 - x0) / 5)
    sx, sy = x0 + .04 * (x1 - x0), y0 + .04 * (y1 - y0)
    ax.plot([sx, sx + km * 1000], [sy, sy], color=INK, lw=3, solid_capstyle="butt", zorder=12)
    ax.text(sx + km * 500, sy + .012 * (y1 - y0), f"{km:g} km", ha="center", fontsize=13, path_effects=HALO, zorder=12)


def bar(fig, ax, cm, nm, ticks, label, pos=(.03, .05, .5, .03), fmt=None):
    cax = ax.inset_axes(list(pos))
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=nm, cmap=cm), cax=cax, orientation="horizontal", ticks=ticks)
    cb.outline.set_visible(False); cb.ax.tick_params(labelsize=13)
    if fmt:
        cb.ax.set_xticklabels([fmt(t) for t in ticks])
    cax.set_title(label, fontsize=13, loc="left", backgroundcolor=(1, 1, 1, .7))


def save(fig, name):
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(POST / name, dpi=240); plt.close(fig)


def density(nb):
    p, ext = img("pop"); a = p["pop2020"] / 1.0                  # people per hectare (100 m cells)
    fig, ax, win = base(CITY)
    lev = [50, 200, 500, 1000, 1500, 3000]; cm = ListedColormap(["#efd9a8", "#d99a55", "#b0553a", "#7a2a1f", "#3e1210"]); nm = BoundaryNorm(lev, 5)
    ax.imshow(np.ma.masked_less(a, 50), extent=ext(a), cmap=cm, norm=nm, zorder=1, interpolation="nearest")
    finish(ax, win); bar(fig, ax, cm, nm, lev, "people per hectare, 2020 (GHSL, 100 m)")
    save(fig, "fig_density.png")
    nb["p99_ha"] = f"{np.nanpercentile(a[a > 0], 99):,.0f}"


def heat(nb):
    h, ext = img("heat"); a = h["lst"]
    fig, ax, win = base(CITY)
    lev = [30, 34, 37, 40, 43, 46, 50]; cm = ListedColormap(["#f1e3c0", "#e9c77f", "#dc9f4f", "#c76f34", "#a14527", "#6e2418"]); nm = BoundaryNorm(lev, 6)
    ax.imshow(np.ma.masked_invalid(a), extent=ext(a), cmap=cm, norm=nm, zorder=1, interpolation="nearest")
    finish(ax, win); bar(fig, ax, cm, nm, lev, "ground temperature, °C, March–May 2020–2025 (Landsat 30 m)")
    save(fig, "fig_heat.png")
    nb["lst_p90"] = f"{np.nanpercentile(a, 90):.0f}"; nb["lst_p10"] = f"{np.nanpercentile(a, 10):.0f}"


def rivers(nb):
    w, ext = img("water"); t, m = w["ndti"], w["mndwi"]
    for name, view in (("fig_rivers.png", CITY), ("fig_buriganga.png", OLD)):
        fig, ax, win = base(view, (10, 7.6) if view == CITY else (10, 6.2))
        lev = [-.2, -.1, -.03, 0, .03, .08, .2]; cm = ListedColormap(["#1f4e6b", "#3f7a93", "#88b3bf", "#d9c99a", "#b98a4c", "#6e3d18"]); nm = BoundaryNorm(lev, 6)
        ax.imshow(np.ma.masked_where(~(m > 0) | np.isnan(t), t), extent=ext(t), cmap=cm, norm=nm, zorder=5, interpolation="nearest")
        finish(ax, win, water=False); bar(fig, ax, cm, nm, lev, "water turbidity (Sentinel-2, 10 m, Dec 2024–Feb 2025): brown = murky")
        save(fig, name)
    nb["ndti_p90"] = f"{np.nanpercentile(t[m > 0], 90):.2f}"


def wetlands(nb):
    w, ext = img("wetland"); a, b = w["mndwi_1991"] > 0, w["mndwi_2023"] > 0
    for name, view in (("fig_wetlands.png", CITY), ("fig_wetlands_east.png", EAST)):
        fig, ax, win = base(view, (10, 8.0) if view == CITY else (10, 9.0))
        ax.imshow(np.where(a & ~b, 1, np.nan), extent=ext(a), cmap=ListedColormap([MADDER]), zorder=2, interpolation="nearest")
        ax.imshow(np.where(a & b, 1, np.nan), extent=ext(a), cmap=ListedColormap(["#2f5d7c"]), zorder=3, interpolation="nearest")
        ax.imshow(np.where(~a & b, 1, np.nan), extent=ext(a), cmap=ListedColormap(["#8fbf6a"]), zorder=3, interpolation="nearest")
        finish(ax, win, water=False)
        for c, t in ((MADDER, "water in 1989–93, gone by 2021–25"), ("#2f5d7c", "water in both"), ("#8fbf6a", "new water")):
            ax.scatter([], [], marker="s", s=140, color=c, label=t)
        ax.legend(loc="lower right", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=13).set_zorder(14)
        save(fig, name)
    px = 0.09                                                     # ha per 30 m pixel
    nb["water_1991_ha"], nb["water_2023_ha"] = f"{a.sum() * px:,.0f}", f"{b.sum() * px:,.0f}"
    nb["water_lost_ha"] = f"{(a & ~b).sum() * px:,.0f}"; nb["water_lost_pct"] = f"{(a & ~b).sum() / a.sum() * 100:.0f}%"
    nb["n_1991"], nb["n_2023"] = str(int(w["n_1991"])), str(int(w["n_2023"]))


def flood(nb):
    f, ext = img("flood"); a = f["flood"].astype(bool)
    wm, _ = water_mask()
    fig, ax, win = base(CITY)
    ax.imshow(np.where(a, 1, np.nan), extent=ext(a), cmap=ListedColormap(["#2c5d8a"]), zorder=3, interpolation="nearest")
    finish(ax, win)
    ax.scatter([], [], marker="s", s=140, color="#2c5d8a", label="open water after the late-August 2024 rain, dry in January–March")
    ax.scatter([], [], marker="s", s=140, color=WATERC, label="permanent water (WorldCover)")
    ax.legend(loc="lower right", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=12).set_zorder(14)
    save(fig, "fig_flood.png")
    nb["flood_km2"] = f"{a.sum() * 100 / 1e6:.0f}"; nb["flood_events"] = str(int(f["n_event"]))


if __name__ == "__main__":
    nb = {}
    for fn in (density, heat, wetlands, flood):       # rivers: turbidity cannot see the Buriganga's dark, chemical pollution
        try:
            fn(nb); print("done", fn.__name__, flush=True)
        except FileNotFoundError as e:
            print("missing data for", fn.__name__, e)
    (POST / "numbers.json").write_text(json.dumps(nb, indent=1), encoding="utf-8"); print(json.dumps(nb, indent=1))
