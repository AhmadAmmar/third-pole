"""Figures and numbers for two azadi.asia posts:
  posts/2026-12-thirdpole-ecology   ecology, habitat and community issues across the Third Pole, and what eco-socialist
                                     South Asian solidarity proposes.
  posts/2026-12-cop31                the Third Pole at COP31 (Antalya, 9-22 November 2026).
Data: Global Dam Watch v1.0 (CC BY 4.0, figshare 25988293); GLOF database v4.2 (glof_hma.csv); GBIF snow leopard
records (Panthera uncia, 383 with coordinates, 2026-11-25); Third Pole domain (shared-geodata, balanced variant).

    python build/post_ecology_figures.py      (eo environment)
"""
import json
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import contextily as cx
import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

DEV = Path.home() / "dev"; G = DEV / "shared-geodata/data"
POSTS = DEV / "third-pole/web/brand/azadi/posts"
PE = POSTS / "2026-12-thirdpole-ecology"; PC = POSTS / "2026-12-cop31"
for p in (PE, PC):
    p.mkdir(parents=True, exist_ok=True)
PAPER, INK, MADDER, INDIGO, MARIGOLD, GREEN = "#f2ead9", "#211d1a", "#9a3b32", "#24324a", "#d39b3a", "#3f6b4a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3, foreground="white")]
EA = "ESRI:102025"                                   # Asia North Albers equal area, for distances
LABELS = {"Kabul": (69.17, 34.53), "Islamabad": (73.05, 33.69), "Gilgit": (74.31, 35.92), "Srinagar": (74.80, 34.08),
          "Delhi": (77.21, 28.61), "Kathmandu": (85.32, 27.70), "Thimphu": (89.64, 27.47), "Lhasa": (91.11, 29.65),
          "Chengdu": (104.07, 30.66), "Kunming": (102.71, 25.04), "Urumqi": (87.62, 43.83), "Xining": (101.78, 36.62),
          "Dhaka": (90.41, 23.81), "Bishkek": (74.59, 42.87), "Dushanbe": (68.79, 38.56)}


def save(fig, path):
    import os, time
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); tmp = path.with_suffix(".tmp.png"); fig.savefig(tmp, dpi=240); plt.close(fig)
    for i in range(10):                                  # the file may be held open by an image viewer
        try:
            os.replace(tmp, path); break
        except OSError:
            time.sleep(1)
    print("wrote", path.name, flush=True)


def base(dom, figsize=(13, 9)):
    fig, ax = plt.subplots(figsize=figsize); ax.axis("off")
    b = dom.total_bounds; ax.set_xlim(b[0], b[2]); ax.set_ylim(b[1], b[3])
    cx.add_basemap(ax, source=cx.providers.Esri.WorldShadedRelief, zoom=5, attribution=False)
    dom.boundary.plot(ax=ax, color=INK, lw=1.2, ls="--", zorder=3)
    for n, (lo, la) in LABELS.items():
        x, y = gpd.GeoSeries.from_xy([lo], [la], crs=4326).to_crs(3857).iloc[0].coords[0]
        if b[0] < x < b[2] and b[1] < y < b[3]:
            ax.plot(x, y, "s", ms=4, color=INK, zorder=6); ax.text(x + 25000, y + 15000, n, fontsize=10, path_effects=HALO, zorder=6)
    return fig, ax


