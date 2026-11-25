"""Figures and numbers for the azadi.asia post on the Astore road (posts/2026-12-astore), from kkh-hazard
(src/50_astore.py), on a hillshade of the 15 m Google GEM bare-earth terrain where available.

    python build/post_astore_figures.py          (eo environment)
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
import rasterio
from matplotlib.colors import BoundaryNorm, LightSource, ListedColormap
from rasterio.windows import from_bounds

DEV = Path.home() / "dev"; K = DEV / "kkh-hazard"; P = K / "data/processed"; HZ = DEV / "shared-geodata/data/third_pole/hazards"
POST = DEV / "third-pole/web/brand/azadi/posts/2026-12-astore"; POST.mkdir(parents=True, exist_ok=True)
PAPER, INK, STONE, MADDER, INDIGO, MARIGOLD = "#f7f7f4", "#211d1a", "#6b6358", "#9a3b32", "#24324a", "#d39b3a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3.2, foreground="white")]
CM = ListedColormap(["#4f8a5b", "#c9c26a", "#e8a04a", "#d2602f", "#8e1f1a"]); NM = BoundaryNorm([0, .2, .35, .5, .65, 1], 5)


def dem(bounds, res=15):
    """Bare-earth terrain for the window: GEM 15 m DTM if it covers it, else Copernicus GLO-30."""
    for f in (P / "dem_gem15_dtm_utm.vrt", P / "dem_glo30_utm.tif"):
        try:
            with rasterio.open(f) as s:
                w = from_bounds(*bounds, s.transform)
                a = s.read(1, window=w, boundless=True, fill_value=np.nan).astype("float32")
                if s.nodata is not None:
                    a[a == s.nodata] = np.nan
                if np.isfinite(a).mean() > .5:
                    return a, abs(s.res[0]), f.name
        except Exception:
            continue
    raise RuntimeError("no terrain for window")


def base(bounds, figsize=(10, 8)):
    z, res, src = dem(bounds)
    ls = LightSource(azdeg=315, altdeg=40)
    hs = ls.hillshade(np.nan_to_num(z, nan=np.nanmean(z)), vert_exag=1.2, dx=res, dy=res)
    fig, ax = plt.subplots(figsize=figsize)
    ext = (bounds[0], bounds[2], bounds[1], bounds[3])
    ax.imshow(hs, extent=ext, cmap="Greys_r", vmin=0, vmax=1, alpha=.85, zorder=0, interpolation="bilinear")
    ax.set_xlim(bounds[0], bounds[2]); ax.set_ylim(bounds[1], bounds[3]); ax.set_aspect("equal"); ax.axis("off")
    return fig, ax, src


def scale(ax, bounds):
    w = bounds[2] - bounds[0]; km = next(k for k in (10, 5, 2, 1, .5, .2) if k * 1000 <= w / 5)
    sx, sy = bounds[0] + .04 * w, bounds[1] + .04 * (bounds[3] - bounds[1])
    ax.plot([sx, sx + km * 1000], [sy, sy], color=INK, lw=3, solid_capstyle="butt", zorder=20)
    ax.text(sx + km * 500, sy + .015 * (bounds[3] - bounds[1]), f"{km:g} km", ha="center", fontsize=13, path_effects=HALO, zorder=20)


def road(ax, s, lw=5):
    for v0, v1 in zip([0, .2, .35, .5, .65], [.2, .35, .5, .65, 1.01]):
        g = s[(s.composite >= v0) & (s.composite < v1)]
        if len(g):
            g.plot(ax=ax, color=CM(NM((v0 + v1) / 2)), lw=lw, zorder=8)


def cbar(fig, ax):
    cax = ax.inset_axes([.55, .05, .42, .03])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=NM, cmap=CM), cax=cax, orientation="horizontal", ticks=[0, .2, .35, .5, .65, 1])
    cb.outline.set_visible(False); cb.ax.tick_params(labelsize=12)
    cax.set_title("combined hazard score of each 100 m of road", fontsize=12.5, loc="left", backgroundcolor=(1, 1, 1, .75))


def overview(nb):
    s = gpd.read_file(P / "astore_segments.gpkg", layer="segments"); hs = pd.read_csv(K / "outputs/astore_hotspots.csv")
    towns = gpd.read_file(P / "corridor.gpkg", layer="towns"); towns = towns[towns.road == "astore"]
    b = s.total_bounds; pad = 4000; bounds = (b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad)
    fig, ax, src = base(bounds, (8.4, 10))
    lk = gpd.read_file(HZ / "himag/Hi-MAG database/Hi_MAG_database_2017.shp").to_crs(s.crs).cx[bounds[0]:bounds[2], bounds[1]:bounds[3]]
    lk.plot(ax=ax, color="#2c6fa6", edgecolor="#2c6fa6", lw=.8, zorder=6)
    q = gpd.read_file(P / "inventories.gpkg", layer="quakes").to_crs(s.crs).cx[bounds[0]:bounds[2], bounds[1]:bounds[3]]
    q = q[q.mag >= 4]; ax.scatter(q.geometry.x, q.geometry.y, s=(q.mag - 3) ** 2.4 * 12, facecolor="none", edgecolor=INDIGO, lw=1, zorder=5)
    f = gpd.read_file(P / "inventories.gpkg", layer="faults").to_crs(s.crs).cx[bounds[0]:bounds[2], bounds[1]:bounds[3]]
    f.plot(ax=ax, color=MADDER, lw=1.6, linestyle=(0, (5, 2)), zorder=7)
    road(ax, s)
    for i, r in hs.head(5).reset_index(drop=True).iterrows():
        ax.text(r.x + 900, r.y, str(i + 1), fontsize=15, weight="bold", color=INK, path_effects=HALO, zorder=12)
    for _, t in towns.iterrows():
        ax.plot(t.geometry.x, t.geometry.y, "o", ms=8, mfc=PAPER, mec=INK, mew=1.5, zorder=13)
        ax.text(t.geometry.x + 900, t.geometry.y - 400, t.town.replace(" (KKH)", ", Karakoram Highway"), fontsize=14, path_effects=HALO, zorder=13)
    scale(ax, bounds); cbar(fig, ax)
    ax.plot([], [], color=MADDER, lw=1.6, ls=(0, (5, 2)), label="mapped active fault")
    ax.scatter([], [], s=60, facecolor="none", edgecolor=INDIGO, label="earthquake M4+, 1973–2025")
    ax.scatter([], [], marker="s", s=80, color="#2c6fa6", label="glacial lake, 2017")
    ax.legend(loc="upper right", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=12).set_zorder(15)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(POST / "fig_astore_overview.png", dpi=240); plt.close(fig)
    nb["terrain_src"] = src
    sm = json.loads((K / "outputs/astore_summary.json").read_text())
    nb.update({f"sm_{k.replace('.', '').replace('>', 'gt')}": v for k, v in sm.items()})
    nb["n_quakes_map"] = str(len(q)); nb["n_lakes_map"] = str(len(lk))


def zooms(nb):
    s = gpd.read_file(P / "astore_segments.gpkg", layer="segments"); hs = pd.read_csv(K / "outputs/astore_hotspots.csv").head(3)
    for i, r in hs.reset_index(drop=True).iterrows():
        half = 2500; bounds = (r.x - half, r.y - half * .8, r.x + half, r.y + half * .8)
        fig, ax, src = base(bounds, (10, 8))
        with rasterio.open(P / "terrain/slope.tif") as sl:
            w = from_bounds(*bounds, sl.transform); a = sl.read(1, window=w, boundless=True, fill_value=np.nan)
        ax.imshow(np.ma.masked_less(a, 35), extent=(bounds[0], bounds[2], bounds[1], bounds[3]), cmap=ListedColormap(["#c2412c"]),
                  alpha=.35, zorder=2, interpolation="nearest")
        with rasterio.open(P / "terrain/d8_acc.tif") as ac:
            w = from_bounds(*bounds, ac.transform); A = ac.read(1, window=w, boundless=True, fill_value=0) * 9e-4
        ax.imshow(np.where(A >= 1, 1, np.nan), extent=(bounds[0], bounds[2], bounds[1], bounds[3]), cmap=ListedColormap(["#2c6fa6"]), zorder=3, interpolation="nearest")
        road(ax, s.cx[bounds[0]:bounds[2], bounds[1]:bounds[3]], 7)
        scale(ax, bounds); cbar(fig, ax)
        ax.scatter([], [], marker="s", s=100, color="#c2412c", alpha=.5, label="slopes steeper than 35°")
        ax.scatter([], [], marker="s", s=100, color="#2c6fa6", label="streams draining over 1 km²")
        ax.legend(loc="upper left", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=12.5).set_zorder(15)
        fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(POST / f"fig_hotspot_{i + 1}.png", dpi=240); plt.close(fig)
        for k in ("from_km", "to_km", "near", "km_from_town", "dominant", "rockfall", "flood", "erosion", "glof"):
            nb[f"h{i + 1}_{k}"] = str(r[k])
        nb[f"h{i + 1}_measure"] = r.measure


def profile(nb):
    s = gpd.read_file(P / "astore_segments.gpkg", layer="segments").sort_values("km")
    fig, ax = plt.subplots(figsize=(10, 4.6))
    for col, c, lab in (("rockfall", "#9a3b32", "rockfall and landslide"), ("flood", "#2c6fa6", "flood and debris flow"),
                        ("erosion", "#d39b3a", "river bank erosion"), ("glof", "#4d2a7a", "glacial lake flood")):
        ax.plot(s.km, s[col].rolling(5, center=True, min_periods=1).mean(), color=c, lw=2, label=lab)
    for km, t in ((0, "KKH"), (48.5, "Astore"), (61.2, "Gorikot"), (105.5, "Chillum")):
        ax.axvline(km, color=STONE, lw=.8, ls=":"); ax.text(km, 1.03, t, ha="center", fontsize=12.5, transform=ax.get_xaxis_transform())
    ax.set_xlabel("km along the road from the Karakoram Highway", fontsize=13); ax.set_ylabel("hazard score (0–1)", fontsize=13)
    ax.set_ylim(0, 1); ax.set_xlim(0, 106); ax.spines[["top", "right"]].set_visible(False); ax.set_facecolor(PAPER)
    ax.legend(loc="upper right", fontsize=11.5, frameon=False, ncol=2)
    fig.tight_layout(); fig.savefig(POST / "fig_profile.png", dpi=240); plt.close(fig)


if __name__ == "__main__":
    import os; os.chdir(K)                  # the GEM-15 VRT lists its tiles relative to the kkh-hazard folder
    nb = {}
    for f in (overview, zooms, profile):
        f(nb); print("done", f.__name__, flush=True)
    (POST / "numbers.json").write_text(json.dumps(nb, indent=1, default=str), encoding="utf-8"); print(json.dumps(nb, indent=1, default=str))
