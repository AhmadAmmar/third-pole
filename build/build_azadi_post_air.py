"""azadi.asia post 1 (air): 'Smog has no border'. A 9-slide carousel in the v3 kit, every number from our own analyses.

    python build/build_azadi_post_air.py      (eo environment)

Data and where each number comes from
  fire pixels, burning dates, November shares  south-asia-smog/outputs/paddy_law_fire_timing.csv, paddy_law_stats.csv
                                               (MODIS Terra + Aqua active fires, 15 Sep-15 Dec, 2003-2025; step 60-61)
  haze map, 1 November 2025                    south-asia-smog/figures/fig_episode_peak_2025.png (MODIS MAIAC AOD + fires)
  groundwater, both Punjabs                    south-asia-groundwater/outputs/units_monthly.csv (GRACE ensemble)
Writes web/brand/azadi/posts/2026-11-air/ (SVG + PNG per slide, caption.txt).
"""
import base64
import io
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import build_azadi_social_v3 as k  # noqa: E402

DEV = Path.home() / "dev"
OUT = Path(__file__).resolve().parents[1] / "web/brand/azadi/posts/2026-11-air"; OUT.mkdir(parents=True, exist_ok=True)
SMOG, GW = DEV / "south-asia-smog/outputs", DEV / "south-asia-groundwater/outputs"
IN, PK = "India: Punjab + Haryana", "Pakistan: Punjab"
OF = 9
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "axes.edgecolor": k.STONE, "axes.labelcolor": k.INK,
                     "xtick.color": k.INK, "ytick.color": k.INK, "axes.spines.top": False, "axes.spines.right": False})


def png64(fig_or_img):
    b = io.BytesIO()
    if isinstance(fig_or_img, Image.Image):
        fig_or_img.save(b, "PNG")
    else:
        fig_or_img.savefig(b, format="png", dpi=150, facecolor=k.PAPER); plt.close(fig_or_img)
    return base64.b64encode(b.getvalue()).decode()


def figure_slide(kicker, title, img64, caption, source, n, theme="paper", w=1080, h=1350, img_h=560):
    bg, fg, ac, mu = k.frame(theme)
    a, y = k.lines(80, 250, title, 26, 60, k.SERIF, fg, 1.06, 600)
    im = f'<image x="80" y="{y + 10:.0f}" width="{w - 160}" height="{img_h}" href="data:image/png;base64,{img64}" preserveAspectRatio="xMidYMid meet"/>'
    c, y2 = k.lines(80, y + img_h + 70, caption, 50, 30, k.SANS, fg, 1.38, op=0.92)
    s = f'<text x="80" y="{h - 160}" font-family="{k.SANS}" font-size="22" fill="{mu}">{k.esc(source)}</text>'
    return k.svg((w, h), k.chrome(w, h, theme, kicker, n, OF) + a + im + c + s, bg, "azadi.asia figure slide")


def map_image():
    im = Image.open(DEV / "south-asia-smog/figures/fig_episode_peak_2025.png").convert("RGB")
    W, H = im.size
    return im.crop((int(W * 0.0), int(H * 0.25), int(W * 0.47), int(H * 0.98)))   # left panel: AOD + fires, with its colour bar


def chart_fires(t):
    w = t.pivot(index="year", columns="region", values="fires")
    fig, ax = plt.subplots(figsize=(9.2, 5.2))
    ax.plot(w.index, w[IN] / 1000, "-o", color=k.MADDER, lw=2.4, ms=5, label="India: Punjab + Haryana")
    ax.plot(w.index, w[PK] / 1000, "-o", color=k.INDIGO, lw=2.4, ms=5, label="Pakistan: Punjab")
    ax.set_ylabel("fire pixels per season (thousands)"); ax.legend(frameon=False, loc="upper left")
    ax.set_ylim(0, None); fig.tight_layout()
    return png64(fig)


def chart_groundwater():
    g = pd.read_csv(GW / "units_monthly.csv"); g = g[g.stores != "CLSM"]; g["year"] = g.month.str[:4].astype(int)
    fig, ax = plt.subplots(figsize=(9.2, 5.2))
    for unit, c, lab in (("Indian Punjab, Haryana, Delhi", k.MADDER, "India: Punjab, Haryana, Delhi"), ("Pakistan Punjab", k.INDIGO, "Pakistan: Punjab")):
        a = g[g.unit == unit].groupby("year").gwsa_cm.mean()
        ax.plot(a.index, a.values, "-o", color=c, lw=2.4, ms=5, label=lab)
    ax.axvspan(2017.5, 2018.5, color="#dcd3c0", lw=0); ax.text(2017.6, 12, "no\nsatellite", fontsize=11, color=k.STONE)
    ax.axhline(0, color=k.STONE, lw=.8); ax.set_ylabel("groundwater stored (cm of water)"); ax.legend(frameon=False, loc="lower left")
    fig.tight_layout()
    return png64(fig)


