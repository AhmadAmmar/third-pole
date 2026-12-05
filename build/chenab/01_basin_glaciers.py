"""Chenab basin above Akhnoor: HydroBASINS outline and GLIMS glacier outlines (Earth Engine), saved as GeoJSON."""
import ee, json, pathlib
ee.Initialize(project="ee-ahmadammargeo")
OUT = pathlib.Path(__file__).resolve().parents[2] / "data" / "chenab"
AKHNOOR = ee.Geometry.Point(74.735, 32.895)
hb = ee.FeatureCollection("WWF/HydroSHEDS/v1/Basins/hybas_7")
box = hb.filterBounds(ee.Geometry.Rectangle(73.5, 32.0, 78.5, 34.5))
rows = box.reduceColumns(ee.Reducer.toList(2), ["HYBAS_ID", "NEXT_DOWN"]).get("list").getInfo()
outlet = hb.filterBounds(AKHNOOR).first().get("HYBAS_ID").getInfo()
up, keep = {}, {outlet}
for i, d in rows: up.setdefault(d, []).append(i)
stack = [outlet]
while stack:
    for u in up.get(stack.pop(), []):
        if u not in keep: keep.add(u); stack.append(u)
basin = box.filter(ee.Filter.inList("HYBAS_ID", list(keep))).union(100).geometry()
(OUT / "basin.geojson").write_text(json.dumps(basin.getInfo()))
print("sub-basins", len(keep), "area km2", basin.area(100).divide(1e6).getInfo())
