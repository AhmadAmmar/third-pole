# Third Pole: what our satellite work found, and the ground and air data that can test it

Written 2026-11-25 from our own outputs (azadi posts' numbers.json, uib-snow-cover, south-asia-groundwater,
kkh-hazard, commons-city). Every number below is ours unless a source is named.

## 1. Problems found so far

| Problem | What we measured | Where it comes from | How sure |
|---|---|---|---|
| Snow is shrinking in five of six ranges | Snow-covered days fall by 1.7 a decade (Tibetan Plateau) to 4.0 (Tian Shan); Karakoram gains 3.9 | MODIS snow 2001–2025, uib-snow-cover, Sen slope with 95% range | Check each range's 95% range before calling it significant; Karakoram gain fits the "anomaly" |
| Warm season warming, less precipitation as snow | +0.3 to +0.7 °C a decade; snowfall share −3.7 to −5.4 percentage points a decade outside the Plateau | ERA5-Land | Reanalysis, not stations: needs station check (section 2) |
| Glaciers losing mass, including the Karakoram | Karakoram −1.9 cm water a year per 50 km cell; other ranges −2.8 to −0.9 | GRACE/GRACE-FO mascons | Coarse (~300 km true resolution); per-glacier rates need Hugonnet et al. 2021 |
| More and bigger glacial lakes | 12,593 lakes (2008) to 15,348 (2017), +22% in number, +7% in area | Hi-MAG | Lake count partly detection; area change more robust |
| Outburst floods recorded more often | 1,386 since 1833; 603 since 2010, 377 before 1990 | GLOF database v4.2 | Part of the rise is better detection |
| Permafrost under 2.03 million km² (1.26 continuous) | extent only, not change | Obu et al. 2019 | Model; thaw trends need boreholes (GTN-P) |
| Groundwater falling under the plains fed by these rivers | 9 regions losing beyond uncertainty, about 28 km³ a year; Indian Punjab–Haryana −3.4 cm a year, Uttar Pradesh −2.1, Rajasthan −1.5; Tibet +0.2 | GRACE mascons by unit | Robust at regional scale; wells needed for local rates |
| Roads cut into unstable slopes | Astore road: worst stretch between the Karakoram Highway and Astore, slopes > 35° on an active fault | kkh-hazard src/50_astore.py, GLO-30 | No landslide inventory yet to validate |
| Air pollution reaches the mountains | Winter smoke and dust over the Indo-Gangetic Plain reach the Himalayan foothills | Sentinel-5P, MODIS AOD (south-asia-smog) | Column amounts, not surface; AERONET and ground monitors needed |

Not yet examined: black carbon on snow (darkening speeds melt), river discharge change, vegetation line moving up,
rangeland degradation, dam and hydropower expansion, landslide frequency.

## 2. Open ground and air data to check these

Access marked **tested** has been downloaded in our projects; **open** is public without login; **login** needs a
free account; **request** needs an application. Not all have been tested from here.

### Weather stations
- NOAA GHCN-Daily, https://www.ncei.noaa.gov/pub/data/ghcn/daily/ (HTTPS/FTP, open). Daily temperature, rain, snow
  depth; Pakistan, India, Nepal, China stations, many with gaps.
- NOAA Global Hourly / ISD and GSOD, https://www.ncei.noaa.gov/data/global-hourly/ (open). Gilgit, Skardu, Chitral,
  Lhasa and airports.
- IGRA v2 radiosondes, https://www.ncei.noaa.gov/pub/data/igra/ (open). Upper-air temperature: freezing-level height.
- National Tibetan Plateau Data Center, https://data.tpdc.ac.cn (login). Chinese stations, lake levels, glacier and
  permafrost field data.
- ICIMOD Regional Database System, https://rds.icimod.org (open/login). HKH hydromet stations, glacier inventories,
  GLOF lists, Langtang and other catchment records.
- India Meteorological Department gridded rain and temperature, https://www.imdpune.gov.in (open).
- Pakistan Meteorological Department and WAPDA Snow and Ice Hydrology Project: **request**, often paid.
- Nepal Department of Hydrology and Meteorology, https://www.dhm.gov.np (request for long series).

### Glaciers, snow and permafrost
- WGMS Fluctuations of Glaciers, https://wgms.ch/data_databaseversions/ (open). Field mass balance (Chhota Shigri,
  Mera, Yala and others).
- RGI 7.0 and GLIMS, https://www.glims.org (open). Outlines.
- Hugonnet et al. 2021 glacier elevation change, https://doi.org/10.6096/13 (open). Per-glacier thinning 2000–2019.
- GTN-P permafrost boreholes and active layer, https://gtnp.arcticportal.org (open).
- Pyramid station near Everest (EvK2CNR) via EBAS, https://ebas.nilu.no (open). Weather and black carbon at 5,050 m.

