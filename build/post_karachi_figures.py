"""Figures and numbers for the azadi.asia Karachi overview post (posts/2026-12-karachi), in the v3 palette.

    python build/post_karachi_figures.py          (eo environment; run when the data change, not when the text changes)

Writes into the post folder: fig_people.png, fig_heat.png, fig_sea.png, fig_sinking.png, fig_transit.png,
fig_waste.png and numbers.json (every number the text quotes; slides.tex refers to {{name}}).

Sources (all from the commons-city Karachi strand, outputs/karachi, 100 m grid, UTM 42N):
  layers_people.tif   GHSL population 2020
  layers_heat.tif     Landsat 8/9 surface temperature, April-June median 2019-2024
  layers_landcover.tif ESA WorldCover 2021 fractions (tree, mangrove)
  exposure.tif        connected-bathtub inundation at high tide: today, 2100 SSP5-8.5 with 10 mm/yr local subsidence
  exposure_scenarios.csv, heat_exposure.csv, baseline_towns.csv, transit_coverage.csv, insar_towns.csv
  insar_velocity.tif  Sentinel-1 InSAR vertical velocity, January 2023 to January 2025 (HyP3 + MintPy)
  karachi_vectors.gpkg towns (HDX COD-AB), waterways; karachi_transit.gpkg existing and committed lines
Point locations: OpenStreetMap (landfills: Gond Pass named, Jam Chakro = mapped landfill beside Surjani; Hub Dam);
treatment plants placed at their neighbourhoods (TP-I Haroonabad/SITE, TP-II Mehmoodabad, TP-III Mauripur).
Figures without local data (water supply, waste, sewage, mangrove extent) are quoted from the sources named in the slides.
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
from matplotlib.colors import BoundaryNorm, ListedColormap
from pyproj import Transformer

DEV = Path.home() / "dev"
POST = DEV / "third-pole/web/brand/azadi/posts/2026-12-karachi"; POST.mkdir(parents=True, exist_ok=True)
CC = DEV / "commons-city/outputs/karachi"
PAPER, INK, INDIGO, MADDER, MARIGOLD, STONE = "#f2ead9", "#211d1a", "#24324a", "#9a3b32", "#d39b3a", "#6b6358"
SEA, LAND, MANGROVE = "#c9d6dc", "#ece4d2", "#3f6b4a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "axes.edgecolor": STONE, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.facecolor": PAPER, "axes.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3.5, foreground=PAPER)]
TO_UTM = Transformer.from_crs(4326, 32642, always_xy=True)
VIEW = (66.80, 67.45, 24.78, 25.06)       # lon/lat window: the city from Hawkes Bay to Port Qasim and Malir


CENSUS_2017, CENSUS_2023 = 16.02e6, 20.3e6     # Karachi Division, PBS 6th and 7th censuses (as reported by Dawn, Aug 2023)
YEAR_NOW = 2026
GROWTH = (CENSUS_2023 / CENSUS_2017) ** (1 / 6)  # about 4.0% a year, the 2017-2023 census rate


def karachi_mask():
    """True on 100 m cells inside the 18 Karachi towns (HDX COD-AB, pre-2022 boundaries; same outer limit)."""
    from rasterio.features import rasterize
    t = gpd.read_file(CC / "karachi_vectors.gpkg", layer="towns").to_crs(32642)
    t = t[t.adm2_name.str.contains("Karachi")]
    with rasterio.open(CC / "layers_people.tif") as r:
        return rasterize(((g, 1) for g in t.geometry), out_shape=r.shape, transform=r.transform).astype(bool)


def pop_now():
    """People per 100 m cell in YEAR_NOW: GHSL's 2020-2030 pattern interpolated to 2023, scaled so Karachi Division
    sums to the 2023 census, then grown at the 2017-2023 census rate. Censuses in Karachi are disputed as undercounts,
    so this is a floor, not a ceiling."""
    p20, _ = band("layers_people.tif", "pop2020_ghsl"); p30, _ = band("layers_people.tif", "pop2030_ghsl")
    p23 = np.nan_to_num(p20 + .3 * (p30 - p20))
    k = karachi_mask()
    return p23 * CENSUS_2023 / p23[k].sum() * GROWTH ** (YEAR_NOW - 2023)


def band(f, name):
    with rasterio.open(CC / f) as r:
        a = r.read(list(r.descriptions).index(name) + 1).astype(float)
        if r.nodata is not None:
            a[a == r.nodata] = np.nan
        return a, r.bounds


def sea_mask():
    """Sea and permanent water: cells outside the land DEM (no data in exposure.tif 'sea') or water in >= 50% of
    JRC Global Surface Water observations."""
    s, _ = band("exposure.tif", "sea"); w, _ = band("layers_flood.tif", "water_occ")
    return np.isnan(s) | (w >= 50)


def utm(lon, lat):
    return TO_UTM.transform(lon, lat)


def base(figsize=(10, 5.0)):
    """Axes over the city window with the sea, town boundaries, Karachi's two rivers and a 10 km scale bar."""
    fig, ax = plt.subplots(figsize=figsize)
    (x0, y0), (x1, y1) = utm(VIEW[0], VIEW[2]), utm(VIEW[1], VIEW[3])
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal"); ax.axis("off")
    sea, b = sea_mask(), band("exposure.tif", "sea")[1]
    ax.imshow(np.where(sea, np.nan, 1), extent=(b.left, b.right, b.bottom, b.top), cmap=ListedColormap([LAND]),
              zorder=0, interpolation="nearest")
    ax.imshow(np.where(sea, 1, np.nan), extent=(b.left, b.right, b.bottom, b.top), cmap=ListedColormap([SEA]),
              zorder=5, interpolation="nearest")          # drawn above data layers so the coast stays crisp
    return fig, ax, (x0, y0, x1, y1)


