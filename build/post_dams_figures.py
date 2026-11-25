"""Figures for posts/2026-12-indus-dams: Tarbela, Neelum-Jhelum and Diamer-Bhasha, and the newer dams of the upper Indus.
Drawn 7.2 in wide with text of 11 pt or more, so labels stay at least 22 px tall on a phone.

    python build/post_dams_figures.py      (eo environment)

Data: shared-geodata/data/pakistan/indus_dams_additions.csv (our additions, each with sources); Global Dam Watch v1.0;
commons-city outputs: neelum_check.csv and neelum_<year>.npz (03_neelum_check.py), diamer_reservoir.* and
diamer_overture_buildings_flooded.gpkg (04_diamer_reservoir.py).
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import contextily as cx
import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LightSource, ListedColormap
from matplotlib.lines import Line2D

DEV = Path.home() / "dev"; G = DEV / "shared-geodata/data"; CC = DEV / "commons-city"
P = DEV / "third-pole/web/brand/azadi/posts/2026-12-indus-dams"; P.mkdir(parents=True, exist_ok=True)
PAPER, INK, MADDER, INDIGO, MARIGOLD, WATER = "#f7f7f4", "#211d1a", "#9a3b32", "#24324a", "#d39b3a", "#2f6f9f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3, foreground="white")]


def save(fig, name):
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(P / name, dpi=300); plt.close(fig); print("wrote", name, flush=True)


def overview(nb):
    a = pd.read_csv(G / "pakistan/indus_dams_additions.csv")
    a = gpd.GeoDataFrame(a, geometry=gpd.points_from_xy(a.lon, a.lat), crs=4326).to_crs(3857)
    b = gpd.GeoSeries.from_xy([71.3, 74.6], [33.0, 36.15], crs=4326).to_crs(3857).total_bounds
    gdw = gpd.read_file(G / "global/gdw/GDW_v1_0.gdb", layer="GDW_barriers_v1_0", bbox=(71.3, 33.0, 74.6, 36.15)).to_crs(3857)
    fig, ax = plt.subplots(figsize=(7.2, 6.9)); ax.axis("off"); ax.set_xlim(b[0], b[2]); ax.set_ylim(b[1], b[3])
    cx.add_basemap(ax, source=cx.providers.Esri.WorldShadedRelief, zoom=8, attribution=False)
    ax.scatter(gdw.geometry.x, gdw.geometry.y, s=30, color="#7b7b7b", edgecolor="white", lw=.6, zorder=4)
    col = lambda s: MADDER if ("shut" in s or "flooded" in s) else (MARIGOLD if "construction" in s else INDIGO)
    i, p = a.set_index("name").loc["Neelum-Jhelum intake (Nauseri)"].geometry, a.set_index("name").loc["Neelum-Jhelum powerhouse (Chattar Kalas)"].geometry
    ax.annotate("", (p.x, p.y), (i.x, i.y), arrowprops=dict(arrowstyle="->", color=MADDER, lw=2, ls="--"), zorder=5)
    short = {"Neelum-Jhelum intake (Nauseri)": "Neelum-Jhelum\nintake", "Neelum-Jhelum powerhouse (Chattar Kalas)": "powerhouse",
             "Diamer-Bhasha Dam": "Diamer-Bhasha", "Dasu Dam": "Dasu", "Tarbela Dam": "Tarbela", "Mohmand Dam": "Mohmand",
             "Karot Dam": "Karot", "Suki Kinari Dam": "Suki Kinari", "Patrind Dam": "Patrind", "Golen Gol": "Golen Gol"}
    off = {"Diamer-Bhasha Dam": (8000, 9000), "Dasu Dam": (-8000, -16000), "Tarbela Dam": (8000, -14000), "Patrind Dam": (-8000, 3000),
           "Neelum-Jhelum powerhouse (Chattar Kalas)": (-8000, -12000), "Suki Kinari Dam": (8000, 3000)}
    for _, r in a.iterrows():
        ax.scatter(r.geometry.x, r.geometry.y, s=110, marker="D", color=col(r.status_2026), edgecolor="white", lw=1.2, zorder=6)
        dx, dy = off.get(r["name"], (8000, 3000))
        ax.text(r.geometry.x + dx, r.geometry.y + dy, short[r["name"]], fontsize=14, ha="left" if dx > 0 else "right", path_effects=HALO, zorder=7)
    h = [Line2D([], [], marker="D", ls="", ms=9, color=INDIGO, mec="white", label="Operating"),
         Line2D([], [], marker="D", ls="", ms=9, color=MARIGOLD, mec="white", label="Under construction"),
         Line2D([], [], marker="D", ls="", ms=9, color=MADDER, mec="white", label="Shut or damaged, 2024-26"),
         Line2D([], [], marker="o", ls="", ms=7, color="#7b7b7b", mec="white", label="Dam in Global Dam Watch")]
    ax.legend(handles=h, loc="lower left", fontsize=12.5, facecolor=PAPER, edgecolor="none")
    save(fig, "fig_overview.png")
    nb["added_dams"] = int((a.in_global_dam_watch_v1 == "no").sum())


def neelum(nb):
    d = pd.read_csv(CC / "outputs/pakistan/neelum_check.csv")
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    c = {"before": "#7b7b7b", "partial": "#7b7b7b", "running": MADDER, "shut": WATER}
    ax.bar(d.winter, d.water_ha_below_intake, color=[c[s] for s in d.plant], width=.7)
    for x, v, n in zip(range(len(d)), d.water_ha_below_intake, d.scenes):
        ax.text(x, v + 2, f"{v:.0f}", ha="center", fontsize=11)
    ax.set_ylabel("open water below the intake, hectares"); ax.set_ylim(0, 185)
    ax.tick_params(axis="x", rotation=45, labelsize=11); ax.spines[["top", "right"]].set_visible(False)
    h = [Line2D([], [], marker="s", ls="", ms=11, color=c[k], label=l) for k, l in (("before", "Before the plant"), ("running", "Plant running"), ("shut", "Plant shut"))]
    ax.legend(handles=h, loc="upper right", fontsize=11, frameon=False, ncol=3, bbox_to_anchor=(1, 1.12))
    fig.subplots_adjust(left=.12, right=.98, top=.9, bottom=.2); fig.savefig(P / "fig_neelum_bars.png", dpi=300); plt.close(fig); print("wrote bars")
    run = d[d.plant == "running"].water_ha_below_intake; pre = d[d.plant.isin(["before", "partial"])].water_ha_below_intake; shut = d[d.plant == "shut"].water_ha_below_intake
    nb.update({"nj_pre": f"{pre.mean():.0f}", "nj_run": f"{run.mean():.0f}", "nj_shut": f"{shut.mean():.0f}",
               "nj_drop": f"{(1 - run.mean() / pre.mean()) * 100:.0f}%", "nj_run_lo": f"{run.min():.0f}", "nj_run_hi": f"{run.max():.0f}"})
    # map: winter 2021 (running) vs 2026 (shut) along the diverted reach
    w = {}
    for y in (2021, 2026):
        z = np.load(CC / f"data/pakistan/neelum_{y}.npz"); t = z["transform"]; w[y] = z["ndwi"] > 0
    ext = (t[2], t[2] + w[2026].shape[1] * t[0], t[5] + w[2026].shape[0] * t[4], t[5])
    from pyproj import Transformer
    from rasterio.features import geometry_mask
    import os, sys
    os.environ.setdefault("OSM_CONFIG_FILE", str(Path(sys.executable).parent / "Library/share/gdal/osmconf.ini"))
    import pyogrio
    T = Transformer.from_crs(4326, 32643, always_xy=True)
    l = pyogrio.read_dataframe(DEV / "AhmadAmmar.github.io/guides/study-area/notebooks/data/pakistan-latest.osm.pbf", layer="lines", bbox=(73.42, 34.30, 73.90, 34.62))
    riv = l[(l.waterway == "river") & l.name.fillna("").str.contains("Neelum|Kishanganga|\u0646\u06cc\u0644\u0645", regex=True)].to_crs(32643)
    nx, ny = T.transform(73.718, 34.397)
    down = riv.clip((riv.total_bounds[0], riv.total_bounds[1], nx, riv.total_bounds[3]))      # west of the intake = the diverted reach
    buf = down.buffer(120).union_all()
    from affine import Affine
    keep = ~geometry_mask([buf], out_shape=w[2026].shape, transform=Affine(*t[:6]))
    rgb = np.full(w[2026].shape + (3,), 0.93)
    rgb[keep] = (0.80, 0.78, 0.74)                                        # the river corridor, no water
    both = keep & w[2021] & w[2026]; only26 = keep & w[2026] & ~w[2021]; only21 = keep & w[2021] & ~w[2026]
    rgb[both] = (0.18, 0.44, 0.62); rgb[only26] = (0.83, 0.61, 0.23); rgb[only21] = (0.55, 0.35, 0.55)
    bx = down.total_bounds; x0, x1, y0, y1 = bx[0] - 1500, nx + 2500, bx[1] - 1500, bx[3] + 1500
    fig, ax = plt.subplots(figsize=(7.2, 7.2 * (y1 - y0) / (x1 - x0))); ax.imshow(rgb, extent=ext, interpolation="nearest"); ax.axis("off")
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
    for n, lo, la, dy in (("Nauseri intake", 73.718, 34.397, 900), ("Muzaffarabad", 73.47, 34.37, 900)):
        x, y = T.transform(lo, la)
        ax.plot(x, y, "o", ms=6, mfc=PAPER, mec=INK); ax.text(x, y + dy, n, fontsize=11.5, ha="center", path_effects=HALO)
    h = [Line2D([], [], marker="s", ls="", ms=11, color=(0.18, 0.44, 0.62), label="Water in both winters"),
         Line2D([], [], marker="s", ls="", ms=11, color=(0.83, 0.61, 0.23), label="Water only with the plant shut (2026)"),
         Line2D([], [], marker="s", ls="", ms=11, color=(0.55, 0.35, 0.55), label="Water only with the plant running (2021)")]
    ax.legend(handles=h, loc="lower right", fontsize=11, facecolor=PAPER, edgecolor="none")
    sx = x0 + 800; ax.plot([sx, sx + 2000], [y0 + 700] * 2, color=INK, lw=3); ax.text(sx + 1000, y0 + 1000, "2 km", ha="center", fontsize=11)
    save(fig, "fig_neelum_map.png")


def diamer(nb):
    z = np.load(CC / "data/pakistan/diamer_reservoir.npz"); t = z["transform"]; dem, res = z["z"], z["res"]
    r = json.load(open(CC / "outputs/pakistan/diamer_reservoir.json", encoding="utf-8"))
    ext = (t[2], t[2] + dem.shape[1] * t[0], t[5] + dem.shape[0] * t[4], t[5])
    hs = LightSource(315, 40).hillshade(np.nan_to_num(dem, nan=np.nanmean(dem)), vert_exag=1.5, dx=30, dy=30)
    fig, ax = plt.subplots(figsize=(7.2, 4.4)); ax.axis("off")
    ax.imshow(hs, extent=ext, cmap="gray", vmin=-.1, vmax=1.3)
    ax.imshow(np.where(res, 1, np.nan), extent=ext, cmap=ListedColormap([WATER]), alpha=.8, interpolation="nearest")
    b = gpd.read_file(CC / "data/pakistan/diamer_overture_buildings_flooded.gpkg").to_crs(32643)
    ax.scatter(b.centroid.x, b.centroid.y, s=1.5, color=MARIGOLD, zorder=4)
    k = gpd.read_file(CC / "data/pakistan/diamer_kkh.gpkg").to_crs(32643); k.plot(ax=ax, color=INK, lw=1.2, ls="--", zorder=3)
    rp = gpd.read_file(CC / "data/pakistan/diamer_reservoir.gpkg").to_crs(32643); bb = rp.total_bounds
    ax.set_xlim(bb[0] - 3000, bb[2] + 3000); ax.set_ylim(bb[1] - 6000, bb[3] + 6000)
    from pyproj import Transformer
    T = Transformer.from_crs(4326, 32643, always_xy=True)
    for n, lo, la, dy in (("Dam", 73.738, 35.522, -3500), ("Chilas", 74.10, 35.42, -3500), ("Thalpan", 74.12, 35.43, 2200), ("Jalipur", 74.42, 35.53, 2200)):
        x, y = T.transform(lo, la); ax.plot(x, y, "o", ms=6, mfc=PAPER, mec=INK, zorder=6); ax.text(x, y + dy, n, fontsize=11.5, ha="center", path_effects=HALO, zorder=6)
    h = [Line2D([], [], marker="s", ls="", ms=11, color=WATER, label="Reservoir at 1,160 m (modelled)"),
         Line2D([], [], marker="o", ls="", ms=6, color=MARIGOLD, label="Building footprint"),
         Line2D([], [], color=INK, ls="--", lw=1.5, label="Karakoram Highway")]
    ax.legend(handles=h, loc="lower right", fontsize=11, facecolor=PAPER, edgecolor="none")
    sx = bb[0]; ax.plot([sx, sx + 10000], [bb[1] - 4500] * 2, color=INK, lw=3); ax.text(sx + 5000, bb[1] - 3700, "10 km", ha="center", fontsize=11)
    save(fig, "fig_diamer.png")
    nb.update({"db_km2": f"{r['area_km2']:.0f}", "db_kkh_km": f"{r['kkh_km_flooded']:.0f}", "db_buildings": f"{r['overture_buildings_flooded']:,}",
               "db_google": f"{r['overture_sources'].get('Google Open Buildings', 0):,}", "db_ms": f"{r['overture_sources'].get('Microsoft ML Buildings', 0):,}",
               "db_osm": f"{r['overture_sources'].get('OpenStreetMap', 0):,}", "db_places": ", ".join(r["osm_places_flooded"])})


if __name__ == "__main__":
    nb = {}
    overview(nb); neelum(nb); diamer(nb)
    json.dump(nb, open(P / "numbers.json", "w"), indent=1); print(nb)