def main():
    t = pd.read_csv(SMOG / "paddy_law_fire_timing.csv"); s = pd.read_csv(SMOG / "paddy_law_stats.csv").set_index("series")
    f = t.pivot(index="year", columns="region", values="fires")
    nov_pre, nov_post = s.loc[IN, "nov_share_2003_2008"], s.loc[IN, "nov_share_2010_2025"]
    drop = 1 - f.loc[2025, IN] / f.loc[2021, IN]
    pk_early, pk_late = f.loc[2003:2009, PK].mean(), f.loc[2023:2025, PK].mean()
    slides = [
        k.cover("Air · one airshed", "Smog has no border",
                "Every November the same haze covers Lahore and Delhi. What satellites show about where it comes from, why it moved into November, and why it is also a story about water.", of=OF),
        figure_slide("Air · 1 November 2025", "One haze, two Punjabs", png64(map_image()),
                     "Haze (aerosol optical depth) and fire detections on 1 November 2025. Fires burn on both sides of the border; "
                     "the haze fills the plain from Lahore past Delhi to Lucknow, held in by the Himalaya to the north.",
                     "MODIS MAIAC aerosol and MODIS fire detections; south-asia-smog analysis", 2, img_h=600),
        k.context("Air · why November", "The plain is a closed room in winter",
                  "In November the nights cool, the air near the ground stops mixing upward and the wind drops. Smoke and exhaust stay "
                  "within a few hundred metres of the ground. The Himalaya closes the plain to the north. Traffic, industry, brick "
                  "kilns, coal power and household fuel pollute this air all year; crop fires add a pulse in October and November, "
                  "the weeks when the room is most closed.", n=3, of=OF),
        figure_slide("Air · fires on both sides", "Fewer fires in India, more in Pakistan", chart_fires(t),
                     f"Detections fell {drop:.0%} in India's Punjab and Haryana from 2021 to 2025, and doubled in Pakistan's Punjab since the 2000s "
                     f"({pk_early:,.0f} to {pk_late:,.0f} a season). Fewer detections is not less burning: small fires and fires lit after the satellites pass are missed.",
                     "MODIS Terra and Aqua active fires, 15 Sep-15 Dec; azadi.asia analysis", 4, img_h=470),
        k.big_number("Air · timing", f"{nov_post:.0%}", "of India's Punjab fires now burn in November",
                     f"In 2003-08 it was {nov_pre:.0%}. The median burning date moved from 24 October to 3 November, into the stillest weeks of the year.",
                     "MODIS active fires, Punjab and Haryana, 2003-2025", n=5, of=OF),
        k.context("Water · the hidden cause", "A water law moved the smoke",
                  "Rice is a monsoon crop. Punjab grows it in a semi-arid climate, on tubewells, because the state buys it at a guaranteed "
                  "price, a legacy of the Green Revolution. The water table fell so fast that Punjab and Haryana banned transplanting "
                  "rice before mid-June (2008-09). Planting later means harvesting later, with less time before wheat is sown, so the "
                  "straw is burnt later, in November. Burning was already drifting later before the law; the law fixed it there.", n=6, of=OF),
        figure_slide("Water · groundwater", "The water is still falling", chart_groundwater(),
                     "Groundwater stored under India's Punjab, Haryana and Delhi has fallen about 3.4 cm of water a year since 2002, the "
                     "fastest of the 20 regions we measured; Pakistan's Punjab is falling too. The same farming on the same aquifer, across the border.",
                     "GRACE and GRACE-FO satellites, ensemble of solutions; azadi.asia analysis", 7, img_h=500),
        k.demands("What would change it", "One airshed, one plan",
                  ["Monitor and share air data across the border, as one airshed, in public and in real time.",
                   "Pay for straw to be used, not burnt: machines, collection and markets, instead of fines on farmers.",
                   "Guarantee farmers' incomes for crops that need less water, so rice is not the only safe choice.",
                   "Control traffic, industry, brick kilns and coal plants all year: they are the base the fires sit on.",
                   "Count fires honestly, by night and small ones too."], n=8, of=OF),
        k.sources("Air · sources", [
            "Fires: NASA MODIS Terra and Aqua active fires (MOD14A1, MYD14A1, collection 6.1).",
            "Haze: NASA MODIS MAIAC aerosol optical depth (MCD19A2).",
            "Groundwater: NASA/JPL, CSR and GFZ GRACE and GRACE-FO, with ERA5-Land and GLDAS soil moisture removed.",
            "Law: Punjab Preservation of Subsoil Water Act, 2009; Haryana Preservation of Subsoil Water Act, 2009.",
            "Background: Balwinder-Singh et al. (2019), Nature Sustainability 2, 580-583, on the trade-off between groundwater and crop fires.",
            "Methods and code: github.com/AhmadAmmar/south-asia-smog and south-asia-groundwater."], n=9, of=OF),
    ]
    for i, svg in enumerate(slides, 1):
        p = OUT / f"{i:02d}.svg"; p.write_text(svg, encoding="utf-8"); k.render(p, p.with_suffix(".png"), 1080, 1350)
    (OUT / "caption.txt").write_text(CAPTION.format(drop=drop, nov_pre=nov_pre, nov_post=nov_post), encoding="utf-8")
    print("wrote", OUT)


CAPTION = """Smog has no border.

Every November one haze covers Lahore and Delhi. Satellites show fires on both sides of the border, and a plain that
traps smoke under cool, still air. In India's Punjab and Haryana, {nov_post:.0%} of crop fires now burn in November
({nov_pre:.0%} in 2003-08), partly because a 2009 law to save groundwater pushed the rice crop later. Detected fires there
fell {drop:.0%} since 2021; in Pakistan's Punjab they have doubled since the 2000s.

All numbers come from open satellite data and our own analysis; sources on the last slide, methods and code linked in bio.
"""

if __name__ == "__main__":
    main()