ROADS = {  # OSM name pattern -> label; the label sits on the longest piece of the road inside the window
    "Shahrah.e.Faisal": "Shahrah-e-Faisal", "^Korangi Road": "Korangi Road", "University Road": "University Road",
    "Rashid Minhas": "Rashid Minhas Road", "National Highway": "National Highway", "Lyari Expressway": "Lyari Expressway",
    "Super Highway|M-9|Motorway": "Super Highway (M-9)", "Northern Bypass": "Northern Bypass",
}


def main_roads(ax, win):
    """Trunk and primary roads as thin lines; the arteries in ROADS named along their longest segment."""
    s = gpd.read_file(CC / "karachi_vectors.gpkg", layer="streets").to_crs(32642)
    s = s[s.highway.isin(["motorway", "trunk", "primary"])]
    s.plot(ax=ax, color="#8a7f70", lw=.9, alpha=.8, zorder=6)
    x0, y0, x1, y1 = win
    for pat, lab in ROADS.items():
        r = s[s.name.fillna("").str.contains(pat, regex=True)].cx[x0:x1, y0:y1]
        if r.empty:
            continue
        g = r.geometry.length.idxmax(); line = r.geometry[g]
        p = line.interpolate(.3, normalized=True); q = line.interpolate(.35, normalized=True)
        ang = np.degrees(np.arctan2(q.y - p.y, q.x - p.x))
        ang = ang - 180 if ang > 90 else ang + 180 if ang < -90 else ang
        ax.text(p.x, p.y, lab, fontsize=10.5, color="#5e5548", rotation=ang, rotation_mode="anchor", ha="center",
                va="bottom", style="italic", path_effects=HALO, zorder=8)


def finish(ax, win, towns=True, rivers=True, scale=True, roads=True):
    x0, y0, x1, y1 = win
    if towns:
        t = gpd.read_file(CC / "karachi_vectors.gpkg", layer="towns").to_crs(32642)
        t.boundary.plot(ax=ax, color=INK, lw=.45, alpha=.55, zorder=6)
    if rivers:
        w = gpd.read_file(CC / "karachi_vectors.gpkg", layer="waterways").to_crs(32642)
        col = next((c for c in ("name", "name_en") if c in w.columns), None)
        if col:
            w = w[w[col].fillna("").str.contains("Lyari|Malir|لیاری|ملیر", regex=True)]
        w.plot(ax=ax, color="#4a6f8a", lw=1.3, zorder=6)
    if roads:
        main_roads(ax, win)
    if scale:
        sx, sy = x0 + .04 * (x1 - x0), y0 + .05 * (y1 - y0)
        ax.plot([sx, sx + 10000], [sy, sy], color=INK, lw=3, solid_capstyle="butt", zorder=9)
        ax.text(sx + 5000, sy + .015 * (y1 - y0), "10 km", ha="center", fontsize=13, zorder=9)


