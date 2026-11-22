"""Slide-shaped figures for the azadi.asia air-map post (posts/2026-12-air-map), from the same prepared layers as the
QGIS project (south-asia-smog src/70_qgis_prep.py): the map fills the slide width and the legend sits underneath in
large type, instead of an A3 layout with a narrow legend column.

    python build/post_airmap_figures.py          (eo environment)
"""
from pathlib import Path

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import rasterio
from matplotlib.colors import BoundaryNorm, ListedColormap

DEV = Path.home() / "dev"
Q = DEV / "south-asia-smog/data/qgis"; G = Q / "smog_layers.gpkg"
POST = DEV / "third-pole/web/brand/azadi/posts/2026-12-air-map"
NE = DEV / "shared-geodata/data/natural_earth"
PAPER, INK, STONE, SEA = "#f2ead9", "#211d1a", "#6b6358", "#c3d3dc"
CRS = "+proj=laea +lon_0=79 +lat_0=22 +datum=WGS84 +units=m"
SEQ = ["#fbecc9", "#f6cf8e", "#ee9f5c", "#d96b3c", "#b33b2e", "#7c1f1f", "#4a0f14"]
DIV = ["#2c5d8a", "#7fa7c9", "#efe8d6", "#e89a7a", "#b33b2e"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 16, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3, foreground=PAPER)]
CITIES = {"Karachi": (67.01, 24.86), "Lahore": (74.35, 31.55), "Delhi": (77.21, 28.63), "Mumbai": (72.88, 19.08),
          "Kolkata": (88.36, 22.57), "Dhaka": (90.41, 23.81), "Kabul": (69.17, 34.53), "Lucknow": (80.95, 26.85),
          "Kathmandu": (85.32, 27.72), "Quetta": (67.0, 30.18), "Zaranj": (61.88, 30.96), "Patna": (85.14, 25.59)}
W, E, S, N = 60.5, 93, 15, 37        # Pakistan, the Indo-Gangetic Plain, Bangladesh, the dusty west; landscape for slides


def frame(figsize=(10, 7.0)):
    land = gpd.read_file(NE / "ne_50m_land.geojson").cx[50:110, 0:45].to_crs(CRS)
    fig, ax = plt.subplots(figsize=figsize); ax.set_facecolor(SEA)
    land.plot(ax=ax, color="#e9e3d6", lw=0, zorder=0)
    from pyproj import Transformer
    t = Transformer.from_crs(4326, CRS, always_xy=True)
    xs, ys = t.transform([W, E, W, E, 79, 79], [S, S, N, N, S, N])
    ax.set_xlim(min(xs) + 2e5, max(xs) - 2e5); ax.set_ylim(min(ys) + 1e5, max(ys) - 1.5e5); ax.set_aspect("equal"); ax.axis("off")
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim()                  # sea as a filled panel: axis("off") hides the face colour
    ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, color=SEA, zorder=-1))
    return fig, ax, land, t


def finish(fig, ax, land, t, cm=None, norm=None, ticks=None, label="", legend=None, fmt="{:g}"):
    land.boundary.plot(ax=ax, color=INK, lw=.9, zorder=5)
    for n, (lo, la) in CITIES.items():
        x, y = t.transform(lo, la); ax.plot(x, y, "o", ms=6, mfc=PAPER, mec=INK, mew=1.3, zorder=8)
        ax.text(x + 4e4, y + 3e4, n, fontsize=14, path_effects=HALO, zorder=9)
    if cm is not None:                                       # legend inside the map, over the Arabian Sea
        cax = ax.inset_axes([.03, .06, .40, .035])
        cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cm), cax=cax, orientation="horizontal", ticks=ticks)
        cb.outline.set_visible(False); cb.ax.tick_params(labelsize=14)
        cax.set_title(label, fontsize=14, loc="left", pad=6, wrap=True)
        cb.ax.set_xticklabels([fmt.format(v) for v in ticks])
    if legend:
        ax.legend(handles=legend, loc="lower left", bbox_to_anchor=(.0, .2) if cm is not None else (0, 0), frameon=True,
                  facecolor=PAPER, edgecolor="none", fontsize=14).set_zorder(10)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)


def raster(name, file, levels, cols, label, fmt="{:g}", extra=None):
    fig, ax, land, t = frame()
    with rasterio.open(Q / file) as r:
        a = r.read(1); b = r.bounds
    from rasterio.warp import reproject, Resampling, calculate_default_transform
    with rasterio.open(Q / file) as r:
        tr, w, h = calculate_default_transform(r.crs, CRS, r.width, r.height, *r.bounds)
        dst = np.full((h, w), np.nan, "float32")
        reproject(rasterio.band(r, 1), dst, dst_transform=tr, dst_crs=CRS, resampling=Resampling.bilinear, dst_nodata=np.nan)
    from rasterio.features import rasterize                      # land only: the sea keeps its own colour
    onland = rasterize(((g, 1) for g in land.geometry), out_shape=dst.shape, transform=tr).astype(bool)
    dst[~onland] = np.nan
    cm, norm = ListedColormap(cols), BoundaryNorm(levels, len(cols))
    ax.imshow(np.ma.masked_invalid(dst), extent=(tr.c, tr.c + w * tr.a, tr.f + h * tr.e, tr.f), cmap=cm, norm=norm, zorder=1,
              interpolation="nearest", alpha=.92)
    leg = extra(ax, t) if extra else None
    finish(fig, ax, land, t, cm, norm, levels, label, leg, fmt)
    fig.savefig(POST / f"{name}.png", dpi=200); plt.close(fig)