def main():
    nb = {}
    dom = gpd.read_file(G / "third_pole/domain_variants/third_pole_domain_balanced.geojson").to_crs(3857)
    # dams
    d = gpd.read_file(G / "global/gdw/GDW_v1_0.gdb", layer="GDW_barriers_v1_0").to_crs(3857)
    hull = gpd.read_file(G / "third_pole/domain_variants/third_pole_domain_balanced_convex_hull.geojson").to_crs(3857)
    d = d[d.within(hull.union_all())].copy()       # the mountains and the upper reaches of their rivers
    d["era"] = pd.cut(d.YEAR_DAM.where(d.YEAR_DAM > 0), [0, 1979, 1999, 2030], labels=["before 1980", "1980-1999", "2000 or later"])
    mw = d.POWER_MW.where(d.POWER_MW > 0)
    hgt = d.DAM_HGT_M.where(d.DAM_HGT_M > 0)
    nb.update({"dams_n": f"{len(d):,}", "dams_100m": f"{(hgt >= 100).sum():,}",
               "dams_2000_pct": f"{(d.era == '2000 or later').sum() / d.era.notna().sum() * 100:.0f}%",
               "dams_2000_n": f"{(d.era == '2000 or later').sum():,}", "dams_dated": f"{d.era.notna().sum():,}",
               "dams_noyear": f"{d.era.isna().sum():,}"})
    by = d.groupby("COUNTRY").size().sort_values(ascending=False); nb["dams_by_country"] = ", ".join(f"{k} {v}" for k, v in by.head(6).items())
    fig, ax = base(hull)
    dom.boundary.plot(ax=ax, color=INK, lw=1.2, ls="--", zorder=3)
    col = {"before 1980": "#7b7b7b", "1980-1999": INDIGO, "2000 or later": MADDER}
    for e, c in col.items():
        s = d[d.era == e]; ax.scatter(s.geometry.x, s.geometry.y, s=np.clip(s.DAM_HGT_M.fillna(0) ** 1.4 / 6, 6, 260), color=c, alpha=.75, edgecolor="white", lw=.4, zorder=4)
    s = d[d.era.isna()]; ax.scatter(s.geometry.x, s.geometry.y, s=6, color="#bbbbbb", zorder=3)
    h = [Line2D([], [], marker="o", ls="", color=c, ms=9, label=f"Built {e}") for e, c in col.items()] + \
        [Line2D([], [], marker="o", ls="", color="#bbbbbb", ms=5, label="Year not recorded")] + \
        [Line2D([], [], marker="o", ls="", color="#999", ms=m, label=f"{w} m high") for w, m in ((30, 4), (100, 9), (200, 15))]
    ax.legend(handles=h, loc="lower left", fontsize=11, facecolor=PAPER, edgecolor="none", ncol=2)
    ax.text(.99, .01, "Global Dam Watch v1.0; Esri shaded relief; dashed: high-mountain Third Pole", transform=ax.transAxes, ha="right", fontsize=9)
    save(fig, PE / "fig_dams.png")
    # outburst floods and dams near them
    gl = pd.read_csv(G / "third_pole/hazards/glof_hma.csv").dropna(subset=["Longitude", "Latitude"])
    gl = gpd.GeoDataFrame(gl, geometry=gpd.points_from_xy(gl.Longitude, gl.Latitude), crs=4326).to_crs(3857)
    gl = gl[gl.within(dom.union_all())]
    near = gpd.sjoin_nearest(d.to_crs(EA), gl.to_crs(EA)[["geometry"]], max_distance=30000, distance_col="km")
    nd = d.loc[near.index.unique()]
    nb.update({"glof_events_tp": f"{len(gl):,}", "dams_near_glof": f"{len(nd):,}", "dams_near_glof_2000": f"{(nd.era == '2000 or later').sum():,}"})
    fig, ax = base(hull)
    rec = gl.year >= 2000
    ax.scatter(gl.geometry.x[~rec], gl.geometry.y[~rec], s=14, color="#5f8fb3", alpha=.6, zorder=4)
    ax.scatter(gl.geometry.x[rec], gl.geometry.y[rec], s=18, color="#1f4e79", alpha=.9, zorder=4)
    ax.scatter(d.geometry.x, d.geometry.y, s=5, color="#999", zorder=3)
    ax.scatter(nd.geometry.x, nd.geometry.y, s=60, marker="^", color=MADDER, edgecolor="white", lw=.6, zorder=5)
    h = [Line2D([], [], marker="o", ls="", color="#5f8fb3", ms=6, label="Outburst flood before 2000"),
         Line2D([], [], marker="o", ls="", color="#1f4e79", ms=6, label="Outburst flood 2000 or later"),
         Line2D([], [], marker="^", ls="", color=MADDER, ms=9, label="Dam within 30 km of a recorded flood"),
         Line2D([], [], marker="o", ls="", color="#999", ms=4, label="Other dam")]
    ax.legend(handles=h, loc="lower left", fontsize=11, facecolor=PAPER, edgecolor="none")
    ax.text(.99, .01, "GLOF database v4.2 (Lützow et al.); Global Dam Watch v1.0", transform=ax.transAxes, ha="right", fontsize=9)
    save(fig, PE / "fig_glof_dams.png")
    # snow leopard records and dams
    sl = pd.DataFrame(json.load(open(G / "third_pole/species/gbif_panthera_uncia.json")))
    sl = gpd.GeoDataFrame(sl, geometry=gpd.points_from_xy(sl.lon, sl.lat), crs=4326).to_crs(3857)
    sl = sl[sl.within(dom.union_all()) & (sl.basis != "PRESERVED_SPECIMEN") | False]
    sl = sl[sl.within(dom.union_all())]
    nb.update({"sl_n": f"{len(sl):,}", "sl_since2010": f"{(sl.year >= 2010).sum():,}"})
    fig, ax = base(dom)
    ax.scatter(d.geometry.x, d.geometry.y, s=5, color="#999", zorder=3)
    ax.scatter(sl.geometry.x, sl.geometry.y, s=40, color=GREEN, edgecolor="white", lw=.6, zorder=5)
    h = [Line2D([], [], marker="o", ls="", color=GREEN, ms=8, label="Snow leopard record (GBIF)"), Line2D([], [], marker="o", ls="", color="#999", ms=4, label="Dam")]
    ax.legend(handles=h, loc="lower left", fontsize=11, facecolor=PAPER, edgecolor="none")
    ax.text(.99, .01, "GBIF occurrences, 25 Nov 2026: where people recorded the cat, not where it lives", transform=ax.transAxes, ha="right", fontsize=9)
    save(fig, PE / "fig_snowleopard.png")
    drivers(nb)
    json.dump(nb, open(PE / "numbers.json", "w"), indent=1); print(nb)
    # reuse earlier figures (copied so each post folder is self-contained)
    for src, dst in (("2026-12-cryosphere/fig_snow_map.png", "fig_snow.png"), ("2026-12-cryosphere/fig_lakes.png", "fig_lakes.png"),
                     ("2026-12-cryosphere/fig_glofs.png", "fig_glofs.png"), ("2026-12-cryosphere/fig_permafrost.png", "fig_permafrost.png"),
                     ("2026-12-groundwater/fig_gw_units.png", "fig_groundwater.png"), ("2026-12-astore/fig_astore_overview.png", "fig_astore.png"),
                     ("2026-12-air-map/15_pm25_districts.png", "fig_air.png")):
        if (POSTS / src).exists():
            shutil.copy(POSTS / src, PE / dst); shutil.copy(POSTS / src, PC / dst)
    for f in ("fig_dams.png", "fig_glof_dams.png", "fig_drivers.png"):
        shutil.copy(PE / f, PC / f)


