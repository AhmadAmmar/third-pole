"""Figures and numbers for two azadi.asia posts built from books, mapped:
  posts/2026-12-military-land   Ayesha Siddiqa, Military Inc. (2nd ed., Pluto 2017), ch. 7, with OpenStreetMap and
                                 Sentinel-2, and the 2023-2025 corporate farming leases and Cholistan canals.
  posts/2026-12-orange-line      Maqsood, Moffat and Sajjad (eds), Lahore in Motion (UCL Press 2025, CC BY-NC 4.0):
                                 the 26 Orange Line stations, with OpenStreetMap and Esri World Imagery (current and
                                 the Wayback archive release of December 2014, before construction began in October 2015).

    python build/post_books_figures.py [military|orange]      (eo environment)
"""
import io
import json
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import requests
from PIL import Image
from pyproj import Transformer
from shapely.ops import unary_union

DEV = Path.home() / "dev"
PM = DEV / "third-pole/web/brand/azadi/posts/2026-12-military-land"; PM.mkdir(parents=True, exist_ok=True)
PO = DEV / "third-pole/web/brand/azadi/posts/2026-12-orange-line"; PO.mkdir(parents=True, exist_ok=True)
PBF = DEV / "AhmadAmmar.github.io/guides/study-area/notebooks/data/pakistan-latest.osm.pbf"
os.environ.setdefault("OSM_CONFIG_FILE", str(Path(sys.executable).parent / "Library/share/gdal/osmconf.ini"))
PAPER, INK, MADDER, INDIGO, MARIGOLD, ORANGE = "#f2ead9", "#211d1a", "#9a3b32", "#24324a", "#d39b3a", "#e8731c"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3.2, foreground="white")]
ACRE = 4046.8564224                       # m2
M = Transformer.from_crs(4326, 3857, always_xy=True)


def save(fig, path):
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(path, dpi=240); plt.close(fig); print("wrote", path.name, flush=True)


# ---------------------------------------------------------------- imagery tiles (Esri World Imagery and Wayback)
def tiles(lon0, lat0, lon1, lat1, z, release=None):
    """Stitch Web Mercator tiles; returns image and extent in EPSG:3857."""
    import math
    def xy(lo, la):
        n = 2 ** z; return (lo + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(la))) / math.pi) / 2 * n
    x0, y0 = xy(lon0, lat1); x1, y1 = xy(lon1, lat0)
    X, Y = range(int(x0), int(x1) + 1), range(int(y0), int(y1) + 1)
    im = Image.new("RGB", (256 * len(X), 256 * len(Y)))
    url = ("https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/"
           f"{release}/{{z}}/{{y}}/{{x}}") if release else "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
    s = requests.Session(); s.headers["User-Agent"] = "research-mapping/1.0"
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            r = s.get(url.format(z=z, x=x, y=y), timeout=60)
            if r.ok and r.headers.get("content-type", "").startswith("image"):
                im.paste(Image.open(io.BytesIO(r.content)).convert("RGB"), (256 * i, 256 * j))
    R = 6378137 * math.pi; n = 2 ** z
    ext = (X[0] / n * 2 * R - R, (X[-1] + 1) / n * 2 * R - R, R - (Y[-1] + 1) / n * 2 * R, R - Y[0] / n * 2 * R)
    return np.asarray(im), ext


def scalebar(ax, e, unit_m=None):
    w = e[1] - e[0]; m = unit_m or next(k for k in (20000, 10000, 5000, 2000, 1000, 500, 200, 100, 50) if k <= w / 5)
    sx, sy = e[0] + .04 * w, e[2] + .04 * (e[3] - e[2])
    ax.plot([sx, sx + m], [sy, sy], color="white", lw=6, solid_capstyle="butt", zorder=12)
    ax.plot([sx, sx + m], [sy, sy], color=INK, lw=3, solid_capstyle="butt", zorder=13)
    ax.text(sx + m / 2, sy + .015 * (e[3] - e[2]), f"{m/1000:g} km" if m >= 1000 else f"{m} m", ha="center", fontsize=13, path_effects=HALO, zorder=13)


