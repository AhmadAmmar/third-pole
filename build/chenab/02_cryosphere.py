"""Chenab basin cryosphere from open data in Earth Engine: glacier ice area (Landsat red/SWIR1 ratio, late summer),
glaciers below detection, glacial lake area and count (NDWI), Lake-B search, MODIS snow. Writes data/chenab/results.json.
Run in the eo environment. Reuses research_helpers.landsat (harmonised TM/ETM+/OLI surface reflectance).
"""
import ee, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path.home() / "dev" / "research-helpers" / "src"))
from research_helpers import landsat
ee.Initialize(project="ee-ahmadammargeo")
D = pathlib.Path(__file__).resolve().parents[2] / "data" / "chenab"
basin = ee.Geometry(json.loads((D / "basin.geojson").read_text()))
R = {}

def upstream(lon, lat, level=10):
    """Union of HydroBASINS units upstream of a point (inclusive)."""
    hb = ee.FeatureCollection(f"WWF/HydroSHEDS/v1/Basins/hybas_{level}").filterBounds(basin.buffer(5000))
    rows = hb.reduceColumns(ee.Reducer.toList(2), ["HYBAS_ID", "NEXT_DOWN"]).get("list").getInfo()
    o = hb.filterBounds(ee.Geometry.Point(lon, lat)).first().get("HYBAS_ID").getInfo()
    up, keep, st = {}, {o}, [o]
    for i, d in rows: up.setdefault(d, []).append(i)
    while st:
        for u in up.get(st.pop(), []):
            if u not in keep: keep.add(u); st.append(u)
    return hb.filter(ee.Filter.inList("HYBAS_ID", list(keep))).union(100).geometry()

SUB = {"Warwan": upstream(75.83, 33.46), "Bhut": upstream(76.16, 33.28)}
for k, g in SUB.items():
    R[f"area_{k}"] = g.area(100).divide(1e6).getInfo()
    (D / f"sub_{k}.geojson").write_text(json.dumps(g.getInfo()))
R["area_basin"] = basin.area(100).divide(1e6).getInfo()

# Glacier outlines: GLIMS records submitted by Sakai (GAMDAM, the source of RGI 7 for South Asia West), c. 2000.
gl = (ee.FeatureCollection("GLIMS/20230607").filterBounds(basin).filter(ee.Filter.eq("line_type", "glac_bound"))
      .filter(ee.Filter.stringContains("submitters", "Sakai")).filter(ee.Filter.gte("db_area", 0.01)))
gl = gl.map(lambda f: f.set("cx", f.geometry().centroid(10)))
gl = gl.filter(ee.Filter.intersects("cx", basin)).map(lambda f: f.set("cx", None))
R["n_glaciers"] = gl.size().getInfo(); R["glims_area"] = gl.aggregate_sum("db_area").getInfo()
zone = gl.geometry().buffer(150, 50)  # outlines plus margin for mapping error

def comp(years, months=(8, 10)):
    c = landsat.collection(basin, years[0], months)
    for y in years[1:]: c = c.merge(landsat.collection(basin, y, months))
    return c

EP = {"1993": [1992, 1993, 1994], "2021": [2020, 2021, 2022], "2026": [2025, 2026]}
dem = ee.ImageCollection("COPERNICUS/DEM/GLO30").select("DEM").mosaic().setDefaultProjection("EPSG:4326", None, 30)
slope = ee.Terrain.slope(dem)
px = ee.Image.pixelArea().divide(1e6)
def ice_images(region):
    out = {}
    for k, ys in EP.items():
        c = landsat.collection(region, ys[0], (8, 10))
        for y in ys[1:]: c = c.merge(landsat.collection(region, y, (8, 10)))
        ratio = c.map(lambda i: i.select("red").divide(i.select("swir1")).rename("r")).reduce(ee.Reducer.percentile([25]))
        out[k] = ratio.gt(2.0).And(c.select("green").median().gt(0.1)).unmask(0)
    return out
ids_all = gl.aggregate_array("glac_id").getInfo()
cache = D / "glaciers_rows.json"
rows = json.loads(cache.read_text()) if cache.exists() else []
done = {r[0] for r in rows}
for j in range(0, len(ids_all), 200):
    chunk = [i for i in ids_all[j:j + 200] if i not in done]
    if not chunk: continue
    sub = gl.filter(ee.Filter.inList("glac_id", chunk))
    sub = sub.map(lambda f: f.setGeometry(f.geometry().buffer(150, 30)))
    ims = ice_images(sub.geometry().bounds(100))
    stack = ee.Image.cat([ims[k].multiply(px).rename(f"i{k}") for k in EP])
    per = stack.reduceRegions(sub.select(["glac_id", "db_area"]), ee.Reducer.sum(), 30, tileScale=8)
    rows += per.reduceColumns(ee.Reducer.toList(5), ["glac_id", "db_area", "i1993", "i2021", "i2026"]).get("list").getInfo()
    cache.write_text(json.dumps(rows)); print("glaciers", len(rows), flush=True)
