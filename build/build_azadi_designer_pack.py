"""azadi.asia v3 mark: designer pack. Every vector and raster layer of the mark, at full extent, on one fixed map frame.

    python build/build_azadi_designer_pack.py          (eo environment; Earth Engine for the relief raster)

Writes web/brand/azadi/designer-pack-v3/ (and dist/azadi-designer-pack-v3.zip):
  01-vector/    azadi-master.svg (all layers, named, editable), one SVG per layer
  02-raster/    relief (hillshade) and elevation as GeoTIFF, PNG + world file; every vector layer as a transparent PNG
                + world file; azadi-layers.psd (all layers, named)
  03-gis/       azadi.gpkg (all layers, metres) and azadi.qgz
  04-colours/   palette as .ase (Adobe), .gpl (GIMP/Inkscape) and .txt
  05-georeference/  frame.txt (the one rule that keeps coordinates right), world files, check points

The frame: Lambert azimuthal equal-area centred on 80 E, 24 N (WGS84), square, 9,000 km wide (x and y from -4,500,000 to
+4,500,000 m), drawn as 3,600 x 3,600 px, so 1 px = 2,500 m. Every file in the pack uses this frame. As long as the
canvas stays 3,600 x 3,600 (any re-save, any app), the world file puts it back on the map: geography cannot drift.
"""
import math
import shutil
import struct
import sys
from pathlib import Path

import geopandas as gpd
import numpy as np
from shapely.geometry import LineString, MultiLineString, Point, Polygon, box
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).parent))
import build_azadi_social as v  # noqa: E402
from build_azadi_brand import DEV, NE, star_points  # noqa: E402

R = Path(__file__).resolve().parents[1]
OUT = R / "web/brand/azadi/designer-pack-v3"
CRS = v.LAEA
H, PX = 4_500_000, 3600
RES = 2 * H / PX                                  # 2,500 m per pixel
D = {k: OUT / k for k in ("01-vector", "01-vector/layers", "02-raster", "02-raster/layers", "03-gis", "04-colours", "05-georeference")}
for d in D.values():
    d.mkdir(parents=True, exist_ok=True)
PAL = {"paper": "#f2ead9", "ink": "#211d1a", "indigo": "#24324a", "madder": "#9a3b32", "marigold": "#d39b3a", "stone": "#6b6358",
       "river-blue": "#3b6ea5"}
K = 1080 / 962                                    # stroke widths: the v3 mark's, scaled from its 2048 px canvas to this frame
tx = lambda x, y: ((x + H) / RES, (H - y) / RES)


def lines(g):
    if g.is_empty:
        return []
    if isinstance(g, LineString):
        return [g]
    if isinstance(g, MultiLineString):
        return list(g.geoms)
    return [l for p in getattr(g, "geoms", []) for l in lines(p)]


def polys(g):
    if isinstance(g, Polygon):
        return [g]
    return [q for p in getattr(g, "geoms", []) for q in polys(p)]


def dpoly(g):
    return "".join("M" + "L".join("%.1f,%.1f" % tx(x, y) for x, y in r.coords) + "Z" for p in polys(g) for r in [p.exterior, *p.interiors])


def dline(g):
    return "".join("M" + "L".join("%.1f,%.1f" % tx(x, y) for x, y in l.coords) for l in lines(g))


