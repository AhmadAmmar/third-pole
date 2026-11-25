"""Winter fine-particle pollution (PM2.5) at about 1 km across South Asia, for the ecology post (fig_air.png).
Data: south-asia-smog/src/51_pm25_winter_grid.py (van Donkelaar V6.GL.02 monthly, Nov-Feb 2017-18 to 2022).
Classes follow the WHO guideline (5) and interim targets (15, 25, 35, 50, 75), then 100 and 150; a hillshade shows the
Himalaya that holds the winter smog over the plains.

    python build/post_pm25_winter_map.py      (eo environment)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import contextily as cx
import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import rasterio
from matplotlib.colors import BoundaryNorm, ListedColormap
from rasterio.warp import Resampling, calculate_default_transform, reproject

DEV = Path.home() / "dev"
SRC = DEV / "south-asia-smog/data/grids/pm25/pm25_winter_2018_2022.tif"
P = DEV / "third-pole/web/brand/azadi/posts/2026-12-thirdpole-ecology"
PAPER, INK = "#f7f7f4", "#1b1b1a"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=2.6, foreground="white")]
BREAKS = [0, 15, 25, 35, 50, 75, 100, 125, 150, 400]
CITIES = {"Kabul": (69.17, 34.53), "Peshawar": (71.58, 34.01), "Lahore": (74.35, 31.55), "Delhi": (77.21, 28.61), "Lucknow": (80.95, 26.85),
          "Patna": (85.14, 25.59), "Kathmandu": (85.32, 27.70), "Dhaka": (90.41, 23.81), "Kolkata": (88.36, 22.57), "Karachi": (67.01, 24.86),
          "Thimphu": (89.64, 27.47)}

with rasterio.open(SRC) as s:
    tf, w, h = calculate_default_transform(s.crs, "EPSG:3857", s.width, s.height, *s.bounds)
    a = np.full((h, w), np.nan, "float32")
    reproject(rasterio.band(s, 1), a, src_transform=s.transform, src_crs=s.crs, dst_transform=tf, dst_crs="EPSG:3857", resampling=Resampling.bilinear)
ext = (tf.c, tf.c + w * tf.a, tf.f + h * tf.e, tf.f)
cols = ["#fff5c2", "#fed976", "#feb24c", "#fd8d3c", "#f03b20", "#bd0026", "#800026", "#4a0026", "#14000f"]
cmap, norm = ListedColormap(cols), BoundaryNorm(BREAKS, 9)

fig, ax = plt.subplots(figsize=(7.2, 5.0)); ax.axis("off")
x0, y0 = gpd.GeoSeries.from_xy([62.0], [17.0], crs=4326).to_crs(3857).iloc[0].coords[0]
x1, y1 = gpd.GeoSeries.from_xy([97.0], [37.0], crs=4326).to_crs(3857).iloc[0].coords[0]
ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
cx.add_basemap(ax, source=cx.providers.Esri.WorldGrayCanvas, zoom=5, attribution=False)
from rasterio.features import geometry_mask
land = gpd.read_file(DEV / "shared-geodata/data/natural_earth/ne_50m_land.geojson").to_crs(3857)
a[geometry_mask(land.geometry, out_shape=a.shape, transform=tf)] = np.nan          # land only: the grid also covers sea
ax.imshow(np.ma.masked_invalid(a), extent=ext, cmap=cmap, norm=norm, interpolation="nearest", zorder=2)
cx.add_basemap(ax, source=cx.providers.Esri.WorldShadedRelief, zoom=6, attribution=False, alpha=.12, zorder=3)
import cartopy.io.shapereader as shpreader
bl = gpd.read_file(shpreader.natural_earth("50m", "cultural", "admin_0_boundary_lines_land"))
bl.set_crs(4326, allow_override=True).to_crs(3857).plot(ax=ax, color="white", lw=.7, zorder=4)
for n, (lo, la) in CITIES.items():
    x, y = gpd.GeoSeries.from_xy([lo], [la], crs=4326).to_crs(3857).iloc[0].coords[0]
    ax.plot(x, y, "o", ms=3.5, mfc="white", mec=INK, mew=.8, zorder=6); ax.text(x + 30000, y + 20000, n, fontsize=10.5, path_effects=HALO, zorder=6)
cax = fig.add_axes([.05, .06, .62, .026])
cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cmap), cax=cax, orientation="horizontal", ticks=BREAKS[:-1] + [400])
cb.ax.set_xticklabels([str(v) for v in BREAKS[:-1]] + ["400"], fontsize=9.5); cb.outline.set_visible(False)
cb.set_label("PM2.5, November–February, µg/m³ (WHO guideline: 5)", fontsize=10.5)
cb.ax.xaxis.set_label_position("top")
fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
fig.savefig(P / "fig_air.png", dpi=300)
v = a[np.isfinite(a)]
json.dump({"pm_winter_p50": f"{np.median(v):.0f}", "pm_winter_p95": f"{np.percentile(v, 95):.0f}", "pm_winter_max": f"{v.max():.0f}"},
          open(P / "pm25_numbers.json", "w"), indent=1)
print("ok", np.percentile(v, [50, 95]).round(0), v.max().round(0))
