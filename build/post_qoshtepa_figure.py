"""The Qosh Tepa canal in northern Afghanistan, seen as water appearing year by year in Sentinel-2 images (October-November
composites, 30 m, 2021-2026). A pixel counts as water when MNDWI > 0.1; new water is coloured by the first year it appears
and stays (water in that year and every later year), which picks out the canal as it is dug and filled and ignores
short-lived ponds. Water already present in 2021 (the Amu Darya and older canals) is shown in grey-blue.

    python build/post_qoshtepa_figure.py      (eo environment; data: commons-city/src/thirdpole/01_langtang_qoshtepa.py)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.lines import Line2D
from pyproj import Transformer
from scipy import ndimage

DEV = Path.home() / "dev"; D = DEV / "commons-city/data/thirdpole"
P = DEV / "third-pole/web/brand/azadi/posts/2026-12-thirdpole-ecology"
PAPER, INK = "#f7f7f4", "#1b1b1a"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3, foreground="white")]
YEARS = list(range(2021, 2027))
COL = {2022: "#fde725", 2023: "#5ec962", 2024: "#21918c", 2025: "#3b528b", 2026: "#440154"}
PLACES = {"Kaldar": (67.27, 37.32), "Mazar-i-Sharif": (67.11, 36.71), "Sheberghan": (65.75, 36.67), "Andkhoy": (65.12, 36.95),
          "Termez (Uzbekistan)": (67.28, 37.23)}

W = {}
for y in YEARS:
    z = np.load(D / f"qoshtepa_{y}.npz"); W[y] = np.nan_to_num(z["mndwi"], nan=-1) > 0.1; t = z["transform"]
old = W[2021]
first = np.zeros(old.shape, "int16")
for i, y in enumerate(YEARS[1:], 1):
    stays = np.logical_and.reduce([W[k] for k in YEARS[i:]])          # water from year y onwards
    new = stays & ~old & (first == 0)
    first[new] = y
first[~ndimage.binary_opening(first > 0)] = 0                          # drop single-pixel speckle
ha = {y: int((first == y).sum() * 900 / 1e4) for y in YEARS[1:]}
json.dump({"qt_new_ha": f"{sum(ha.values()):,}", "qt_by_year": ha}, open(P / "qoshtepa_numbers.json", "w"), indent=1)

ext = (t[2], t[2] + old.shape[1] * t[0], t[5] + old.shape[0] * t[4], t[5])
fig, ax = plt.subplots(figsize=(7.2, 3.4)); ax.axis("off"); ax.set_facecolor("#ece8df")
ax.imshow(np.full(old.shape, 1), extent=ext, cmap=ListedColormap(["#ece8df"]))
ax.imshow(np.where(old, 1, np.nan), extent=ext, cmap=ListedColormap(["#8fb3cc"]), interpolation="nearest")
for y, c in COL.items():
    ax.imshow(np.where(ndimage.binary_dilation(first == y, iterations=2), 1, np.nan), extent=ext, cmap=ListedColormap([c]), interpolation="nearest")
T = Transformer.from_crs(4326, 32642, always_xy=True)
for n, (lo, la) in PLACES.items():
    x, y = T.transform(lo, la); ax.plot(x, y, "o", ms=4, mfc=PAPER, mec=INK); ax.text(x + 3000, y + 2000, n, fontsize=10.5, path_effects=HALO)
h = [Line2D([], [], marker="s", ls="", ms=10, color="#8fb3cc", label="Water in 2021 (Amu Darya)")] + \
    [Line2D([], [], marker="s", ls="", ms=10, color=c, label=f"New water from {y}") for y, c in COL.items()]
ax.legend(handles=h, loc="lower right", fontsize=10, ncol=2, facecolor=PAPER, edgecolor="none")
fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(P / "fig_qoshtepa.png", dpi=300); print(ha)
