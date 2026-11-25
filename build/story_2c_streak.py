"""Instagram stories (1080 x 1920) on the November 2026 run of days above 2 degrees C over pre-industrial.

    python build/story_2c_streak.py      (eo environment)

Data: Copernicus Climate Pulse, ERA5 daily global mean 2 m temperature and anomaly against 1991-2020
(data/climatepulse/era5_daily_series_2t_global.csv). Pre-industrial (1850-1900) anomaly = 1991-2020 anomaly + 0.88 C,
the offset Copernicus uses. The latest days are preliminary and change slightly when final.
Writes web/brand/azadi/stories/2026-11-2c/story_1.png, story_2.png (and story_3.png from story_2c_map.py).
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

R = Path(__file__).resolve().parents[1]
OUT = R / "web/brand/azadi/stories/2026-11-2c"; OUT.mkdir(parents=True, exist_ok=True)
BG, INK, MU, RED = "#f7f7f4", "#1b1b1a", "#5d5d58", "#b3262b"
OFFSET = 0.88
plt.rcParams.update({"font.family": "Source Sans 3", "font.size": 15, "figure.facecolor": BG, "savefig.facecolor": BG,
                     "axes.facecolor": BG, "axes.edgecolor": MU, "xtick.color": MU, "ytick.color": MU})
for f in ("Source Sans 3", "DejaVu Sans"):
    try:
        matplotlib.font_manager.findfont(f, fallback_to_default=False); plt.rcParams["font.family"] = f; break
    except Exception:
        continue

d = pd.read_csv(R / "data/climatepulse/era5_daily_series_2t_global.csv", comment="#", header=0, names=["date", "t", "clim", "ano", "status"], parse_dates=["date"], date_format="%Y-%m-%d")
d["pi"] = d.ano + OFFSET; d["year"] = d.date.dt.year; d["doy"] = d.date.dt.dayofyear
last = d.iloc[-1]
above = (d.pi >= 2.0).values
run, best = 0, (0, None)
for i, a in enumerate(above):
    run = run + 1 if a else 0
    if run > best[0]:
        best = (run, i)
streak_end = d.iloc[best[1]].date; streak_start = d.iloc[best[1] - best[0] + 1].date
cur = 0
for a in above[::-1]:
    if not a:
        break
    cur += 1
nb = {"streak_days_in_data": int(best[0]), "streak_start": str(streak_start.date()), "streak_end": str(streak_end.date()),
      "current_run_to_last_day": cur, "last_day": str(last.date.date()), "last_value": round(float(last.pi), 2),
      "last_status": last.status, "max_2026": round(float(d[d.year == 2026].pi.max()), 2),
      "days_ge2_before_2026": int(((d.pi >= 2.0) & (d.year < 2026)).sum())}
json.dump(nb, open(OUT / "numbers.json", "w"), indent=1); print(nb)


def frame(title, lines):
    fig = plt.figure(figsize=(3.6, 6.4), dpi=300)
    fig.text(.07, .945, title, fontsize=16, weight="bold", color=INK, va="top", linespacing=1.15)
    y = .945 - .042 * (title.count("\n") + 1) - .035
    for l in lines:                                    # lines are pre-broken at <= 42 characters; fixed line spacing
        fig.text(.07, y, l, fontsize=10, color=INK, va="top"); y -= .03
    fig.text(.07, .035, "azadi.asia", fontsize=9, color=MU)
    fig.text(.93, .035, "Data: Copernicus Climate Pulse (ERA5)", fontsize=7.5, color=MU, ha="right")
    return fig


# story 1: every year since 1940
fig = frame("Global temperature,\nevery day since 1940",
            ["Each line is one year: the global average", "temperature each day, in degrees above", "the 1850–1900 average. Grey lines are", "1940 to 2022; 2026 is in red."])
ax = fig.add_axes([.15, .12, .8, .6])
for y, g in d[d.year < 2023].groupby("year"):
    ax.plot(g.doy, g.pi, color="#c9c7c0", lw=.4)
for y, c in ((2023, "#e6a04b"), (2024, "#d06f2e")):
    g = d[d.year == y]; ax.plot(g.doy, g.pi, color=c, lw=1); ax.text(368, g.pi.iloc[-1] + (.12 if y == 2023 else -.12), str(y), fontsize=9, color=c, va="center")
g = d[d.year == 2026]; ax.plot(g.doy, g.pi, color=RED, lw=1.6); ax.text(g.doy.iloc[-1] + 2, g.pi.iloc[-1] + .08, "2026", fontsize=10, color=RED, weight="bold")
ax.axhline(2.0, color=INK, lw=.8, ls="--"); ax.text(5, 2.03, "2 °C above 1850–1900", fontsize=9, color=INK)
ax.set_xticks([1, 91, 182, 274]); ax.set_xticklabels(["Jan", "Apr", "Jul", "Oct"], fontsize=9)
ax.set_ylabel("°C above 1850–1900", fontsize=9, labelpad=2); ax.tick_params(labelsize=9); ax.spines[["top", "right"]].set_visible(False)
ax.set_xlim(1, 380)
fig.savefig(OUT / "story_1.png"); plt.close(fig)

# story 2: October and November 2026, day by day
s = d[(d.date >= "2026-10-01")]
fig = frame("Days in a row above 2 °C,\nNovember 2026",
            ["Each bar is one day's global average", "temperature, in degrees above 1850–1900.",
             f"From {streak_start:%d} to {streak_end:%d November} every day passed", "2 °C (red): five days in the published",
             "data. Copernicus reported a sixth day", "on 24 November.",
             f"Before 2026, only {nb['days_ge2_before_2026']} days had passed 2 °C:", "17 and 18 November 2023."])
ax = fig.add_axes([.15, .15, .8, .42])
ax.bar(s.date, s.pi, color=[RED if v >= 2 else "#9a9891" for v in s.pi], width=.8)
ax.axhline(2.0, color=INK, lw=.8, ls="--")
pre = s[s.status != "FINAL"]
for _, r in pre.iterrows():
    ax.text(r.date, r.pi + .03, "p", fontsize=7, ha="center", color=MU)
ax.set_ylim(1.0, 2.4); ax.set_ylabel("°C above 1850–1900", fontsize=9, labelpad=2)
ax.xaxis.set_major_locator(matplotlib.dates.DayLocator(bymonthday=[1, 15])); ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%d %b")); ax.tick_params(labelsize=8.5)
ax.spines[["top", "right"]].set_visible(False)
fig.text(.07, .085, "p: preliminary value, may change slightly", fontsize=8, color=MU)
fig.savefig(OUT / "story_2.png"); plt.close(fig)
print("wrote stories 1 and 2")
