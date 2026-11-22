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


def base(figsize=(10, 5.0), view=None):
    """Axes over the city window with the sea, town boundaries, Karachi's two rivers and a 10 km scale bar."""
    fig, ax = plt.subplots(figsize=figsize)
    view = view or VIEW
    (x0, y0), (x1, y1) = utm(view[0], view[2]), utm(view[1], view[3])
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
        km = next(k for k in (10, 5, 2, 1, .5) if k * 1000 <= (x1 - x0) / 5)      # about a fifth of the map width
        ax.plot([sx, sx + km * 1000], [sy, sy], color=INK, lw=3, solid_capstyle="butt", zorder=9)
        ax.text(sx + km * 500, sy + .015 * (y1 - y0), f"{km:g} km", ha="center", fontsize=13, zorder=9, path_effects=HALO)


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
    LINES = {  # line: (colour, solid if operating, legend text) - each line in its own colour, cased in ink
        "Green Line BRT": ("#2e7d32", "Green Line bus (BRT), operating since 2021"),
        "Orange Line BRT": ("#e07b00", "Orange Line bus, operating since 2022"),
        "Red Line BRT": ("#b3261e", "Red Line bus, under construction"),
        "Yellow Line BRT": ("#f2c200", "Yellow Line bus, planned for 2028"),
        "KCR": ("#24324a", "Karachi Circular Railway, revival proposed"),
        "ML-1": ("#8a7f70", "Main Line 1 railway, upgrade planned")}
    for _, r in ex.iterrows():
        col, lab = LINES.get(r[namecol], (INDIGO, r[namecol]))
        op = stat and str(r[stat]).startswith("operating")
        g = gpd.GeoSeries([r.geometry])
        g.plot(ax=ax, color=INK, lw=6.2 if op else 4.6, zorder=7)                     # dark casing so yellow shows on beige
        g.plot(ax=ax, color=col, lw=4.4 if op else 3.0, linestyle="-" if op else (0, (3, 1.5)), zorder=8)
        ax.plot([], [], color=col, lw=4, ls="-" if op else (0, (3, 1.5)), label=lab)
    finish(ax, win, rivers=False); places(ax)
    ax.scatter([], [], marker="s", s=150, color="#e2c89c", label="more than 150 people per hectare")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=11.5, ncol=2)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.27); fig.savefig(POST / "fig_transit.png", dpi=220); plt.close(fig)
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


