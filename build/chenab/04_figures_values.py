"""Figures and the LaTeX values file for the Chenab fact-check report and slides. Every number in the text comes from here."""
import json, pathlib, sys, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, geopandas as gpd
sys.path.insert(0, str(pathlib.Path.home() / "dev" / "research-helpers" / "src"))
from research_helpers.autotex import write_values
from scipy.stats import theilslopes, kendalltau
ROOT = pathlib.Path(__file__).resolve().parents[2]; D = ROOT / "data" / "chenab"; F = ROOT / "docs" / "chenab" / "figures"
R = json.loads((D / "results.json").read_text()); G = json.loads((D / "glaciers.json").read_text()); B = json.loads((D / "lake_b.json").read_text())
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 150})
INK, A1, A2, A3 = "#24324a", "#9a3b32", "#d39b3a", "#5b7f95"
V = {}
rows = np.array([[r[1], r[2] or 0, r[3] or 0, r[4] or 0] for r in G["rows"]], float); ids = [r[0] for r in G["rows"]]
TH = 0.01  # km2, about 11 Landsat pixels
def stats(mask, tag):
    m = rows[mask]; s = m.sum(0)
    det = m[:, 1] >= TH
    V[f"nGl{tag}"] = int(mask.sum()); V[f"nDet{tag}"] = int(det.sum())
    V[f"nGone{tag}"] = int((det & (m[:, 2] < TH)).sum()); V[f"nGoneNow{tag}"] = int((det & (m[:, 3] < TH)).sum())
    V[f"ice93{tag}"] = (s[1], 1); V[f"ice21{tag}"] = (s[2], 1); V[f"ice26{tag}"] = (s[3], 1)
    V[f"chg9321{tag}"] = (100 * (s[2] / s[1] - 1), 1); V[f"chg9326{tag}"] = (100 * (s[3] / s[1] - 1), 1)
    V[f"chg2126{tag}"] = (100 * (s[3] / s[2] - 1), 1)
    V[f"rate9321{tag}"] = (100 * (s[2] / s[1] - 1) / 28, 2); V[f"rate2126{tag}"] = (100 * (s[3] / s[2] - 1) / 5, 2)
    return s
allm = np.ones(len(ids), bool); bw = np.array([i in set(G["sub"]["Bhut"]) | set(G["sub"]["Warwan"]) for i in ids])
sA = stats(allm, "All"); sB = stats(bw, "BW"); V["glimsArea"] = (R["glims_area"], 0)
V["basinArea"] = (R["area_basin"], 0); V["areaBhut"] = (R["area_Bhut"], 0); V["areaWarwan"] = (R["area_Warwan"], 0)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
x = np.arange(3); ax.bar(x - 0.2, sA[1:], 0.4, color=INK, label="Chenab basin"); ax.bar(x + 0.2, sB[1:], 0.4, color=A2, label="Bhut + Warwan")
ax.set_xticks(x, ["c. 1993\n(1992-94)", "c. 2021\n(2020-22)", "2025-26"]); ax.set_ylabel("Clean ice mapped, km$^2$"); ax.legend(frameon=False)
ax.set_title("Clean glacier ice, late summer (Landsat red/SWIR1 > 2)", loc="left", fontsize=10); fig.tight_layout(); fig.savefig(F / "glacier_ice.png"); plt.close()
# lakes: points from 02, river reaches (compactness < 0.25) removed, assigned to sub-basins
from shapely.geometry import Point
subs = {k: gpd.read_file(D / f"sub_{k}.geojson").geometry.iloc[0] for k in ("Bhut", "Warwan")}
L = {}
for f in sorted(D.glob("lakepts_*.json")):
    y = f.stem.split("_")[1]; p = [q for q in json.loads(f.read_text()) if q[3] >= 0.25]
    g = gpd.GeoDataFrame({"a": [q[2] for q in p]}, geometry=[Point(q[0], q[1]) for q in p], crs=4326)
    l = {"n": len(g), "area": g["a"].sum(), "n05": int((g["a"] >= 0.05).sum()), "a05": g.loc[g["a"] >= 0.05, "a"].sum(), "gdf": g}
    for k, sg in subs.items(): s_ = g[g.within(sg)]; l[f"n_{k}"] = len(s_); l[f"a_{k}"] = s_["a"].sum()
    L[y] = l
ys = sorted(int(y) for y in L)
for y in ys:
    l = L[str(y)]; V[f"lakeN{y}"] = l["n"]; V[f"lakeA{y}"] = (l["area"], 2); V[f"lakeNbig{y}"] = l["n05"]; V[f"lakeAbig{y}"] = (l["a05"], 2)
    for k in ("Bhut", "Warwan"): V[f"lakeN{k}{y}"] = l[f"n_{k}"]; V[f"lakeA{k}{y}"] = (l[f"a_{k}"], 2)
