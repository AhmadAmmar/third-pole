"""Who guards the mountains and who studies them: military land use against research and conservation sites, Third
Pole. For posts/2026-12-thirdpole-ecology.

    python build/post_science_military.py      (eo environment)

Data: Overture Maps release 2026-11-18 (shared-geodata/data/third_pole/overture): land_use subtype military (from
OpenStreetMap) and places whose category is a research institute, laboratory, observatory or environmental
organisation (universities left out: they crowd the plains). Both are what volunteers and companies have mapped, not
complete registers; counts compare like with like inside the high-mountain Third Pole outline.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import contextily as cx
import duckdb
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely import wkb

DEV = Path.home() / "dev"; O = DEV / "shared-geodata/data/third_pole/overture"
P = DEV / "third-pole/web/brand/azadi/posts/2026-12-thirdpole-ecology"
PAPER, INK, MADDER, GREEN = "#f2ead9", "#211d1a", "#9a3b32", "#2e7d4f"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
SCI = ("educational_research_institute", "environmental_conservation_organization", "environmental_or_ecological_service",
       "observatory", "weather_station", "scientific_research")      # laboratories left out: mostly medical test labs


def read(q):
    con = duckdb.connect(); con.execute("LOAD spatial")
    df = con.sql(q).df()
    return gpd.GeoDataFrame(df.drop(columns="g"), geometry=[wkb.loads(bytes(x)) for x in df.g], crs=4326)


def main():
    dom = gpd.read_file(DEV / "shared-geodata/data/third_pole/domain_variants/third_pole_domain_balanced.geojson").to_crs(4326)
    mil = read(f"SELECT name, ST_AsWKB(geometry) g FROM '{O / 'military_landuse.parquet'}'")
    sci = read(f"SELECT name, cat, ST_AsWKB(geometry) g FROM '{O / 'science_places.parquet'}' WHERE cat IN {SCI} OR regexp_matches(lower(name), 'icimod|observatory|research station|research centre|research center')")
    u = dom.union_all(); mi = mil[mil.within(u)]; si = sci[sci.within(u)]
    nb = {"mil_tp": f"{len(mi):,}", "sci_tp": f"{len(si):,}", "ratio": f"{len(mi) / max(len(si), 1):.0f}"}
    hull = gpd.read_file(DEV / "shared-geodata/data/third_pole/domain_variants/third_pole_domain_balanced_convex_hull.geojson").to_crs(3857)
    fig, ax = plt.subplots(figsize=(7.2, 4.6)); ax.axis("off")
    b = hull.total_bounds; ax.set_xlim(b[0], b[2]); ax.set_ylim(b[1], b[3])
    cx.add_basemap(ax, source=cx.providers.Esri.WorldShadedRelief, zoom=5, attribution=False)
    dom.to_crs(3857).boundary.plot(ax=ax, color=INK, lw=.8, ls="--", zorder=3)
    m3, s3 = mil.to_crs(3857), sci.to_crs(3857)
    ax.scatter(m3.geometry.x, m3.geometry.y, s=4, color=MADDER, alpha=.6, zorder=4, label=f"Military land ({len(mi):,} inside the dashed line)")
    ax.scatter(s3.geometry.x, s3.geometry.y, s=14, marker="^", color=GREEN, edgecolor="white", lw=.3, zorder=5, label=f"Research or conservation site ({len(si):,})")
    ax.legend(loc="lower left", fontsize=11.5, facecolor=PAPER, edgecolor="none", markerscale=2.5)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(P / "fig_science_military.png", dpi=300); plt.close(fig)
    num = json.load(open(P / "numbers.json")); num.update(nb); json.dump(num, open(P / "numbers.json", "w"), indent=1); print(nb)
    print(si.name.dropna().head(40).tolist())


if __name__ == "__main__":
    main()