def rivers(nb):
    """The city read through its rivers: the Lyari and Malir flow from the north-east hills to the sea in the south-west,
    and the city's economy sorts itself along them. Industry and military land (OpenStreetMap landuse), water in
    (Keenjhar Lake to the east, Hub Dam to the north-west), sewage out at the river mouths, the afternoon sea breeze
    from the south-west, and a 10 km UTM grid labelled in eastings and northings to teach map coordinates."""
    fig, ax, win = base((10, 6.0))
    x0, y0, x1, y1 = win
    lu = gpd.read_file(DEV / "commons-city/data/karachi/osm_landuse_econ.gpkg").to_crs(32642)
    lu[lu.landuse == "industrial"].plot(ax=ax, color="#8c6f5a", alpha=.75, lw=0, zorder=3)
    lu[lu.landuse == "military"].plot(ax=ax, color="#5f6b4e", alpha=.65, lw=0, zorder=3)
    finish(ax, win, towns=False)
    w = gpd.read_file(CC / "karachi_vectors.gpkg", layer="waterways").to_crs(32642)
    w[w.name.fillna("").str.contains("Lyari|Malir|لیاری|ملیر", regex=True)].plot(ax=ax, color="#2f5d7c", lw=3.2, zorder=7)
    # UTM grid in kilometres: eastings across, northings up
    for e in range(int(x0 // 10000 + 1) * 10000, int(x1), 10000):
        ax.axvline(e, color=STONE, lw=.5, alpha=.5, zorder=1)
        ax.text(e, y1 - 400, f"E {e // 1000}", fontsize=10, ha="center", va="top", color=STONE, path_effects=HALO, zorder=12)
    for n in range(int(y0 // 10000 + 1) * 10000, int(y1), 10000):
        ax.axhline(n, color=STONE, lw=.5, alpha=.5, zorder=1)
        ax.text(x1 - 300, n + 250, f"N {n // 1000:,}", fontsize=10, ha="right", color=STONE, path_effects=HALO, zorder=12)
    # north arrow
    ax.annotate("N", xy=(x1 - 3000, y1 - 3500), xytext=(x1 - 3000, y1 - 7500), ha="center", fontsize=16, weight="bold",
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=2), zorder=12)
    def arrow(a, b, text, col, ha="center", dy=0):
        (ax_, ay), (bx, by) = utm(*a), utm(*b)
        ax.annotate("", xy=(bx, by), xytext=(ax_, ay), arrowprops=dict(arrowstyle="-|>", color=col, lw=2.6, mutation_scale=22), zorder=10)
        ax.text(ax_, ay + dy, text, fontsize=12, color=col, ha=ha, path_effects=HALO, zorder=11)
    arrow((67.43, 24.92), (67.35, 24.905), "water in: Keenjhar\nLake, 120 km east", "#2f5d7c", "right", 700)
    arrow((66.90, 25.035), (66.94, 25.005), "water in: Hub Dam,\n20 km north-west", "#2f5d7c", "left", -2600)
    arrow((66.985, 24.85), (66.965, 24.83), "sewage out", MADDER, "left", 300)
    arrow((67.175, 24.825), (67.16, 24.80), "sewage out", MADDER, "left", 300)
    arrow((67.13, 24.77), (67.17, 24.80), "sea breeze from the south-west", INDIGO, "left", -900)
    for lon, lat, t in ((67.255, 24.935, "Malir River, flowing south-west"), (67.055, 24.93, "Lyari River")):
        x, y = utm(lon, lat); ax.text(x, y, t, fontsize=12, color="#2f5d7c", style="italic", rotation=28, path_effects=HALO, zorder=11)
    for lon, lat, t, ha in ((66.945, 24.895, "PAF Masroor", "center"), (67.136, 24.846, "Korangi\nIndustrial Area", "center"),
                            (67.31, 24.815, "Port Qasim and\nSteel Mills", "center"), (66.99, 24.905, "SITE", "center"),
                            (67.084, 24.964, "North Karachi\nIndustrial Area", "center"), (66.978, 24.824, "Karachi Port", "right"),
                            (67.03, 24.815, "Clifton", "center"), (67.072, 24.785, "DHA Phase 8", "center"),
                            (66.98, 24.863, "Machar Colony", "right"), (67.228, 24.816, "Rehri Goth", "center"),
                            (67.09, 24.951, "Sohrab Goth", "left"), (67.22, 24.93, "Malir Cantonment", "center")):
        x, y = utm(lon, lat); ax.text(x, y, t, fontsize=11, ha=ha, va="center", weight="bold", color=INK, path_effects=HALO, zorder=11)
    for c, t in (("#8c6f5a", "industry (OpenStreetMap)"), ("#5f6b4e", "military land (OpenStreetMap)")):
        ax.scatter([], [], marker="s", s=140, color=c, label=t)
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=12, ncol=2)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.08); fig.savefig(POST / "fig_rivers.png", dpi=220); plt.close(fig)
    nb["industry_km2"] = f"{lu[lu.landuse == 'industrial'].area.sum() / 1e6:.0f}"
    nb["military_km2"] = f"{lu[lu.landuse == 'military'].area.sum() / 1e6:.0f}"


IMG = DEV / "commons-city/data/karachi/imagery"     # written by commons-city src/karachi/18_new_imagery.py


def on_grid(mask100, t, shape):
    """Sample a mask on the 100 m layer grid at the centres of another grid's pixels (transform t, shape)."""
    with rasterio.open(CC / "layers_people.tif") as r:
        b = r.bounds; H, W = r.shape
    h, w = shape
    xs = t[2] + (np.arange(w) + .5) * t[0]; ys = t[5] + (np.arange(h) + .5) * t[4]
    rows = np.clip(((b.top - ys) / 100).astype(int), 0, H - 1); cols = np.clip(((xs - b.left) / 100).astype(int), 0, W - 1)
    return mask100[rows][:, cols]


def img(name):
    d = np.load(IMG / f"{name}.npz"); t = d["transform"]
    def ext(a):
        h, w = a.shape; return (t[2], t[2] + w * t[0], t[5] + h * t[4], t[5])
    return d, ext


def water_quality(nb):
    """Sentinel-2 turbidity (NDTI) over water, Nov 2024 - Feb 2025 median; higher = more suspended solids."""
    d, ext = img("water_s2"); ndti, mndwi = d["ndti"], d["mndwi"]
    fig, ax, win = base()
    levels = [-.3, -.15, -.05, 0, .05, .15, .3]
    cm, norm = ListedColormap(["#1f4e6b", "#3f7a93", "#88b3bf", "#d9c99a", "#b98a4c", "#7a4a22"]), BoundaryNorm(levels, 6)
    ax.imshow(np.ma.masked_where(~(mndwi > 0) | np.isnan(ndti), ndti), extent=ext(ndti), cmap=cm, norm=norm, zorder=6,
              interpolation="nearest")
    finish(ax, win, towns=False); places(ax)
    colorbar_below(fig, ax, cm, norm, levels, "water turbidity index (Sentinel-2, Nov 2024–Feb 2025): brown = murky, blue = clear")
    save(fig, "fig_water.png")
    from pyproj import Transformer as Tr
    t = d["transform"]
    def at(lon, lat, r=10):
        x, y = utm(lon, lat); c, rr = int((x - t[2]) / t[0]), int((y - t[5]) / t[4])
        w = ndti[rr - r:rr + r, c - r:c + r]; m = mndwi[rr - r:rr + r, c - r:c + r] > 0
        return np.nanmedian(w[m])
    nb["ndti_lyari"] = f"{at(66.965, 24.835):.2f}"; nb["ndti_malir"] = f"{at(67.16, 24.80):.2f}"
    nb["ndti_open_sea"] = f"{at(66.92, 24.76):.2f}"; nb["n_s2"] = str(int(d["n_scenes"]))


def mangrove_change(nb):
    """Landsat dry-season NDVI > 0.3 on land no higher than 4 m (GLO-30) near the sea: 1989-93 against 2022-25."""
    d, ext = img("mangrove_landsat"); n0, n1 = d["ndvi_1991"], d["ndvi_2023"]; t = d["transform"]
    elev, b = band("layers_terrain.tif", "elev_glo30")
    h, w = n1.shape
    xs = t[2] + (np.arange(w) + .5) * t[0]; ys = t[5] + (np.arange(h) + .5) * t[4]
    with rasterio.open(CC / "layers_terrain.tif") as r:
        rows = np.clip(((r.bounds.top - ys) / 100).astype(int), 0, r.height - 1)
        cols = np.clip(((xs - r.bounds.left) / 100).astype(int), 0, r.width - 1)
    low = np.nan_to_num(elev[rows][:, cols], nan=99) <= 4
    wc, _ = band("layers_landcover.tif", "mangrove")
    target = np.nansum(wc) / (30 * 30 / 1e4)                    # WorldCover 2021 mangrove area, in 30 m pixels
    ths = np.arange(.10, .41, .01)                                # NDVI threshold calibrated so 2023 matches WorldCover
    th = ths[np.argmin([abs(((n1 > x) & low).sum() - target) for x in ths])]
    nb["mg_ndvi_threshold"] = f"{th:.2f}"
    m0, m1 = (n0 > th) & low, (n1 > th) & low
    fig, ax, win = base()
    e = ext(n1)
    for arr, col, z in ((m0 & m1, MANGROVE, 6), (m1 & ~m0, "#8fbf6a", 7), (m0 & ~m1, MADDER, 8)):
        ax.imshow(np.where(arr, 1, np.nan), extent=e, cmap=ListedColormap([col]), zorder=z, interpolation="nearest")
    finish(ax, win, towns=False); places(ax)
    for c, t_ in ((MANGROVE, "mangrove in both 1991 and 2023"), ("#8fbf6a", "gained since 1991"), (MADDER, "lost since 1991")):
        ax.scatter([], [], marker="s", s=140, color=c, label=t_)
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=13, ncol=3)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.1); fig.savefig(POST / "fig_mangrove.png", dpi=220); plt.close(fig)
    ha = 30 * 30 / 1e4
    nb["mg_1991_ha"] = f"{m0.sum() * ha:,.0f}"; nb["mg_2023_ha"] = f"{m1.sum() * ha:,.0f}"
    nb["mg_lost_ha"] = f"{(m0 & ~m1).sum() * ha:,.0f}"; nb["mg_gained_ha"] = f"{(m1 & ~m0).sum() * ha:,.0f}"
    wc, _ = band("layers_landcover.tif", "mangrove")
    nb["mg_worldcover_ha"] = f"{np.nansum(wc) * 1.0:,.0f}"      # fractions of 1 ha cells