def drivers(nb):
    """Which problems trace to which drivers, and how strong the evidence is. Rows: issue; columns: global emissions,
    regional emissions and land use, local extraction and policy. 3 = strong published attribution, 2 = moderate, 1 = suggested,
    0 = none. Bold where we measured the problem ourselves."""
    rows = [("Glacier loss", 3, 2, 0, "GRACE (ours); Hugonnet 2021; IPCC AR6"), ("Snow-cover decline", 3, 2, 0, "MODIS (ours); black carbon studies"),
            ("Glacial lakes and outburst floods", 2, 1, 2, "Hi-MAG; GLOF DB; exposure"),
            ("Permafrost thaw", 3, 0, 1, "Obu 2019; road cuts"), ("Groundwater depletion", 0, 0, 3, "GRACE (ours); Rodell 2009"),
            ("Winter smog", 0, 3, 2, "Sentinel-5P, MODIS (ours)"), ("River fragmentation by dams", 0, 2, 3, "Global Dam Watch (ours)"),
            ("Landslides on roads", 1, 0, 3, "Astore (ours); Froude and Petley 2018"), ("City land sinking", 0, 0, 3, "InSAR Karachi, Lahore (ours)"),
            ("2022 Indus floods", 2, 0, 2, "WWA 2022; embankments")]
    ours = {"Glacier loss", "Snow-cover decline", "Groundwater depletion", "Winter smog", "River fragmentation by dams", "Landslides on roads", "City land sinking"}
    cols = ["Global\nemissions", "Regional\nemissions,\nland use", "Local\nextraction,\npolicy"]
    fig, ax = plt.subplots(figsize=(13, 9))
    cmap = {0: "#efe7d6", 1: "#e9c98f", 2: "#d0894a", 3: "#9a3b32"}; word = {0: "", 1: "suggested", 2: "moderate", 3: "strong"}
    for i, (n, *v, src) in enumerate(rows):
        y = len(rows) - i
        ax.text(-.1, y, n, ha="right", va="center", fontsize=14, weight="bold" if n in ours else "normal")
        for j, s in enumerate(v):
            ax.add_patch(plt.Rectangle((j + .04, y - .42), .92, .84, color=cmap[s]))
            ax.text(j + .5, y, word[s], ha="center", va="center", fontsize=11.5, color="white" if s >= 2 else INK)
        ax.text(3.15, y, src, va="center", fontsize=10.5, color="#5a524a")
    for j, c in enumerate(cols):
        ax.text(j + .5, len(rows) + 1.0, c, ha="center", va="center", fontsize=11.5)
    ax.set_xlim(-4.2, 6.6); ax.set_ylim(-.2, len(rows) + 1.7); ax.axis("off")
    ax.text(-4.1, -.05, "Bold: measured in our own satellite work. Strength = published attribution of the cause.", fontsize=10.5, color="#5a524a")
    save(fig, PE / "fig_drivers.png")


if __name__ == "__main__":
    main()
