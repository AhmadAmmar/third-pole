"""Find the lake matching Lake-B of Sattar et al. (2026) in the Warwan sub-basin (proglacial, about 0.07 km2 in 1999 and
0.30 km2 in 2024) from our NDWI lake polygons, then map its area each autumn 1999-2026 (Landsat; Sentinel-2 from 2017)."""
import ee, json, pathlib, geopandas as gpd
ee.Initialize(project="ee-ahmadammargeo")
D = pathlib.Path(__file__).resolve().parents[2] / "data" / "chenab"
import json as js
from shapely.geometry import Point
w = gpd.read_file(D / "sub_Warwan.geojson").geometry.iloc[0]
def pts(y):
    p = js.loads((D / f"lakepts_{y}.json").read_text())
    g = gpd.GeoDataFrame({"a": [q[2] for q in p], "c": [q[3] for q in p]}, geometry=[Point(q[0], q[1]) for q in p], crs=4326)
    return g[g.within(w)].to_crs(32643)
new, old = pts(2024), pts(2000)
# lake with the largest area gained since 2000 among lakes already present in 2000 (corrected water rule)
a = new.copy()
a["a2000"] = [old[old.distance(g) < 400]["a"].sum() for g in a.geometry]
a["gain"] = a["a"] - a["a2000"]
c = a[a["a2000"] >= 0.01].sort_values("gain", ascending=False)
print(c[["a", "a2000", "gain"]].head(5))
geom = gpd.GeoSeries([c.iloc[0].geometry], crs=32643).to_crs(4326).iloc[0]
roi = ee.Geometry(geom.buffer(0.006).__geo_interface__)
out = {"centroid": [round(geom.centroid.x, 2), round(geom.centroid.y, 2)], "series": {}}
import sys; sys.path.insert(0, str(pathlib.Path.home() / "dev" / "research-helpers" / "src"))
from research_helpers import landsat
def ndwi(roi, y):
    """Aug-Oct median Landsat NDWI with only cloud and shadow masked (water has NIR <= 0, which landsat.prepare masks)."""
    out = None
    for a, b in (("LANDSAT/LT05/C02/T1_L2", ["SR_B2", "SR_B4"]), ("LANDSAT/LE07/C02/T1_L2", ["SR_B2", "SR_B4"]),
                 ("LANDSAT/LC08/C02/T1_L2", ["SR_B3", "SR_B5"]), ("LANDSAT/LC09/C02/T1_L2", ["SR_B3", "SR_B5"])):
        c = ee.ImageCollection(a).filterBounds(roi).filterDate(f"{y}-08-01", f"{y}-11-01")
        c = c.map(lambda i: i.select(b, ["g", "n"]).multiply(0.0000275).add(-0.2).updateMask(i.select("QA_PIXEL").bitwiseAnd(0b11010).eq(0))
                  .normalizedDifference(["g", "n"]).rename("nd"))
        out = c if out is None else out.merge(c)
    return out.median() if out.size().getInfo() else None
px = ee.Image.pixelArea().divide(1e6)
for y in range(1999, 2027):
    nd = ndwi(roi, y)
    if nd is None: continue
    out["series"][y] = {"landsat": nd.gt(0.3).multiply(px).reduceRegion(ee.Reducer.sum(), roi, 30).getInfo().get("nd")}
    if y >= 2017:
        s2 = (ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED").filterBounds(roi).filterDate(f"{y}-08-01", f"{y}-11-01")
              .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 40)).map(lambda i: i.normalizedDifference(["B3", "B8"]).rename("nd")).median())
        out["series"][y]["s2"] = s2.gt(0.3).multiply(px).reduceRegion(ee.Reducer.sum(), roi, 10).getInfo().get("nd")
    print(y, out["series"][y], flush=True)
(D / "lake_b.json").write_text(json.dumps(out, indent=1))