def flood2022(nb):
    d, ext = img("flood_s1_2022"); f = d["flood"].astype(bool); ref = d["vv_ref"]
    sea = np.isnan(ref) | (ref < -18)                                    # permanent water in the dry reference
    f = f & ~sea & ~on_grid(sea_mask(), d["transform"], f.shape)    # also drop the coast layer's sea and water
    fig, ax, win = base()
    ax.imshow(np.where(f, 1, np.nan), extent=ext(f), cmap=ListedColormap(["#2f5d7c"]), zorder=6, interpolation="nearest")
    finish(ax, win); places(ax)
    ax.scatter([], [], marker="s", s=140, color="#2f5d7c", label="open water seen by radar after the 2022 monsoon rains, not there in April–June")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=12)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.08); fig.savefig(POST / "fig_flood.png", dpi=220); plt.close(fig)
    nb["flood_km2"] = f"{f.sum() * 400 / 1e6:.0f}"


def night_heat(nb):
    day, b = band("layers_heat.tif", "lst_modis_day"); night, _ = band("layers_heat.tif", "lst_modis_night")
    sea = sea_mask(); k = karachi_mask()
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.1))
    (x0, y0), (x1, y1) = utm(VIEW[0], VIEW[2]), utm(VIEW[1], VIEW[3])
    for ax, a, lv, t in ((axs[0], day, [32, 35, 38, 41, 44, 48], "day, 1:30 pm"), (axs[1], night, [24, 25.5, 26, 26.5, 27, 29], "night, 1:30 am")):
        cm, norm = ListedColormap(["#f1e3c0", "#e2b46a", "#cf8240", "#a8512a", "#6e2418"]), BoundaryNorm(lv, 5)
        ax.imshow(np.ma.masked_where(sea | np.isnan(a), a), extent=(b.left, b.right, b.bottom, b.top), cmap=cm, norm=norm, interpolation="nearest")
        ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal"); ax.axis("off")
        ax.set_title(f"ground temperature, {t}", fontsize=13)
        cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cm), ax=ax, orientation="horizontal", fraction=.05, pad=.02, ticks=lv)
        cb.outline.set_visible(False); cb.ax.tick_params(labelsize=11); cb.set_label("°C, May–June 2019–2024 (MODIS)", fontsize=11)
        t_ = gpd.read_file(CC / "karachi_vectors.gpkg", layer="towns").to_crs(32642); t_.boundary.plot(ax=ax, color=INK, lw=.3, alpha=.5)
    fig.subplots_adjust(left=0, right=1, top=.92, bottom=0, wspace=.02); fig.savefig(POST / "fig_night.png", dpi=220); plt.close(fig)
    day[~np.isfinite(day) | (day < -50)] = np.nan; night[~np.isfinite(night) | (night < -50)] = np.nan
    land = ~sea & np.isfinite(night) & np.isfinite(day)
    city = land & k & (pop_now() > 50); rural = land & ~k
    nb["day_city"], nb["day_rural"] = f"{np.nanmean(day[city]):.1f}", f"{np.nanmean(day[rural]):.1f}"
    nb["night_city"], nb["night_rural"] = f"{np.nanmean(night[city]):.1f}", f"{np.nanmean(night[rural]):.1f}"


def hospitals_map(nb):
    """Hospitals (OSM), people more than 3 km from one (2026), and the 12 greedy maximal-coverage sites."""
    a = np.load(DEV / "commons-city/data/karachi/hospital_access.npz")
    dist, pop = a["dist_km"], a["pop"]; hxy = a["hospitals_xy"]
    fig, ax, win = base()
    _, b = band("layers_people.tif", "pop2020_ghsl")
    ax.imshow(np.ma.masked_less(pop, 50), extent=(b.left, b.right, b.bottom, b.top), cmap=ListedColormap(["#e7d6b4"]), zorder=2, interpolation="nearest")
    ax.imshow(np.where((dist > 3) & (pop > 20), 1, np.nan), extent=(b.left, b.right, b.bottom, b.top),
              cmap=ListedColormap([MADDER]), zorder=3, interpolation="nearest")
    ax.scatter(hxy[:, 0], hxy[:, 1], s=6, color=INK, alpha=.6, lw=0, zorder=7)
    s = pd.read_csv(DEV / "commons-city/outputs/karachi/hospital_sites.csv")
    for _, r in s.iterrows():
        x, y = utm(r.lon, r.lat); ax.plot(x, y, "P", ms=13, mfc=MARIGOLD, mec=INK, mew=1.3, zorder=10)
        ax.text(x + 600, y + 300, str(int(r["rank"])), fontsize=11, weight="bold", path_effects=HALO, zorder=11)
    finish(ax, win); places(ax)
    ax.scatter([], [], s=20, color=INK, label="hospital (OpenStreetMap)")
    ax.scatter([], [], marker="s", s=120, color=MADDER, label="people more than 3 km from a hospital")
    ax.scatter([], [], marker="P", s=150, color=MARIGOLD, edgecolor=INK, label="proposed site, by people newly in reach")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=12, ncol=2)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.14); fig.savefig(POST / "fig_hospitals.png", dpi=220); plt.close(fig)
    nb["n_hospitals"] = f"{len(hxy):,}"


def insar_check(nb):
    """Where the radar measurement passes the phase-closure test, and the rate at named places (commons-city
    20_insar_reliability.py): reliable = no closure error in 30 triplets, temporal coherence > 0.7, spatial > 0.5."""
    with rasterio.open(CC / "insar_reliability.tif") as r:
        rel = r.read(2); vr = r.read(3); b = r.bounds
    fig, ax, win = base()
    ax.imshow(np.where(rel == 0, 1, np.nan), extent=(b.left, b.right, b.bottom, b.top), cmap=ListedColormap(["#b7aea0"]),
              zorder=2, interpolation="nearest")
    levels = [-30, -15, -10, -5, 5, 15]
    cm, norm = ListedColormap(["#5a2116", "#9a3b32", "#cf7a4a", "#efe8d6", "#9fb6c4"]), BoundaryNorm(levels, 5)
    ax.imshow(np.ma.masked_invalid(vr), extent=(b.left, b.right, b.bottom, b.top), cmap=cm, norm=norm, zorder=3, interpolation="nearest")
    finish(ax, win); places(ax, skip=("Korangi", "Saddar", "Keamari"))
    s = pd.read_csv(CC / "insar_sites.csv")
    for _, q in s.iterrows():
        if q.site in ("DHA Phase 8", "Machar Colony", "Surjani Town Sector 5", "Mansehra Colony", "Qayyumabad"):
            x, y = utm(q.lon, q.lat); ax.plot(x, y, "o", ms=6, color=INK, zorder=10)
            ax.text(x + 500, y + 300, f"{q.site}: {q.vel_reliable_mmyr:+.0f} mm/yr", fontsize=11, path_effects=HALO, zorder=11)
    colorbar_below(fig, ax, cm, norm, levels, "vertical motion where reliable, mm a year, 2023–2025; grey = failed the closure test")
    save(fig, "fig_insar_check.png")
    with rasterio.open(CC / "insar_reliability.tif") as r:
        nb["insar_reliable_pct"] = f"{np.nanmean(r.read(2)) * 100:.0f}%"
    for _, q in s.iterrows():
        key = q.site.lower().replace(" ", "_").replace("-", "_")
        nb["site_" + key] = f"{q.vel_reliable_mmyr:.0f}"                 # signed, for tables and labels
        nb["sinks_" + key] = f"{-q.vel_reliable_mmyr:.0f}"               # positive, for "sinks about N mm a year"