def label(ax, lon, lat, text, dx=0, dy=0, size=14, dot=True, ha="left", color=INK, style="normal"):
    x, y = utm(lon, lat)
    if dot:
        ax.plot(x, y, "o", ms=7, mfc=PAPER, mec=INK, mew=1.5, zorder=10)
    ax.text(x + dx, y + dy, text, fontsize=size, ha=ha, color=color, style=style, path_effects=HALO, zorder=11)


def places(ax, skip=()):
    for lon, lat, t, ha, dx in ((67.03, 24.85, "Saddar", "left", 700), (67.13, 24.84, "Korangi", "left", 700),
                                (66.99, 24.79, "Keamari", "right", -700), (67.20, 24.89, "Malir", "left", 700),
                                (67.06, 24.97, "North Karachi", "left", 700), (66.97, 24.93, "Orangi", "right", -700)):
        if t not in skip:
            label(ax, lon, lat, t, dx=dx, ha=ha, size=13)
    label(ax, 66.90, 24.805, "Arabian Sea", dot=False, size=15, color="#335a74", style="italic")


def colorbar_below(fig, ax, cm, norm, ticks, text):
    cax = fig.add_axes([.2, .1, .6, .025])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cm), cax=cax, orientation="horizontal", ticks=ticks)
    cb.outline.set_visible(False); cb.ax.tick_params(labelsize=13); cb.set_label(text, fontsize=13)


def save(fig, name):
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.2)
    fig.savefig(POST / name, dpi=220); plt.close(fig)


def people(nb):
    b = band("layers_people.tif", "pop2020_ghsl")[1]; p = pop_now()   # people per 100 m cell, YEAR_NOW
    dens = p / 1.0                                             # 1 ha cell -> people per hectare
    fig, ax, win = base()
    levels = [1, 50, 150, 300, 500, 800, 3000]
    cols = ["#efe0c4", "#e3c08a", "#cf9655", "#b0663a", "#86402a", "#5a2116"]
    cm, norm = ListedColormap(cols), BoundaryNorm(levels, len(cols))
    ax.imshow(np.ma.masked_less(dens, 1), extent=(b.left, b.right, b.bottom, b.top), cmap=cm, norm=norm, zorder=2,
              interpolation="nearest")
    finish(ax, win); places(ax)
    colorbar_below(fig, ax, cm, norm, levels, f"people per hectare, {YEAR_NOW} (census 2023, GHSL pattern)")
    save(fig, "fig_people.png")
    t = pd.read_csv(CC / "baseline_towns.csv"); k = t[t.karachi]
    nb["pop_now_m"] = f"{p[karachi_mask()].sum() / 1e6:.1f}"
    nb["pop_year"] = str(YEAR_NOW)
    nb["census_2023_m"] = f"{CENSUS_2023 / 1e6:.1f}"
    nb["growth_pct"] = f"{(GROWTH - 1) * 100:.1f}"
    top = k.sort_values("density_per_ha_urban", ascending=False).iloc[0]
    from rasterio.features import rasterize                   # people per hectare of urban land, YEAR_NOW, by town
    tw = gpd.read_file(CC / "karachi_vectors.gpkg", layer="towns").to_crs(32642)
    tw = tw[tw.adm2_name.str.contains("Karachi")].reset_index(drop=True)
    with rasterio.open(CC / "layers_people.tif") as r:
        ids = rasterize(((g, i + 1) for i, g in enumerate(tw.geometry)), out_shape=r.shape, transform=r.transform)
    dens_t = {tw.adm3_name[i]: p[ids == i + 1].sum() / (k.set_index("town").loc[tw.adm3_name[i], "urban_km2"] * 100)
              for i in range(len(tw)) if tw.adm3_name[i] in set(k.town)}
    top_t = max(dens_t, key=dens_t.get)
    nb["densest_town"], nb["densest_per_ha"] = top_t.replace(" Town", ""), f"{dens_t[top_t]:,.0f}"


