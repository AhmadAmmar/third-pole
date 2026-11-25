"""Map of community disasters and struggles in the Third Pole, for posts/2026-12-thirdpole-ecology (and cop31).
Each point is a documented event; the year and one-line fact are printed on the map.

    python build/post_ecology_events.py      (eo environment)
"""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import contextily as cx
import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt

DEV = Path.home() / "dev"; POSTS = DEV / "third-pole/web/brand/azadi/posts"
PE, PC = POSTS / "2026-12-thirdpole-ecology", POSTS / "2026-12-cop31"
PAPER, INK, MADDER, INDIGO = "#f2ead9", "#211d1a", "#9a3b32", "#24324a"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3, foreground="white")]
# name, lon, lat, kind (disaster / struggle), label, label offset (km east, km north)
EV = [("Attabad", 74.82, 36.31, "d", "Attabad 2010: landslide dams the Hunza;\nprotesters for the displaced jailed", (-40, 60)),
      ("Diamer-Bhasha", 73.73, 35.52, "s", "Diamer-Bhasha dam:\nvillages to be flooded", (-330, -10)),
      ("Siachen", 77.10, 35.42, "s", "Siachen: armies on\na glacier since 1984", (40, 40)),
      ("Leh", 77.58, 34.16, "s", "Leh 2025: protest for land\nand self-rule, four killed", (60, -10)),
      ("Kedarnath", 79.07, 30.73, "d", "Kedarnath 2013: lake outburst\nand floods, thousands dead", (-450, -30)),
      ("Chamoli", 79.73, 30.37, "d", "Chamoli 2021: rock-ice avalanche\nwrecks two hydropower plants", (60, 40)),
      ("Joshimath", 79.56, 30.56, "s", "Joshimath 2023: town sinks;\nresidents blame a power tunnel", (-40, 140)),
      ("Melamchi", 85.57, 27.83, "d", "Melamchi 2021: debris flood", (-260, 70)),
      ("Thame", 86.65, 27.83, "d", "Thame 2024: lake outburst\nburies a Sherpa village", (30, 110)),
      ("South Lhonak", 88.20, 27.91, "d", "South Lhonak 2023: outburst\ndestroys the Teesta-III dam", (-330, -150)),
      ("Okara", 73.45, 30.81, "s", "Okara 2001-: tenants vs\nmilitary farms", (-330, -40)),
      ("Cholistan", 71.5, 28.6, "s", "Cholistan 2025: canals\nstopped by Sindh protests", (40, -110))]


def main():
    g = gpd.GeoDataFrame([e[:4] for e in EV], columns=["n", "lon", "lat", "k"], geometry=gpd.points_from_xy([e[1] for e in EV], [e[2] for e in EV]), crs=4326).to_crs(3857)
    fig, ax = plt.subplots(figsize=(13, 9.5)); ax.axis("off")
    b = gpd.GeoSeries.from_xy([69.0, 90.5], [26.0, 37.5], crs=4326).to_crs(3857).total_bounds
    ax.set_xlim(b[0], b[2]); ax.set_ylim(b[1], b[3])
    cx.add_basemap(ax, source=cx.providers.Esri.WorldShadedRelief, zoom=6, attribution=False)
    for (n, lo, la, k, lab, (dx, dy)), p in zip(EV, g.geometry):
        c = MADDER if k == "d" else INDIGO
        ax.plot(p.x, p.y, "o" if k == "d" else "s", ms=11, color=c, mec="white", mew=1.2, zorder=5)
        ax.annotate(lab, (p.x, p.y), (p.x + dx * 1000, p.y + dy * 1000), fontsize=10.5, path_effects=HALO, zorder=6,
                    arrowprops=dict(arrowstyle="-", color=c, lw=.8))
    ax.plot([], [], "o", color=MADDER, ms=10, label="Disaster"); ax.plot([], [], "s", color=INDIGO, ms=10, label="Struggle over land, water or rule")
    ax.legend(loc="lower right", fontsize=12, facecolor=PAPER, edgecolor="none")
    ax.text(.01, .01, "Esri shaded relief; events from news and scientific reports", transform=ax.transAxes, fontsize=9)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(PE / "fig_struggles.png", dpi=240); plt.close(fig)
    shutil.copy(PE / "fig_struggles.png", PC / "fig_struggles.png"); print("wrote fig_struggles")


if __name__ == "__main__":
    main()
