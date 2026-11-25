"""Story 3: where 19 November 2026, the first day of the run above 2 degrees C, was warmer or colder than the 1991-2020
average for that date. ERA5 daily mean 2 m temperature, 1 degree grid (build/climatepulse_map_data.py).

    python build/story_2c_map.py      (eo environment)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import cartopy.crs as ccrs
import cartopy.feature as cf
import matplotlib.pyplot as plt
import numpy as np
import xarray as xr

R = Path(__file__).resolve().parents[1]; D = R / "data/climatepulse"
OUT = R / "web/brand/azadi/stories/2026-11-2c"
BG, INK, MU = "#f7f7f4", "#1b1b1a", "#5d5d58"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": BG, "savefig.facecolor": BG})

day = xr.open_dataset(D / "era5_2026-11-19.nc"); clim = xr.open_dataset(D / "era5_clim_11-19_1991-2020.nc")
v = [k for k in day.data_vars if k.startswith("t2m") or k == "2t" or "temperature" in k][0]
a = day[v].squeeze() - clim[v].mean([d for d in clim[v].dims if d not in ("latitude", "longitude")])
a = a.assign_coords(longitude=((a.longitude + 180) % 360) - 180).sortby("longitude")
w = np.cos(np.radians(a.latitude)); gm = float(a.weighted(w).mean())
nh = float(a.where(a.latitude > 0).weighted(w).mean()); sa = a.sel(latitude=slice(40, 5) if a.latitude[0] > a.latitude[-1] else slice(5, 40), longitude=slice(60, 100))
sa_mean = float(sa.weighted(np.cos(np.radians(sa.latitude))).mean())
json.dump({"global_vs_9120": round(gm, 2), "south_asia_vs_9120": round(sa_mean, 2)}, open(OUT / "map_numbers.json", "w"), indent=1)

fig = plt.figure(figsize=(3.6, 6.4), dpi=300)
fig.text(.07, .945, "Where 19 November 2026\nwas warmer than usual", fontsize=16, weight="bold", color=INK, va="top", linespacing=1.15)
y = .84
for l in ["Colours show how much warmer (red) or", "colder (blue) each place was than its", "1991–2020 average for 19 November, the",
          "first day of the run above 2 °C.", f"Averaged over the globe: {gm:+.2f} °C.", f"Over South Asia (5–40° N, 60–100° E): {sa_mean:+.2f} °C."]:
    fig.text(.07, y, l, fontsize=10, color=INK, va="top"); y -= .03
ax = fig.add_axes([.02, .2, .96, .42], projection=ccrs.EqualEarth(central_longitude=80))
m = ax.pcolormesh(a.longitude, a.latitude, a, transform=ccrs.PlateCarree(), cmap="RdBu_r", vmin=-10, vmax=10, shading="auto")
ax.add_feature(cf.COASTLINE.with_scale("110m"), lw=.4, edgecolor=INK); ax.set_global(); ax.spines["geo"].set_edgecolor(MU)
cax = fig.add_axes([.12, .17, .76, .012]); cb = fig.colorbar(m, cax=cax, orientation="horizontal", extend="both")
cb.set_label("°C warmer or colder than 1991–2020", fontsize=9); cb.ax.tick_params(labelsize=8.5)
fig.text(.07, .035, "azadi.asia", fontsize=9, color=MU)
fig.text(.93, .035, "Data: ERA5, Copernicus Climate Data Store", fontsize=7.5, color=MU, ha="right")
fig.savefig(OUT / "story_3.png"); print("ok", round(gm, 2), round(sa_mean, 2))
