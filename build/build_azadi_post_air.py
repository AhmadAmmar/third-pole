"""azadi.asia post 1 (air): 'Smog has no border'. Nine slides in the v3 kit, every number from our own analyses.

    python build/build_azadi_post_air.py      (eo environment)

Writing rules for these slides: full, self-contained sentences in paragraphs; no lists or fragments; plain scientific
language that names places, mechanisms, units and uncertainties; every figure is explained (what is plotted, in what
unit, how to read it, what it cannot show). The text block on each slide is fitted to the space left by the title and
figure: the largest type size (42 down to 25 px, readable on a phone) at which the paragraphs fill the slide without overflowing it.

Data and where each number comes from
  fire pixels, burning dates, November shares  south-asia-smog/outputs/paddy_law_fire_timing.csv, paddy_law_stats.csv
                                               (MODIS Terra + Aqua active fires, 15 Sep-15 Dec, 2003-2025; steps 60-61)
  haze map, 1 November 2025                    south-asia-smog/figures/fig_episode_peak_2025.png (MODIS MAIAC AOD + fires)
  groundwater, both Punjabs                    south-asia-groundwater/outputs/units_monthly.csv, units_trends.csv (GRACE)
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
W, H, X0, X1, BOTTOM = 1080, 1350, 80, 1000, 1350 - 175          # text frame: 920 px wide, ends above the footer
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


def chars_per_line(size):
    """Characters of Source Sans 3 that fit the 920 px frame at a given size (average glyph ~0.43 em, measured on the slides, with a small margin)."""
    return int((X1 - X0) / (0.43 * size))


def text_block(y0, paragraphs, fg, bottom=BOTTOM, sizes=tuple(range(42, 24, -1)), lh=1.42, gap=0.55, op=0.95):
    """Paragraphs set at the largest size that fits between y0 and bottom; returns svg."""
    for size in sizes:
        n = chars_per_line(size); y = y0 + size; out = []
        for p in paragraphs:
            for line in k.wrap(p, n):
                out.append(f'<text x="{X0}" y="{y:.0f}" font-family="{k.SANS}" font-size="{size}" fill="{fg}" opacity="{op}">{k.esc(line)}</text>')
                y += size * lh
            y += size * gap
        if y - size * gap <= bottom:
            return "".join(out)
    raise ValueError(f"text does not fit even at {sizes[-1]} px ({y - size * gap - bottom:.0f} px too long): {paragraphs[0][:60]}")


def title_block(title, fg, y=250, size=62):
    a, y2 = k.lines(X0, y, title, 27, size, k.SERIF, fg, 1.06, 600)
    return a, y2


def prose_slide(kicker, title, paragraphs, n, theme="paper"):
    bg, fg, ac, mu = k.frame(theme)
    a, y = title_block(title, fg)
    rule = f'<rect x="{X0}" y="{y - 18:.0f}" width="96" height="6" fill="{ac}"/>'
    return k.svg((W, H), k.chrome(W, H, theme, kicker, n, OF) + a + rule + text_block(y + 40, paragraphs, fg), bg, "azadi.asia slide")


def figure_slide(kicker, title, img64, paragraphs, source, n, img_h, theme="paper"):
    bg, fg, ac, mu = k.frame(theme)
    a, y = title_block(title, fg, size=56)
    im = f'<image x="{X0 - 20}" y="{y - 20:.0f}" width="{X1 - X0 + 40}" height="{img_h}" href="data:image/png;base64,{img64}" preserveAspectRatio="xMidYMid meet"/>'
    src, ys = k.lines(X0, y + img_h - 2, source, 92, 20, k.SANS, mu, 1.25)
    return k.svg((W, H), k.chrome(W, H, theme, kicker, n, OF) + a + im + src + text_block(ys + 18, paragraphs, fg), bg, "azadi.asia figure")


def cover(title, paragraphs):
    bg, fg, ac, mu = k.frame("paper")
    a, y = k.lines(X0, 330, title, 17, 112, k.SERIF, fg, 1.02, 600)
    sig = f'<g transform="translate({W-430},{H-560}) scale({520/512:.3f})" opacity="0.10">{k.v.mark_southasia(512, land_col=fg, sea=bg, contours=bg, ink=bg, ring=False)}</g>'
    rule = f'<rect x="{X0}" y="{y + 6:.0f}" width="96" height="6" fill="{ac}"/>'
    swipe = f'<text x="{X1}" y="{H - 145}" text-anchor="end" font-family="{k.SANS}" font-size="26" fill="{ac}">swipe  →</text>'
    return k.svg((W, H), sig + k.chrome(W, H, "paper", "Air · one airshed", 1, OF) + a + rule + text_block(y + 70, paragraphs, fg, bottom=H - 200) + swipe, bg, "azadi.asia cover")


def number_slide(kicker, number, unit, paragraphs, source, n):
    bg, fg, ac, mu = k.frame("indigo")
    big = (f'<text x="72" y="520" font-family="{k.SERIF}" font-weight="600" font-size="280" fill="{ac}">{k.esc(number)}</text>'
           + k.lines(84, 590, unit, 40, 40, k.SANS, fg, 1.2, 600)[0])
    src = f'<text x="{X0}" y="{BOTTOM + 10}" font-family="{k.SANS}" font-size="20" fill="{mu}">{k.esc(source)}</text>'
    return k.svg((W, H), k.chrome(W, H, "indigo", kicker, n, OF) + big + text_block(720, paragraphs, fg, bottom=BOTTOM - 30) + src, bg, "azadi.asia number")


def map_image():
    im = Image.open(DEV / "south-asia-smog/figures/fig_episode_peak_2025.png").convert("RGB")
    w, h = im.size
    return im.crop((0, int(h * 0.25), int(w * 0.47), int(h * 0.98)))


def chart_fires(t):
    w = t.pivot(index="year", columns="region", values="fires")
    fig, ax = plt.subplots(figsize=(10, 4.6))
    ax.plot(w.index, w[IN] / 1000, "-o", color=k.MADDER, lw=2.4, ms=5, label="India: Punjab and Haryana")
    ax.plot(w.index, w[PK] / 1000, "-o", color=k.INDIGO, lw=2.4, ms=5, label="Pakistan: Punjab")
    ax.set_ylabel("fire pixels per season (thousands)"); ax.legend(frameon=False, loc="upper left"); ax.set_ylim(0, None)
    fig.tight_layout(); return png64(fig)


def chart_groundwater():
    g = pd.read_csv(GW / "units_monthly.csv"); g = g[g.stores != "CLSM"]; g["year"] = g.month.str[:4].astype(int)
    fig, ax = plt.subplots(figsize=(10, 4.6))
    for unit, c, lab in (("Indian Punjab, Haryana, Delhi", k.MADDER, "India: Punjab, Haryana and Delhi"), ("Pakistan Punjab", k.INDIGO, "Pakistan: Punjab")):
        a = g[g.unit == unit].groupby("year").gwsa_cm.mean()
        ax.plot(a.index, a.values, "-o", color=c, lw=2.4, ms=5, label=lab)
    ax.axvspan(2017.5, 2018.5, color="#dcd3c0", lw=0); ax.text(2017.6, 12, "gap between\nmissions", fontsize=11, color=k.STONE)
    ax.axhline(0, color=k.STONE, lw=.8); ax.set_ylabel("groundwater stored, cm of water\n(difference from 2004-09 average)")
    ax.legend(frameon=False, loc="lower left"); fig.tight_layout(); return png64(fig)


def main():
    t = pd.read_csv(SMOG / "paddy_law_fire_timing.csv"); s = pd.read_csv(SMOG / "paddy_law_stats.csv").set_index("series")
    f = t.pivot(index="year", columns="region", values="fires")
    u = pd.read_csv(GW / "units_trends.csv"); u = u[u.period.str.startswith("whole")].set_index("unit")
    gw_in, gw_pk = u.loc["Indian Punjab, Haryana, Delhi", "trend_cm_yr"], u.loc["Pakistan Punjab", "trend_cm_yr"]
    nov_pre, nov_post = s.loc[IN, "nov_share_2003_2008"], s.loc[IN, "nov_share_2010_2025"]
    pk_nov = s.loc[PK, "nov_share_2010_2025"]
    drop = 1 - f.loc[2025, IN] / f.loc[2021, IN]
    pk_early, pk_late = f.loc[2003:2009, PK].mean(), f.loc[2023:2025, PK].mean()
    slides = [
        cover("Smog has no border", [
            "Every winter the same brown haze settles over Lahore, Amritsar, Delhi and the cities of the Ganges plain. It is usually "
            "reported city by city, as if each capital produced its own air, and each government tends to point at the other side "
            "of the border.",
            "Satellites see it differently. This series uses open satellite records of haze, crop fires and groundwater to show that "
            "the plain shares one body of air, why the worst smoke has moved into November, and how a law written to protect "
            "groundwater in Indian Punjab helped to move it there."]),
        figure_slide("Air · 1 November 2025", "One haze over two Punjabs", png64(map_image()), [
            "The colours show aerosol optical depth, a measure of how much the particles in the air dim sunlight passing down "
            "through the whole atmosphere: values near 0 mean clear air, and values above 1 mean air thick enough to hide the sun. "
            "Red dots are fires detected by NASA's MODIS instruments on the same day, and white patches are places where cloud or "
            "bright ground prevented a reading.",
            "On this day the haze covered the plain from west of Lahore to beyond Lucknow, about a thousand kilometres, and fires "
            "burned on both sides of the border. The thickest haze sat over Indian Punjab, Haryana and Delhi, pressed against the "
            "Himalaya, which closes the plain to the north."],
            "MODIS MAIAC aerosol optical depth at 550 nm and MODIS active fires, 1 November 2025", 2, img_h=430),
        prose_slide("Air · why November", "Why the plain traps smoke in winter", [
            "Air near the ground usually rises as the sun warms it, carrying pollution upward and diluting it. On clear November "
            "nights the ground cools quickly and the air in contact with it becomes colder than the air above. This temperature "
            "inversion acts as a lid: the layer in which pollution can mix shrinks from two or three kilometres in summer to a few "
            "hundred metres, and winds over the plain are weak. The same emissions therefore produce far higher concentrations.",
            "The sources are both constant and seasonal. Vehicles, industry, coal-fired power stations, brick kilns and household "
            "cooking and heating fuel emit throughout the year and form the base of the pollution. Burning of rice straw adds a "
            "large pulse in late October and November, and fireworks add a short spike around Diwali. Weather decides how much of "
            "all of this stays near the ground, which is why the timing of the crop fires matters as much as their number."], 3),
        figure_slide("Air · fires on both sides", "Fire detections, 2003 to 2025", chart_fires(t), [
            "Each point counts the one-kilometre pixels in which the two MODIS satellites detected a fire between 15 September and "
            "15 December. It is not a count of fields or of straw burnt, but the same instruments were used throughout, so years "
            "and places can be compared fairly.",
            f"Detections in India's Punjab and Haryana stayed between about 20,000 and 35,000 a season until 2021, then fell by "
            f"{drop:.0%} by 2025. In Pakistan's Punjab they roughly doubled, from about {pk_early:,.0f} a season in 2003 to 2009 to "
            f"about {pk_late:,.0f} in 2023 to 2025. Part of India's fall may be real; part may be smaller fires, or fires lit after "
            "the satellites pass in the afternoon, which these instruments miss."],
            "MODIS Terra and Aqua active fires (MOD14A1, MYD14A1, collection 6.1); azadi.asia analysis", 4, img_h=380),
        number_slide("Air · timing", f"{nov_post:.0%}", "of the season's fires in India's Punjab and Haryana now burn in November", [
            f"Between 2003 and 2008, {nov_pre:.0%} of the fires detected in India's Punjab and Haryana each season burned in November. "
            f"Since 2010 the average has been {nov_post:.0%}. The date by which half of a season's fires had burned moved from about "
            "24 October to about 3 November, from weeks when the air still mixes to weeks when inversions are frequent.",
            f"Pakistan's Punjab has always burned later, with {pk_nov:.0%} of its fires in November since 2010, so the two harvests now "
            "overlap in time as well as in space. Smoke from both arrives in the same shallow layer of air."],
            "MODIS active fires, 15 September to 15 December, 2003-2025; azadi.asia analysis", 5),
        prose_slide("Water · the hidden cause", "How a groundwater law moved the smoke", [
            "Rice needs standing water, and in Indian Punjab, where annual rainfall is low, most of that water is pumped from "
            "aquifers by electric tubewells. Farmers grow rice there because the government buys it at a guaranteed minimum price, "
            "a system built during the Green Revolution of the 1960s and 1970s. Electricity for pumping has been free or cheap for "
            "farmers for decades, and the water table has fallen across most of the state.",
            "To slow that fall, Punjab and Haryana passed laws in 2008 and 2009 that forbid transplanting rice before mid-June, so "
            "that more of the crop's water comes from monsoon rain. Planting later means harvesting later, in late October and "
            "November, and leaves only two or three weeks before wheat must be sown. Clearing straw by burning is the cheapest way "
            "to meet that deadline. Our analysis shows that burning had already been drifting later before the laws, so the laws "
            "did not start the shift, but they fixed the harvest in the season when the air disperses smoke least. Researchers "
            "described this trade-off between saving water and clean air in Nature Sustainability in 2019."], 6),
        figure_slide("Water · groundwater", "The groundwater is still falling", chart_groundwater(), [
            "The GRACE and GRACE-FO satellites measure month-to-month changes in Earth's gravity, which reveal how much water is "
            "stored in and under the ground; subtracting soil moisture, snow and glacier ice leaves groundwater. Each line is the "
            "change in that store, in centimetres of water spread over the region, relative to its 2004 to 2009 average.",
            f"Under India's Punjab, Haryana and Delhi the store has fallen by about {abs(gw_in):.1f} cm of water a year since 2002, the "
            f"fastest of the twenty South Asian regions we measured. Pakistan's Punjab, on the same aquifer system and the same "
            f"rice-wheat rotation, has lost about {abs(gw_pk):.1f} cm a year. GRACE sees regions about 300 km across, not single districts."],
            "GRACE and GRACE-FO, ensemble of JPL, CSR and GFZ solutions with ERA5-Land and GLDAS stores removed; azadi.asia analysis", 7, img_h=345),
        prose_slide("What would change it", "One airshed needs one plan", [
            "Because the haze ignores the border, measurement should too. India and Pakistan each publish air-quality data, but not "
            "in a shared, open and real-time form for the whole plain, and no joint body plans for the airshed as a whole. Sharing "
            "monitor data and satellite analyses across the border would make it possible to see where smoke comes from on each "
            "day, rather than arguing about it.",
            "Fines and bans have not ended burning, because they do not change its economics. Paying for straw to be collected and "
            "used, through machines, storage and markets for biomass, gives farmers an alternative within the two weeks they have. "
            "Guaranteed prices and procurement for crops that need less water would let farmers in semi-arid Punjab move away from "
            "rice without losing income, which would slow both the fall of the water table and the late-season burning.",
            "Finally, the year-round sources deserve the same attention as the fires. Controls on vehicles, industry, brick kilns "
            "and coal power reduce the base on which each November's smoke accumulates, and fire monitoring should include "
            "night-time and small-fire detection so that progress is measured honestly."], 8),
        prose_slide("Sources and methods", "Where these numbers come from", [
            "Fire detections are from NASA's MODIS instruments on the Terra and Aqua satellites (products MOD14A1 and MYD14A1, "
            "collection 6.1), counted daily in each region from 15 September to 15 December for 2003 to 2025. Haze is MODIS MAIAC "
            "aerosol optical depth at 550 nm (MCD19A2). Groundwater is from the GRACE and GRACE-FO missions, using the mean of the "
            "JPL, CSR and GFZ solutions, with soil moisture from ERA5-Land and GLDAS and glacier loss from Hugonnet and others (2021) "
            "removed. Regional boundaries are from the FAO Global Administrative Unit Layers.",
            "The laws are the Punjab Preservation of Subsoil Water Act, 2009, and the Haryana Preservation of Subsoil Water Act, "
            "2009. The trade-off between groundwater conservation and air pollution was described by Balwinder-Singh and others in "
            "Nature Sustainability, volume 2, pages 580 to 583 (2019).",
            "All analyses, with code that reproduces every number in this series, are open at github.com/AhmadAmmar, in the "
            "repositories south-asia-smog and south-asia-groundwater. The statistical tests and their uncertainties are documented "
            "there, including the result that the shift in burning dates began before the 2009 laws."], 9),
    ]
    for i, svg in enumerate(slides, 1):
        p = OUT / f"{i:02d}.svg"; p.write_text(svg, encoding="utf-8"); k.render(p, p.with_suffix(".png"), W, H)
    (OUT / "caption.txt").write_text(CAPTION.format(drop=drop, nov_pre=nov_pre, nov_post=nov_post), encoding="utf-8")
    print("wrote", OUT)


CAPTION = """Smog has no border.

Every winter one haze covers Lahore, Amritsar, Delhi and the cities of the Ganges plain. Satellite records show fires on
both sides of the border and a plain whose air is trapped under shallow winter inversions. In India's Punjab and Haryana,
{nov_post:.0%} of the crop fires detected each season now burn in November, compared with {nov_pre:.0%} in 2003 to 2008, partly
because laws passed in 2008 and 2009 to protect groundwater delayed the rice crop. Detected fires there fell by {drop:.0%}
between 2021 and 2025, while detections in Pakistan's Punjab have roughly doubled since the 2000s.

Every number comes from open satellite data and our own analysis. Sources and methods are on the last slide, and the code
that reproduces them is linked in our bio.
"""

if __name__ == "__main__":
    main()