def geometry():
    """All layers in metres. 'in circle' layers are what the mark shows; 'beyond' layers continue them outward."""
    frame = box(-H, -H, H, H)
    disc = Point(0, 0).buffer(v.RADIUS, 512)
    land = gpd.read_file(NE / "ne_50m_land.geojson").cx[0:180, -40:85].to_crs(CRS)
    land = unary_union([g.intersection(frame) for g in land.geometry if g.intersects(frame)]).simplify(2000)
    riv = gpd.read_file(NE / "ne_50m_rivers_lake_centerlines.geojson").cx[0:180, -40:85].to_crs(CRS)
    src = v.DOM.buffer(150000)
    seeds = riv[riv.intersects(src)]
    riv = riv[riv.name.isin(set(seeds.name.dropna())) | riv.intersects(src)]
    rivers = unary_union([g.intersection(frame) for g in riv.geometry]).simplify(2000)
    span = math.sqrt(v.DOM.area)
    rings = [(i, v.DOM.buffer(-i * span * 0.09).simplify(8000)) for i in range(4)]
    c = v.DOM.representative_point()
    star_r = 0.06 * 2048 * K * RES                 # same size relative to the circle as in the mark
    star = Polygon(star_points(c.x, c.y, star_r, rot=90))   # y is up in metres, so the point faces north
    dom = gpd.read_file(DEV / "shared-geodata/data/third_pole/domain_variants/third_pole_domain_balanced_contiguous.geojson").to_crs(CRS).union_all()
    grat = []
    for lon in range(30, 141, 10):
        grat.append(("meridian", f"{lon} E", LineString(gpd.GeoSeries([Point(lon, la) for la in np.arange(-30, 80.1, 0.5)], crs=4326).to_crs(CRS).apply(lambda p: (p.x, p.y)).tolist())))
    for lat in range(-20, 71, 10):
        grat.append(("parallel", f"{lat} N", LineString(gpd.GeoSeries([Point(lo, lat) for lo in np.arange(20, 150.1, 0.5)], crs=4326).to_crs(CRS).apply(lambda p: (p.x, p.y)).tolist())))
    return dict(frame=frame, disc=disc, land=land, rivers=rivers, rings=rings, star=star, domain=dom, graticule=grat)


def svg_layers(G):
    """(id, label, colour notes, svg body) bottom to top. All layers full; clipped/beyond pairs so either can be dropped."""
    p = PAL; disc = G["disc"]
    land_in, land_out = G["land"].intersection(disc), G["land"].difference(disc)
    riv_in = G["rivers"].intersection(G["land"]).intersection(disc)
    riv_out = G["rivers"].difference(disc)
    ring_r = (v.RADIUS + 0.006 * 2048 * K * RES * 0) / RES
    L = [
        ("background", "Background (paper; delete for transparent)", f'<rect width="{PX}" height="{PX}" fill="{p["paper"]}"/>'),
        ("land-beyond", "Land beyond the circle (hidden in the mark)", f'<path d="{dpoly(land_out)}" fill="{p["madder"]}" opacity="0.25" fill-rule="evenodd"/>'),
        ("sea-disc", "Sea disc", f'<circle cx="{PX/2}" cy="{PX/2}" r="{v.RADIUS/RES + 0.012*2048*K:.1f}" fill="{p["paper"]}"/>'),
        ("land", "Land inside the circle, no borders", f'<path d="{dpoly(land_in)}" fill="{p["madder"]}" fill-rule="evenodd"/>'),
        ("mountains-edge", "Mountains: Third Pole edge", f'<path d="{dpoly(G["rings"][0][1])}" fill="none" stroke="{p["indigo"]}" stroke-width="{0.010*2048*K:.1f}" stroke-linejoin="round" opacity="0.9"/>'),
        ("mountains-rings", "Mountains: inner contour rings", "".join(
            f'<path d="{dpoly(g)}" fill="none" stroke="{p["indigo"]}" stroke-width="{0.0065*2048*K:.1f}" stroke-linejoin="round" opacity="0.6"/>' for i, g in G["rings"][1:] if not g.is_empty)),
        ("rivers", "Rivers inside the circle", f'<path d="{dline(riv_in)}" fill="none" stroke="{p["paper"]}" stroke-width="{0.0075*2048*K:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'),
        ("rivers-beyond", "Rivers beyond the circle (trim as you like)", f'<path d="{dline(riv_out)}" fill="none" stroke="{p["river-blue"]}" stroke-width="{0.0075*2048*K*0.7:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'),
        ("star", "Star", f'<path d="{dpoly(G["star"])}" fill="{p["marigold"]}" stroke="{p["indigo"]}" stroke-width="{0.008*2048*K:.1f}" stroke-linejoin="round"/>'),
        ("ring", "Outer ring", f'<circle cx="{PX/2}" cy="{PX/2}" r="{v.RADIUS/RES + 0.006*2048*K:.1f}" fill="none" stroke="{p["indigo"]}" stroke-width="{0.012*2048*K:.1f}"/>'),
    ]
    return L, dict(land_in=land_in, land_out=land_out, riv_in=riv_in, riv_out=riv_out)


