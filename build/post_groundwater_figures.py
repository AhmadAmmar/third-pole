"""Slide-shaped figures for the azadi.asia Third Pole groundwater post (posts/2026-12-groundwater), drawn from the
south-asia-groundwater outputs (GRACE/GRACE-FO ensemble by region, glacier loss removed; Hugonnet et al. 2021).

    python build/post_groundwater_figures.py        (eo environment)
"""
import json
from pathlib import Path

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import xarray as xr
from matplotlib.colors import BoundaryNorm, ListedColormap

DEV = Path.home() / "dev"; GW = DEV / "south-asia-groundwater"
POST = DEV / "third-pole/web/brand/azadi/posts/2026-12-groundwater"; POST.mkdir(parents=True, exist_ok=True)
NE = DEV / "shared-geodata/data/natural_earth"
PAPER, INK, STONE, SEA = "#f7f7f4", "#211d1a", "#6b6358", "#c3d3dc"
CRS = "+proj=laea +lon_0=80 +lat_0=27 +datum=WGS84 +units=m"
BREAKS = [-4, -3, -2, -1, -.25, .25, 1, 2, 3]
COLS = ["#5a2116", "#9a3b32", "#cf6a3a", "#f0b45a", "#f7f7f4", "#a9c4d4", "#5f8fb3", "#2c5d8a"]
CM, NORM = ListedColormap(COLS), BoundaryNorm(BREAKS, len(COLS))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3, foreground="white")]
VIEW = (60, 102, 8, 39)


def frame(figsize=(10, 7.2), view=None):
    V = view or VIEW
    from pyproj import Transformer
    t = Transformer.from_crs(4326, CRS, always_xy=True)
    xs, ys = t.transform([V[0], V[1], V[0], V[1], 80, 80], [V[2], V[2], V[3], V[3], V[2], V[3]])
    fig, ax = plt.subplots(figsize=figsize)
    pad = 6e5 if view is None else 1e5
    ax.set_xlim(min(xs) + pad, max(xs) - pad); ax.set_ylim(min(ys) + pad / 3, max(ys) - pad / 3); ax.set_aspect("equal"); ax.axis("off")
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
    ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, color=SEA, zorder=-2))
    land = gpd.read_file(NE / "ne_50m_land.geojson").cx[40:120, -5:55].to_crs(CRS)
    land.plot(ax=ax, color="#e9e3d6", lw=0, zorder=-1)
    return fig, ax, land


def colourbar(fig, ax, label):
    cax = ax.inset_axes([.03, .06, .6, .035])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=NORM, cmap=CM), cax=cax, orientation="horizontal", ticks=[-4, -2, -1, 0, 1, 2, 3])
    cb.outline.set_visible(False); cb.ax.tick_params(labelsize=13); cb.ax.set_xticklabels(["−4", "−2", "−1", "0", "+1", "+2", "+3"])
    cax.set_title(label, fontsize=13.5, loc="left")


def units():
    u = gpd.read_file(GW / "outputs/qgis/groundwater.gpkg", layer="units").to_crs(CRS)
    u["geometry"] = u.buffer(3000).buffer(-3000); u["res"] = u.resolvable.astype(str) == "True"
    return u


def unit_map(col, name, label, figsize=(10, 7.2), labels=True):
    fig, ax, land = frame(figsize); u = units()
    u.plot(ax=ax, column=col, cmap=CM, norm=NORM, edgecolor="white", lw=.7, zorder=1)
    u[~u.res].plot(ax=ax, facecolor="none", edgecolor="#333333", hatch="////", lw=.5, zorder=2)
    land.boundary.plot(ax=ax, color=INK, lw=.7, zorder=3)
    if labels:
        for _, r in u.iterrows():
            c = r.geometry.representative_point()
            ax.text(c.x, c.y, f"{r[col]:+.1f}", fontsize=12.5, ha="center", va="center", weight="bold", path_effects=HALO, zorder=5)
    colourbar(fig, ax, label)
    ax.add_patch(plt.Rectangle((0, 0), 0, 0, facecolor="none", edgecolor="#333", hatch="////", label="too small for the satellites to resolve alone"))
    ax.legend(loc="upper right", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=12)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(POST / name, dpi=200); plt.close(fig)


