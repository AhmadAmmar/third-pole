"""Groundwater-storage trend on the GRACE 0.5 degree grid, 2002-2025, for the ecology post (fig_groundwater.png).
Replaces the map of 18 regional averages. Data: south-asia-groundwater (JPL mascons minus ERA5-Land soil, snow and canopy,
glacier loss removed; trend with an annual cycle). We show the 0.5 degree field, smoothly shaded between cell centres
for display. The 0.1 degree machine-learning downscaling (src/10_downscale.py) is not shown: tested on well records it
added no skill (rank correlation 0.076 against 0.075 for plain GRACE, 0.02 inside GRACE cells), so its finer detail is
not supported by evidence. GRACE's true resolution is about 300 km; the slide says so.

    python build/post_gw_grid_map.py      (eo environment)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import cartopy.crs as ccrs
import cartopy.feature as cf
import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import xarray as xr
from matplotlib.colors import BoundaryNorm, ListedColormap
from rasterio.features import geometry_mask
from rasterio.transform import from_origin

DEV = Path.home() / "dev"
P = DEV / "third-pole/web/brand/azadi/posts/2026-12-thirdpole-ecology"
PAPER, INK = "#f7f7f4", "#1b1b1a"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=2.6, foreground="white")]
CITIES = {"Lahore": (74.35, 31.55), "Delhi": (77.21, 28.61), "Lucknow": (80.95, 26.85), "Patna": (85.14, 25.59),
          "Dhaka": (90.41, 23.81), "Karachi": (67.01, 24.86), "Kabul": (69.17, 34.53), "Kolkata": (88.36, 22.57)}

d = xr.open_dataset(DEV / "south-asia-groundwater/data/processed/gwsa_trend_0p1.nc")["grace_plain_whole"]
g = d.coarsen(lat=5, lon=5).mean()                                     # back to the 0.5 degree GRACE cells
fine = g.interp(lat=d.lat, lon=d.lon, method="linear")                 # smooth shading between cell centres, display only
a = fine.values.astype("float32")
land = gpd.read_file(DEV / "shared-geodata/data/natural_earth/ne_50m_land.geojson")
tf = from_origin(float(d.lon[0]) - .05, float(d.lat[0]) + .05, .1, .1)
a[geometry_mask(land.geometry, out_shape=a.shape, transform=tf)] = np.nan
mtn = gpd.read_file(DEV / "shared-geodata/data/third_pole/domain_variants/third_pole_domain_balanced.geojson").to_crs(4326)
in_mtn = ~geometry_mask(mtn.geometry, out_shape=a.shape, transform=tf)      # high mountains: glacier and lake change dominate GRACE
a[in_mtn] = np.nan

breaks = [-6, -4, -3, -2, -1, -.5, .5, 1, 2, 3]
cols = ["#3b0a0a", "#7f1d1d", "#b33b2e", "#d96b3c", "#efa76b", "#f2efe6", "#9cc3dd", "#5b93c2", "#2c5d8a"]
cmap, norm = ListedColormap(cols), BoundaryNorm(breaks, len(cols))
fig = plt.figure(figsize=(7.2, 4.9))
ax = fig.add_axes([0, 0, 1, 1], projection=ccrs.LambertConformal(central_longitude=80, standard_parallels=(15, 35)))
ax.set_extent([62, 97, 16.5, 36.5], ccrs.PlateCarree())
ax.add_feature(cf.OCEAN.with_scale("50m"), facecolor="#d8dee2", zorder=0)
ax.pcolormesh(d.lon, d.lat, np.ma.masked_invalid(a), transform=ccrs.PlateCarree(), cmap=cmap, norm=norm, shading="auto", zorder=1)
ax.add_feature(cf.COASTLINE.with_scale("50m"), lw=.4, edgecolor=INK, zorder=2); ax.spines["geo"].set_visible(False)
mtn.plot(ax=ax, transform=ccrs.PlateCarree(), facecolor="#cfccc4", edgecolor="none", zorder=1.5)
ax.text(88.5, 33.6, "high mountains: glacier and lake changes\ndominate the signal, not shown", fontsize=9.5, color="#4d4b46",
        ha="center", transform=ccrs.PlateCarree(), zorder=4)
for n, (lo, la) in CITIES.items():
    ax.plot(lo, la, "o", ms=3.5, mfc="white", mec=INK, mew=.8, transform=ccrs.PlateCarree(), zorder=4)
    ax.text(lo + .35, la + .25, n, fontsize=10.5, path_effects=HALO, transform=ccrs.PlateCarree(), zorder=4)
cax = fig.add_axes([.05, .07, .55, .026])
cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cmap), cax=cax, orientation="horizontal", ticks=breaks)
cb.ax.set_xticklabels([f"{b:+g}" if b else "0" for b in breaks], fontsize=9); cb.outline.set_visible(False)
cb.set_label("groundwater change, cm of water a year, 2002–2025", fontsize=10.5); cb.ax.xaxis.set_label_position("top")
fig.savefig(P / "fig_groundwater.png", dpi=300); print("ok", float(np.nanmin(a)), float(np.nanmax(a)))