def heat(nb):
    lst, b = band("layers_heat.tif", "lst_landsat")
    tree, _ = band("layers_landcover.tif", "tree")
    fig, ax, win = base()
    levels = [36, 40, 42, 44, 46, 48, 52]
    cols = ["#f1e3c0", "#e9c77f", "#dc9f4f", "#c76f34", "#a14527", "#6e2418"]
    cm, norm = ListedColormap(cols), BoundaryNorm(levels, len(cols))
    ax.imshow(np.ma.masked_where(sea_mask() | np.isnan(lst), lst), extent=(b.left, b.right, b.bottom, b.top), cmap=cm,
              norm=norm, zorder=2, interpolation="nearest")
    finish(ax, win); places(ax)
    colorbar_below(fig, ax, cm, norm, levels, "ground surface temperature, °C (Landsat, April–June 2019–2024)")
    save(fig, "fig_heat.png")
    h = pd.read_csv(CC / "heat_exposure.csv").set_index("scenario")
    nb["heat_pop45_today_m"] = f"{np.nansum(np.where(lst >= 45, pop_now(), 0)) / 1e6:.1f}"
    t = pd.read_csv(CC / "baseline_towns.csv"); k = t[t.karachi]
    nb["tree_share_pct"] = f"{(k.tree_share * k.urban_km2).sum() / k.urban_km2.sum() * 100:.1f}"
    nb["lst_urban_mean"] = f"{h.loc['today', 'urban_lst_mean']:.0f}"
    hs = pd.read_csv(CC / "heat_summary.csv", header=[0, 1], index_col=[0, 1])
    nb["wet_bulb_days_hist"] = f"{hs[('tw_days31', 'median')].iloc[0]:.0f}"
    nb["wet_bulb_days_2041"] = f"{hs[('tw_days31', 'median')].iloc[1]:.0f}"


def sea(nb):
    today, b = band("exposure.tif", "inund_ht_today")
    fut, _ = band("exposure.tif", "inund_ht_2100_585_sub10")
    mg, _ = band("layers_landcover.tif", "mangrove")
    fig, ax, win = base((10, 4.6))
    ext = (b.left, b.right, b.bottom, b.top)
    ax.imshow(np.where(mg > .3, 1, np.nan), extent=ext, cmap=ListedColormap([MANGROVE]), zorder=8, interpolation="nearest")
    ax.imshow(np.where(fut > 0, 1, np.nan), extent=ext, cmap=ListedColormap(["#8fb3c7"]), zorder=6, alpha=.9, interpolation="nearest")
    ax.imshow(np.where(today > 0, 1, np.nan), extent=ext, cmap=ListedColormap(["#2f5d7c"]), zorder=7, interpolation="nearest")
    finish(ax, win); places(ax)
    for c, t in ((MANGROVE, "mangroves (WorldCover 2021)"), ("#2f5d7c", "below high tide today"),
                 ("#8fb3c7", "below high tide in 2100: highest emissions,\nland sinking 10 mm a year")):
        ax.scatter([], [], marker="s", s=150, color=c, label=t)
    ax.legend(loc="upper left", frameon=True, facecolor=PAPER, edgecolor="none", framealpha=.9, fontsize=13).set_zorder(12)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(POST / "fig_sea.png", dpi=220); plt.close(fig)
    e = pd.read_csv(CC / "exposure_scenarios.csv").set_index("scenario")
    pop = pop_now()
    nb["sea_today_km2"] = f"{np.sum(today > 0) * .01:.0f}"
    nb["sea_2100_km2"] = f"{np.sum(fut > 0) * .01:.0f}"                       # the scenario drawn on the map
    nb["sea_2100_pop"] = f"{round(np.nansum(np.where(fut > 0, pop, 0)), -3):,.0f}"
    nb["sea_245_km2_sub0"] = f"{e.loc['high_tide_ssp245_2100_p50_sub0', 'area_km2']:.0f}"   # moderate emissions, no sinking
    nb["sea_245_km2_sub10"] = f"{e.loc['high_tide_ssp245_2100_p50_sub10', 'area_km2']:.0f}"
    nb["mangrove_km2_map"] = f"{np.nansum(np.where(mg > 0, mg, 0)) * .01:.0f}"


