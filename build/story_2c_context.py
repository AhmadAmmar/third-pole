"""Stories 4 and 5 on the November 2026 run above 2 degrees C: how it compares with every year since 1940, and what it
means. Data: Copernicus Climate Pulse ERA5 daily series; pre-industrial = 1991-2020 anomaly + 0.88 C.

    python build/story_2c_context.py      (eo environment)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

R = Path(__file__).resolve().parents[1]; OUT = R / "web/brand/azadi/stories/2026-11-2c"
BG, INK, MU, RED, ORANGE, GREY = "#f7f7f4", "#1b1b1a", "#5d5d58", "#b3262b", "#d06f2e", "#9a9891"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": BG, "savefig.facecolor": BG, "axes.facecolor": BG,
                     "axes.edgecolor": MU, "xtick.color": MU, "ytick.color": MU})
d = pd.read_csv(R / "data/climatepulse/era5_daily_series_2t_global.csv", comment="#")
d["pi"] = d["ano_91-20"] + .88; d["date"] = pd.to_datetime(d.date); d["y"] = d.date.dt.year
g = d.groupby("y").agg(mx=("pi", "max"), mean=("pi", "mean"), d15=("pi", lambda s: int((s >= 1.5).sum())), d20=("pi", lambda s: int((s >= 2).sum())))
nb = {"rank_last": int((d.pi >= d.pi.iloc[-1]).sum()), "n_days": len(d), "last": round(float(d.pi.iloc[-1]), 2),
      "max_before_2015": round(float(g.loc[:2014, "mx"].max()), 2), "max_before_2015_year": int(g.loc[:2014, "mx"].idxmax()),
      "d15_before_2015": int(g.loc[:2014, "d15"].sum()), "d15_2023_2026": int(g.loc[2023:, "d15"].sum()),
      "mean_2026_to_date": round(float(g.loc[2026, "mean"]), 2), "mean_1991_2020": round(float(g.loc[1991:2020, "mean"].mean()), 2)}
json.dump(nb, open(OUT / "context_numbers.json", "w"), indent=1); print(nb)


def frame(title, lines, credit=True):
    fig = plt.figure(figsize=(3.6, 6.4), dpi=300)
    fig.text(.07, .945, title, fontsize=16, weight="bold", color=INK, va="top", linespacing=1.15)
    y = .945 - .042 * (title.count("\n") + 1) - .035
    for l in lines:
        fig.text(.07, y, l, fontsize=10, color=INK, va="top"); y -= .03
    fig.text(.07, .035, "azadi.asia", fontsize=9, color=MU)
    if credit:
        fig.text(.93, .035, "Data: Copernicus Climate Pulse (ERA5)", fontsize=7.5, color=MU, ha="right")
    return fig, y


# story 4: each year's warmest day, and days above 1.5 C
fig, y = frame("How far outside\nthe record this is",
               ["Top: each year's single warmest day,", "in °C above 1850–1900. Bottom: how many",
                "days each year passed 1.5 °C.",
                f"Before 2015 the warmest day on record was", f"{nb['max_before_2015']:.2f} °C, in {nb['max_before_2015_year']}.",
                f"23 November 2026, at {nb['last']:.2f} °C, is the warmest", f"of all {nb['n_days']:,} days since 1940."])
a1 = fig.add_axes([.15, .37, .8, .25]); a2 = fig.add_axes([.15, .11, .8, .19], sharex=a1)
col = [RED if yr == 2026 else (ORANGE if yr >= 2023 else GREY) for yr in g.index]
a1.bar(g.index, g.mx, color=col, width=.8); a1.axhline(2, color=INK, ls="--", lw=.8); a1.axhline(1.5, color=MU, ls=":", lw=.8)
a1.text(1941, 2.04, "2 °C", fontsize=8.5); a1.text(1941, 1.54, "1.5 °C", fontsize=8.5, color=MU)
a1.set_ylabel("warmest day, °C", fontsize=8.5); a1.tick_params(labelsize=8, labelbottom=False); a1.spines[["top", "right"]].set_visible(False)
a2.bar(g.index, g.d15, color=col, width=.8); a2.set_ylabel("days ≥ 1.5 °C", fontsize=8.5)
a2.tick_params(labelsize=8); a2.spines[["top", "right"]].set_visible(False)
a2.text(2026, g.loc[2026, "d15"] + 8, "to 23 Nov", fontsize=7, ha="right", color=RED)
fig.savefig(OUT / "story_4.png"); plt.close(fig)

# story 5: what it means, in plain prose
txt = ["Is this fear-mongering? No, but the",
       "number needs to be read correctly.",
       "",
       "The Paris Agreement's 1.5 °C and 2 °C",
       "limits refer to the average over about",
       "20 years, not to single days. Daily values",
       "swing by several tenths of a degree with",
       "weather and with El Niño, which is strong",
       "this year. Five or six days above 2 °C do",
       "not mean that the 2 °C limit has been",
       "crossed.",
       "",
       "They should still be taken seriously.",
       "No day passed 1.5 °C before 2015;",
       f"{nb['d15_2023_2026']} of the roughly 1,060 days since",
       "January 2023 did, about three in four.",
       "These spikes sit on long-term warming of",
       "about 1.4 °C (World Meteorological",
       "Organization), and each further tenth of",
       "a degree makes heatwaves, glacier melt",
       "and extreme rain more likely, as South",
       "Asia saw in 2022 and again in 2026."]
fig, _ = frame("What it means", [], credit=False)
y = .85
for l in txt:
    fig.text(.07, y, l, fontsize=10.5, color=INK, va="top"); y -= .033
fig.text(.93, .035, "Sources: Copernicus; WMO; IPCC AR6", fontsize=7.5, color=MU, ha="right")
fig.savefig(OUT / "story_5.png"); plt.close(fig); print("wrote stories 4 and 5")