def guides(G):
    """Non-printing helpers: graticule, the circle, text paths for circular lettering, registration marks with coordinates."""
    c = PX / 2; r = v.RADIUS / RES
    b = [f'<path d="{dline(unary_union([g for *_, g in G["graticule"]]).intersection(G["frame"]))}" fill="none" stroke="#7a7a7a" stroke-width="2" stroke-dasharray="8 8"/>']
    for name, lab, g in G["graticule"]:
        gi = g.intersection(G["frame"])
        if gi.is_empty:
            continue
        x, y = tx(*lines(gi)[0].coords[0 if name == "meridian" else -1])
        b.append(f'<text x="{x + (6 if name == "meridian" else -6):.0f}" y="{y - 8:.0f}" font-family="Arial" font-size="30" fill="#555" text-anchor="{"start" if name == "meridian" else "end"}">{lab}</text>')
    for rr, lab in ((r + 60, "text path: outside the ring (azadi.asia around the logo)"), (r - 70, "text path: inside the ring")):
        pid = "textpath-outer" if rr > r else "textpath-inner"
        b.append(f'<path id="{pid}" d="M{c - rr:.1f},{c:.1f}A{rr:.1f},{rr:.1f} 0 1,1 {c + rr:.1f},{c:.1f}A{rr:.1f},{rr:.1f} 0 1,1 {c - rr:.1f},{c:.1f}" '
                 f'fill="none" stroke="#c0392b" stroke-width="3" stroke-dasharray="20 10"/>')
    b.append(f'<text font-family="Arial" font-size="56" fill="#c0392b" letter-spacing="12"><textPath href="#textpath-outer" startOffset="25%" text-anchor="middle">azadi.asia (sample on the outer path)</textPath></text>')
    for (X, Y) in ((-4e6, 4e6), (4e6, 4e6), (-4e6, -4e6), (4e6, -4e6), (0, 0)):
        x, y = tx(X, Y); lon, lat = gpd.GeoSeries([Point(X, Y)], crs=CRS).to_crs(4326).iloc[0].coords[0]
        b.append(f'<path d="M{x-40},{y}H{x+40}M{x},{y-40}V{y+40}" stroke="#000" stroke-width="3"/><circle cx="{x}" cy="{y}" r="14" fill="none" stroke="#000" stroke-width="3"/>'
                 f'<text x="{x+22 if X <= 0 else x-22}" y="{y-22}" text-anchor="{"start" if X <= 0 else "end"}" font-family="Arial" font-size="26">x {X/1e3:+,.0f} km, y {Y/1e3:+,.0f} km ({lon:.2f}, {lat:.2f})</text>')
    return "".join(b)


def svg_doc(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
            f'width="{PX}px" height="{PX}px" viewBox="0 0 {PX} {PX}">'
            f'<desc>azadi.asia mark, v3. Map frame: LAEA lon_0=80 lat_0=24 WGS84; x,y from -4500000 to 4500000 m; 1 px = 2500 m. Keep the canvas {PX}x{PX}.</desc>{body}</svg>')


def layer(i, lid, label, body, hidden=False):
    return (f'<g id="{lid}" inkscape:groupmode="layer" inkscape:label="{i:02d} {label}"'
            + (' style="display:none"' if hidden else "") + f'>{body}</g>')


def world_file(path):
    """Six-line world file (pixel centre of the top-left pixel), for PNG (.pgw) or TIFF (.tfw)."""
    path.write_text(f"{RES}\n0\n0\n{-RES}\n{-H + RES/2}\n{H - RES/2}\n", encoding="ascii")
    path.with_suffix(".prj").write_text(gpd.GeoSeries([], crs=CRS).crs.to_wkt("WKT1_ESRI"), encoding="ascii")


