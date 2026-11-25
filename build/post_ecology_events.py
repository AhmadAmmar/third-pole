"""Numbered map of disasters, struggles and big projects across the Third Pole, for the ecology and COP31 posts.
Each event has a number on the map; the key (events_key.csv) is set out on the slides after the map, so the map
carries no long labels.

    python build/post_ecology_events.py      (eo environment)

Positions: OpenStreetMap or the place named in the source; approximate to a few kilometres.
"""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import contextily as cx
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd

DEV = Path.home() / "dev"; POSTS = DEV / "third-pole/web/brand/azadi/posts"
PE, PC = POSTS / "2026-12-thirdpole-ecology", POSTS / "2026-12-cop31"
PAPER, INK, MADDER, INDIGO, MARIGOLD = "#f7f7f4", "#211d1a", "#9a3b32", "#24324a", "#d39b3a"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
# kind: d = disaster, s = people's struggle, p = big project
EV = [("Attabad", 74.82, 36.31, "d", 2010, "a landslide blocks the Hunza River and its lake drowns villages; protesters for the displaced were jailed"),
      ("Kedarnath", 79.07, 30.73, "d", 2013, "a lake above the temple town bursts in monsoon rain; thousands killed"),
      ("Chamoli", 79.73, 30.37, "d", 2021, "rock and ice fall from a peak; the flood wrecks two hydropower plants"),
      ("Melamchi", 85.57, 27.83, "d", 2021, "a monsoon flood of mud and boulders buries the town"),
      ("South Lhonak", 88.20, 27.91, "d", 2023, "a glacial lake bursts and sweeps away the Teesta-III dam"),
      ("Thame", 86.65, 27.83, "d", 2024, "a glacial lake bursts and buries a Sherpa village below Everest"),
      ("Rasuwa", 85.45, 28.33, "d", 2026, "a glacier collapse and landslide just inside Tibet send a flood down the Bhote Koshi into Nepal; at least 903 dead"),
      ("Astore", 74.86, 35.36, "d", 2026, "a July cloudburst at Lous Bala floods homes and fields"),
      ("Tarbela T-5", 72.69, 34.09, "d", 2026, "rock collapses into the new power tunnel; river releases raised 162%"),
      ("Okara", 73.45, 30.81, "s", 2001, "tenant farmers resist eviction from military farms; eight killed"),
      ("Siachen", 77.10, 35.42, "s", 1984, "Indian and Pakistani armies have occupied the glacier since 1984"),
      ("Joshimath", 79.56, 30.56, "s", 2023, "the town cracks and sinks; residents blame a power tunnel"),
      ("Leh", 77.58, 34.16, "s", 2025, "protest for land rights and self-rule in Ladakh; four killed"),
      ("Cholistan", 71.5, 28.6, "s", 2025, "Sindh's farmers stop six canals planned for desert corporate farms"),
      ("Diamer-Bhasha", 73.74, 35.52, "s", 2025, "4,200+ families face displacement; compensation protests in Chilas"),
      ("Muzaffarabad", 73.47, 34.37, "s", 2019, "Darya Bachao, Muzaffarabad Bachao: save the river, against the Neelum diversion"),
      ("Rawalakot", 73.76, 33.86, "s", 2026, "the Awami Action Committee is banned; dozens of protesters killed"),
      ("Medog", 95.33, 29.33, "p", 2025, "China begins a 60 GW dam on the Yarlung Tsangpo, 50 km above India"),
      ("Qosh Tepa", 66.9, 36.9, "p", 2023, "an Afghan canal to take up to a third of the Amu Darya"),
      ("Kumtor", 78.20, 41.86, "p", 1997, "a gold mine digs through glacier ice in the Tian Shan"),
      ("Neelum-Jhelum", 73.72, 34.40, "p", 2018, "969 MW plant diverts the Neelum; shut since its 2024 tunnel collapse")]
OFF = {"Muzaffarabad": (-110000, 0), "Neelum-Jhelum": (90000, 50000), "Rawalakot": (-60000, -100000), "Tarbela T-5": (-130000, -30000),
       "Diamer-Bhasha": (-110000, 70000), "Astore": (90000, -40000), "Attabad": (0, 100000), "Joshimath": (-80000, 80000),
       "Chamoli": (60000, -70000), "Thame": (60000, 80000), "Melamchi": (-60000, -80000), "Rasuwa": (-60000, 100000), "Kedarnath": (-100000, -20000)}


def main():
    d = pd.DataFrame(EV, columns=["place", "lon", "lat", "kind", "year", "what"])
    d["k"] = d.kind.map({"d": 0, "s": 1, "p": 2}); d = d.sort_values(["k", "lon"]).reset_index(drop=True); d["n"] = range(1, len(d) + 1)
    d.drop(columns="k").to_csv(PE / "events_key.csv", index=False)
    g = gpd.GeoDataFrame(d, geometry=gpd.points_from_xy(d.lon, d.lat), crs=4326).to_crs(3857)
    fig, ax = plt.subplots(figsize=(7.2, 4.6)); ax.axis("off")
    b = gpd.GeoSeries.from_xy([64.5, 97.5], [26.0, 43.0], crs=4326).to_crs(3857).total_bounds
    ax.set_xlim(b[0], b[2]); ax.set_ylim(b[1], b[3])
    cx.add_basemap(ax, source=cx.providers.Esri.WorldShadedRelief, zoom=6, attribution=False)
    col = {"d": MADDER, "s": INDIGO, "p": MARIGOLD}
    for _, r in g.iterrows():
        x, y = r.geometry.x, r.geometry.y; dx, dy = OFF.get(r.place, (0, 0))
        if dx or dy:
            ax.plot([x, x + dx], [y, y + dy], color=INK, lw=.7, zorder=4); ax.plot(x, y, "o", ms=2.5, color=INK, zorder=4)
        ax.scatter(x + dx, y + dy, s=230, color=col[r.kind], edgecolor="white", lw=1, zorder=5)
        ax.text(x + dx, y + dy, str(r.n), ha="center", va="center", fontsize=10, color="white", weight="bold", zorder=6)
    for k, l in (("d", "Disaster"), ("s", "People's struggle"), ("p", "Big project")):
        ax.scatter([], [], s=140, color=col[k], label=l)
    ax.legend(loc="lower left", fontsize=12, facecolor=PAPER, edgecolor="none")
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(PE / "fig_struggles.png", dpi=300); plt.close(fig)
    shutil.copy(PE / "fig_struggles.png", PC / "fig_struggles.png"); shutil.copy(PE / "events_key.csv", PC / "events_key.csv")
    for _, r in d.iterrows():
        print(f"{r.n} {r.place} {r.year}: {r.what}")


if __name__ == "__main__":
    main()
