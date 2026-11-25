"""COP31 post: daily global temperature in October-November 2026 with the conference period (9-22 November) shaded.
Data: Copernicus Climate Pulse (ERA5), pre-industrial = 1991-2020 anomaly + 0.88 C.

    python build/post_cop31_heat.py      (eo environment)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

R = Path(__file__).resolve().parents[1]; P = R / "web/brand/azadi/posts/2026-12-cop31"
BG, INK, MU, RED, GREY = "#f7f7f4", "#1b1b1a", "#5d5d58", "#b3262b", "#9a9891"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": BG, "savefig.facecolor": BG, "axes.facecolor": BG})
d = pd.read_csv(R / "data/climatepulse/era5_daily_series_2t_global.csv", comment="#"); d["date"] = pd.to_datetime(d.date)
d["pi"] = d["ano_91-20"] + .88; s = d[d.date >= "2026-10-01"]
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.axvspan(pd.Timestamp("2026-11-08 12:00"), pd.Timestamp("2026-11-22 12:00"), color="#e6e1d3", zorder=0)
ax.text(pd.Timestamp("2026-11-15"), 2.33, "COP31 in session,\n9–22 November", ha="center", fontsize=11, color=INK)
ax.bar(s.date, s.pi, color=[RED if v >= 2 else GREY for v in s.pi], width=.8, zorder=2)
ax.axhline(2, color=INK, lw=.9, ls="--", zorder=3); ax.text(pd.Timestamp("2026-10-02"), 2.03, "2 °C above 1850–1900", fontsize=10.5)
ax.set_ylim(1.4, 2.45); ax.set_ylabel("°C above 1850–1900", fontsize=11)
ax.xaxis.set_major_locator(mdates.DayLocator(bymonthday=[1, 15])); ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
ax.tick_params(labelsize=10.5); ax.spines[["top", "right"]].set_visible(False)
fig.subplots_adjust(left=.11, right=.99, top=.97, bottom=.1); fig.savefig(P / "fig_heat.png", dpi=300)
json.dump({"last_day": str(d.date.iloc[-1].date()), "last_pi": round(float(d.pi.iloc[-1]), 2)}, open(P / "heat_numbers.json", "w")); print("ok")