CENTRE = (66.96, 67.16, 24.83, 24.98)        # old city, Lyari, SITE, Gulshan: where streams were built over
SOUTH = (66.98, 67.16, 24.76, 24.86)         # Clifton, DHA Phase 8, Gizri Creek, Korangi Creek mouth
HARBOUR = (66.92, 67.04, 24.80, 24.88)       # Lyari mouth, Machar Colony, the harbour, Manora
KCREEK = (67.08, 67.26, 24.76, 24.85)        # Korangi Creek, Ibrahim Hyderi, Rehri Goth


EXTRA_PLACES = {  # OpenStreetMap Nominatim, 2026-11-22: town centroids, or the named stop / road for villages and beaches
    "Ibrahim Hyderi": (67.1359, 24.7975), "Sea View": (67.0605, 24.7722), "Keamari": (66.9841, 24.8219),
    "Mauripur": (66.9115, 24.8796), "Manghopir": (67.0311, 24.9957), "Baldia": (66.9614, 24.9188),
    "SITE": (67.0065, 24.9132), "Gulberg": (67.0652, 24.9382), "Mai Kolachi": (67.01, 24.839), "Kakri": (66.9993, 24.8563)}


def name_places(ax, names, size=11):
    """Label OSM place nodes by name (first match), for zoomed maps."""
    import json as _j
    d = _j.load(open(Path.home() / "AppData/Local/Temp/claude/a37d9ee43acbb737/14ca0ab5-91c1-45ba-acb8-d861975d564a/scratchpad/k_places.json", encoding="utf-8"))
    nm = lambda e: e["tags"].get("name:en") or e["tags"].get("name", "")
    rank = {"suburb": 0, "quarter": 1, "neighbourhood": 2}
    for want in names:
        # exact name first, then the largest place type, then the shortest name; the label is the full name used,
        # never the search word ("Saddar" once matched a housing society in Gulshan, "Jamshed" was Jamshed Quarters)
        squash = lambda t: t.lower().replace(" ", "").replace("-", "")
        hits = ([e for e in d["elements"] if nm(e) == want] or [e for e in d["elements"] if squash(nm(e)) == squash(want)]
                or [e for e in d["elements"] if nm(e).startswith(want + " ")])
        if not hits and want in EXTRA_PLACES:                # Nominatim points for places with no OSM place node
            lon, lat = EXTRA_PLACES[want]; hits = [{"lon": lon, "lat": lat, "tags": {"name": want, "place": "suburb"}}]
        if not hits:
            print(f"  place not found: {want}"); continue
        e = min(hits, key=lambda e: (nm(e) != want, rank.get(e["tags"].get("place"), 3), len(nm(e))))
        x, y = utm(e["lon"], e["lat"]); ax.plot(x, y, "o", ms=4, color=INK, zorder=12)
        ax.text(x + 150, y + 120, nm(e), fontsize=size, path_effects=HALO, zorder=13)


def streams_layers():
    d = np.load(DEV / "commons-city/data/karachi/streams_history.npz"); t = d["transform"]
    h, w = d["cls"].shape
    return d, (t[2], t[2] + w * t[0], t[5] + h * t[4], t[5])


def history(nb):
    """When each part of Karachi was first built (GHSL 1975-2020) over its natural streams (D8 on GLO-30)."""
    d, ext = streams_layers()
    fig, ax, win = base((10, 5.6))
    fb = d["first_built"].astype(float); fb[fb == 0] = np.nan
    yrs = [1975, 1990, 2000, 2010, 2020]
    cm = ListedColormap(["#5a2116", "#9a3b32", "#cf7a4a", "#e2b46a", "#efdcae"]); norm = BoundaryNorm([1970, 1980, 1995, 2005, 2015, 2025], 5)
    ax.imshow(fb, extent=ext, cmap=cm, norm=norm, zorder=2, interpolation="nearest")
    ch = d["cls"]
    for c, lw in ((2, .8), (3, 1.8)):
        ax.imshow(np.where(ch == c, 1, np.nan), extent=ext, cmap=ListedColormap(["#2f5d7c"]), zorder=4, interpolation="nearest")
    finish(ax, win, towns=False, roads=False); places(ax)
    for c, t in zip(cm.colors, ["built by 1975", "1975–1990", "1990–2000", "2000–2010", "2010–2020"]):
        ax.scatter([], [], marker="s", s=130, color=c, label=t)
    ax.scatter([], [], marker="s", s=130, color="#2f5d7c", label="natural streams (draining > 10 km²)")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=12, ncol=3)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.16); fig.savefig(POST / "fig_history.png", dpi=220); plt.close(fig)
    sb = pd.read_csv(CC / "streams_built.csv"); a = sb[sb["class"] == "all"].set_index("year")
    nb["city_km2_1975"], nb["city_km2_2020"] = f"{a.loc[1975, 'city_km2']:.0f}", f"{a.loc[2020, 'city_km2']:.0f}"
    nb["stream_built_km_1975"], nb["stream_built_km_2020"] = f"{a.loc[1975, 'built_km']:.0f}", f"{a.loc[2020, 'built_km']:.0f}"


def choked(nb):
    """Central Karachi zoomed: stream channels open (blue) or built over (red) by 2020, named localities."""
    d, ext = streams_layers()
    fig, ax, win = base((10, 6.4), CENTRE)
    ch = d["cls"] >= 1; fb = d["first_built"]
    ax.imshow(np.where(fb > 0, 1, np.nan), extent=ext, cmap=ListedColormap(["#e7dcc6"]), zorder=2, interpolation="nearest")
    ax.imshow(np.where(ch & (fb == 0), 1, np.nan), extent=ext, cmap=ListedColormap(["#2f5d7c"]), zorder=4, interpolation="nearest")
    ax.imshow(np.where(ch & (fb > 0), 1, np.nan), extent=ext, cmap=ListedColormap([MADDER]), zorder=5, interpolation="nearest")
    finish(ax, win, towns=False)
    name_places(ax, ["Lyari Town", "Orangi Town", "Gulshan-e-Iqbal Block 13", "Liaquatabad", "Nazimabad", "SITE", "Sohrab Goth", "Jamshed Quarters", "Saddar Bazaar",
                     "Gulberg", "Manghopir", "Baldia", "Machar Colony"])
    for c, t in (("#2f5d7c", "natural stream, still open"), (MADDER, "natural stream, now under buildings"), ("#e7dcc6", "built up by 2020")):
        ax.scatter([], [], marker="s", s=130, color=c, label=t)
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=11, ncol=2)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.1); fig.savefig(POST / "fig_choked.png", dpi=220); plt.close(fig)


