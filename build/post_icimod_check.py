"""Chart for the ecology post: our snow-persistence anomalies beside ICIMOD's 2026 figure.
    python build/post_icimod_check.py      (eo environment; data from uib-snow-cover/src/icimod_check_snow_persistence.py)"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
DEV = Path.home() / "dev"; P = DEV / "third-pole/web/brand/azadi/posts/2026-12-thirdpole-ecology"
d = pd.read_csv(DEV / "uib-snow-cover/outputs/icimod_check_snow_persistence.csv")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12, "figure.facecolor": "#f7f7f4", "savefig.facecolor": "#f7f7f4"})
fig, ax = plt.subplots(figsize=(7.2, 3.5))
ax.bar(d.season.str[2:], d.anomaly_pct, color=["#2f6f9f" if v > 0 else "#9a3b32" for v in d.anomaly_pct], width=.75)
ax.scatter([d.season.str[2:].iloc[-1]], [-27], marker="D", s=90, color="#d39b3a", edgecolor="#211d1a", zorder=5, label="ICIMOD, 2025-26: -27%")
ax.axhline(0, color="#211d1a", lw=.8); ax.set_ylabel("snow persistence, % from normal")
ax.tick_params(axis="x", rotation=90, labelsize=10.5); ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="upper left", fontsize=11.5, frameon=False)
fig.subplots_adjust(left=.13, right=.98, top=.97, bottom=.25); fig.savefig(P / "fig_icimod_check.png", dpi=300); print("ok")