SINKING_PLACES = (   # lon, lat, name, alignment, x and y offsets (m)
    (67.187, 24.857, "Mansehra Colony", "left", 500, -900), (67.181, 24.869, "Gulistan-e-Malir", "left", 600, 250),
    (67.172, 24.878, "Al Falah Society", "right", -500, 400), (67.152, 24.858, "Bagh-e-Korangi", "right", -500, -1000),
    (67.081, 24.825, "Qayyumabad", "right", -500, 0), (67.108, 24.811, "Bhittai Colony", "left", 500, -500))


def sinking(nb):
    v, b = band("insar_velocity.tif", "vel_vertical_mmyr")
    fig, ax, win = base()
    levels = [-30, -15, -10, -5, 5, 15]                    # +-5 mm/yr ~ twice the median uncertainty (2.4 mm/yr)
    cols = ["#5a2116", "#9a3b32", "#cf7a4a", "#efe8d6", "#9fb6c4"]
    cm, norm = ListedColormap(cols), BoundaryNorm(levels, len(cols))
    ax.imshow(np.ma.masked_invalid(v), extent=(b.left, b.right, b.bottom, b.top), cmap=cm, norm=norm, zorder=2,
              interpolation="nearest")
    finish(ax, win); places(ax, skip=("Korangi", "Saddar"))
    for lon, lat, t, ha, dx, dy in SINKING_PLACES:         # OSM place nodes; median rate within 350 m in the slide text
        x, y = utm(lon, lat); ax.plot(x, y, "o", ms=4.5, color=INK, zorder=10)
        ax.text(x + dx, y + dy, t, fontsize=11, ha=ha, path_effects=HALO, zorder=11)
    colorbar_below(fig, ax, cm, norm, levels, "mm a year, 2023–2025 (Sentinel-1), relative to the Mulri hills; −5 to +5: no detectable change")
    save(fig, "fig_sinking.png")
    s = pd.read_csv(CC / "insar_towns.csv")
    nb["sink_pop_gt10_k"] = f"{round(np.nansum(np.where(v < -10, pop_now(), 0)), -3):,.0f}"
    nb["sink_km2_gt10"] = f"{s.km2_sub_gt10.sum():.0f}"
    top = s.sort_values("vel_popw_mmyr").iloc[0]
    nb["sink_town"], nb["sink_town_rate"] = top.town.replace(" Town", ""), f"{-top.vel_popw_mmyr:.0f}"
    nb["sink_town_p5"] = f"{-top.vel_p5_mmyr:.0f}"


def transit(nb):
    b = band("layers_people.tif", "pop2020_ghsl")[1]; p = pop_now()
    fig, ax, win = base()
    ax.imshow(np.ma.masked_less(p, 150), extent=(b.left, b.right, b.bottom, b.top),
              cmap=ListedColormap(["#e2c89c"]), zorder=2, interpolation="nearest")
    ex = gpd.read_file(CC / "karachi_transit.gpkg", layer="existing_committed").to_crs(32642)
    namecol = next(c for c in ("line", "name") if c in ex.columns)
    stat = next((c for c in ("status",) if c in ex.columns), None)
    for _, r in ex.iterrows():
        op = stat and str(r[stat]).startswith("operating")
        gpd.GeoSeries([r.geometry]).plot(ax=ax, color=MADDER if op else INDIGO, lw=4 if op else 2.2,
                                         linestyle="-" if op else (0, (4, 2)), zorder=7)
    finish(ax, win, rivers=False); places(ax)
    ax.plot([], [], color=MADDER, lw=4, label="operating: Green and Orange Line buses (BRT)")
    ax.plot([], [], color=INDIGO, lw=2.2, ls=(0, (4, 2)), label="committed or planned: other BRT lines, Karachi Circular Railway")
    ax.scatter([], [], marker="s", s=150, color="#e2c89c", label="more than 150 people per hectare")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=13)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.2); fig.savefig(POST / "fig_transit.png", dpi=220); plt.close(fig)
    c = pd.read_csv(CC / "transit_coverage.csv")
    g = lambda n: c[(c.network.str.startswith(n)) & (c.year == 2020)].iloc[0]
    nb["transit_today_pct"] = f"{g('today').rapid_800 * 100:.0f}%"
    nb["transit_committed_pct"] = f"{g('committed').rapid_800 * 100:.0f}%"
    nb["transit_plan_pct"] = f"{g('plan').rapid_800 * 100:.0f}%"