def south_coast(nb):
    """Southern coast zoomed: mangroves (WorldCover 2021), new land since 1991 (Landsat: NDVI < 0 water in 1989-93,
    > 0.05 land in 2022-25), sinking where reliable (InSAR), named places."""
    fig, ax, win = base((10, 5.6), SOUTH)
    m, ext = img("mangrove_landsat"); n0, n1 = m["ndvi_1991"], m["ndvi_2023"]
    new = (n0 < 0) & (n1 > .05) & ~on_grid(sea_mask(), m["transform"], n0.shape)
    with rasterio.open(CC / "insar_reliability.tif") as r:
        vr = r.read(3); b = r.bounds
    levels = [-30, -15, -10, -5, 5, 15]
    cm, norm = ListedColormap(["#5a2116", "#9a3b32", "#cf7a4a", "#efe8d6", "#9fb6c4"]), BoundaryNorm(levels, 5)
    ax.imshow(np.ma.masked_invalid(vr), extent=(b.left, b.right, b.bottom, b.top), cmap=cm, norm=norm, zorder=2, alpha=.85, interpolation="nearest")
    ax.imshow(np.where(new, 1, np.nan), extent=ext(n0), cmap=ListedColormap(["#d39b3a"]), zorder=6, alpha=.75, interpolation="nearest")
    wc, bb = band("layers_landcover.tif", "mangrove")
    ax.imshow(np.where(wc > .3, 1, np.nan), extent=(bb.left, bb.right, bb.bottom, bb.top), cmap=ListedColormap([MANGROVE]), zorder=7, interpolation="nearest")
    finish(ax, win, towns=False)
    name_places(ax, ["DHA Phase 8", "Clifton", "Gizri", "Old Clifton", "Defence", "Qayyumabad", "Bhittai Colony", "Ibrahim Hyderi", "Sea View", "Mai Kolachi"])
    for c, t in ((MANGROVE, "mangroves, 2021"), ("#d39b3a", "sea or creek in 1991, land by 2023")):
        ax.scatter([], [], marker="s", s=130, color=c, label=t)
    ax.legend(loc="upper right", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=12).set_zorder(14)
    colorbar_below(fig, ax, cm, norm, levels, "ground motion where reliable, mm a year, 2023–2025 (Sentinel-1)")
    save(fig, "fig_south_coast.png")
    nb["new_land_ha"] = f"{new.sum() * .09:,.0f}"


def water_zoom(nb):
    """Turbidity zoomed on the two outfalls, so neighbourhoods can find their own shore."""
    d, ext = img("water_s2"); ndti, mndwi = d["ndti"], d["mndwi"]
    levels = [-.3, -.15, -.05, 0, .05, .15, .3]
    cm, norm = ListedColormap(["#1f4e6b", "#3f7a93", "#88b3bf", "#d9c99a", "#b98a4c", "#7a4a22"]), BoundaryNorm(levels, 6)
    for name, view, labs in (("fig_water_lyari.png", HARBOUR, ["Machar Colony", "Lyari Town", "Keamari", "Manora", "Mauripur", "Kakri", "Chakiwara", "Old Clifton"]),
                             ("fig_water_korangi.png", KCREEK, ["Ibrahim Hyderi", "Rehri Goth", "Bhittai Colony", "Korangi", "Landhi", "Lath Basti", "Chashma Goth"])):
        fig, ax, win = base((10, 5.6), view)
        ax.imshow(np.ma.masked_where(~(mndwi > 0) | np.isnan(ndti), ndti), extent=ext(ndti), cmap=cm, norm=norm, zorder=6, interpolation="nearest")
        finish(ax, win, towns=False); name_places(ax, labs, 12)
        colorbar_below(fig, ax, cm, norm, levels, "water turbidity (Sentinel-2, Nov 2024–Feb 2025): brown = murky, blue = clear")
        save(fig, name)


NE = (67.12, 67.52, 24.90, 25.17)            # Malir, Bahria Town, Bahria Sports City, DHA City, the M-9


def schemes_layer():
    s = gpd.read_file(CC / "karachi_vectors.gpkg", layer="schemes").to_crs(32642)
    return s[s.name.isin(["Bahria Town Karachi", "Bahria Town Sports City Karachi", "DHA City"])]


def bahria_today(nb):
    """North-east zoomed, today: people per hectare (2026) and built-up land (WorldCover 2021) in the private schemes."""
    fig, ax, win = base((10, 5.4), NE)
    p = pop_now(); _, b = band("layers_people.tif", "pop2020_ghsl")
    bu, _ = band("layers_landcover.tif", "built_wc")
    ax.imshow(np.where(bu > .3, 1, np.nan), extent=(b.left, b.right, b.bottom, b.top), cmap=ListedColormap(["#cbbfa8"]), zorder=2, interpolation="nearest")
    levels = [5, 50, 150, 300, 1000]
    cm, norm = ListedColormap(["#e3c08a", "#cf9655", "#9a3b32", "#5a2116"]), BoundaryNorm(levels, 4)
    ax.imshow(np.ma.masked_less(p, 5), extent=(b.left, b.right, b.bottom, b.top), cmap=cm, norm=norm, zorder=3, interpolation="nearest")
    sc = schemes_layer(); sc.boundary.plot(ax=ax, color=INK, lw=1.6, linestyle=(0, (4, 2)), zorder=8)
    for _, r in sc.iterrows():
        c = r.geometry.representative_point(); ax.text(c.x, c.y, r["name"].replace(" Karachi", ""), fontsize=13, weight="bold", ha="center", path_effects=HALO, zorder=11)
    finish(ax, win, towns=False); name_places(ax, ["Gadap Town"], 11)
    ax.scatter([], [], marker="s", s=130, color="#cbbfa8", label="built up (WorldCover 2021)")
    colorbar_below(fig, ax, cm, norm, levels, "people per hectare, 2026 (census 2023, GHSL pattern)")
    ax.legend(loc="upper left", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=12).set_zorder(14)
    save(fig, "fig_bahria_today.png")
    rs = pd.read_csv(CC / "reuse_schemes.csv").set_index("name")
    for n, k in (("Bahria Town Karachi", "bt"), ("DHA City", "dhac"), ("Bahria Town Sports City Karachi", "btsc")):
        q = rs.loc[n]
        nb[f"{k}_km2"] = f"{q.area_km2:.0f}"; nb[f"{k}_built_km2"] = f"{q.built_worldcover_km2:.1f}"
        nb[f"{k}_pop"] = f"{round(q.pop_worldpop, -3):,.0f}"
        nb[f"{k}_cap15k"] = f"{q.area_km2 * 15000 / 1e6:.1f}"            # million residents if planned compact
        nb[f"{k}_dens"] = f"{q.pop_worldpop / q.area_km2:,.0f}"


