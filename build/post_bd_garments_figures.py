"""Figures for posts/2026-12-bangladesh-garments. Numbers: marxist-economics/examples/bangladesh/numbers.json (calc.py,
every input sourced). Factory map: Overture Maps places (November 2026), manufacturers and named garment firms only.

    python build/post_bd_garments_figures.py      (eo environment)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import contextily as cx
import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import pandas as pd

DEV = Path.home() / "dev"; N = json.load(open(Path.home() / "marxist-economics/examples/bangladesh/numbers.json", encoding="utf-8"))
P = DEV / "third-pole/web/brand/azadi/posts/2026-12-bangladesh-garments"; P.mkdir(parents=True, exist_ok=True)
BG, INK, MU, RED, GREY, GOLD = "#f7f7f4", "#1b1b1a", "#5d5d58", "#b3262b", "#9a9891", "#d39b3a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12, "figure.facecolor": BG, "savefig.facecolor": BG, "axes.facecolor": BG,
                     "axes.edgecolor": MU})
HALO = [pe.withStroke(linewidth=2.6, foreground="white")]
I, C = N["inputs"], N["calc"]


def save(fig, name):
    import os, time
    tmp = P / (name + ".tmp.png"); fig.savefig(tmp, dpi=300); plt.close(fig)
    for _ in range(20):                                  # the file may be held open by an image viewer
        try:
            os.replace(tmp, P / name); break
        except OSError:
            time.sleep(.5)
    print("wrote", name)


# 1. minimum wage since 1986, with the demands
w = {int(k): v for k, v in I["min_wage_hist_tk"]["value"].items()}
fig, ax = plt.subplots(figsize=(7.2, 4.4))
ax.step(list(w), list(w.values()), where="post", color=INK, lw=2)
ax.plot(list(w), list(w.values()), "o", color=INK, ms=5)
for y, val in w.items():
    ax.text(y, val + 700, f"{val:,}", ha="center", fontsize=10)
for y, d, lab in ((2023, I["demand_2023_tk"]["value"], "demanded 2023"), (2026, I["demand_2026_tk"]["value"], "demanded 2026")):
    ax.plot(y, d, "D", color=RED, ms=8); ax.text(y - .4, d, f"{lab}: {d:,}", ha="right", va="center", fontsize=10.5, color=RED)
ax.set_ylabel("Tk a month", fontsize=11.5); ax.set_xlim(1984, 2028); ax.set_ylim(0, 32000)
ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=10.5)
fig.subplots_adjust(left=.12, right=.98, top=.97, bottom=.1); save(fig, "fig_wage.png")

# 2. where the factory price of a basic T-shirt goes
fob = I["fob_tshirt_usd"]["value"]; fabric = I["fabric_share_tshirt"]["value"]; making = I["making_share_tshirt"]["value"]
wage_lo, wage_hi = C["wage_per_tshirt_usd_range_2023"]
parts = [("Fabric", fabric * fob, GREY), ("Making\n(factory labour)", making * fob, GOLD),
         ("Other inputs,\noverheads, profit", fob * (1 - fabric - making), "#c9c7c0")]
fig, ax = plt.subplots(figsize=(7.2, 3.2)); left = 0
for lab, val, col in parts:
    ax.barh(0, val, left=left, color=col, height=.5); ax.text(left + val / 2, 0, f"${val:.2f}", ha="center", va="center", fontsize=11.5)
    ax.text(left + val / 2, -.32, lab, ha="center", va="top", fontsize=11); left += val
ax.barh(.62, (wage_lo + wage_hi) / 2, left=fabric * fob, color=RED, height=.18)
ax.text(fabric * fob + .12, .62, f"sewing wages at the minimum: {wage_lo * 100:.0f}–{wage_hi * 100:.0f} US cents", va="center", fontsize=10.5, color=RED)
ax.set_xlim(0, fob); ax.set_ylim(-.9, .85); ax.axis("off")
ax.text(0, .82, f"Basic T-shirt, factory price (FOB) US${fob:.2f}", fontsize=12, weight="bold")
fig.subplots_adjust(left=.02, right=.98, top=.97, bottom=.02); save(fig, "fig_price.png")

# 3. the eight-hour day: hours that pay the wage and hours of surplus labour
fig, ax = plt.subplots(figsize=(7.2, 2.8))
for i, (lab, tn) in enumerate((("If surplus value is 3.1 times wages", C["necessary_hours_of_8_min"]), ("If surplus value is 0.8 times wages", C["necessary_hours_of_8_max"]))):
    ax.barh(i, tn, color=GREY, height=.55); ax.barh(i, 8 - tn, left=tn, color=RED, height=.55)
    ax.text(tn / 2, i, f"{tn:.1f} h\nwage", ha="center", va="center", fontsize=10.5, color="white")
    ax.text(tn + (8 - tn) / 2, i, f"{8 - tn:.1f} h unpaid (surplus labour)", ha="center", va="center", fontsize=10.5, color="white")
    ax.text(0, i + .38, lab, fontsize=10.5)
ax.set_xlim(0, 8); ax.set_xticks(range(9)); ax.set_xlabel("hours of an eight-hour working day", fontsize=11)
ax.set_yticks([]); ax.spines[["top", "right", "left"]].set_visible(False); ax.set_ylim(-.5, 1.75)
fig.subplots_adjust(left=.03, right=.97, top=.97, bottom=.2); save(fig, "fig_day.png")

# 4. the garment belt around Dhaka
g = pd.read_csv(DEV / "shared-geodata/data/bangladesh/garment_places_overture.csv")
keep = g.cat.isin(["textile_manufacturer", "clothing_company", "manufacturing_and_industrial_goods"]) | (
    g.name.fillna("").str.contains("garment|apparel|knit|rmg|sweater|denim", case=False) & ~g.cat.fillna("").str.contains("store|shop|tailor"))
g = gpd.GeoDataFrame(g[keep], geometry=gpd.points_from_xy(g[keep].lon, g[keep].lat), crs=4326).to_crs(3857)
b = gpd.GeoSeries.from_xy([90.05, 90.75], [23.55, 24.15], crs=4326).to_crs(3857).total_bounds
inbox = g.cx[b[0]:b[2], b[1]:b[3]]
fig, ax = plt.subplots(figsize=(7.2, 6.0)); ax.axis("off"); ax.set_xlim(b[0], b[2]); ax.set_ylim(b[1], b[3])
cx.add_basemap(ax, source=cx.providers.Esri.WorldGrayCanvas, zoom=11, attribution=False)
ax.hexbin(inbox.geometry.x, inbox.geometry.y, gridsize=34, mincnt=1, cmap="Reds", alpha=.85, zorder=3)
for n, lo, la in (("Dhaka", 90.41, 23.78), ("Savar", 90.26, 23.85), ("Ashulia", 90.30, 23.90), ("Gazipur", 90.42, 24.00),
                  ("Narayanganj", 90.50, 23.62), ("Tongi", 90.40, 23.89), ("Rana Plaza (2013)", 90.257, 23.846)):
    x, y = gpd.GeoSeries.from_xy([lo], [la], crs=4326).to_crs(3857).iloc[0].coords[0]
    ax.plot(x, y, "o", ms=4, mfc="white", mec=INK, zorder=5); ax.text(x + 900, y + 600, n, fontsize=11, path_effects=HALO, zorder=5)
fig.subplots_adjust(left=0, right=1, top=1, bottom=0); save(fig, "fig_belt.png")
json.dump({"mapped_firms_dhaka_box": int(len(inbox)), "mapped_firms_bd": int(len(g))}, open(P / "map_numbers.json", "w"))
print("firms in Dhaka box", len(inbox), "of", len(g))