# ---------------------------------------------------------------- Orange Line
STN = ["Dera Gujran", "Islam Bagh", "Salamatpura", "Mehmood Booti", "Pakistan Mint", "Shalamar Bagh", "Baghbanpura", "UET",
       "Sultanpura", "Lahore Railway", "Lakshmi Chowk", "GPO", "Anarkali-Lake Road", "Chauburji", "Gulshan-e-Ravi", "Samanabad",
       "Bund Road", "Salahuddin Road", "Shahnoor", "Sabzazar", "Awan Town", "Wahdat Road", "Hanjarwal", "Canal View",
       "Thokar Niaz Baig", "Ali Town"]
OSMN = {"Dera Gujran": ["ڈیرہ گجراں"], "Islam Bagh": ["اسلام پارک"], "Salamatpura": ["سلامت پورہ"], "Mehmood Booti": ["محمود بوٹی"],
        "Pakistan Mint": ["پاکستان منٹ"], "Shalamar Bagh": ["شالا مار باغ"], "Baghbanpura": ["باغبان پورہ"], "UET": ["U.E.T", "یو-ای-ٹی"],
        "Sultanpura": ["Sultanpura"], "Lahore Railway": ["Railway", "ریلوے اسٹیشن"], "Lakshmi Chowk": ["Lakshmi"], "GPO": ["جی پی او", "جی-پی-او"],
        "Anarkali-Lake Road": ["Anarkali"], "Chauburji": ["Chauburji"], "Gulshan-e-Ravi": ["گلشنِ راوی"], "Samanabad": ["Samanabad"],
        "Bund Road": ["Bund Road"], "Salahuddin Road": ["Salahudin Road"], "Shahnoor": ["Shahnoor"], "Sabzazar": ["Sabzazar"],
        "Awan Town": ["Awan Town"], "Wahdat Road": ["Wahdat Road"], "Hanjarwal": ["Hanjarwal"], "Canal View": ["Canal View"],
        "Thokar Niaz Baig": ["Thokar Niaz Baig"], "Ali Town": ["Ali Town"]}


def orange_osm():
    import pyogrio
    b = (74.15, 31.40, 74.45, 31.65)
    l = pyogrio.read_dataframe(PBF, layer="lines", bbox=b)
    line = l[l.name.fillna("").str.contains("Orange|اورنج", regex=True) | l.railway.isin(["subway", "light_rail"])].to_crs(3857)
    line = line[line.length > 50]
    p = pyogrio.read_dataframe(PBF, layer="points", bbox=b, columns=["name", "other_tags"])
    p = p[p.other_tags.fillna("").str.contains('"station"=>"(?:subway|light_rail)"|"subway"=>"yes"|"light_rail"=>"yes"|"railway"=>"station"', regex=True)].to_crs(3857)
    st = {}
    for s, keys in OSMN.items():
        h = p[p.name.fillna("").apply(lambda n: any(k in n for k in keys))]
        if s == "Lahore Railway":                                     # the metro station, not the mainline station
            h = h[h.other_tags.str.contains("subway|light_rail")] if h.other_tags.str.contains("subway|light_rail").any() else h
        if len(h):
            c = unary_union(h.geometry).centroid
            # snap to the line
            st[s] = (c.x, c.y)
    return line, st