def districts(name, field, levels, cols, label, layer="districts_pm25", fmt="{:g}"):
    fig, ax, land, t = frame()
    d = gpd.read_file(G, layer=layer).to_crs(CRS)
    cm, norm = ListedColormap(cols), BoundaryNorm(levels, len(cols))
    d.plot(ax=ax, column=field, cmap=cm, norm=norm, lw=.15, edgecolor="#f7f1e4", zorder=1)
    finish(fig, ax, land, t, cm, norm, levels, label, None, fmt)
    fig.savefig(POST / f"{name}.png", dpi=200); plt.close(fig)


def points(layer, cats, field):
    from matplotlib.lines import Line2D
    def draw(ax, t):
        g = gpd.read_file(G, layer=layer).to_crs(CRS); hs = []
        for val, lab, col, ms, mk in cats:
            s = g[g[field] == val]
            ax.scatter(s.geometry.x, s.geometry.y, s=ms, c=col, marker=mk, edgecolor=INK, lw=.6, zorder=7)
            hs.append(Line2D([], [], marker=mk, ls="", mfc=col, mec=INK, ms=(ms ** .5) * .9, label=f"{lab} ({len(s)})"))
        return hs
    return draw


def plants_and(hot):
    def draw(ax, t):
        p = gpd.read_file(G, layer="power_plants").to_crs(CRS); p = p[p.fuel == "Coal"]
        ax.scatter(p.geometry.x, p.geometry.y, s=p.mw / 60, facecolor="none", edgecolor=INK, lw=.8, zorder=6)
        from matplotlib.lines import Line2D
        return points(hot, [("coal power", "hotspot at a coal plant", "#c2412c", 110, "o"),
                            ("gas/oil power", "at a gas or oil plant", "#e6a23f", 110, "o"),
                            ("city", "at a city", "#2c5d8a", 110, "s"),
                            ("unattributed", "no listed source", "#9a948a", 110, "D")], "class")(ax, t) + \
            [Line2D([], [], marker="o", ls="", mfc="none", mec=INK, ms=11, label="coal plant (size = capacity)")]
    return draw


def monitors_map():
    fig, ax, land, t = frame()
    m = gpd.read_file(G, layer="monitors").to_crs(CRS)
    ref = m["monitor"].astype(str).str.lower().isin(["true", "1"])
    ax.scatter(m[~ref].geometry.x, m[~ref].geometry.y, s=14, c="#e6a23f", edgecolor=INK, lw=.3, zorder=6)
    ax.scatter(m[ref].geometry.x, m[ref].geometry.y, s=20, c="#2c5d8a", edgecolor=INK, lw=.3, zorder=7)
    from matplotlib.lines import Line2D
    leg = [Line2D([], [], marker="o", ls="", mfc="#2c5d8a", mec=INK, ms=9, label=f"reference monitor ({ref.sum():,})"),
           Line2D([], [], marker="o", ls="", mfc="#e6a23f", mec=INK, ms=9, label=f"low-cost sensor ({(~ref).sum():,})")]
    finish(fig, ax, land, t, legend=leg)
    fig.savefig(POST / "19_monitors.png", dpi=200); plt.close(fig)


if __name__ == "__main__":
    districts("15_pm25_districts", "pm25_popw", [0, 15, 25, 35, 50, 75, 100, 140], SEQ,
              "PM2.5, population-weighted, µg/m³, 2022 (WHO annual guideline: 5)")
    districts("17_life_years", "life_years_lost", [0, 1, 2, 3, 4, 6, 9, 13], SEQ, "years of life expectancy lost (AQLI), 2022")
    districts("18_asthma_no2", "af_child_asthma", [0, .05, .1, .15, .2, .25, .3, .4], SEQ,
              "share of new childhood asthma cases due to NO₂, 2025", "districts_no2", "{:.0%}")
    raster("10_no2_hotspots", "no2_mean_2019_2025.tif", [5, 10, 15, 25, 40, 60, 90], SEQ[:6],
           "NO₂ column, µmol/m², mean 2019–2025 (Sentinel-5P)", extra=plants_and("hotspots_no2"))
    raster("09_so2_sources", "so2_mean_2019_2025.tif", [0, 20, 50, 100, 150, 200, 300], SEQ[:6],
           "SO₂ column, µmol/m², mean 2019–2025 (Sentinel-5P)", extra=plants_and("hotspots_so2"))
    raster("12_dust", "uvai_mean_2019_2025.tif", [-1, -.5, 0, .5, 1, 1.5], ["#e2dccd", "#efe6cf", "#f2cf9a", "#e0864f", "#a8321f"], "UV aerosol index, 2019–2025: above 0 = dust or smoke", "{:+g}")
    raster("04_no2_change", "no2_change.tif", [-6, -2, 0, 2, 6, 12], DIV, "NO₂ change, 2025 minus 2019, µmol/m²", "{:+g}")
    raster("13_fires_november", "fire_nov_2019_2025.tif", [1, 5, 15, 40, 100, 200, 340], SEQ[:6], "fire pixels per 0.1° cell, November mean 2019–2025")
    monitors_map()
    print("done")
