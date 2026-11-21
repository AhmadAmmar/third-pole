"""QGIS project for the azadi.asia v3 designer pack (after build_azadi_designer_pack.py).

    "C:/Program Files/QGIS 4.2.3/bin/python-qgis.bat" build/build_azadi_pack_qgis.py
Writes web/brand/azadi/designer-pack-v3/03-gis/azadi.qgz, using paths relative to the pack, so it works after unzipping anywhere.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "dev/research-helpers/src"))
from research_helpers import qgis as qk  # noqa: E402
from qgis.core import QgsCoordinateReferenceSystem, QgsRectangle, QgsRasterLayer  # noqa: E402

O = Path(__file__).resolve().parents[1] / "web/brand/azadi/designer-pack-v3"; G = str(O / "03-gis/azadi.gpkg")
PAPER, INDIGO, MADDER, MARIGOLD, BLUE = "#f2ead9", "#24324a", "#9a3b32", "#d39b3a", "#3b6ea5"
P, root = qk.start("EPSG:4326", "azadi.asia v3 mark: designer pack")
P.setCrs(QgsCoordinateReferenceSystem.fromProj("+proj=laea +lon_0=80 +lat_0=24 +datum=WGS84 +units=m"))
P.writeEntryBool("Paths", "/Absolute", False)
def V(layer, name, grp, vis=True, **st):
    l = qk.vec(G, layer, name, subset=st.pop("subset", None)); qk.single(l, **st); qk.add(P, l, grp, visible=vis); return l
g = root.addGroup("Guides")
V("graticule", "Graticule, 10 degrees", g, stroke="#888888", width=0.2)
V("frame", "Frame: 9,000 km square = 3,600 px canvas", g, stroke="#000000", width=0.4)
m = root.addGroup("The mark (top to bottom)")
V("star", "Star", m, fill=MARIGOLD, stroke=INDIGO, width=1.0)
V("rivers_beyond", "Rivers beyond the circle", m, stroke=BLUE, width=0.6)
V("rivers", "Rivers inside the circle", m, stroke=PAPER, width=0.9)
V("mountains", "Mountains: inner rings", m, subset="ring > 0", stroke=INDIGO, width=0.8, opacity=.6)
V("mountains", "Mountains: Third Pole edge", m, subset="ring = 0", stroke=INDIGO, width=1.3, opacity=.9)
V("land", "Land inside the circle", m, fill=MADDER, stroke=MADDER, width=0)
V("sea_disc", "Sea disc and ring", m, fill=PAPER, stroke=INDIGO, width=2.0)
V("land_beyond", "Land beyond the circle", m, fill=MADDER, stroke=MADDER, width=0, opacity=.25)
r = root.addGroup("Rasters")
for f, n, vis in (("02-raster/relief_hillshade.tif", "Relief shading, ETOPO1 (GeoTIFF)", True), ("02-raster/azadi-master-preview.png", "Master preview PNG, placed by its world file", False)):
    l = QgsRasterLayer(str(O / f), n); assert l.isValid(), f
    if f.endswith(".tif"):
        from qgis.PyQt.QtGui import QPainter
        l.setBlendMode(QPainter.CompositionMode.CompositionMode_Multiply); l.renderer().setOpacity(0.6)
    if f.endswith(".png"):
        l.setCrs(P.crs())
    qk.add(P, l, r, visible=vis)
qk.add(P, qk.xyz(qk.LABELS, "Place labels and borders (Esri)"), root.addGroup("Basemap"), visible=False)
V("domain", "Third Pole domain, unsimplified", root.addGroup("Reference"), vis=False, stroke=INDIGO, width=0.5)
qk.set_view(P, QgsRectangle(-4500000, -4500000, 4500000, 4500000), P.crs())
P.write(str(O / "03-gis/azadi.qgz")); print("wrote", O / "03-gis/azadi.qgz")
qk.stop()