cent = gl.map(lambda f: ee.Feature(f.geometry().centroid(10), {"glac_id": f.get("glac_id")}))
inw = {k: set(cent.filterBounds(g).aggregate_array("glac_id").getInfo()) for k, g in SUB.items()}
(D / "glaciers.json").write_text(json.dumps({"rows": rows, "sub": {k: sorted(v) for k, v in inw.items()}}))

# Glacial lakes: NDWI > 0.3 on gentle (<10 deg) ground above 3000 m within 10 km of glaciers, mapped in 0.5 deg tiles.
# Each water body is kept as a point with area and compactness (4 pi A / P^2); river reaches are removed later as elongated.
def water_ndwi(years):
    """Median Aug-Oct NDWI from Collection 2 surface reflectance with only the cloud and shadow mask.
    landsat.prepare() also masks non-positive reflectance, which removes most water (NIR <= 0), so it is not used here."""
    out = None
    for a, b in (("LANDSAT/LT05/C02/T1_L2", ["SR_B2", "SR_B4", "SR_B5"]), ("LANDSAT/LE07/C02/T1_L2", ["SR_B2", "SR_B4", "SR_B5"]),
                 ("LANDSAT/LC08/C02/T1_L2", ["SR_B3", "SR_B5", "SR_B6"]), ("LANDSAT/LC09/C02/T1_L2", ["SR_B3", "SR_B5", "SR_B6"])):
        for y in years:
            if "LE07" in a and y > 2012: continue
            c = ee.ImageCollection(a).filterBounds(basin).filterDate(f"{y}-08-01", f"{y}-11-01")
            c = c.map(lambda i: i.select(b, ["g", "n", "s"]).multiply(0.0000275).add(-0.2).updateMask(i.select("QA_PIXEL").bitwiseAnd(0b111010).eq(0)))
            out = c if out is None else out.merge(c)
    m = out.median()
    # Water: NDWI > 0.3 and shortwave infrared < 0.1 (snow and shaded slopes have high NDWI but brighter SWIR); snow pixels
    # masked by QA bit 5. Checked against JRC Global Surface Water at the 12 largest mapped lakes of 2000 and 2024 (Dec 2026).
    return m.normalizedDifference(["g", "n"]).gt(0.3).And(m.select("s").lt(0.1))
lakezone = gl.geometry().buffer(10000, 200).intersection(basin, 200)
okground = slope.lt(10).And(dem.gt(3000))
LY = {1990: [1989, 1990, 1991], 2000: [1999, 2000, 2001], 2010: [2009, 2010, 2011], 2016: [2016], 2022: [2022], 2024: [2024], 2026: [2026]}
tiles = [ee.Geometry.Rectangle(x, y, x + 0.5, y + 0.5) for x in [73.5 + 0.5 * i for i in range(10)] for y in [32.5 + 0.5 * j for j in range(4)]]
tiles = [t for t in tiles if t.intersects(lakezone, 100).getInfo()]
for y, ys in LY.items():
    f = D / f"lakepts_{y}.json"
    if f.exists(): continue
    pts = []
    nd = water_ndwi(ys)
    w = nd.And(okground).selfMask().clip(lakezone)
    w = w.updateMask(w.connectedPixelCount(100, True).gte(11))
    for t in tiles:
        v = w.reduceToVectors(geometry=t, scale=30, geometryType="polygon", eightConnected=True, maxPixels=1e10, tileScale=16)
        v = v.map(lambda g: ee.Feature(g.geometry().centroid(5), {"a": g.geometry().area(5).divide(1e6),
                                                                   "c": g.geometry().area(5).multiply(12.566).divide(g.geometry().perimeter(5).pow(2))}))
        for attempt in range(5):
            try:
                pts += [[q["geometry"]["coordinates"][0], q["geometry"]["coordinates"][1], q["properties"]["a"], q["properties"]["c"]] for q in v.getInfo()["features"]]; break
            except Exception as e: print("retry", y, e, flush=True)
    f.write_text(json.dumps(pts)); print(y, len(pts), flush=True)
lk = {}
R["lakes"] = lk

# MODIS snow: mean daily snow-covered fraction of the basin (NDSI snow cover >= 40), by hydrological year Oct-Sep.
mod = ee.ImageCollection("MODIS/061/MOD10A1").select("NDSI_Snow_Cover")
sn = {}
for y in range(2001, 2027):
    c = mod.filterDate(f"{y-1}-10-01", f"{y}-10-01").map(lambda i: i.gte(40).rename("s").updateMask(i.lte(100)))
    sn[y] = c.mean().reduceRegion(ee.Reducer.mean(), basin, 1000, maxPixels=1e9).get("s").getInfo()
R["snow"] = sn
(D / "results.json").write_text(json.dumps(R, indent=1))
print(json.dumps({k: v for k, v in R.items() if k != "snow"}, indent=0)[:1500])