def waste(nb):
    fig, ax, win = base()
    b = band("layers_people.tif", "pop2020_ghsl")[1]; p = pop_now()
    ax.imshow(np.ma.masked_less(p, 50), extent=(b.left, b.right, b.bottom, b.top),
              cmap=ListedColormap(["#e7d6b4"]), zorder=2, interpolation="nearest")
    finish(ax, win)
    for lon, lat, t, ha, dx in ((66.921, 25.009, "Gond Pass landfill", "right", -800),
                                (67.032, 25.031, "Jam Chakro landfill", "left", 800)):
        x, y = utm(lon, lat); ax.plot(x, y, "s", ms=13, color=INK, zorder=10)
        ax.text(x + dx, y - 300, t, fontsize=14, ha=ha, path_effects=HALO, zorder=11)
    for lon, lat, t, ha, dx, dy in ((66.99, 24.89, "TP-I, SITE", "left", 800, 0),
                                    (67.073, 24.851, "TP-II, Mehmoodabad", "left", 800, -300),
                                    (66.92, 24.865, "TP-III, Mauripur", "right", -800, 0)):
        x, y = utm(lon, lat); ax.plot(x, y, "o", ms=12, mfc=MARIGOLD, mec=INK, mew=1.5, zorder=10)
        ax.text(x + dx, y + dy, t, fontsize=14, ha=ha, path_effects=HALO, zorder=11)
    for lon, lat, t, ha in ((66.975, 24.845, "Lyari River outfall", "right"), (67.17, 24.81, "Malir River outfall", "left")):
        x, y = utm(lon, lat)
        ax.annotate(t, (x, y), xytext=(x + (-2500 if ha == "right" else 2500), y - 2500), ha=ha, fontsize=13,
                    arrowprops=dict(arrowstyle="-|>", color=MADDER, lw=1.6), color=MADDER, path_effects=HALO, zorder=11)
    x, y = utm(67.42, 25.08)
    ax.annotate("Keenjhar Lake, 120 km east:\nmost of the city's water", (x, y), xytext=(x - 9000, y - 6500), ha="center",
                fontsize=13, arrowprops=dict(arrowstyle="-|>", color="#335a74", lw=1.6), color="#335a74",
                path_effects=HALO, zorder=11)
    label(ax, 67.113, 25.243 - .14, "", dot=False)
    ax.scatter([], [], marker="s", s=120, color=INK, label="official landfill")
    ax.scatter([], [], marker="o", s=120, color=MARIGOLD, edgecolor=INK, label="sewage treatment plant (TP)")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=13, ncol=2)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.13); fig.savefig(POST / "fig_waste.png", dpi=220); plt.close(fig)


SMOG = DEV / "south-asia-smog/data/grids"     # monthly means on 0.1 degree, 60-98 E, 5-37 N, row 0 = 37 N
G_W, G_N, G_RES = 60.0, 37.0, 0.1


def monthly(var):
    """{(year, month): 2-D monthly mean} for one variable from the smog project's grids."""
    out = {}
    for f in sorted((SMOG / var).glob("*.npz")):
        y, m = map(int, f.stem.split("-")); out[(y, m)] = np.load(f)["mean"].astype(float)
    return out


def box_mean(a, w, e, s_, n):
    r0, r1 = int((G_N - n) / G_RES), int((G_N - s_) / G_RES); c0, c1 = int((w - G_W) / G_RES), int((e - G_W) / G_RES)
    return np.nanmean(a[r0:r1, c0:c1])