def bahria_vision(nb):
    """The same window, proposed: compact districts at the best sites, rail with 800 m station catchments, the Malir
    river corridor and farmland kept open, the schemes completed at compact density instead of plots."""
    fig, ax, win = base((10, 5.4), NE)
    _, b = band("layers_people.tif", "pop2020_ghsl")
    crop, _ = band("layers_landcover.tif", "crop")
    ax.imshow(np.where(crop > .3, 1, np.nan), extent=(b.left, b.right, b.bottom, b.top), cmap=ListedColormap(["#9bb87a"]), zorder=2, interpolation="nearest")
    with rasterio.open(CC / "layers_flood.tif") as r:
        fl = np.fmax(np.nan_to_num(r.read(list(r.descriptions).index("river100_rcp8p5_2080") + 1)), np.nan_to_num(r.read(list(r.descriptions).index("glofas100") + 1)))
    ax.imshow(np.where(fl > .3, 1, np.nan), extent=(b.left, b.right, b.bottom, b.top), cmap=ListedColormap(["#a9c4d4"]), zorder=3, interpolation="nearest")
    sc = schemes_layer(); sc.plot(ax=ax, color="#d39b3a", alpha=.35, lw=0, zorder=4); sc.boundary.plot(ax=ax, color=INK, lw=1.2, zorder=8)
    rs = pd.read_csv(CC / "relocation_sites.csv")
    for _, q in rs.iterrows():
        x, y = utm(q.lon, q.lat); h = (q.area_km2 ** .5) * 500
        ax.add_patch(plt.Rectangle((x - h, y - h), 2 * h, 2 * h, color=MADDER, alpha=.8, zorder=6))
    lines = gpd.read_file(CC / "karachi_transit.gpkg", layer="lines").to_crs(32642)
    stops = gpd.read_file(CC / "karachi_transit.gpkg", layer="stops").to_crs(32642)
    rail = lines[lines["mode"] == "rail"]
    stops[stops["mode"] == "rail"].buffer(800).plot(ax=ax, color=INDIGO, alpha=.12, lw=0, zorder=5)
    rail.plot(ax=ax, color=INK, lw=4.2, zorder=9); rail.plot(ax=ax, color=PAPER, lw=1.6, linestyle=(0, (3, 3)), zorder=10)
    stops[stops["mode"] == "rail"].plot(ax=ax, color=PAPER, edgecolor=INK, markersize=26, zorder=11)
    finish(ax, win, towns=False); name_places(ax, ["Gadap Town"], 11)
    for c, t in ((MADDER, "compact district, 15,000 residents per km²"), ("#d39b3a", "private scheme: complete at compact density"),
                 ("#9bb87a", "farmland kept"), ("#a9c4d4", "river floodplain kept open (100-year flood)"),
                 (INDIGO, "within 800 m of a rail station")):
        ax.scatter([], [], marker="s", s=130, color=c, alpha=.8 if c == INDIGO else 1, label=t)
    ax.plot([], [], color=INK, lw=4, label="proposed Bahria rail line")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=10.5, ncol=2)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.2); fig.savefig(POST / "fig_bahria_vision.png", dpi=220); plt.close(fig)
    l = pd.read_csv(CC / "transit_lines.csv").drop_duplicates("line").set_index("line")   # one row per line
    br = next(n for n in l.index if n.startswith("Bahria rail"))
    nb["bahria_rail_km"], nb["bahria_rail_stops"] = f"{l.loc[br, 'km']:.0f}", str(int(l.loc[br, "stops"]))
    nb["bahria_rail_pphpd"] = f"{l.loc[br, 'pphpd_2050']:,.0f}"
    nb["n_sites"] = str(len(rs)); nb["site_residents"] = f"{rs.residents_at_15k.iloc[0]:,.0f}"


def flood_history(nb):
    """Three monsoon events seen by Sentinel-1 radar (new open water, sea excluded) and the places news reports named
    as flooded in 2020 and 2025, marked by whether they sit below the ground around them (FABDEM, 1.1 km window)."""
    from scipy import ndimage
    fig, ax, win = base((10, 6.0))
    for name, col, z in (("flood_s1_2020", "#7fa7c9", 5), ("flood_s1_2022", "#2c5d8a", 6), ("flood_s1_2025", "#16324f", 7)):
        try:
            d, ext = img(name)
        except FileNotFoundError:
            continue
        f = d["flood"].astype(bool) & ~on_grid(sea_mask(), d["transform"], d["flood"].shape)
        ax.imshow(np.where(f, 1, np.nan), extent=ext(f), cmap=ListedColormap([col]), zorder=z, interpolation="nearest")
        nb[name + "_km2"] = f"{f.sum() * 400 / 1e6:.0f}"
    z, b = band("layers_terrain.tif", "elev_fabdem"); zf = np.nan_to_num(z, nan=np.nanmean(z))
    rel = zf - ndimage.uniform_filter(zf, 11)
    g = pd.read_csv(CC / "flood_reports.csv").dropna(subset=["lon"]).drop_duplicates("query")
    low = []
    for _, q in g.iterrows():
        x, y = utm(q.lon, q.lat); c, r = int((x - b.left) / 100), int((b.top - y) / 100)
        low.append(rel[r, c] < 0)
        ax.plot(x, y, "v" if q.event == 2025 else "^", ms=11, mfc=MADDER if rel[r, c] < 0 else PAPER, mec=INK, mew=1.4, zorder=12)
    finish(ax, win); places(ax)
    for c, t in (("#7fa7c9", "radar: open water, August 2020"), ("#2c5d8a", "July–August 2022"), ("#16324f", "August 2025")):
        ax.scatter([], [], marker="s", s=130, color=c, label=t)
    ax.plot([], [], "^", ms=10, mfc=MADDER, mec=INK, ls="", label="reported flooded 2020, on low ground")
    ax.plot([], [], "v", ms=10, mfc=MADDER, mec=INK, ls="", label="reported flooded 2025, on low ground")
    ax.plot([], [], "v", ms=10, mfc=PAPER, mec=INK, ls="", label="reported flooded, not on low ground")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=11, ncol=2)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.17); fig.savefig(POST / "fig_flood_history.png", dpi=220); plt.close(fig)
    nb["fr_n"] = str(len(low)); nb["fr_low"] = str(int(sum(low))); nb["fr_low_pct"] = f"{np.mean(low) * 100:.0f}%"


