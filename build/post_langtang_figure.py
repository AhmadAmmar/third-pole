"""Where the land surface changed in the Langtang and upper Bhote Koshi valleys between autumn 2025 and autumn 2026,
around the 26 August 2026 disaster (Sentinel-2, 10 m). Change = a pixel that became much brighter (fresh sediment, debris
or scoured rock) and lost vegetation, outside snow and ice in both periods. For the ecology post.

    python build/post_langtang_figure.py      (eo environment; data: commons-city/src/thirdpole/01_langtang_qoshtepa.py)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from pyproj import Transformer
from scipy import ndimage

DEV = Path.home() / "dev"; D = DEV / "commons-city/data/thirdpole"
P = DEV / "third-pole/web/brand/azadi/posts/2026-12-thirdpole-ecology"
PAPER, INK = "#f7f7f4", "#1b1b1a"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3, foreground="white")]
PLACES = {"Rasuwagadhi (border)": (85.378, 28.274, 400, 300), "Syabrubesi": (85.343, 28.161, 400, -900), "Dhunche": (85.297, 28.111, 400, 300),
          "Langtang village": (85.517, 28.214, -300, 500), "Kyanjin Gompa": (85.563, 28.211, -300, -1100)}
T = Transformer.from_crs(4326, 32645, always_xy=True)

b, a = np.load(D / "langtang_before.npz"), np.load(D / "langtang_after.npz"); t = a["transform"]
rb, ra = np.nan_to_num(b["rgb"]) / 10000, np.nan_to_num(a["rgb"]) / 10000
br_b, br_a = rb.mean(2), ra.mean(2)
green_b, green_a = rb[..., 1] - rb[..., 0], ra[..., 1] - ra[..., 0]
snow = (br_b > .35) | (br_a > .35)
change = (br_a - br_b > .06) & (green_a < green_b) & ~snow
change = ndimage.binary_opening(change, iterations=1)
lab, nlab = ndimage.label(change); sizes = ndimage.sum(change, lab, range(1, nlab + 1))
change = np.isin(lab, np.nonzero(sizes >= 20)[0] + 1)                 # patches of at least 0.2 ha
ha = change.sum() * 100 / 1e4
json.dump({"langtang_change_ha": f"{ha:,.0f}", "langtang_scenes_before": int(b["scenes"]), "langtang_scenes_after": int(a["scenes"])},
          open(P / "langtang_numbers.json", "w"), indent=1)
ext = (t[2], t[2] + ra.shape[1] * t[0], t[5] + ra.shape[0] * t[4], t[5])
fig, axs = plt.subplots(1, 2, figsize=(7.2, 5.2))
for ax, img, title in zip(axs, (rb, ra), ("Autumn 2025", "Autumn 2026: red = new bare ground")):
    ax.imshow(np.clip(img / .22, 0, 1) ** .85, extent=ext); ax.axis("off")
    if img is ra:
        ax.imshow(np.where(change, 1, np.nan), extent=ext, cmap=ListedColormap(["#e0262b"]), interpolation="nearest")
    ax.text(.02, .98, title, transform=ax.transAxes, va="top", fontsize=11.5, weight="bold", path_effects=HALO)
    for n, (lo, la, dx, dy) in PLACES.items():
        x, y = T.transform(lo, la); ax.plot(x, y, "o", ms=4, mfc=PAPER, mec=INK)
        ax.text(x + dx, y + dy, n, fontsize=10.5, ha="left" if dx >= 0 else "right", path_effects=HALO)
    sx, sy = ext[0] + 1000, ext[2] + 1500
    ax.plot([sx, sx + 5000], [sy, sy], color="white", lw=5); ax.plot([sx, sx + 5000], [sy, sy], color=INK, lw=2.5)
    ax.text(sx + 2500, sy + 700, "5 km", ha="center", fontsize=10.5, path_effects=HALO)
fig.subplots_adjust(left=0, right=1, top=1, bottom=0, wspace=.02)
fig.savefig(P / "fig_langtang.png", dpi=300); print("change ha", round(ha))
