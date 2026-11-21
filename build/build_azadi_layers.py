"""azadi.asia v3 map mark, split into its components for designers and for GIS.

    python build/build_azadi_layers.py
    "C:/Program Files/QGIS 4.2.3/bin/python-qgis.bat" build/build_azadi_qgis.py    # then the QGIS project

Writes web/brand/azadi/layers-v3/ (v1, v2 and social-v3 are left untouched):
  azadi_mark.gpkg            the geometry in metres (Lambert azimuthal equal-area, 80 E 24 N): disc, land, contours
                             (ring 0 = Third Pole edge), rivers (named), star, domain (Third Pole, unsimplified)
  components/NN-<part>.svg   one component per file, all on the same 2048 x 2048 canvas so they stack in register
  components/NN-<part>.png   the same, 2048 px with a transparent background
  azadi-mark-layered.svg     all components as named layers (Illustrator, Inkscape, Affinity, Canva, Figma)
  azadi-mark-layered.psd     the PNG components as named pixel layers (Photoshop, GIMP, Photopea, Affinity, Krita)
  palette.txt                the v3 colours as hex and RGB
"""
import math
import sys
from pathlib import Path

import geopandas as gpd
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).parent))
import build_azadi_social as v  # noqa: E402
from build_azadi_brand import DEV, NE, d_line, d_poly, star_points  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "web/brand/azadi/layers-v3"
C = OUT / "components"; C.mkdir(parents=True, exist_ok=True)
PAPER, INDIGO, MADDER, MARIGOLD = "#f2ead9", "#24324a", "#9a3b32", "#d39b3a"
S = 2048
k = (0.47 * S) / v.RADIUS
tx = lambda x, y: (S / 2 + x * k, S / 2 - y * k + S * 0.02)          # same placement as the mark
inv = lambda px, py: ((px - S / 2) / k, -(py - S / 2 - S * 0.02) / k)


def rings():
    span = math.sqrt(v.DOM.area); out = []
    for i in range(4):
        g = v.DOM.buffer(-i * span * 0.09).simplify(8000)
        if not g.is_empty:
            out.append((i, g))
    return out


def star_geom():
    c = v.DOM.representative_point(); cx, cy = tx(c.x, c.y)
    return star_points(cx, cy, S * 0.06)


def components():
    """(file stem, layer name, svg body) in drawing order, bottom first."""
    R = rings(); st = star_geom()
    return [
        ("01-sea-disc", "Sea disc (paper)", f'<circle cx="{S/2}" cy="{S/2}" r="{0.47*S + S*0.012:.1f}" fill="{PAPER}"/>'),
        ("02-land", "Land, Iran to Myanmar, no borders (madder)", f'<path d="{d_poly(v.LAND, tx)}" fill="{MADDER}" fill-rule="evenodd"/>'),
        ("03-mountains", "Third Pole contours (indigo)", "".join(
            f'<path d="{d_poly(g, tx)}" fill="none" stroke="{INDIGO}" stroke-width="{S*(0.010 if i == 0 else 0.0065):.1f}" '
            f'stroke-linejoin="round" opacity="{0.9 if i == 0 else 0.6}"/>' for i, g in R)),
        ("04-rivers", "Rivers from the Third Pole (cream)", f'<path d="{d_line(v.RIVERS, tx)}" fill="none" stroke="{PAPER}" '
            f'stroke-width="{S*0.0075:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'),
        ("05-star", "Star (marigold)", f'<path d="M{"L".join(f"{x:.1f},{y:.1f}" for x, y in st)}Z" fill="{MARIGOLD}" stroke="{INDIGO}" '
            f'stroke-width="{S*0.008:.1f}" stroke-linejoin="round"/>'),
        ("06-ring", "Outer ring (indigo)", f'<circle cx="{S/2}" cy="{S/2}" r="{0.47*S + S*0.006:.1f}" fill="none" stroke="{INDIGO}" stroke-width="{S*0.012:.1f}"/>'),
    ]


def head(extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
            f'viewBox="0 0 {S} {S}" width="{S}" height="{S}"{extra}>')


def write_svgs(parts):
    for stem, name, body in parts:
        (C / f"{stem}.svg").write_text(head() + f'<g id="{stem}" inkscape:groupmode="layer" inkscape:label="{name}">{body}</g></svg>', encoding="utf-8")
    layered = head() + "".join(f'<g id="{stem}" inkscape:groupmode="layer" inkscape:label="{name}">{body}</g>' for stem, name, body in parts) + "</svg>"
    (OUT / "azadi-mark-layered.svg").write_text(layered, encoding="utf-8")


