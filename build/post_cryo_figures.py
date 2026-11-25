"""Slide-shaped figures for the azadi.asia post on the Third Pole's snow, ice and hazards (posts/2026-12-cryosphere).

    python build/post_cryo_figures.py        (eo environment)

Snow       uib-snow-cover outputs/atlas_summary.csv (MODIS snow duration 2001-2025, Sen slope, Mann-Kendall, FDR q)
           and data/regions/tp_regions_v2.geojson; cleared for public use by the author on 2026-11-22.
Lakes      Hi-MAG annual glacial lake inventory 2008-2017, 30 m (Chen et al. 2021, Zenodo 4275164).
GLOFs      Glacial Lake Outburst Flood Database v4.2 (Zenodo 23370149), records within 60-105 E, 25-45 N.
Permafrost Obu et al. (2019) Northern Hemisphere permafrost zonation 2000-2016 (PANGAEA 888600).
Glaciers   Hugonnet et al. (2021) via south-asia-groundwater glacier_cmyr_0p5.nc (shown in the groundwater post).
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
from matplotlib.colors import BoundaryNorm, ListedColormap
from pyproj import Transformer

DEV = Path.home() / "dev"; H = DEV / "shared-geodata/data/third_pole/hazards"; U = DEV / "uib-snow-cover"
POST = DEV / "third-pole/web/brand/azadi/posts/2026-12-cryosphere"; POST.mkdir(parents=True, exist_ok=True)
NE = DEV / "shared-geodata/data/natural_earth"
PAPER, INK, STONE, SEA, LAND = "#f7f7f4", "#211d1a", "#6b6358", "#c3d3dc", "#e9e3d6"
CRS = "+proj=laea +lon_0=85 +lat_0=35 +datum=WGS84 +units=m"
TR = Transformer.from_crs(4326, CRS, always_xy=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3, foreground="white")]
VIEW = (63, 104, 25, 45)
TOWNS = {"Gilgit": (74.31, 35.92), "Leh": (77.58, 34.16), "Kathmandu": (85.32, 27.72), "Lhasa": (91.11, 29.65),
         "Kabul": (69.17, 34.53), "Bishkek": (74.59, 42.87), "Kashgar": (75.99, 39.47), "Xining": (101.78, 36.62),
         "Thimphu": (89.64, 27.47), "Delhi": (77.21, 28.63)}


def frame(figsize=(10, 6.0), view=VIEW, towns=True):
    xs, ys = TR.transform([view[0], view[1], view[0], view[1], 85, 85], [view[2], view[2], view[3], view[3], view[2], view[3]])
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(min(xs) + 2e5, max(xs) - 2e5); ax.set_ylim(min(ys) + 1e5, max(ys) - 1e5); ax.set_aspect("equal"); ax.axis("off")
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()
    ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, color=SEA, zorder=-2))
    gpd.read_file(NE / "ne_50m_land.geojson").cx[40:130, 0:60].to_crs(CRS).plot(ax=ax, color=LAND, lw=0, zorder=-1)
    if towns:
        for n, (lo, la) in TOWNS.items():
            x, y = TR.transform(lo, la)
            if x0 < x < x1 and y0 < y < y1:
                ax.plot(x, y, "o", ms=6, mfc=PAPER, mec=INK, mew=1.3, zorder=20)
                ax.text(x + 3e4, y + 2e4, n, fontsize=13, path_effects=HALO, zorder=21)
    return fig, ax


def save(fig, name, bottom=0):
    fig.subplots_adjust(left=0, right=1, top=1, bottom=bottom); fig.savefig(POST / name, dpi=200); plt.close(fig)


def snow(nb):
    s = pd.read_csv(U / "outputs/atlas_summary.csv").set_index("range")
    r = gpd.read_file(U / "data/regions/tp_regions_v2.geojson").to_crs(CRS)
    r = r[(r.level == "range") & r.unit.isin(s.index)]; col = "unit"       # the six ranges, not divisions or sub-basins
    r["trend"] = r[col].map(s.sen_days_decade)
    fig, ax = frame()
    lev = [-6, -4, -2, 0, 2, 4, 6]; cm = ListedColormap(["#7c1f1f", "#c2412c", "#eba57a", "#bcd2e0", "#6f9cc2", "#2c5d8a"]); nm = BoundaryNorm(lev, 6)
    r.plot(ax=ax, column="trend", cmap=cm, norm=nm, edgecolor="white", lw=.8, zorder=1)
    for _, q in r.iterrows():
        c = q.geometry.representative_point()
        ax.text(c.x, c.y, f"{q[col]}\n{q.trend:+.1f}", fontsize=12.5, ha="center", va="center", weight="bold", path_effects=HALO, zorder=5)
    cax = ax.inset_axes([.03, .07, .45, .035])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=nm, cmap=cm), cax=cax, orientation="horizontal", ticks=lev)
    cb.outline.set_visible(False); cb.ax.tick_params(labelsize=13)
    cax.set_title("change in days with snow cover, per decade, 2001–2025", fontsize=13, loc="left")
    save(fig, "fig_snow_map.png")
    fig, ax = plt.subplots(figsize=(10, 5.2))
    o = s.sort_values("sen_days_decade")
    ax.barh(o.index, o.sen_days_decade, color=["#2c5d8a" if v > 0 else "#c2412c" for v in o.sen_days_decade], height=.55)
    for i, (lo, hi) in enumerate(zip(o.ci_lo, o.ci_hi)):
        ax.plot([lo, hi], [i, i], color=INK, lw=2)
    ax.axvline(0, color=INK, lw=.8); ax.set_xlabel("days of snow cover per decade, with 95% range", fontsize=14)
    ax.spines[["top", "right"]].set_visible(False); ax.set_facecolor(PAPER); ax.tick_params(labelsize=14)
    fig.tight_layout(); fig.savefig(POST / "fig_snow_bars.png", dpi=200); plt.close(fig)
    nb["snow_k"] = f"{s.loc['Karakoram', 'sen_days_decade']:+.1f}"; nb["snow_h"] = f"{s.loc['Himalaya', 'sen_days_decade']:+.1f}"
    nb["snow_ts"] = f"{s.loc['Tian Shan', 'sen_days_decade']:+.1f}"; nb["snow_tp"] = f"{s.loc['Tibetan Plateau', 'sen_days_decade']:+.1f}"
    nb["snow_pmin"] = f"{s.mk_p.min() * 100:.0f}%"
    nb["warm_lo"], nb["warm_hi"] = f"{s.warm_t_C_decade.min():.1f}", f"{s.warm_t_C_decade.max():.1f}"
    sf = s.drop("Tibetan Plateau").snowfall_pct_decade
    nb["snowfall_lo"], nb["snowfall_hi"] = f"{-sf.max():.1f}", f"{-sf.min():.1f}"


def lakes(nb):
    a = gpd.read_file(H / "himag/Hi-MAG database/Hi_MAG_database_2008.shp")
    b = gpd.read_file(H / "himag/Hi-MAG database/Hi_MAG_database_2017.shp")
    # new = a 2017 lake that overlaps no 2008 lake (lake IDs are not stable between the annual inventories)
    hit = gpd.sjoin(b[["geometry"]], a[["geometry"]], predicate="intersects", how="left")
    old_idx = hit.index[hit["index_right"].notna()].unique()
    new = b.drop(index=old_idx)
    fig, ax = frame()
    for g, col, sz, z in ((b.loc[old_idx], "#2c5d8a", 3, 2), (new, "#d39b3a", 6, 3)):
        c = g.to_crs(CRS).geometry.centroid; ax.scatter(c.x, c.y, s=sz, c=col, lw=0, zorder=z)
    ax.scatter([], [], s=40, c="#2c5d8a", label=f"lake already there in 2008 ({len(old_idx):,})")
    ax.scatter([], [], s=40, c="#d39b3a", label=f"new lake by 2017, overlapping none from 2008 ({len(new):,})")
    ax.legend(loc="lower left", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=13, markerscale=1.5)
    save(fig, "fig_lakes.png")
    nb["lakes_2008"], nb["lakes_2017"], nb["lakes_new"] = f"{len(a):,}", f"{len(b):,}", f"{len(new):,}"
    nb["lake_area_2008"], nb["lake_area_2017"] = f"{a.GL_Area.sum() / 1e6:,.0f}", f"{b.GL_Area.sum() / 1e6:,.0f}"   # m2 -> km2
    nb["lake_area_pct"] = f"{(b.GL_Area.sum() / a.GL_Area.sum() - 1) * 100:.0f}%"
    nb["lakes_pct"] = f"{(len(b) / len(a) - 1) * 100:.0f}%"


def glofs(nb):
    g = pd.read_csv(H / "glof_hma.csv").dropna(subset=["Longitude", "Latitude"])
    g["era"] = pd.cut(g.year, [0, 1989, 2009, 2100], labels=["before 1990", "1990–2009", "2010–2025"])
    fig, ax = frame()
    cols = {"before 1990": "#b7aea0", "1990–2009": "#e0864f", "2010–2025": "#9a3b32"}
    for era, c in cols.items():
        q = g[g.era == era]; x, y = TR.transform(q.Longitude.values, q.Latitude.values)
        ax.scatter(x, y, s=26, c=c, edgecolor=INK, lw=.3, zorder=5, label=f"{era} ({len(q):,})")
    ax.legend(loc="lower left", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=13, title="recorded outburst floods", title_fontsize=13)
    save(fig, "fig_glofs.png")
    nb["glof_n"] = f"{len(g):,}"; nb["glof_2010"] = f"{int((g.year >= 2010).sum()):,}"; nb["glof_pre1990"] = f"{int((g.year < 1990).sum()):,}"
    for k, n in (("Karakoram", "k"), ("Inner Tibet", "it"), ("W Tien Shan", "wts")):
        nb[f"glof_{n}"] = str(int((g.Mountain_range_Region == k).sum()))
    nb["glof_pk"] = str(int((g.Country == "Pakistan").sum())); nb["glof_ice"] = f"{int((g.Lake_type == 'ice').sum()):,}"
    nb["glof_moraine"] = str(int((g.Lake_type == "moraine").sum()))


def permafrost(nb):
    p = gpd.read_file(H / "perzones/UiO_PEX_PERZONES_5.0_20181128_2000_2016_NH.shp")
    from shapely.geometry import box
    bb = gpd.GeoSeries([box(VIEW[0], VIEW[2], VIEW[1], VIEW[3])], crs=4326).to_crs(p.crs).iloc[0]
    p = p[p.intersects(bb)].to_crs(CRS)
    fig, ax = frame()
    cols = {"Cont": ("#24324a", "continuous, over 90% of the ground"), "Discon": ("#5f7fa6", "discontinuous, 50–90%"),
            "Spora": ("#9fb9d1", "sporadic, 10–50%"), "Isol": ("#d3dfe9", "isolated patches, under 10%")}
    for k, (c, lab) in cols.items():
        q = p[p.EXTENT == k]
        if len(q):
            q.plot(ax=ax, color=c, lw=0, zorder=1)
        ax.scatter([], [], marker="s", s=120, c=c, label=lab)
    ax.legend(loc="lower left", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=12.5, title="permafrost, 2000–2016", title_fontsize=13)
    save(fig, "fig_permafrost.png")
    area = p.assign(a=p.area / 1e6).groupby("EXTENT").a.sum()
    nb["pf_cont_mkm2"] = f"{area.get('Cont', 0) / 1e6:.2f}"; nb["pf_all_mkm2"] = f"{area.sum() / 1e6:.2f}"


def karakoram(nb):
    """Glacier mass change by range (Hugonnet et al. 2021, 2000-2019, 0.5 degree grid in cm water a year over each cell,
    via south-asia-groundwater) beside snow-cover trend and warm-season warming (uib-snow-cover), one row per range."""
    import xarray as xr
    from rasterio.features import rasterize
    from rasterio.transform import from_origin
    g = xr.open_dataset(DEV / "south-asia-groundwater/data/processed/glacier_cmyr_0p5.nc"); v = g[list(g.data_vars)[0]]
    lat, lon = v.lat.values, v.lon.values
    T = from_origin(lon.min() - .25, lat.max() + .25, .5, .5)
    a = v.values[::-1] if lat[0] < lat[-1] else v.values              # rows north to south for the transform
    r = gpd.read_file(U / "data/regions/tp_regions_v2.geojson"); r = r[r.level == "range"]
    s = pd.read_csv(U / "outputs/atlas_summary.csv").set_index("range")
    rows = []
    for _, q in r.iterrows():
        if q.unit not in s.index:
            continue
        m = rasterize([(q.geometry, 1)], out_shape=a.shape, transform=T).astype(bool)
        rows.append({"range": q.unit, "glacier": np.nanmean(np.where(m & (a < -0.01), a, np.nan)),
                     "snow": s.loc[q.unit, "sen_days_decade"], "warm": s.loc[q.unit, "warm_t_C_decade"],
                     "snowfall": s.loc[q.unit, "snowfall_pct_decade"]})
    d = pd.DataFrame(rows).set_index("range").sort_values("glacier")
    fig, axs = plt.subplots(1, 3, figsize=(10, 5.4), sharey=True)
    for ax, col, lab, c in ((axs[0], "glacier", "glacier loss in glacier cells,\ncm of water a year", "#4d2a7a"),
                            (axs[1], "snow", "snow-cover days\nper decade", None),
                            (axs[2], "warm", "warm-season warming,\n°C per decade", "#c2412c")):
        cols = [("#2c5d8a" if x > 0 else "#c2412c") if c is None else c for x in d[col]]
        cols = ["#d39b3a" if i == "Karakoram" else cc for i, cc in zip(d.index, cols)]
        ax.barh(d.index, d[col], color=cols, height=.6); ax.axvline(0, color=INK, lw=.8)
        ax.set_xlabel(lab, fontsize=13); ax.spines[["top", "right"]].set_visible(False); ax.set_facecolor(PAPER); ax.tick_params(labelsize=13)
    fig.tight_layout(); fig.savefig(POST / "fig_karakoram.png", dpi=200); plt.close(fig)
    k = d.loc["Karakoram"]; o = d.drop("Karakoram")
    nb["kk_glacier"] = f"{k.glacier:.1f}"; nb["kk_glacier_others"] = f"{o.glacier.min():.1f} to {o.glacier.max():.1f}"
    nb["kk_rank"] = str(int((d.glacier < k.glacier).sum()) + 1)
    nb["kk_warm"] = f"{k.warm:.2f}"; nb["kk_snowfall"] = f"{-k.snowfall:.1f}"
    d.round(2).to_csv(POST / "karakoram_table.csv")


if __name__ == "__main__":
    nb = {}
    for f in (snow, lakes, glofs, permafrost, karakoram):
        f(nb); print("done", f.__name__, flush=True)
    (POST / "numbers.json").write_text(json.dumps(nb, indent=1), encoding="utf-8"); print(json.dumps(nb, indent=1))