def periods():
    fig, axs = plt.subplots(1, 3, figsize=(10, 4.2)); u = units()
    from pyproj import Transformer
    t = Transformer.from_crs(4326, CRS, always_xy=True)
    xs, ys = t.transform([62, 92, 62, 92], [8, 8, 37, 37])
    land = gpd.read_file(NE / "ne_50m_land.geojson").cx[40:120, -5:55].to_crs(CRS)
    for ax, col, title in zip(axs, ["trend_2002_2009", "trend_2010_2017", "trend_2018_latest"], ["2002–2009", "2010–2017", "2018–2025"]):
        ax.set_xlim(min(xs), max(xs)); ax.set_ylim(min(ys), max(ys)); ax.set_aspect("equal"); ax.axis("off")
        x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim(); ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, color=SEA, zorder=-2))
        land.plot(ax=ax, color="#e9e3d6", lw=0, zorder=-1)
        u.plot(ax=ax, column=col, cmap=CM, norm=NORM, edgecolor="white", lw=.4, zorder=1)
        u[~u.res].plot(ax=ax, facecolor="none", edgecolor="#333333", hatch="////", lw=.3, zorder=2)
        ax.set_title(title, fontsize=17)
    cax = fig.add_axes([.12, .14, .76, .04])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=NORM, cmap=CM), cax=cax, orientation="horizontal", ticks=[-4, -2, -1, 0, 1, 2, 3])
    cb.outline.set_visible(False); cb.ax.tick_params(labelsize=13); cb.ax.set_xticklabels(["−4", "−2", "−1", "0", "+1", "+2", "+3"])
    cb.set_label("groundwater change, cm of water a year", fontsize=14)
    fig.subplots_adjust(left=0, right=1, top=.93, bottom=.27, wspace=.02); fig.savefig(POST / "fig_gw_periods.png", dpi=200); plt.close(fig)


def glaciers():
    fig, ax, land = frame((10, 6.0), (68, 100, 26, 40))
    g = xr.open_dataset(GW / "data/processed/glacier_cmyr_0p5.nc"); v = g[list(g.data_vars)[0]]
    lon, lat = np.meshgrid(v.lon.values, v.lat.values)
    from pyproj import Transformer
    from pyproj import Transformer
    X, Y = Transformer.from_crs(4326, CRS, always_xy=True).transform(lon, lat)
    a = np.where(v.values < -0.05, v.values, np.nan)
    lev = [-30, -10, -3, -1, -.05]; cm = ListedColormap(["#2a1446", "#4d2a7a", "#8a6bb0", "#c9bde0"]); nm = BoundaryNorm(lev, 4)
    ax.pcolormesh(X, Y, a, cmap=cm, norm=nm, shading="nearest", zorder=1)
    land.boundary.plot(ax=ax, color=INK, lw=.7, zorder=3)
    riv = gpd.read_file(NE / "ne_50m_rivers_lake_centerlines.geojson")
    riv[riv.name.isin(["Indus", "Ganges", "Brahmaputra", "Yarlung", "Sutlej", "Karnali", "Amu Darya"])].to_crs(CRS).plot(ax=ax, color="#2f5d7c", lw=1.3, zorder=2)
    tr = Transformer.from_crs(4326, CRS, always_xy=True)
    for n, (lo, la) in {"Gilgit": (74.31, 35.92), "Leh": (77.58, 34.16), "Kathmandu": (85.32, 27.72), "Lhasa": (91.11, 29.65),
                        "Thimphu": (89.64, 27.47), "Kabul": (69.17, 34.53), "Delhi": (77.21, 28.63), "Kashgar": (75.99, 39.47)}.items():
        x, y = tr.transform(lo, la); ax.plot(x, y, "o", ms=6, mfc=PAPER, mec=INK, mew=1.3, zorder=8)
        ax.text(x + 3e4, y + 2e4, n, fontsize=13, path_effects=HALO, zorder=9)
    for n, (lo, la) in {"KARAKORAM": (76.5, 35.6), "HIMALAYA": (84.5, 28.9), "TIBETAN PLATEAU": (88, 33), "HINDU KUSH": (70.5, 35.6)}.items():
        x, y = tr.transform(lo, la); ax.text(x, y, n, fontsize=13, color=STONE, style="italic", ha="center", path_effects=HALO, zorder=9)
    cax = ax.inset_axes([.03, .06, .44, .035])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=nm, cmap=cm), cax=cax, orientation="horizontal", ticks=lev)
    cb.outline.set_visible(False); cb.ax.tick_params(labelsize=13); cb.ax.set_xticklabels(["−30", "−10", "−3", "−1", "0"])
    cax.set_title("glacier ice lost, cm of water a year over each 50 km cell, 2000–2019", fontsize=13, loc="left")
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(POST / "fig_gw_glaciers.png", dpi=200); plt.close(fig)