def groundwater_region(nb):
    """Downscaled groundwater storage trend (south-asia-groundwater 10_downscale.py, 0.1 degree), Pakistan and the
    lower Indus, with Karachi marked; a model estimate where GRACE itself cannot resolve Sindh."""
    import xarray as xr
    d = xr.open_dataset(DEV / "south-asia-groundwater/data/processed/gwsa_trend_0p1.nc")["gwsa_trend_whole"]
    d = d.sel(lon=slice(60.5, 78), lat=slice(37.5, 23.0))
    fig, ax = plt.subplots(figsize=(10, 7.4))
    levels = [-4, -2, -1, -.5, 0, .5, 2]
    cm, norm = ListedColormap(["#5a2116", "#9a3b32", "#cf7a4a", "#ecc08c", "#cfdbe0", "#7fa7c9"]), BoundaryNorm(levels, 6)
    ax.imshow(d.values, extent=(60.5, 78, 23.0, 37.5), cmap=cm, norm=norm, interpolation="nearest", aspect=1 / np.cos(np.deg2rad(30)))
    land = gpd.read_file(DEV / "shared-geodata/data/natural_earth/ne_50m_land.geojson").cx[55:85, 18:42]
    land.boundary.plot(ax=ax, color=INK, lw=.8)
    riv = gpd.read_file(DEV / "shared-geodata/data/natural_earth/ne_50m_rivers_lake_centerlines.geojson")
    riv[riv.name.isin(["Indus", "Sutlej", "Chenab", "Jhelum", "Ravi"])].plot(ax=ax, color="#2f5d7c", lw=1.4)
    for n, (x, y) in {"Karachi": (67.01, 24.86), "Hyderabad": (68.37, 25.39), "Sukkur": (68.86, 27.7), "Lahore": (74.35, 31.55),
                      "Multan": (71.47, 30.2), "Quetta": (67.0, 30.18), "Delhi": (77.21, 28.63)}.items():
        ax.plot(x, y, "o", ms=7, mfc=PAPER, mec=INK, mew=1.5); ax.text(x + .2, y + .15, n, fontsize=14, path_effects=HALO)
    ax.set_xlim(60.5, 78); ax.set_ylim(23.0, 37.5); ax.axis("off")
    cax = ax.inset_axes([.50, .90, .46, .035])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cm), cax=cax, orientation="horizontal", ticks=levels)
    cb.outline.set_visible(False); cb.ax.tick_params(labelsize=13)
    cax.set_title("groundwater change, cm of water a year, 2002–2025 (downscaled GRACE)", fontsize=12.5, loc="left")
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(POST / "fig_groundwater_region.png", dpi=220); plt.close(fig)
    k = d.sel(lon=slice(66.8, 67.5), lat=slice(25.2, 24.7))
    nb["gw_karachi"] = f"{float(k.mean()):.1f}"; nb["gw_karachi_lo"] = f"{float(k.min()):.1f}"; nb["gw_karachi_hi"] = f"{float(k.max()):.1f}"
    t = pd.read_csv(DEV / "south-asia-groundwater/outputs/units_trends.csv")
    s = t[(t.unit == "Sindh") & (t.period.str.startswith("whole"))].iloc[0]
    nb["gw_sindh"], nb["gw_sindh_lo"], nb["gw_sindh_hi"] = f"{s.trend_cm_yr:.1f}", f"{s.lo95:.1f}", f"{s.hi95:.1f}"


def network(nb):
    """The 2050 draft network (commons-city 10-11_transit): every line by mode, solid for phase 1 (to 2035), dashed for
    phases 2-3 (2035-2050), stations as dots; population density behind. Line and station names: 23_network_names.py."""
    fig, ax, win = base((10, 6.6), (66.85, 67.45, 24.78, 25.12))
    p = pop_now(); _, b = band("layers_people.tif", "pop2020_ghsl")
    ax.imshow(np.ma.masked_less(p, 150), extent=(b.left, b.right, b.bottom, b.top), cmap=ListedColormap(["#e7d6b4"]), zorder=2, interpolation="nearest")
    L = gpd.read_file(CC / "karachi_transit.gpkg", layer="lines").to_crs(32642)
    S = gpd.read_file(CC / "karachi_transit.gpkg", layer="stops").to_crs(32642)
    col = {"rail": INK, "metro": MADDER, "brt": "#2e7d32", "tram": "#e07b00"}
    for (mode, ph), g in L.groupby(["mode", "phase"]):
        g.plot(ax=ax, color=col.get(mode, STONE), lw=3.2 if mode in ("rail", "metro") else 2.4,
               linestyle="-" if ph <= 1 else (0, (4, 1.6)), zorder=7 if mode == "rail" else 6, alpha=.95)
    S.plot(ax=ax, color=PAPER, edgecolor=INK, markersize=7, lw=.6, zorder=9)
    finish(ax, win, towns=False, roads=False); places(ax)
    for m, t in (("rail", "rail (main line, Circular Railway, Bahria, Gadap, Hub)"), ("metro", "metro"), ("brt", "bus rapid transit"), ("tram", "tram")):
        ax.plot([], [], color=col[m], lw=3, label=t)
    ax.plot([], [], color=STONE, lw=2.5, ls=(0, (4, 1.6)), label="dashed: built 2035–2050")
    ax.scatter([], [], s=30, color=PAPER, edgecolor=INK, label="station")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -.01), frameon=False, fontsize=11, ncol=3)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=.13); fig.savefig(POST / "fig_network.png", dpi=220); plt.close(fig)
    ln = pd.read_csv(CC / "transit_lines.csv").drop_duplicates("line")
    new = ln[ln.status.astype(str).str.startswith("proposed")]
    for m in ("rail", "metro", "brt", "tram"):
        q = new[new["mode"] == m]
        nb[f"net_{m}_lines"], nb[f"net_{m}_km"], nb[f"net_{m}_st"] = str(len(q)), f"{q.km.sum():.0f}", f"{int(q.stops.sum())}"
    nb["net_all_km"] = f"{ln.km.sum():.0f}"; nb["net_all_st"] = f"{int(ln.stops.sum()):,}"
    cov = pd.read_csv(CC / "transit_coverage.csv")
    ph = pd.read_csv(CC / "transit_phasing.csv", index_col=0)
    nb["net_steel_kt"] = f"{(ph.steel_t_low.sum() / 1000):.0f} to {(ph.steel_t_high.sum() / 1000):.0f}"
    nb["net_co2_mt"] = f"{ph.ktco2e_low.sum() / 1000:.1f} to {ph.ktco2e_high.sum() / 1000:.1f}"
    nb["net_jobs_py"] = f"{ph.person_years_low.sum() / 1000:.0f},000 to {ph.person_years_high.sum() / 1000:.0f},000"
    # buildings per 100,000 new residents: 20-35 m2 floor per person; 600 m2 footprint; 8 or 16 storeys
    lo, hi = 1e5 * 20, 1e5 * 35
    nb["bld_floor_m"] = f"{lo / 1e6:.1f} to {hi / 1e6:.1f}"
    nb["bld_8"] = f"{lo / (600 * 8):,.0f} to {hi / (600 * 8):,.0f}"; nb["bld_16"] = f"{lo / (600 * 16):,.0f} to {hi / (600 * 16):,.0f}"
    it = pd.read_csv(CC / "rescue_plan_items.csv").set_index("item").loc["new_floor"]
    nb["retreat_floor_m"] = f"{it.qty_low / 1e6:.1f} to {it.qty_high / 1e6:.1f}"
    nb["retreat_bld_8"] = f"{it.qty_low / 4800:,.0f} to {it.qty_high / 4800:,.0f}"