def relief():
    """ETOPO1 (NOAA, public domain) elevation on the frame grid via Earth Engine; hillshade computed here."""
    import io, zipfile, requests, ee, rasterio
    from rasterio.transform import from_origin
    tif = D["02-raster"] / "elevation_m.tif"
    if not tif.exists():
        ee.Initialize(project="ee-ahmadammargeo")
        wkt = gpd.GeoSeries([], crs=CRS).crs.to_wkt("WKT1_GDAL")
        img = ee.Image("NOAA/NGDC/ETOPO1").select("bedrock").toInt16()
        url = img.getDownloadURL({"crs": wkt, "crs_transform": [RES, 0, -H, 0, -RES, H], "dimensions": f"{PX}x{PX}", "format": "GEO_TIFF"})
        raw = requests.get(url, timeout=600).content
        if raw[:2] == b"PK":
            raw = zipfile.ZipFile(io.BytesIO(raw)).read([n for n in zipfile.ZipFile(io.BytesIO(raw)).namelist() if n.endswith(".tif")][0])
        with rasterio.open(io.BytesIO(raw)) as s:
            z = s.read(1)
        with rasterio.open(tif, "w", driver="GTiff", width=PX, height=PX, count=1, dtype="int16", crs=CRS,
                           transform=from_origin(-H, H, RES, RES), compress="deflate") as d:
            d.write(z, 1)
    with rasterio.open(tif) as s:
        z = s.read(1).astype(float); prof = s.profile
    land = np.clip(z, 0, None)
    gy, gx = np.gradient(land * 4, RES)                           # 4x vertical exaggeration at this scale
    slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
    az, alt = math.radians(315), math.radians(45)
    hs = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
    hs = (np.clip(hs, 0, 1) * 255).astype("uint8")
    prof.update(dtype="uint8", nodata=None)
    with rasterio.open(D["02-raster"] / "relief_hillshade.tif", "w", **prof) as d:
        d.write(hs, 1)
    from PIL import Image
    Image.fromarray(hs).save(D["02-raster"] / "relief_hillshade.png"); world_file(D["02-raster"] / "relief_hillshade.pgw")
    a = np.zeros((PX, PX, 4), "uint8"); a[..., :3] = 0; a[..., 3] = (255 - hs) * (z > 0)   # shadows only, transparent elsewhere
    Image.fromarray(a).save(D["02-raster"] / "relief_shadows_transparent.png"); world_file(D["02-raster"] / "relief_shadows_transparent.pgw")
    return hs


def palettes():
    rows = list(PAL.items())
    (D["04-colours"] / "azadi-v3.txt").write_text("azadi.asia v3 palette\n" + "".join(
        f"{n:11s} {h}  RGB {int(h[1:3],16)} {int(h[3:5],16)} {int(h[5:],16)}\n" for n, h in rows), encoding="utf-8")
    (D["04-colours"] / "azadi-v3.gpl").write_text("GIMP Palette\nName: azadi.asia v3\nColumns: 7\n#\n" + "".join(
        f"{int(h[1:3],16):3d} {int(h[3:5],16):3d} {int(h[5:],16):3d}\t{n}\n" for n, h in rows), encoding="utf-8")
    blocks = b""
    for n, h in rows:                                            # Adobe Swatch Exchange 1.0
        name = (n + "\0").encode("utf-16-be")
        body = struct.pack(">H", len(n) + 1) + name + b"RGB " + struct.pack(">3f", *(int(h[i:i+2], 16) / 255 for i in (1, 3, 5))) + struct.pack(">H", 2)
        blocks += struct.pack(">HI", 1, len(body)) + body
    (D["04-colours"] / "azadi-v3.ase").write_bytes(b"ASEF" + struct.pack(">HHI", 1, 0, len(rows)) + blocks)


def gis(G, parts):
    f = D["03-gis"] / "azadi.gpkg"
    def put(name, geoms, **cols):
        gpd.GeoDataFrame(cols or {"part": [name] * len(geoms)}, geometry=geoms, crs=CRS).to_file(f, layer=name)
    put("frame", [G["frame"].boundary]); put("sea_disc", [G["disc"]]); put("land", [parts["land_in"]]); put("land_beyond", [parts["land_out"]])
    put("mountains", [g.boundary for _, g in G["rings"]], ring=[i for i, _ in G["rings"]], role=["Third Pole edge"] + ["inner ring"] * 3)
    put("rivers", [parts["riv_in"]]); put("rivers_beyond", [parts["riv_out"]]); put("star", [G["star"]]); put("domain", [G["domain"]])
    put("graticule", [g for *_, g in G["graticule"]], kind=[k for k, *_ in G["graticule"]], label=[l for _, l, _ in G["graticule"]])
    import sqlite3
    with sqlite3.connect(f) as db:
        db.execute("PRAGMA journal_mode=DELETE")