def orange():
    line, st = orange_osm(); print("stations found", len(st), "missing", [s for s in STN if s not in st])
    track = unary_union(line.geometry)
    nb = {"ol_stations": len(st), "ol_km": f"{track.length * np.cos(np.radians(31.53)) / 2 / 1000:.0f}"}   # two directions mapped
    # whole route on current imagery
    xs, ys = zip(*st.values()); lon0, lat0 = M.transform(min(xs) - 1500, min(ys) - 1500, direction="INVERSE"); lon1, lat1 = M.transform(max(xs) + 1500, max(ys) + 1500, direction="INVERSE")
    img, e = tiles(lon0, lat0, lon1, lat1, 14)
    fig, ax = plt.subplots(figsize=(12.5, 10)); ax.imshow(img, extent=e, zorder=0); ax.axis("off")
    ax.set_xlim(min(xs) - 1500, max(xs) + 1500); ax.set_ylim(min(ys) - 1500, max(ys) + 1500)
    gpd.GeoSeries([track]).plot(ax=ax, color="white", lw=6, zorder=2); gpd.GeoSeries([track]).plot(ax=ax, color=ORANGE, lw=3.5, zorder=3)
    for i, s in enumerate(STN, 1):
        if s in st:
            x, y = st[s]; ax.plot(x, y, "o", ms=17, mfc="white", mec=INK, mew=1.5, zorder=5)
            ax.text(x, y, str(i), ha="center", va="center", fontsize=9.5, weight="bold", zorder=6)
            dx = -450 if i in (2, 4, 8) or (i % 2 == 0 and i not in (6,)) else 450
            ax.text(x + dx, y, s, ha="left" if dx > 0 else "right", va="center", fontsize=11.5, path_effects=HALO, zorder=6)
    ee = (ax.get_xlim()[0], ax.get_xlim()[1], ax.get_ylim()[0], ax.get_ylim()[1]); scalebar(ax, ee)
    ax.text(ee[1] - 300, ee[2] + 300, "Imagery: Esri World Imagery", ha="right", fontsize=9, color="white")
    save(fig, PO / "fig_route.png")
    # zooms: current vs before construction (Wayback release 2014-12-03, id 23383: the first release with sub-metre imagery here,
    # unchanged in every release to May 2016, so captured before construction began in October 2015)
    Z = {"shalamar": ("Shalamar Bagh", (74.3790, 31.5835), 900), "uet": ("UET", (74.3540, 31.5755), 450),
         "lakshmi": ("Lakshmi Chowk", (74.3200, 31.5660), 450), "chauburji": ("Chauburji", (74.3010, 31.5530), 450),
         "anarkali": ("Anarkali-Lake Road", (74.3110, 31.5620), 400)}
    for k, (s, (lo, la), half) in Z.items():
        if s in st:                                                       # centre on the mapped station
            lo, la = M.transform(*st[s], direction="INVERSE")
        cx_, cy_ = M.transform(lo, la)
        a = M.transform(cx_ - half, cy_ - half * 1.25, direction="INVERSE"); b = M.transform(cx_ + half, cy_ + half * 1.25, direction="INVERSE")
        fig, axs = plt.subplots(1, 2, figsize=(16, 10))
        for ax, rel, title in zip(axs, (23383, None), ("December 2014, before construction", "Today")):
            img, e = tiles(a[0], a[1], b[0], b[1], 18, rel)
            ax.imshow(img, extent=e); ax.set_xlim(cx_ - half, cx_ + half); ax.set_ylim(cy_ - half * 1.25, cy_ + half * 1.25); ax.axis("off")
            if rel is None:
                gpd.GeoSeries([track]).plot(ax=ax, color=ORANGE, lw=2.2, alpha=.75, zorder=3)
            ax.text(.03, .97, title, transform=ax.transAxes, va="top", fontsize=17, weight="bold", path_effects=HALO)
            scalebar(ax, (cx_ - half, cx_ + half, cy_ - half * 1.25, cy_ + half * 1.25))
        axs[1].text(.97, .02, "Esri World Imagery and Wayback; orange: Orange Line, OpenStreetMap", transform=axs[1].transAxes, ha="right", fontsize=10, color="white")
        fig.subplots_adjust(left=0, right=1, top=1, bottom=0, wspace=.01); fig.savefig(PO / f"fig_{k}.png", dpi=200); plt.close(fig); print("wrote", k, flush=True)
    # Shalamar Bagh: distance from the track to the garden wall
    import pyogrio
    g = pyogrio.read_dataframe(PBF, layer="multipolygons", bbox=(74.37, 31.57, 74.39, 31.595), columns=["name", "other_tags"])
    sg = g[g.name.fillna("").str.contains("Shalimar|Shalamar|شالامار|شالیمار", regex=True)].to_crs(3857)
    if len(sg):
        poly = unary_union(sg.geometry); nb["shalamar_m"] = f"{track.distance(poly) * np.cos(np.radians(31.585)):.0f}"
    json.dump(nb, open(PO / "numbers.json", "w"), indent=1); print(nb)