def write_pngs(parts):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": S, "height": S})
        for stem, *_ in parts + [("azadi-mark-layered", "", "")]:
            src = (OUT if stem.startswith("azadi") else C) / f"{stem}.svg"
            pg.set_content(f'<html><body style="margin:0;background:transparent">{src.read_text(encoding="utf-8")}</body></html>')
            pg.screenshot(path=str(src.with_suffix(".png")), omit_background=True)
        b.close()


def write_psd(parts):
    from PIL import Image
    from psd_tools import PSDImage
    from psd_tools.api.layers import PixelLayer
    psd = PSDImage.new("RGBA", (S, S))
    for stem, name, _ in parts:
        psd.append(PixelLayer.frompil(Image.open(C / f"{stem}.png").convert("RGBA"), psd, name))
    psd.save(str(OUT / "azadi-mark-layered.psd"))


def write_gpkg():
    f = OUT / "azadi_mark.gpkg"
    crs = v.LAEA   # layers are overwritten one by one, so the file can stay open in QGIS
    disc = Point(0, 0).buffer(v.RADIUS, 256)
    gpd.GeoDataFrame({"part": ["sea disc"]}, geometry=[disc], crs=crs).to_file(f, layer="disc")
    gpd.GeoDataFrame({"part": ["land"]}, geometry=[v.LAND], crs=crs).to_file(f, layer="land")
    R = rings()
    gpd.GeoDataFrame({"ring": [i for i, _ in R], "role": ["Third Pole edge" if i == 0 else f"inner ring {i}" for i, _ in R]},
                     geometry=[g.boundary for _, g in R], crs=crs).to_file(f, layer="contours")
    riv = gpd.read_file(NE / "ne_50m_rivers_lake_centerlines.geojson").to_crs(crs)
    riv = riv[riv.geometry.intersects(v.RIVERS.buffer(5000))]
    riv["geometry"] = riv.geometry.intersection(v.LAND).simplify(3000)
    riv = riv[~riv.geometry.is_empty & riv.geom_type.isin(["LineString", "MultiLineString"])]
    riv[["name", "geometry"]].dissolve("name").reset_index().to_file(f, layer="rivers")
    full = gpd.read_file(NE / "ne_50m_rivers_lake_centerlines.geojson").cx[25:135, -15:60]   # same rivers, not cut at the circle
    full = full.to_crs(crs); src = v.DOM.buffer(150000)
    seeds = full[full.intersects(src)]                     # rivers that rise in or cross the Third Pole ...
    full = full[full.name.isin(set(seeds.name.dropna())) | full.intersects(src)]   # ... at full length, every named piece
    full["name"] = full.name.fillna("")
    full[["name", "geometry"]].dissolve("name").reset_index().to_file(f, layer="rivers_full")
    land = gpd.read_file(NE / "ne_50m_land.geojson").cx[25:135, -15:60].to_crs(crs)
    gpd.GeoDataFrame({"part": ["land beyond the circle"]}, geometry=[land.union_all()], crs=crs).to_file(f, layer="land_context")
    star = Polygon([inv(x, y) for x, y in star_geom()])
    gpd.GeoDataFrame({"part": ["star"]}, geometry=[star], crs=crs).to_file(f, layer="star")
    dom = gpd.read_file(DEV / "shared-geodata/data/third_pole/domain_variants/third_pole_domain_balanced_contiguous.geojson").to_crs(crs)
    gpd.GeoDataFrame({"part": ["Third Pole domain (balanced, contiguous)"]}, geometry=[dom.union_all()], crs=crs).to_file(f, layer="domain")
    import sqlite3
    with sqlite3.connect(f) as db:   # no WAL side files: QGIS opens several layers of it at once
        db.execute("PRAGMA journal_mode=DELETE")


def palette():
    rows = [("paper", PAPER), ("ink", "#211d1a"), ("indigo", INDIGO), ("madder", MADDER), ("marigold", MARIGOLD), ("stone", "#6b6358")]
    (OUT / "palette.txt").write_text("azadi.asia v3 palette\n" + "".join(
        f"{n:9s} {h}  rgb({int(h[1:3],16)}, {int(h[3:5],16)}, {int(h[5:],16)})\n" for n, h in rows), encoding="utf-8")


if __name__ == "__main__":
    parts = components()
    write_svgs(parts); write_pngs(parts); write_psd(parts); write_gpkg(); palette()
    print("wrote", OUT)