def dust(nb):
    """Seasonal cycle of aerosol over Karachi: MODIS aerosol optical depth (all particles) and the Sentinel-5P UV
    absorbing aerosol index (positive for dust and smoke, which absorb ultraviolet light), 2019-2025 monthly means,
    plus a map of the index in May-July, the dust season, over Pakistan, Iran, Oman and the Arabian Sea."""
    aod, ai, no2 = monthly("aod"), monthly("uvai"), monthly("no2")
    K = (66.9, 67.3, 24.8, 25.1); LHR = (74.1, 74.5, 31.4, 31.7)
    yrs = range(2019, 2026)
    clim = lambda d, b: [np.nanmean([box_mean(d[(y, m)], *b) for y in yrs if (y, m) in d]) for m in range(1, 13)]
    a_k, i_k = clim(aod, K), clim(ai, K)
    fig, ax = plt.subplots(figsize=(10, 4.2)); ax2 = ax.twinx()
    mo = np.arange(1, 13)
    ax2.bar(mo, i_k, color=MARIGOLD, alpha=.45, width=.7, zorder=1)
    ax.plot(mo, a_k, "o-", color=MADDER, lw=2.5, zorder=3)
    ax.set_zorder(ax2.get_zorder() + 1); ax.patch.set_visible(False)
    ax.set_xticks(mo, list("JFMAMJJASOND")); ax.set_ylabel("aerosol optical depth\n(haze of all particles)", color=MADDER)
    ax2.set_ylabel("UV aerosol index\n(bars: dust and smoke)", color="#9a6a1c"); ax2.spines["right"].set_visible(True)
    ax.set_ylim(0, max(a_k) * 1.15)
    fig.tight_layout(); fig.savefig(POST / "fig_dust.png", dpi=220); plt.close(fig)
    peak = int(np.argmax(a_k)); low = int(np.argmin(a_k))
    nb["aod_peak_month"] = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
                            "October", "November", "December"][peak]
    nb["aod_peak"], nb["aod_low"] = f"{a_k[peak]:.2f}", f"{a_k[low]:.2f}"
    nb["aod_low_month"] = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
                           "October", "November", "December"][low]
    nb["ai_jun"], nb["ai_dec"] = f"{i_k[5]:.1f}", f"{i_k[11]:.1f}"
    nk = np.nanmean([box_mean(no2[k], *K) for k in no2 if k[0] in yrs]); nl = np.nanmean([box_mean(no2[k], *LHR) for k in no2 if k[0] in yrs])
    nb["no2_karachi"], nb["no2_lahore"] = f"{nk:.0f}", f"{nl:.0f}"
    # map: May-July index over the region
    w, e, s_, n = 60.0, 72.0, 20.0, 31.0
    stack = [ai[(y, m)] for y in yrs for m in (5, 6, 7) if (y, m) in ai]
    mean = np.nanmean(stack, axis=0)
    r0, r1, c0, c1 = int((G_N - n) / G_RES), int((G_N - s_) / G_RES), int((w - G_W) / G_RES), int((e - G_W) / G_RES)
    sub = mean[r0:r1, c0:c1]
    fig, ax = plt.subplots(figsize=(10, 5.0))
    levels = [-1, 0, .5, 1, 1.5, 2, 3]
    cm, norm = ListedColormap(["#e8eef0", "#f3e3bd", "#e8c27a", "#d79a46", "#b8692c", "#874018"]), BoundaryNorm(levels, 6)
    ax.imshow(sub, extent=(w, e, s_, n), cmap=cm, norm=norm, interpolation="nearest", aspect="auto")
    land = gpd.read_file(DEV / "shared-geodata/data/natural_earth/ne_50m_land.geojson").cx[50:80, 15:35]
    land.boundary.plot(ax=ax, color=INK, lw=.8)
    for t, (x, y) in {"Karachi": (67.01, 24.86), "Quetta": (66.99, 30.18), "Gwadar": (62.33, 25.13),
                      "Hyderabad": (68.37, 25.39), "Jacobabad": (68.44, 28.28)}.items():
        ax.plot(x, y, "o", ms=7, mfc=PAPER, mec=INK, mew=1.5); ax.text(x + .2, y + .15, t, fontsize=14, path_effects=HALO)
    for t, (x, y) in {"ARABIAN SEA": (62.5, 21.5), "BALOCHISTAN": (65.0, 28.0), "THAR": (70.6, 26.3), "SINDH": (68.6, 26.6),
                      "IRAN": (60.9, 30.3)}.items():
        ax.text(x, y, t, fontsize=14, color=STONE, style="italic", ha="center", path_effects=HALO)
    ax.set_xlim(w, e); ax.set_ylim(s_, n); ax.axis("off")
    cax = fig.add_axes([.2, .1, .6, .025])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cm), cax=cax, orientation="horizontal", ticks=levels)
    cb.outline.set_visible(False); cb.set_label("UV aerosol index, May–July 2019–2025 (Sentinel-5P): above 1 mostly dust", fontsize=13)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.2); fig.savefig(POST / "fig_dust_map.png", dpi=220); plt.close(fig)