# ---------------------------------------------------------------- Military land
T71 = {"Dera Ismail Khan": 185000, "Muzaffargarh": 173000.7, "Dera Ghazi Khan": 153000.5, "Rajanpur": 133000.3, "Vehari": 170987,
       "Pakpattan": 193676, "Multan": 123793, "Khanewal": 143283, "Sahiwal": 173407, "Lahore": 273413, "Kasur": 387283, "Sheikhupura": 193863}
CANTT = {"Lahore": (12000, 74.39, 31.53), "Karachi": (12000, 67.08, 24.87), "Rawalpindi": (8000, 73.05, 33.59), "Peshawar": (4000, 71.55, 34.00),
         "Kamra": (3500, 72.40, 33.87), "Taxila": (2500, 72.82, 33.75), "Quetta": (2500, 67.00, 30.20)}
LOFF = {"Peshawar": (-60000, 90000, "right"), "Kamra": (-40000, 160000, "right"), "Taxila": (60000, 150000, "left"),
        "Rawalpindi": (60000, 60000, "left"), "Lahore": (40000, 120000, "left"), "Karachi": (40000, -60000, "left"), "Quetta": (40000, 0, "left")}
GPI = {"Bhakkar": 71.06, "Khushab": 72.35, "Sahiwal": 73.10}       # 45,267 acres leased 2023 (LHC record), districts named


def districts():
    d = gpd.read_file(DEV / "shared-geodata/data/pakistan/ocha_2018/pakistan_adm2_districts_ocha_2018.geojson")
    col = next(c for c in d.columns if c.lower() in ("adm2_en", "district", "name", "shapename"))
    d["n"] = d[col].str.replace(r"[\.\s]+", " ", regex=True).str.strip()
    fix = {"D I Khan": "Dera Ismail Khan", "D G Khan": "Dera Ghazi Khan", "Dera Ismail Khan": "Dera Ismail Khan"}
    d["n"] = d["n"].replace(fix)
    return d.to_crs(3857), d.to_crs("ESRI:102028")