def main():
    if OUT.exists():
        for p in (D["01-vector/layers"], D["02-raster/layers"]):
            shutil.rmtree(p); p.mkdir()
    G = geometry(); L, parts = svg_layers(G); hs = relief()
    rel = f'<image xlink:href="../02-raster/relief_shadows_transparent.png" href="../02-raster/relief_shadows_transparent.png" x="0" y="0" width="{PX}" height="{PX}" opacity="0.35"/>'
    full = L[:4] + [("relief", "Relief shading (linked raster, ETOPO1)", rel)] + L[4:]
    body = "".join(layer(i + 1, lid, lab, b) for i, (lid, lab, b) in enumerate(full)) + layer(len(full) + 1, "guides", "GUIDES (non-printing: hide before export)", guides(G))
    (D["01-vector"] / "azadi-master.svg").write_text(svg_doc(body), encoding="utf-8")
    for i, (lid, lab, b) in enumerate(L + [("guides", "Guides", guides(G))]):
        (D["01-vector/layers"] / f"{i+1:02d}-{lid}.svg").write_text(svg_doc(layer(i + 1, lid, lab, b)), encoding="utf-8")
    from playwright.sync_api import sync_playwright
    from PIL import Image
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": PX, "height": PX})
        for s in sorted(D["01-vector/layers"].glob("*.svg")):
            pg.set_content(f'<html><body style="margin:0;background:transparent">{s.read_text(encoding="utf-8")}</body></html>')
            o = D["02-raster/layers"] / (s.stem + ".png"); pg.screenshot(path=str(o), omit_background=True); world_file(o.with_suffix(".pgw"))
        pg.goto((D["01-vector"] / "azadi-master.svg").resolve().as_uri()); pg.wait_for_timeout(1500)
        pg.screenshot(path=str(D["02-raster"] / "azadi-master-preview.png")); world_file(D["02-raster"] / "azadi-master-preview.pgw")
        br.close()
    from psd_tools import PSDImage
    from psd_tools.api.layers import PixelLayer
    psd = PSDImage.new("RGBA", (PX, PX))
    pngs = sorted(D["02-raster/layers"].glob("*.png"))
    for o in pngs[:4] + [D["02-raster"] / "relief_shadows_transparent.png"] + pngs[4:]:
        psd.append(PixelLayer.frompil(Image.open(o).convert("RGBA"), psd, o.stem))
    psd.save(str(D["02-raster"] / "azadi-layers.psd"))
    gis(G, parts); palettes()
    (D["05-georeference"] / "frame.txt").write_text(FRAME, encoding="utf-8")
    for n in ("azadi-frame.pgw", "azadi-frame.tfw", "azadi-frame.jgw"):
        world_file(D["05-georeference"] / n)
    pts = [(X, Y, *tx(X, Y), *gpd.GeoSeries([Point(X, Y)], crs=CRS).to_crs(4326).iloc[0].coords[0]) for X, Y in ((-4e6, 4e6), (4e6, 4e6), (-4e6, -4e6), (4e6, -4e6), (0, 0))]
    (D["05-georeference"] / "check_points.csv").write_text("x_m,y_m,pixel_x,pixel_y,lon,lat\n" + "".join("%d,%d,%.1f,%.1f,%.4f,%.4f\n" % p for p in pts), encoding="utf-8")
    print("pack written:", OUT)


FRAME = f"""azadi.asia v3 designer pack: the map frame

Projection   Lambert azimuthal equal-area, centre 80 E 24 N, datum WGS84
             PROJ: {CRS}
             (equal-area: every country keeps its true area; shapes are truest near the centre)
Frame        square, x and y from -4,500,000 m to +4,500,000 m (9,000 km a side)
Canvas       {PX} x {PX} pixels, so 1 pixel = {RES:.0f} m on the ground (at the centre)
The circle   radius 2,700 km around 80 E 24 N = {v.RADIUS/RES:.0f} px around the canvas centre ({PX//2}, {PX//2})

THE ONE RULE: keep the canvas {PX} x {PX} with nothing moved relative to it.
Then any file saved from Photoshop, Illustrator, GIMP, Inkscape or Canva (PNG, JPG or TIFF, exported at {PX} x {PX}) can be put back on
the map by giving it the matching world file from this folder (same name as the image, .pgw for PNG, .jgw for JPG, .tfw for TIFF)
and the .prj. Design programs strip map metadata when they save; the world file restores it.

If you need a different size: export at an exact multiple (1800, 7200 px...) and multiply the 1st and 4th lines of the world
file by {PX}/new_size; or scale the export back to {PX} px.
Moving, rotating or skewing the map relative to the canvas breaks the link to coordinates. Moving text, ornaments or the
star does not matter: they are not geography.

Check points (pixel position -> map coordinates) are in check_points.csv and drawn on the GUIDES layer.
"""

if __name__ == "__main__":
    main()
