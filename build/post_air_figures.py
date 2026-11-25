"""Figures and numbers for the azadi.asia air post (posts/2026-11-air), drawn from our data in the v3 palette.

    python build/post_air_figures.py          (eo environment; run when the data change, not when the text changes)

Writes into the post folder: fig_map.png, fig_pm25.png, fig_fires.png, fig_groundwater.png, and numbers.json (every
number the text quotes, so slides.tex refers to {{name}} instead of typing numbers by hand).

Sources: south-asia-smog data/episode/2026-10-20_2026-11-14.npz (MODIS MAIAC aerosol optical depth and MODIS fire pixel
counts on a 0.1 degree grid, 66-92 E, 21-35 N), outputs/pm25_ground_daily.csv (OpenAQ ground monitors, daily city means),
outputs/paddy_law_fire_timing.csv and paddy_law_stats.csv (MODIS fires 2003-2025); south-asia-groundwater
outputs/units_monthly.csv and units_trends.csv (GRACE ensemble); Natural Earth land and rivers; FAO GAUL boundaries.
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

DEV = Path.home() / "dev"
POST = DEV / "third-pole/web/brand/azadi/posts/2026-11-air"; POST.mkdir(parents=True, exist_ok=True)
SMOG, GW = DEV / "south-asia-smog", DEV / "south-asia-groundwater"
NE = DEV / "shared-geodata/data/natural_earth"
PAPER, INK, INDIGO, MADDER, MARIGOLD, STONE = "#f7f7f4", "#211d1a", "#24324a", "#9a3b32", "#d39b3a", "#6b6358"
WATER = "#c9d6dc"
IN, PK = "India: Punjab + Haryana", "Pakistan: Punjab"
MAP_DAY = "2026-11-06"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "axes.edgecolor": STONE, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.facecolor": PAPER, "axes.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3.5, foreground=PAPER)]


def save(fig, name):
    fig.savefig(POST / name, dpi=220); plt.close(fig)


def haze_map(numbers):
    e = np.load(SMOG / "data/episode/2026-10-20_2026-11-14.npz")
    i = list(e["dates"]).index(MAP_DAY); aod, fire = e["aod"][i], e["fire"][i]
    W, E_, S, N = e["extent"]; ny, nx = aod.shape
    lon = W + (np.arange(nx) + .5) * (E_ - W) / nx; lat = N - (np.arange(ny) + .5) * (N - S) / ny
    view = (67.5, 88.5, 23.0, 34.3)
    fig, ax = plt.subplots(figsize=(10, 6.6))
    ax.set_facecolor(WATER)
    land = gpd.read_file(NE / "ne_50m_land.geojson").cx[55:100, 15:45]; land.plot(ax=ax, color="#ece4d2", lw=0)
    levels = [0, .2, .4, .6, .8, 1.0, 1.5, 3.0]
    cols = ["#f4eedf", "#efd9a8", "#e3b66d", "#cf8a3f", "#b25d2a", "#8a3a1f", "#5a2113"]
    cm, norm = ListedColormap(cols), BoundaryNorm(levels, len(cols))
    ax.pcolormesh(lon, lat, np.ma.masked_invalid(aod), cmap=cm, norm=norm, shading="nearest", alpha=.92, rasterized=True)
    a1 = gpd.read_file(GW / "data/processed/admin1.geojson").explode(index_parts=False)
    a1 = a1[a1.geom_type == "Polygon"].dissolve("ADM0_NAME").reset_index()
    a1["geometry"] = a1.buffer(0.03).buffer(-0.03)          # close slivers so only national borders are drawn
    a1.boundary.plot(ax=ax, color=INK, lw=.7, alpha=.75)
    riv = gpd.read_file(NE / "ne_50m_rivers_lake_centerlines.geojson")
    names = ["Indus", "Sutlej", "Ravi", "Chenab", "Jhelum", "Beas", "Ganges", "Yamuna", "Ghaghara", "Gomati"]
    r = riv[riv.name.isin(names)]; r.plot(ax=ax, color="#4a6f8a", lw=1.1)
    fy, fx = np.where(fire > 0)
    ax.scatter(lon[fx], lat[fy], s=6 + 4 * np.sqrt(fire[fy, fx]), color=INK, alpha=.8, lw=0, zorder=5)
    cities = {"Lahore": (74.35, 31.55), "Amritsar": (74.87, 31.63), "Ludhiana": (75.85, 30.90), "Delhi": (77.21, 28.63),
              "Islamabad": (73.05, 33.70), "Multan": (71.47, 30.20), "Jaipur": (75.79, 26.91), "Lucknow": (80.95, 26.85),
              "Kanpur": (80.33, 26.45), "Dehradun": (78.03, 30.32), "Kathmandu": (85.32, 27.72), "Patna": (85.14, 25.59),
              "Bikaner": (73.31, 28.02), "Agra": (78.01, 27.18)}
    for n, (x, y) in cities.items():
        ax.plot(x, y, "o", ms=7, mfc=PAPER, mec=INK, mew=1.5, zorder=6)
        dx, ha = .18, "left"
        if n in ("Lahore", "Kanpur", "Multan"):
            dx, ha = -.18, "right"
        ax.text(x + dx, y + .14, n, fontsize=16, color=INK, ha=ha, zorder=7, path_effects=HALO)
    for t, (x, y), rot in (("HIMALAYA", (80.4, 31.2), -27), ("THAR DESERT", (71.0, 26.6), 0),
                           ("INDO-GANGETIC PLAIN", (81.4, 27.25), -22), ("PUNJAB (Pakistan)", (71.6, 32.35), 0), ("PUNJAB (India)", (76.35, 32.2), 0)):
        ax.text(x, y, t, fontsize=15 if not t.startswith("PUNJAB") else 14, color=STONE, style="italic", rotation=rot, ha="center", alpha=.9,
                path_effects=HALO, zorder=4)
    for n, (x, y) in {"Indus": (70.3, 28.2), "Sutlej": (72.2, 29.2), "Ganges": (83.5, 25.25), "Yamuna": (77.45, 27.8)}.items():
        ax.text(x, y, n, fontsize=13, color="#335a74", style="italic", path_effects=HALO, zorder=4)
    # scale bar: 200 km at 25 N
    kx = 200 / (111.32 * np.cos(np.deg2rad(25)))
    ax.plot([68.2, 68.2 + kx], [23.5, 23.5], color=INK, lw=3, solid_capstyle="butt"); ax.text(68.2 + kx / 2, 23.72, "200 km", ha="center", fontsize=14)
    ax.set_xlim(view[0], view[1]); ax.set_ylim(view[2], view[3]); ax.set_aspect(1 / np.cos(np.deg2rad(29)))
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(True); sp.set_color(STONE); sp.set_linewidth(.8)
    cax = fig.add_axes([0.06, 0.115, 0.56, 0.03])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cm), cax=cax, orientation="horizontal", ticks=levels[:-1] + [3.0])
    cb.ax.set_xticklabels(["0", ".2", ".4", ".6", ".8", "1", "1.5", "3"], fontsize=14); cb.outline.set_visible(False)
    fig.text(0.06, 0.02, "Haze (aerosol optical depth): below 0.2 clear, above 1 the sun is hidden", fontsize=15, color=INK)
    fig.text(0.68, 0.105, "●  fires detected that day", fontsize=15, color=INK)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.995, bottom=0.2)
    save(fig, "fig_map.png")
    box = aod[(lat[:, None] > 28) & (lat[:, None] < 32) & np.ones_like(aod, bool) & ((lon[None, :] > 73) & (lon[None, :] < 78))]
    numbers.update(map_day="6 November 2026", map_fire_cells=int((fire > 0).sum()), map_aod_punjab=round(float(np.nanmedian(box)), 1))


def ventilation(numbers):
    """Monthly mean mixing-layer height (m), 10 m wind (m/s) and ventilation coefficient (their product, m2/s: how fast
    the air near the ground is replaced), ERA5 daily means 2019-2026, Delhi and Lahore (south-asia-smog step 02)."""
    c = pd.read_csv(SMOG / "outputs/city_daily.csv", parse_dates=["date"])
    out = {}
    for city in ("Delhi", "Lahore"):
        x = c[c.city == city].copy(); x["vc"] = x.boundary_layer_height * x.wind
        m = x.groupby(x.date.dt.month)[["boundary_layer_height", "wind", "vc"]].mean(); out[city] = m
        key = city.lower()
        numbers[f"{key}_blh_may"] = f"{m.loc[5, 'boundary_layer_height']:,.0f}"; numbers[f"{key}_blh_nov"] = f"{m.loc[11, 'boundary_layer_height']:,.0f}"
        numbers[f"{key}_wind_nov"] = f"{m.loc[11, 'wind']:.1f}"; numbers[f"{key}_wind_may"] = f"{m.loc[5, 'wind']:.1f}"
        numbers[f"{key}_vc_nov_share"] = f"{m.loc[11, 'vc'] / m.loc[5, 'vc']:.0%}"
        numbers[f"{key}_vc_oct_to_nov"] = f"{1 - m.loc[11, 'vc'] / m.loc[10, 'vc']:.0%}"
    numbers["met_years"] = "2019 to 2026"
    return out


def pm25_cycle(numbers):
    d = pd.read_csv(SMOG / "outputs/pm25_ground_daily.csv", parse_dates=["date"])
    vent = ventilation(numbers)
    fig, ax = plt.subplots(figsize=(10, 3.45))
    months = np.arange(1, 13)
    ax2 = ax.twinx(); ax2.set_zorder(0); ax.set_zorder(1); ax.patch.set_visible(False)
    vc = (vent["Delhi"].vc + vent["Lahore"].vc) / 2 / 1000
    ax2.bar(months, vc.reindex(months).values, width=.62, color="#d8cdb6", lw=0)
    ax2.set_ylabel("ventilation, thousand m²/s\n(bars: how fast the air is replaced)", color=STONE, fontsize=12)
    ax2.tick_params(colors=STONE, labelsize=11); ax2.spines["right"].set_visible(True); ax2.spines["right"].set_color(STONE)
    for c, col in (("Delhi", MADDER), ("Lahore", INDIGO)):
        s = d[(d.city == c) & (d.date.dt.year <= 2025)]
        m = s.groupby(s.date.dt.month).pm25.median().reindex(months)
        ax.plot(months, m.values, "-o", color=col, lw=2.6, ms=6)
        ax.text(1.25, m.values[0] + (14 if c == "Lahore" else -18), c, color=col, fontsize=14, va="center", fontweight="bold",
                path_effects=[pe.withStroke(linewidth=3, foreground=PAPER)])
        numbers[f"pm25_{c.lower()}_nov"] = int(round(m.loc[11])); numbers[f"pm25_{c.lower()}_jul"] = int(round(m.loc[7]))
    ax.axhline(15, color=STONE, lw=1, ls="--"); ax.text(1.1, 22, "WHO daily guideline, 15", fontsize=12, color=STONE)
    ax.set_xticks(months, list("JFMAMJJASOND")); ax.set_xlim(.5, 12.5)
    ax.set_ylabel("PM2.5, micrograms per m³\n(median of daily means)")
    ax.axvspan(10.5, 11.5, color=MARIGOLD, alpha=.18, lw=0)
    fig.tight_layout(); save(fig, "fig_pm25.png")
    numbers["pm25_years"] = "2019 to 2025"


def fires_chart(numbers):
    t = pd.read_csv(SMOG / "outputs/paddy_law_fire_timing.csv"); s = pd.read_csv(SMOG / "outputs/paddy_law_stats.csv").set_index("series")
    w = t.pivot(index="year", columns="region", values="fires")
    fig, ax = plt.subplots(figsize=(10, 3.45))
    ax.axvspan(2007.5, 2009.5, color=MARIGOLD, alpha=.22, lw=0)
    ax.text(2008.5, 37.5, "groundwater\nlaws", ha="center", fontsize=11, color=STONE, va="top")
    ax.plot(w.index, w[IN] / 1000, "-o", color=MADDER, lw=2.6, ms=5)
    ax.plot(w.index, w[PK] / 1000, "-o", color=INDIGO, lw=2.6, ms=5)
    ax.annotate(f"{w.loc[2021, IN]:,} in 2021", (2021, w.loc[2021, IN] / 1000), xytext=(2016.2, 37), fontsize=12, color=MADDER,
                arrowprops=dict(arrowstyle="-", color=MADDER, lw=.8))
    ax.annotate(f"{w.loc[2025, IN]:,} in 2025", (2025, w.loc[2025, IN] / 1000), xytext=(2021.6, 12.5), fontsize=12, color=MADDER,
                arrowprops=dict(arrowstyle="-", color=MADDER, lw=.8))
    ax.text(2009.9, 15.5, "India: Punjab and Haryana", color=MADDER, fontsize=13, fontweight="bold")
    ax.text(2003, 5.2, "Pakistan: Punjab", color=INDIGO, fontsize=13, fontweight="bold")
    ax.set_ylabel("fire pixels detected per season\n(thousands, 15 Sep to 15 Dec)"); ax.set_ylim(0, 39); ax.set_xlim(2002.5, 2025.8)
    fig.tight_layout(); save(fig, "fig_fires.png")
    numbers.update(fires_in_2021=f"{w.loc[2021, IN]:,}", fires_in_2025=f"{w.loc[2025, IN]:,}", fires_drop=f"{1 - w.loc[2025, IN] / w.loc[2021, IN]:.0%}",
                   fires_pk_early=f"{w.loc[2003:2009, PK].mean():,.0f}", fires_pk_late=f"{w.loc[2023:2025, PK].mean():,.0f}",
                   nov_pre=f"{s.loc[IN, 'nov_share_2003_2008']:.0%}", nov_post=f"{s.loc[IN, 'nov_share_2010_2025']:.0%}",
                   nov_pk=f"{s.loc[PK, 'nov_share_2010_2025']:.0%}", step_p_gap=f"{s.loc['gap India - Pakistan', 'step_p']:.2f}")


def groundwater_chart(numbers):
    g = pd.read_csv(GW / "outputs/units_monthly.csv"); g = g[g.stores != "CLSM"]; g["year"] = g.month.str[:4].astype(int)
    u = pd.read_csv(GW / "outputs/units_trends.csv"); u = u[u.period.str.startswith("whole")].set_index("unit")
    fig, ax = plt.subplots(figsize=(10, 3.45))
    ax.axvspan(2017.5, 2018.5, color="#dcd3c0", lw=0); ax.text(2018, 15, "no\nsatellite", fontsize=10, color=STONE, ha="center")
    ends = {}
    for unit, c, lab in (("Indian Punjab, Haryana, Delhi", MADDER, "India: Punjab,\nHaryana, Delhi"), ("Pakistan Punjab", INDIGO, "Pakistan:\nPunjab")):
        a = g[g.unit == unit].groupby("year").gwsa_cm.mean(); a = a[a.index <= 2025]
        ax.plot(a.index, a.values, "-o", color=c, lw=2.6, ms=5); ax.text(2025.4, a.values[-1], lab, color=c, fontsize=12, va="center", fontweight="bold")
        ends[unit] = a.values[-1] - a.values[0]
    ax.axhline(0, color=STONE, lw=.8); ax.set_xlim(2001.5, 2028.8)
    ax.set_ylabel("groundwater, cm of water\n(vs 2004-09 average)")
    fig.tight_layout(); save(fig, "fig_groundwater.png")
    t = pd.read_csv(GW / "outputs/units_trends.csv")
    per = lambda unit, pre: abs(t[(t.unit == unit) & t.period.str.startswith(pre)].trend_cm_yr.iloc[0])
    numbers.update(gw_in_0209=f"{per('Indian Punjab, Haryana, Delhi', '2002'):.1f}", gw_in_2018=f"{per('Indian Punjab, Haryana, Delhi', '2018'):.1f}",
                   gw_pk_1017=f"{per('Pakistan Punjab', '2010'):.1f}", gw_pk_2018=f"{per('Pakistan Punjab', '2018'):.1f}")
    numbers.update(gw_in=f"{abs(u.loc['Indian Punjab, Haryana, Delhi', 'trend_cm_yr']):.1f}", gw_pk=f"{abs(u.loc['Pakistan Punjab', 'trend_cm_yr']):.1f}",
                   gw_in_total=f"{abs(ends['Indian Punjab, Haryana, Delhi']):.0f}")


def health_cost(numbers):
    """Cigarette equivalent (PM2.5 / 22, Berkeley Earth) and life expectancy lost (0.098 years per ug/m3 above the WHO
    annual guideline of 5, the AQLI coefficient) for Lahore and Delhi, 2026 to date, from south-asia-smog step 52."""
    c = pd.read_csv(SMOG / "outputs/city_update_2025_2026.csv")
    for city in ("Lahore", "Delhi"):
        r = c[(c.city == city) & (c.year == 2026)].iloc[0]
        numbers[f"{city.lower()}_pm25_2026"] = f"{r.pm25:.0f}"
        numbers[f"{city.lower()}_cigs_2026"] = f"{r.cigarettes_per_day:.1f}"
        numbers[f"{city.lower()}_years_2026"] = f"{r.life_years_lost:.1f}"
        numbers[f"{city.lower()}_cigs_year_2026"] = f"{r.cigarettes_per_day * 365:,.0f}"
    numbers["health_to"] = "14 November 2026"


if __name__ == "__main__":
    nums = {}
    for f in (haze_map, pm25_cycle, fires_chart, groundwater_chart, health_cost):
        f(nums)
    (POST / "numbers.json").write_text(json.dumps(nums, indent=1), encoding="utf-8")
    print(json.dumps(nums, indent=1))
