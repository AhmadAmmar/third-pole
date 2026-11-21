"""QGIS project of the azadi.asia v3 map mark, styled in the v3 palette (after build_azadi_layers.py).

    "C:/Program Files/QGIS 4.2.3/bin/python-qgis.bat" build/build_azadi_qgis.py
Writes web/brand/azadi/layers-v3/azadi_mark.qgz in the mark's projection (Lambert azimuthal equal-area, 80 E 24 N).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "dev/research-helpers/src"))
from research_helpers import qgis as qk  # noqa: E402
from qgis.core import QgsCoordinateReferenceSystem, QgsRectangle  # noqa: E402

O = Path(__file__).resolve().parents[1] / "web/brand/azadi/layers-v3"; G = str(O / "azadi_mark.gpkg")
PAPER, INDIGO, MADDER, MARIGOLD = "#f2ead9", "#24324a", "#9a3b32", "#d39b3a"

P, root = qk.start("EPSG:4326", "azadi.asia map mark, v3")
P.setCrs(QgsCoordinateReferenceSystem.fromProj("+proj=laea +lon_0=80 +lat_0=24 +datum=WGS84 +units=m"))
grp = root.addGroup("azadi mark v3 (top to bottom)")
layers = []
ring = qk.vec(G, "disc", "Outer ring (indigo)"); qk.single(ring, None, INDIGO, 2.4); layers.append(ring)
st = qk.vec(G, "star", "Star (marigold)"); qk.single(st, MARIGOLD, INDIGO, 1.2); layers.append(st)
rv = qk.vec(G, "rivers", "Rivers from the Third Pole (cream)"); qk.single(rv, None, PAPER, 1.1); qk.label(rv, "name", 7); layers.append(rv)
ci = qk.vec(G, "contours", "Mountains: inner rings (indigo, 60%)", subset="ring > 0"); qk.single(ci, None, INDIGO, 1.0, opacity=.6); layers.append(ci)
co = qk.vec(G, "contours", "Mountains: Third Pole edge (indigo)", subset="ring = 0"); qk.single(co, None, INDIGO, 1.5, opacity=.9); layers.append(co)
ld = qk.vec(G, "land", "Land, no borders (madder)"); qk.single(ld, MADDER, MADDER, 0); layers.append(ld)
sd = qk.vec(G, "disc", "Sea disc (paper)"); qk.single(sd, PAPER, PAPER, 0); layers.append(sd)
for l in layers:
    qk.add(P, l, grp)
ref = root.addGroup("Beyond the circle (reference)")
rf = qk.vec(G, "rivers_full", "Rivers, full length (not cut at the circle)"); qk.single(rf, None, "#3b6ea5", 0.7); qk.label(rf, "name", 7)
qk.add(P, rf, ref)
dm = qk.vec(G, "domain", "Third Pole / mountain domain, full outline"); qk.single(dm, None, INDIGO, 0.8)
dm.renderer().symbol().symbolLayer(0).setStrokeStyle(qk.Qt.PenStyle.DashLine); qk.add(P, dm, ref)
lc = qk.vec(G, "land_context", "Land beyond the circle"); qk.single(lc, MADDER, MADDER, 0, opacity=.25); qk.add(P, lc, ref)
bm = root.addGroup("Basemap")
qk.add(P, qk.xyz(qk.LABELS, "Place labels and borders (Esri)"), bm)
qk.add(P, qk.xyz("type=xyz&url=https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/MapServer/tile/%7Bz%7D/%7By%7D/%7Bx%7D&zmax=13&zmin=0", "Shaded relief (Esri)"), bm)
qk.add(P, qk.xyz(qk.ESRI, "Satellite imagery (Esri)"), bm, visible=False)
layers += [rf, lc]
for l in layers + [dm]:
    assert l.isValid(), l.name()
qk.set_view(P, QgsRectangle(-4500000, -3500000, 4500000, 4000000), P.crs())
P.write(str(O / "azadi_mark.qgz")); print("wrote", O / "azadi_mark.qgz")
qk.stop()