V["lakeAchg9022"] = (100 * (L["2022"]["area"] / L["1990"]["area"] - 1), 0); V["lakeAchg9026"] = (100 * (L["2026"]["area"] / L["1990"]["area"] - 1), 0)
V["lakeAbigchg9022"] = (100 * (L["2022"]["a05"] / L["1990"]["a05"] - 1), 0); V["lakeAbigchg2226"] = (100 * (L["2026"]["a05"] / L["2022"]["a05"] - 1), 0)
fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.2))
ax[0].plot(ys, [L[str(y)]["area"] for y in ys], "o-", color=INK, label="all, >0.01 km$^2$"); ax[0].plot(ys, [L[str(y)]["a05"] for y in ys], "s-", color=A1, label=">0.05 km$^2$")
ax[0].set_ylabel("Lake area, km$^2$"); ax[0].legend(frameon=False, fontsize=8); ax[0].set_title("Chenab basin", loc="left", fontsize=10)
for k, c in (("Bhut", A2), ("Warwan", A3)): ax[1].plot(ys, [L[str(y)][f"a_{k}"] for y in ys], "o-", color=c, label=k)
ax[1].set_title("Sub-basins", loc="left", fontsize=10); ax[1].legend(frameon=False, fontsize=8)
fig.tight_layout(); fig.savefig(F / "lakes_trend.png"); plt.close()
# Lake-B
s = B["series"]; yb = sorted(int(y) for y in s)
lb = {y: s[str(y)].get("s2") or s[str(y)]["landsat"] for y in yb}
for y in (1999, 2000, 2005, 2016, 2021, 2024, 2025, 2026):
    if y in lb: V[f"lakeB{y}"] = (lb[y], 3)
V["lakeBfirst"] = yb[0]; V["lakeBlon"] = (B["centroid"][0], 2); V["lakeBlat"] = (B["centroid"][1], 2)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.plot(yb, [s[str(y)]["landsat"] for y in yb], "o-", color=INK, label="Landsat 30 m")
y2 = [y for y in yb if s[str(y)].get("s2") is not None]; ax.plot(y2, [s[str(y)]["s2"] for y in y2], "s-", color=A1, label="Sentinel-2 10 m")
ax.scatter([1999, 2024], [0.07, 0.306], marker="x", color=A2, s=60, zorder=5, label="Sattar et al. 2026")
ax.set_ylabel("Area, km$^2$"); ax.legend(frameon=False, fontsize=8); ax.set_title("Lake-B candidate, Warwan sub-basin, Aug-Oct", loc="left", fontsize=10)
fig.tight_layout(); fig.savefig(F / "lake_b.png"); plt.close()
# snow
sn = {int(k): v for k, v in R["snow"].items() if v is not None}; yy = np.array(sorted(sn)); vv = np.array([100 * sn[y] for y in yy])
sl = theilslopes(vv, yy); tau, p = kendalltau(yy, vv)
V["snowSlope"] = (sl[0] * 10, 2); V["snowP"] = (p, 2); V["snowMean"] = (vv.mean(), 1); V["snowFirst"] = int(yy[0]); V["snowLast"] = int(yy[-1])
m21 = yy <= 2021; t21 = theilslopes(vv[m21], yy[m21]); V["snowSlopeTwentyOne"] = (t21[0] * 10, 2)
fig, ax = plt.subplots(figsize=(6.4, 3.0)); ax.plot(yy, vv, "o-", color=A3)
ax.plot(yy, sl[1] + sl[0] * yy, "--", color=INK, label=f"Sen slope {sl[0]*10:+.2f} pts/decade (p={p:.2f})")
ax.set_ylabel("Mean snow-covered share, %"); ax.set_xlabel("Hydrological year (Oct-Sep)"); ax.legend(frameon=False, fontsize=8)
fig.tight_layout(); fig.savefig(F / "snow.png"); plt.close()
# map
basin = gpd.read_file(D / "basin.geojson"); fig, ax = plt.subplots(figsize=(6.4, 5.2))
basin.boundary.plot(ax=ax, color=INK, lw=1)
for k, c in (("Bhut", A2), ("Warwan", A3)): gpd.read_file(D / f"sub_{k}.geojson").plot(ax=ax, color=c, alpha=0.25)
l26 = L["2026"]["gdf"]; l26.plot(ax=ax, markersize=l26["a"] * 300 + 2, color="#1f6fb2", alpha=0.7)
ax.plot(*B["centroid"], marker="*", color=A1, ms=14); ax.annotate("Lake-B (candidate)", B["centroid"], xytext=(8, 8), textcoords="offset points", fontsize=8, color=A1)
for k, xy in (("Bhut", (76.25, 33.45)), ("Warwan", (75.6, 33.9))): ax.text(*xy, k, fontsize=9)
ax.set_title("Chenab basin above Akhnoor: glacial lakes mapped in autumn 2026", loc="left", fontsize=10); ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude")
fig.tight_layout(); fig.savefig(F / "map.png"); plt.close()
write_values(ROOT / "docs" / "chenab" / "values.tex", V); (ROOT / "docs" / "chenab" / "values.json").write_text(json.dumps(V, indent=0))
print(json.dumps(V)[:3000])
# azadi.asia carousel: figures and numbers.json ({{key}} placeholders in slides.tex)
import shutil
POST = ROOT / "web" / "brand" / "azadi" / "posts" / "2026-12-chenab"; POST.mkdir(parents=True, exist_ok=True)
for n in ("map", "glacier_ice", "lakes_trend", "lake_b", "snow"): shutil.copy(F / f"{n}.png", POST / f"fig_{n}.png")
def s(v):
    if isinstance(v, tuple): return f"{v[0]:,.{v[1]}f}"
    return f"{v:,}" if isinstance(v, int) else str(v)
(POST / "numbers.json").write_text(json.dumps({k: s(v) for k, v in V.items()}, indent=1), encoding="utf-8")