def limits(nb):
    """Land, water and carbon arithmetic for growth and retreat, compact against suburban, from commons-city outputs.

    Densities (people per km2 of built-up land): today's city = 2026 people / WorldCover 2021 built-up area in Karachi;
    compact new districts = 15,000 gross (07_relocation: mid-rise with streets, parks, schools and jobs inside);
    suburban = Bahria Town Karachi as built (WorldPop 2020 and GHSL 2020 residents over WorldCover built area).
    Growth to 2050: two stated scenarios, 1.5% and 3.0% a year from 2026 (the 2017-2023 census rate was 4.0%).
    Water: 650 million imperial gallons a day supplied (Sindh government, 2025), 4.546 litres each, before losses.
    Carbon: embodied emissions of the rescue plan (08_rescue_plan, all phases, low-high)."""
    t = pd.read_csv(CC / "baseline_towns.csv"); k = t[t.karachi]
    lc, _ = band("layers_landcover.tif", "built_wc"); km = karachi_mask()
    built_km2 = np.nansum(lc[km]) * .01
    now = CENSUS_2023 * GROWTH ** (YEAR_NOW - 2023)
    r = pd.read_csv(CC / "reuse_schemes.csv").set_index("name").loc["Bahria Town Karachi"]
    sub_hi, sub_lo = r.pop_worldpop / r.built_worldcover_km2, r.pop_ghsl / r.built_worldcover_km2
    dens = {"today": now / built_km2, "compact": 15000.0, "suburban_hi": sub_hi, "suburban_lo": sub_lo}
    nb["dens_today"] = f"{dens['today']:,.0f}"; nb["dens_suburban"] = f"{sub_lo:,.0f} to {sub_hi:,.0f}"
    nb["built_km2"] = f"{built_km2:.0f}"
    for g, tag in ((.015, "lo"), (.03, "hi")):
        add = now * ((1 + g) ** (2050 - YEAR_NOW) - 1)
        nb[f"add_2050_{tag}_m"] = f"{add / 1e6:.1f}"
        nb[f"pop_2050_{tag}_m"] = f"{(now + add) / 1e6:.1f}"
        nb[f"land_compact_{tag}"] = f"{add / dens['compact']:,.0f}"
        nb[f"land_suburban_{tag}"] = f"{add / sub_hi:,.0f} to {add / sub_lo:,.0f}"
    rp = float(nb["retreat_pop"].replace(",", ""))
    nb["retreat_land_compact"] = f"{rp / 15000:.0f}"; nb["retreat_land_suburban"] = f"{rp / sub_hi:.0f} to {rp / sub_lo:.0f}"
    lpd = 650e6 * 4.546
    nb["water_lpd_now"] = f"{lpd / now:.0f}"
    nb["water_lpd_2050_lo"] = f"{lpd / (now * 1.015 ** (2050 - YEAR_NOW)):.0f}"
    nb["water_lpd_2050_lo_k4"] = f"{(lpd + 650e6 * 4.546) / (now * 1.015 ** (2050 - YEAR_NOW)):.0f}"
    ph = pd.read_csv(CC / "rescue_plan_phases.csv")
    nb["plan_mt_lo"], nb["plan_mt_hi"] = f"{ph.ktco2e_low.sum() / 1000:.1f}", f"{ph.ktco2e_high.sum() / 1000:.1f}"
    it = pd.read_csv(CC / "rescue_plan_items.csv").set_index("item")
    nb["trees_lo"], nb["trees_hi"] = f"{it.loc['street_tree', 'qty_low'] / 1e6:.1f}", f"{it.loc['street_tree', 'qty_high'] / 1e6:.1f}"
    nb["mangrove_plant_lo"], nb["mangrove_plant_hi"] = f"{it.loc['mangrove', 'qty_low']:.0f}", f"{it.loc['mangrove', 'qty_high']:.0f}"
    hs = pd.read_csv(DEV / "commons-city/outputs/karachi/hospital_sites.csv"); hg = pd.read_csv(CC / "hospital_gap.csv")
    nb["hosp_gap_m"] = f"{hg.pop_gap.sum() / 1e6:.2f}"; nb["hosp_sites"] = str(len(hs))
    nb["hosp_sites_cover_k"] = f"{hs.people_newly_within_3km.sum() / 1000:.0f},000"


if __name__ == "__main__":
    nb = {}
    for f in (people, heat, sea, sinking, transit, waste, dust, futures, rivers, water_quality, mangrove_change, flood2022, night_heat, hospitals_map, insar_check, history, choked, south_coast, water_zoom, bahria_today, bahria_vision, flood_history, groundwater_region, network, limits):
        f(nb); print("done", f.__name__)
    (POST / "numbers.json").write_text(json.dumps(nb, indent=1), encoding="utf-8")
    print(json.dumps(nb, indent=1))
    import shutil                                   # sister posts share figures and numbers with this one
    for folder, figs in (("2026-12-karachi-commons", ["fig_futures.png", "fig_hospitals.png", "fig_south_coast.png", "fig_bahria_today.png", "fig_bahria_vision.png"]),
                         ("2026-12-karachi-rivers", ["fig_rivers.png", "fig_history.png", "fig_choked.png"])):
        V = POST.parent / folder; V.mkdir(exist_ok=True)
        for f in figs + ["numbers.json"]:
            shutil.copy(POST / f, V / f)