def military():
    nb = {}
    d, da = districts(); d["km2"] = da.area.values / 1e6
    d["acres"] = d.n.map(T71); miss = [k for k in T71 if k not in set(d.n)]; print("unmatched districts", miss)
    d["pct"] = d.acres * ACRE / 1e6 / d.km2 * 100
    nb.update({"t71_total": "2,303,707", "t71_km2": f"{sum(T71.values()) * ACRE / 1e6:,.0f}",
               "lahore_pct": f"{d.loc[d.n == 'Lahore', 'pct'].iloc[0]:.0f}%", "kasur_pct": f"{d.loc[d.n == 'Kasur', 'pct'].iloc[0]:.0f}%",
               "mil_km2": f"{11.58e6 * ACRE / 1e6:,.0f}", "mil_acres": "11.58 million", "indiv_km2": f"{6.8e6 * ACRE / 1e6:,.0f}"})
    osm = gpd.read_file(DEV / "commons-city/data/pakistan/military_land.gpkg")
    a = osm[osm.is_area.astype(bool)].to_crs("ESRI:102028"); osm_km2 = unary_union(a.geometry.buffer(0)).area / 1e6
    nb["osm_km2"] = f"{osm_km2:,.0f}"; nb["osm_pct_of_book"] = f"{osm_km2 / (11.58e6 * ACRE / 1e6) * 100:.1f}%"
    pk = unary_union(d.geometry)
    # 1 national: Table 7.1 districts, cantonments, barrages, 2023 leases, Cholistan
    fig, ax = plt.subplots(figsize=(11, 10.5)); ax.axis("off")
    gpd.GeoSeries([pk]).plot(ax=ax, color="#e9e3d6", edgecolor=INK, lw=.6)
    d.plot(ax=ax, facecolor="none", edgecolor="#b9ae98", lw=.3)
    t = d[d.acres.notna()]; t.plot(ax=ax, column="acres", cmap="OrRd", vmin=100000, vmax=400000, edgecolor=INK, lw=.6, zorder=2)
    for _, r in t.iterrows():
        p = r.geometry.representative_point(); ax.text(p.x, p.y, f"{r.n}\n{r.acres/1000:.0f}k", fontsize=8.5, ha="center", va="center", path_effects=HALO, zorder=6)
    for n, (ac, lo, la) in CANTT.items():
        x, y = M.transform(lo, la); ax.scatter(x, y, s=ac / 25, color=INDIGO, alpha=.85, edgecolor="white", zorder=5)
        dx, dy, ha = LOFF.get(n, (30000, 0, "left"))
        ax.annotate(f"{n} Cantt {ac:,} acres", (x, y), (x + dx, y + dy), fontsize=9, ha=ha, va="center", path_effects=HALO, zorder=6,
                    arrowprops=dict(arrowstyle="-", color=INK, lw=.6) if dy else None)
    for n, lo, la in (("Guddu barrage", 69.71, 28.42), ("Kotri barrage", 68.32, 25.37)):
        x, y = M.transform(lo, la); ax.plot(x, y, "s", ms=9, color=MARIGOLD, mec=INK, zorder=5); ax.text(x + 25000, y - 30000, n, fontsize=9, path_effects=HALO, zorder=6)
    ch = M.transform(71.0, 28.6); ax.text(*ch, "CHOLISTAN\ncanal plan 2025", fontsize=9.5, color=MADDER, weight="bold", ha="center", path_effects=HALO, zorder=6)
    for n in GPI:
        r = d[d.n == n]
        if len(r):
            r.plot(ax=ax, facecolor="none", edgecolor=MADDER, lw=2.2, hatch="///", zorder=4)
    xb = pk.bounds; ax.set_xlim(xb[0] - 20000, xb[2] + 20000); ax.set_ylim(xb[1] - 20000, xb[3] + 20000)
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    h = [Patch(color="#f4a582", label="Land allotted to military personnel,\n1965-2003 (Siddiqa, Table 7.1)"),
         Line2D([], [], marker="o", ls="", ms=12, color=INDIGO, label="Cantonment area (Siddiqa p. 237)"),
         Line2D([], [], marker="s", ls="", ms=9, color=MARIGOLD, mec=INK, label="Barrages: a share of reclaimed land\nwent to the military"),
         Patch(facecolor="none", edgecolor=MADDER, hatch="///", label="2023 corporate farming leases:\nBhakkar, Khushab, Sahiwal")]
    ax.legend(handles=h, loc="lower right", fontsize=10.5, facecolor=PAPER, edgecolor="none")
    save(fig, PM / "fig_national.png")
    # 2 share bar
    fig, ax = plt.subplots(figsize=(10, 6.5))
    parts = [("Given to individual officers\nand soldiers (rural)", 6.8), ("Urban land, cantonments\nand other", 11.58 - 6.9),
             ("Operational farms", .07), ("Army Welfare Trust, Fauji\nand Bahria foundations", .035)]
    ax.barh([p[0] for p in parts][::-1], [p[1] for p in parts][::-1], color=[MARIGOLD, INDIGO, MADDER, MADDER][::-1], height=.6)
    for i, (n, v) in enumerate(parts[::-1]):
        ax.text(v + .1, i, f"{v:g} million acres" if v >= 1 else f"{v*1e6:,.0f} acres", va="center", fontsize=14)
    ax.set_xlim(0, 9); ax.spines[["top", "right"]].set_visible(False); ax.set_xlabel("million acres")
    ax.set_title("11.58 million acres controlled by the armed forces", loc="left", fontsize=16)
    fig.subplots_adjust(left=.36, right=.97, top=.9, bottom=.13); fig.savefig(PM / "fig_split.png", dpi=240); plt.close(fig)
    # 3 Okara and Renala on Sentinel-2 (10 m) with OSM military land
    okara(osm, nb)
    json.dump(nb, open(PM / "numbers.json", "w"), indent=1); print(nb)