### Rivers and groundwater
- GRDC river discharge, https://portal.grdc.bafg.de (request, free).
- WAPDA daily river flows and IRSA daily reports, https://www.wapda.gov.pk (open PDFs, need parsing).
- India-WRIS, https://indiawris.gov.in (open). River gauges, reservoirs, CGWB well levels.
- IGRAC Global Groundwater Information System, https://ggis.un-igrac.org (open). Well level series.
- Punjab Irrigation Department piezometer reports (open PDFs, Lahore and canal commands).

### Ground motion
- Nevada Geodetic Laboratory GNSS time series, https://geodesy.unr.edu (open). Continuous GPS in Pakistan, Nepal,
  India: the best independent check on our InSAR rates.
- EarthScope (UNAVCO) data, https://www.earthscope.org (open).
- USGS earthquake catalogue, https://earthquake.usgs.gov/fdsnws/event/1/ (open).

### Air quality and aerosols
- OpenAQ, https://openaq.org; full archive on AWS `s3://openaq-data-archive` (open, no login for S3). Pakistan,
  India, Nepal, Bangladesh monitors, including US embassy and consulate monitors.
- US State Department monitors via AirNow, https://www.airnow.gov/international/us-embassies-and-consulates/ (open
  CSV): Islamabad, Karachi, Lahore, Peshawar, Kathmandu, Dhaka, New Delhi, Kolkata.
- India CPCB continuous stations, https://app.cpcbccr.com (open).
- AERONET sun photometers, https://aeronet.gsfc.nasa.gov (open): Lahore, Karachi, Kanpur, Gandhi College,
  Pokhara, Lumbini, Dhaka, NCO-P Pyramid. Checks satellite AOD.
- MPLNET lidar, https://mplnet.gsfc.nasa.gov (open). Smoke and dust layer heights.
- WMO GAW greenhouse gases, https://gaw.kishou.go.jp (open): Mt Waliguan.

### Disasters and hazard events
- DesInventar, https://www.desinventar.net (open). Event-level losses for Nepal, India states, Pakistan (partial).
- EM-DAT, https://www.emdat.be (login). Large disasters since 1900.
- Global Fatal Landslide Database (Froude and Petley 2018) (paper supplement). NASA COOLR returned 404 on 2026-11-22.
- NDMA Pakistan situation reports (open PDFs).

## 3. Next checks, in order
1. GHCN/ISD and IGRA at Gilgit, Skardu, Chitral and Lhasa against ERA5-Land warming and freezing level.
2. Nevada GNSS stations against Karachi and Lahore InSAR rates.
3. AERONET and US embassy PM2.5 against Sentinel-5P and MODIS in the smog work.
4. WGMS field mass balance and Hugonnet 2021 against GRACE Karakoram loss.
5. India-WRIS and IGRAC wells against GRACE groundwater loss in Punjab and Haryana.

## 4. ICIMOD and COP31 resources (added 2026-11-25)
- HI-WISE assessment, "Water, Ice, Society, and Ecosystems in the Hindu Kush Himalaya" (2023): up to 80% of glacier
  volume lost by 2100 on current emissions; 67% of ecoregions and 39% of four biodiversity hotspots outside protected areas.
- HKH Snow Update 2026: snow persistence 27% below normal, Nov 2025 to Mar 2026, fourth year running.
- HKH Glacier Outlook 2026 (lib.icimod.org/records/fk7f9-2ha88); ICIMOD Annual Report 2025 (lib.icimod.org/records/at7wn-bbz57);
  ICIMOD submission to SB64 (glacier area -12%, ice reserve -9%, 1990-2020).
- ICIMOD COP31 press releases (12 Nov 2026 dialogue): ice loss doubled since 2000; about 10% of Central/Eastern Himalaya
  glacier mass left at 3 C vs 35% at 1.5 C.
- ICIMOD Regional Database System, rds.icimod.org; library, lib.icimod.org (open PDFs).
- COP31 outcome: Carbon Brief "COP31: key outcomes"; UN DESA; lobby counts from Kick Big Polluters Out.

## 5. New open layers downloaded (shared-geodata)
- Global Dam Watch v1.0 (figshare 25988293, CC BY 4.0): data/global/gdw. Lacks most dams built or planned after 2020;
  FHReD future-dam list has no direct download.
- GBIF snow leopard records (383 worldwide, 206 in the region): data/third_pole/species.
- Still missing: WDPA protected areas (China's not public), Hansen forest loss tiles, NASA landslide catalogue (404).
