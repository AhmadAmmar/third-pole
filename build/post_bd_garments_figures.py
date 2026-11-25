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
BG, INK, MU, RED, GREY, GOLD = "#000000", "#ffffff", "#b8b8b8", "#e0453a", "#7a7a7a", "#e3a73f"   # black, as the Sialkot deck
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12, "figure.facecolor": BG, "savefig.facecolor": BG, "axes.facecolor": BG,
                     "axes.edgecolor": MU, "text.color": INK, "axes.labelcolor": INK, "xtick.color": MU, "ytick.color": MU})
HALO = [pe.withStroke(linewidth=2.6, foreground="black")]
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


# 1. minimum wage since 1986, with the waves of strikes, protests and wage boards (sources: Daily Star, libcom and WSWS 2006,
#    Wikipedia 2010 protests, ABA report on the 2016-2020 Ashulia cases, Clean Clothes Campaign, AP and Al Jazeera 2023-2026)
w = {int(k): v for k, v in I["min_wage_hist_tk"]["value"].items()}
EVENTS = [(2006.4, "2006: 1.8 million strike; wage board"), (2010.5, "2010: Ashulia strike; wage board"), (2012.45, "2012: Ashulia protests"),
          (2013.85, "2013: clashes; wage board"), (2016.95, "2016: Ashulia strike; leaders charged"), (2018.95, "2018–19: strikes; 5,000 fired"),
          (2023.8, "2023: 4 killed"), (2024.75, "2024: uprising"), (2026.75, "2026: protests")]
fig, ax = plt.subplots(figsize=(7.2, 5.0))
for x, lab in EVENTS:
    ax.axvline(x, color=RED, lw=1, alpha=.55, zorder=1)
    ax.text(x - .12, 28300 if x > 2026 else (21300 if x > 2023 else 31600), lab, rotation=90, ha="right", va="top", fontsize=9, color=RED, zorder=4)
ax.step(list(w), list(w.values()), where="post", color=INK, lw=2.2, zorder=3)
ax.plot(list(w), list(w.values()), "o", color=INK, ms=5, zorder=3)
for y, val in w.items():
    ax.text(y + .3, val - 1500 if y >= 2006 else val + 900, f"{val:,}", ha="left", fontsize=10, zorder=4)
for y, d in ((2023, I["demand_2023_tk"]["value"]), (2026, I["demand_2026_tk"]["value"])):
    ax.plot(y, d, "D", color=GOLD, ms=8, zorder=5); ax.text(y - .35, d, f"{d:,}", ha="right", va="center", fontsize=10, color=GOLD, zorder=5)
ax.plot([], [], color=RED, lw=1.5, label="strikes, protests, wage boards"); ax.plot([], [], "D", color=GOLD, ms=8, ls="", label="workers' demand")
ax.legend(loc="upper left", fontsize=10, frameon=False, bbox_to_anchor=(0, .78))
ax.set_ylabel("minimum wage, Tk a month", fontsize=11); ax.set_xlim(1984, 2029.5); ax.set_ylim(0, 32000)
ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=10)
fig.subplots_adjust(left=.12, right=.98, top=.98, bottom=.08); save(fig, "fig_wage.png")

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

# 4. garment-belt map dropped: open place data showed offices, not factories (needs Open Supply Hub or Mapped in Bangladesh)
