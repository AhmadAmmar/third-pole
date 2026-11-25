"""ERA5 daily mean 2 m temperature for one day of the November 2026 streak and its 1991-2020 same-day climatology,
from the Copernicus Climate Data Store (derived-era5-single-levels-daily-statistics), 1 degree grid.

    python build/climatepulse_map_data.py [YYYY-MM-DD]      (eo environment; ~/.cdsapirc must exist)
Writes data/climatepulse/era5_<date>.nc and era5_clim_<MM-DD>_1991-2020.nc.
"""
import sys
from pathlib import Path

import cdsapi

D = Path(__file__).resolve().parents[1] / "data/climatepulse"; D.mkdir(parents=True, exist_ok=True)
day = sys.argv[1] if len(sys.argv) > 1 else "2026-11-21"
y, m, d = day.split("-")
c = cdsapi.Client()
base = {"product_type": "reanalysis", "variable": ["2m_temperature"], "daily_statistic": "daily_mean", "time_zone": "utc+00:00",
        "frequency": "1_hourly", "grid": ["1.0", "1.0"], "month": [m], "day": [d]}
c.retrieve("derived-era5-single-levels-daily-statistics", dict(base, year=[y]), str(D / f"era5_{day}.nc"))
c.retrieve("derived-era5-single-levels-daily-statistics", dict(base, year=[str(x) for x in range(1991, 2021)]), str(D / f"era5_clim_{m}-{d}_1991-2020.nc"))
print("ok", day)