def futures(nb):
    """Protect, retreat or adapt (commons-city triage, 1 km blocks, 2100 SSP5-8.5), plus what the commons would keep:
    mangroves and creeks, the Malir and Lyari river corridors, empty schemes for reuse, and sites to rebuild on."""
    fig, ax, win = base((10, 5.0))
    tb = gpd.read_file(CC / "karachi_vectors.gpkg", layer="triage_blocks").to_crs(32642)
    col = {"protect": INDIGO, "managed retreat": MADDER}
    for c, g in tb.groupby("class"):
        if c in col:
            g.plot(ax=ax, color=col[c], alpha=.85, lw=0, zorder=4)
    mg, b = band("layers_landcover.tif", "mangrove")
    ax.imshow(np.where(mg > .2, 1, np.nan), extent=(b.left, b.right, b.bottom, b.top), cmap=ListedColormap([MANGROVE]),
              zorder=6, interpolation="nearest")
    sch = gpd.read_file(CC / "karachi_vectors.gpkg", layer="schemes").to_crs(32642)
    sch.boundary.plot(ax=ax, color=INK, lw=1.4, linestyle=(0, (3, 2)), zorder=7)
    rs = pd.read_csv(CC / "relocation_sites.csv").head(8)
    xy = [utm(a, c) for a, c in zip(rs.lon, rs.lat)]
    ax.scatter([p[0] for p in xy], [p[1] for p in xy], marker="^", s=90, color=MARIGOLD, edgecolor=INK, zorder=9)
    finish(ax, win); places(ax)
    for c, t, m in ((MADDER, "retreat: rebuild these blocks elsewhere by 2100", "s"), (INDIGO, "protect: dikes, pumps, raised ground", "s"),
                    (MANGROVE, "keep as commons: mangroves and creeks", "s"),
                    (MARIGOLD, "best sites to rebuild on (high, near rail)", "^")):
        ax.scatter([], [], marker=m, s=130, color=c, edgecolor=INK if m == "^" else "none", label=t)
    ax.plot([], [], color=INK, lw=1.4, ls=(0, (3, 2)), label="private schemes, mostly empty: reuse")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=12, ncol=2)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.22); fig.savefig(POST / "fig_futures.png", dpi=220); plt.close(fig)
    t = pd.read_csv(CC / "triage_summary.csv").set_index("class")
    scale = CENSUS_2023 * GROWTH ** (YEAR_NOW - 2023) / pd.read_csv(CC / "triage_blocks.csv").pop2020.sum()
    nb["retreat_blocks"] = str(int(t.loc["managed retreat", "blocks"])); nb["protect_blocks"] = str(int(t.loc["protect", "blocks"]))
    nb["retreat_pop"] = f"{round(t.loc['managed retreat', 'pop2020'] * scale, -3):,.0f}"
    nb["protect_pop"] = f"{round(t.loc['protect', 'pop2020'] * scale, -3):,.0f}"
    rsch = pd.read_csv(CC / "reuse_schemes.csv").set_index("name")
    nb["bahria_km2"] = f"{rsch.loc['Bahria Town Karachi', 'area_km2']:.0f}"
    nb["bahria_built_km2"] = f"{rsch.loc['Bahria Town Karachi', 'built_worldcover_km2']:.1f}"


if __name__ == "__main__":
    nb = {}
    for f in (people, heat, sea, sinking, transit, waste, dust, futures):
        f(nb); print("done", f.__name__)
    (POST / "numbers.json").write_text(json.dumps(nb, indent=1), encoding="utf-8")
    print(json.dumps(nb, indent=1))
    import shutil                                   # the vision post uses the same futures map and numbers
    V = POST.parent / "2026-12-karachi-commons"; V.mkdir(exist_ok=True)
    shutil.copy(POST / "fig_futures.png", V / "fig_futures.png"); shutil.copy(POST / "numbers.json", V / "numbers.json")