def volumes(nb):
    t = pd.read_csv(GW / "outputs/units_trends.csv"); w = t[t.period.str.startswith("whole")].copy()
    w["unit"] = w.unit.str.replace(" (West Bengal, Bangladesh)", "", regex=False)
    w = w.sort_values("km3_yr")
    fig, ax = plt.subplots(figsize=(10, 6.8))
    c = [("#9a3b32" if r.hi95 < 0 else "#2c5d8a" if r.lo95 > 0 else "#b7aea0") for r in w.itertuples()]
    ax.barh(w.unit, w.km3_yr, color=c)
    ax.axvline(0, color=INK, lw=.8); ax.set_xlabel("groundwater change, cubic kilometres a year, 2002–2025", fontsize=14)
    ax.tick_params(axis="y", labelsize=12.5); ax.spines[["top", "right"]].set_visible(False); ax.set_facecolor(PAPER)
    ax.text(.02, .97, "red: loss beyond the uncertainty; grey: within it; blue: gain", transform=ax.transAxes, ha="left", va="top", fontsize=12.5, color=STONE)
    fig.tight_layout(); fig.savefig(POST / "fig_gw_volumes.png", dpi=200); plt.close(fig)
    loss = w[w.hi95 < 0]
    nb["gw_loss_km3"] = f"{-loss.km3_yr.sum():.0f}"; nb["gw_loss_units"] = str(len(loss))
    for name, key in (("Indian Punjab, Haryana, Delhi", "ipun"), ("Pakistan Punjab", "ppun"), ("Rajasthan", "raj"), ("Uttar Pradesh", "up"),
                      ("Afghanistan", "afg"), ("Nepal", "nep"), ("Sindh", "sindh"), ("Tibet (Xizang)", "tib")):
        q = w[w.unit.str.startswith(name)]
        if len(q):
            r = q.iloc[0]; nb[f"gw_{key}"] = f"{r.trend_cm_yr:+.1f}"; nb[f"gw_{key}_km3"] = f"{r.km3_yr:+.1f}"
    p = t[t.unit.str.startswith("Indian Punjab")].set_index("period").trend_cm_yr
    nb["ipun_0209"], nb["ipun_1017"], nb["ipun_18"] = f"{p.iloc[0]:.1f}", f"{p.iloc[1]:.1f}", f"{p.iloc[2]:.1f}"
    p = t[t.unit == "Pakistan Punjab"].set_index("period").trend_cm_yr
    nb["ppun_0209"], nb["ppun_1017"], nb["ppun_18"] = f"{p.iloc[0]:.1f}", f"{p.iloc[1]:.1f}", f"{p.iloc[2]:.1f}"
    g = w[w.glacier_removed_cm_yr < -0.05]
    nb["glacier_units"] = ", ".join(g.unit.tolist())


if __name__ == "__main__":
    nb = {}
    unit_map("trend_whole", "fig_gw_units.png", "groundwater change, cm of water a year, 2002–2025")
    periods(); glaciers(); volumes(nb)
    (POST / "numbers.json").write_text(json.dumps(nb, indent=1), encoding="utf-8"); print(json.dumps(nb, indent=1))
