"""Figures and numbers for the azadi.asia subsidence post (posts/2026-12-subsidence): Karachi (commons-city
src/karachi/15-16, 20) and Lahore (south-asia-groundwater src/15-16), with the reliability checks applied to both.

    python build/post_subsidence_figures.py        (eo environment)
"""
import json
from pathlib import Path

import h5py
import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import rasterio
from matplotlib.colors import BoundaryNorm, ListedColormap

DEV = Path.home() / "dev"; KO = DEV / "commons-city/outputs/karachi"; LM = DEV / "south-asia-groundwater/data/lahore/insar/mintpy"
POST = DEV / "third-pole/web/brand/azadi/posts/2026-12-subsidence"; POST.mkdir(parents=True, exist_ok=True)
PAPER, INK, STONE, MADDER, INDIGO, MARIGOLD = "#f7f7f4", "#211d1a", "#6b6358", "#9a3b32", "#24324a", "#d39b3a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "figure.facecolor": PAPER, "savefig.facecolor": PAPER})
HALO = [pe.withStroke(linewidth=3, foreground="white")]


def karachi_sites(nb):
    a = pd.read_csv(KO / "insar_sites_notropo.csv").set_index("site"); b = pd.read_csv(KO / "insar_sites.csv").set_index("site")
    d = pd.DataFrame({"before": a.vel_reliable_mmyr, "after": b.vel_reliable_mmyr}).sort_values("after")
    fig, ax = plt.subplots(figsize=(10, 6.4)); y = np.arange(len(d))
    ax.barh(y + .2, d.before, height=.38, color="#c9b9a6", label="before atmospheric correction")
    ax.barh(y - .2, d.after, height=.38, color=MADDER, label="with ERA5 atmospheric correction")
    ax.set_yticks(y, d.index, fontsize=13); ax.axvline(0, color=INK, lw=.8)
    ax.set_xlabel("vertical ground motion, mm a year, 2023–2025 (negative = sinking)", fontsize=13)
    ax.spines[["top", "right"]].set_visible(False); ax.set_facecolor(PAPER); ax.legend(loc="lower right", frameon=False, fontsize=12)
    fig.tight_layout(); fig.savefig(POST / "fig_karachi_sites.png", dpi=240); plt.close(fig)
    for s, k in (("Mansehra Colony", "mansehra"), ("Landhi Sector 21", "landhi"), ("DHA Phase 8", "dha8"), ("Machar Colony", "machar"),
                 ("Qayyumabad", "qayyum"), ("Clifton", "clifton")):
        nb[f"k_{k}"] = f"{-d.loc[s, 'after']:.0f}"
    nb["k_shift_max"] = f"{(d.before - d.after).abs().max():.1f}"


def lahore(nb):
    with h5py.File(LM / "vel_vertical_mmyr.h5") as f:
        v = f[list(f.keys())[0]][:]
    with h5py.File(LM / "avgSpatialCoh.h5") as f:
        sc = f["coherence"][:]
    err = np.load(LM / "closure_errors.npy")
    with rasterio.open(LM / "vel_vertical_mmyr.tif") as r:
        b = r.bounds
    from scipy import ndimage
    ok = (err == 0) & (sc > .5) & np.isfinite(v)               # passes phase closure in all 30 triplets and spatial coherence
    lab, _ = ndimage.label(ok); city = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1   # the city's connected reliable area
    v = v - np.nanmedian(v[city])                              # relative to the city's typical ground (the farmland is too noisy)
    fig, ax = plt.subplots(figsize=(10, 8.4)); ext = (b.left, b.right, b.bottom, b.top)
    ax.imshow(np.where(np.isfinite(v) & ~ok, 1, np.nan), extent=ext, cmap=ListedColormap(["#c9c2b4"]), interpolation="nearest")
    lev = [-60, -30, -15, -5, 5, 15]; cm = ListedColormap(["#5a2116", "#9a3b32", "#cf7a4a", "#efe8d6", "#9fb6c4"]); nm = BoundaryNorm(lev, 5)
    ax.imshow(np.ma.masked_where(~ok, v), extent=ext, cmap=cm, norm=nm, interpolation="nearest")
    ax.set_aspect("equal"); ax.axis("off")
    cax = ax.inset_axes([.03, .05, .5, .03])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=nm, cmap=cm), cax=cax, orientation="horizontal", ticks=lev)
    cb.outline.set_visible(False); cb.ax.tick_params(labelsize=13)
    cax.set_title("mm a year vs the city's median ground, 2023–2024; grey = failed the checks", fontsize=12.5, loc="left", backgroundcolor=(1, 1, 1, .75))
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(POST / "fig_lahore.png", dpi=240); plt.close(fig)
    bowl = city & (v < -10)
    nb["l_ok_share"] = f"{ok.sum() / np.isfinite(v).sum() * 100:.0f}%"
    nb["l_bowl_km2"] = f"{bowl.sum() * .0064:.0f}"; nb["l_fast_km2"] = f"{(city & (v < -30)).sum() * .0064:.0f}"
    nb["l_bowl_median"] = f"{-np.nanmedian(v[bowl]):.0f}"; nb["l_bowl_p1"] = f"{-np.nanpercentile(v[bowl], 1):.0f}"


if __name__ == "__main__":
    nb = {}
    for f in (karachi_sites, lahore):
        f(nb); print("done", f.__name__, flush=True)
    for f in ("fig_insar_check.png", "fig_sinking.png"):
        import shutil; shutil.copy(DEV / "third-pole/web/brand/azadi/posts/2026-12-karachi" / f, POST / f)
    k = json.loads((DEV / "third-pole/web/brand/azadi/posts/2026-12-karachi/numbers.json").read_text())
    nb.update({x: k[x] for x in ("insar_reliable_pct", "sink_pop_gt10_k", "sink_km2_gt10") if x in k})
    (POST / "numbers.json").write_text(json.dumps(nb, indent=1), encoding="utf-8"); print(json.dumps(nb, indent=1))