def okara(osm, nb):
    import planetary_computer as pc, pystac_client
    from odc.stac import load
    b = [73.05, 30.55, 73.75, 31.00]
    cat = pystac_client.Client.open("https://planetarycomputer.microsoft.com/api/stac/v1", modifier=pc.sign_inplace)
    it = list(cat.search(collections=["sentinel-2-l2a"], bbox=b, datetime="2025-02-01/2025-03-31", query={"eo:cloud_cover": {"lt": 10}}).items())
    ds = load(it, bands=["B04", "B03", "B02", "SCL"], bbox=b, crs="EPSG:3857", resolution=10, chunks={}, groupby="solar_day")
    bad = ds.SCL.isin([0, 1, 3, 8, 9, 10, 11])
    rgb = np.dstack([(ds[c].where(~bad & (ds[c] > 0)).astype("float32") - 1000).median("time").compute().values for c in ("B04", "B03", "B02")])
    rgb = np.clip(rgb / 1800, 0, 1) ** .8
    t = ds.odc.geobox.affine; e = (t.c, t.c + rgb.shape[1] * t.a, t.f + rgb.shape[0] * t.e, t.f)
    fig, ax = plt.subplots(figsize=(10, 10)); ax.imshow(rgb, extent=e); ax.axis("off")
    cx_, cy_ = M.transform(73.38, 30.77); ax.set_xlim(cx_ - 18000, cx_ + 18000); ax.set_ylim(cy_ - 18000, cy_ + 18000)
    o = osm.to_crs(3857); o = o[o.is_area.astype(bool)].cx[cx_ - 18000:cx_ + 18000, cy_ - 18000:cy_ + 18000]
    o.plot(ax=ax, facecolor="none", edgecolor="#ff4040", lw=1.8, zorder=3)
    for _, r in o.nlargest(1, "km2").iterrows():
        p = r.geometry.representative_point(); ax.text(p.x, p.y, f"{r['name'] or 'military land'}\n{r.km2:.1f} km² mapped", fontsize=11, ha="center", path_effects=HALO, zorder=5)
    for n, lo, la in (("Okara", 73.446, 30.808), ("Renala Khurd", 73.598, 30.879)):
        x, y = M.transform(lo, la); ax.plot(x, y, "o", ms=8, mfc=PAPER, mec=INK, zorder=6); ax.text(x + 500, y + 400, n, fontsize=14, path_effects=HALO, zorder=6)
    ee = (cx_ - 18000, cx_ + 18000, cy_ - 18000, cy_ + 18000); scalebar(ax, ee)
    ax.text(ee[1] - 400, ee[2] + 400, f"Sentinel-2, Feb-Mar 2025, 10 m ({len(it)} scenes); red: military land in OpenStreetMap", ha="right", fontsize=9.5, color="white")
    save(fig, PM / "fig_okara.png")
    nb["okara_osm_km2"] = f"{o.km2.sum():.0f}"; nb["okara_book_km2"] = f"{16627 * ACRE / 1e6:.0f}"


if __name__ == "__main__":
    for j in sys.argv[1:] or ["military", "orange"]:
        {"military": military, "orange": orange}[j]()
