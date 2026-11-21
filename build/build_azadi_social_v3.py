"""azadi.asia social kit, iteration 3: softer palette, people-first and repeatable formats, many scripts.

    python build/build_azadi_social_v3.py

Leaves v1 (web/brand/azadi/social) and v2 (social-v2) untouched; writes web/brand/azadi/social-v3 for comparison.

Why v3 (from a review of South Asian solidarity, left and diaspora accounts: South Asia Solidarity Group, SOAR, SALAM,
Himal Southasian, South Asian Past / archive accounts, SADAC, SARI and others)
- Palette. v1/v2 put a saturated red (#a30f20) on near-black (#0d0d0f). High-chroma red on black "vibrates" on screens
  (chromatic aberration in the eye) and tires readers. v3 keeps red as a small accent and moves to warm, low-chroma
  colours common to the strongest accounts: cream paper, indigo (neel: the 1859 Bengal indigo revolt), madder brick,
  marigold. Dark cards are indigo, not black, and never carry red text.
- Formats the strong accounts repeat, so followers learn them: numbered demands, a single big number, "on this day"
  history from the archive, event posters with a clear date block, joint statements with co-signers, quote cards with a
  portrait frame, and an explainer carousel (cover, context, number, demands, sources, what you can do).
- People and history before abstract maps: frames reserved for photographs and art (credited), the map as a quiet
  signature rather than the subject.
- Many scripts: AZADI in Urdu, Hindi, Bangla, Gurmukhi and Tamil script lettering on the masthead.
Contrast (WCAG): ink on paper 14.0:1; paper on indigo 10.8:1; madder on paper 5.8:1; marigold on indigo 5.2:1;
stone on paper 4.9:1 (v2's red on black was 2.4:1, below the 4.5:1 minimum for text).
Fonts (Google Fonts, SIL OFL): Cormorant Garamond, Source Sans 3, Noto Nastaliq Urdu, Noto Sans Devanagari, Bengali,
Gurmukhi, Tamil.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_azadi_social as v  # noqa: E402  (geometry and the map mark; its module-level code only reads data)
from build_azadi_brand import svg  # noqa: E402

v.RIVERS_ON = True
OUT = Path(__file__).resolve().parents[1] / "web/brand/azadi/social-v3"
OUT.mkdir(parents=True, exist_ok=True)

PAPER, INK, INDIGO = "#f2ead9", "#211d1a", "#24324a"
MADDER, MARIGOLD, LEAF, STONE = "#9a3b32", "#d39b3a", "#5b6e4f", "#6b6358"
SERIF, SANS = v.SERIF, v.SANS
SCRIPTS = [("آزادی", "'Noto Nastaliq Urdu', serif"), ("आज़ादी", "'Noto Sans Devanagari', sans-serif"),
           ("আজাদি", "'Noto Sans Bengali', sans-serif"), ("ਆਜ਼ਾਦੀ", "'Noto Sans Gurmukhi', sans-serif"),
           ("விடுதலை", "'Noto Sans Tamil', sans-serif")]
wrap, esc = v.wrap, v.esc


def mark(S=512, sea=PAPER, ring=True):
    """The v2 map mark in v3 colours: madder land, indigo mountains, cream rivers, marigold star."""
    s = v.mark_southasia(S, land_col=MADDER, sea=sea, ink=INDIGO, contours=INDIGO, ring=ring)   # mountains indigo, rivers cream
    return s.replace(f'fill="{INDIGO}" stroke="{sea}"', f'fill="{MARIGOLD}" stroke="{INDIGO}"')


def frame(theme):
    """Colours for a theme: background, text, accent, muted."""
    return {"paper": (PAPER, INK, MADDER, STONE), "indigo": (INDIGO, PAPER, MARIGOLD, "#a9b3c4")}[theme]


def chrome(w, h, theme, kicker, n=0, of=0):
    """Shared furniture: small mark, kicker, footer with the address and slide number."""
    bg, fg, ac, mu = frame(theme)
    return (f'<g transform="translate(80,78) scale({72/512:.3f})">{mark(512, sea=PAPER)}</g>'
            f'<text x="172" y="128" font-family="{SANS}" font-weight="600" font-size="28" letter-spacing="5" fill="{ac}">{esc(kicker.upper())}</text>'
            f'<line x1="80" y1="{h-120}" x2="{w-80}" y2="{h-120}" stroke="{fg}" stroke-width="1.5" opacity="0.25"/>'
            f'<text x="80" y="{h-76}" font-family="{SANS}" font-size="24" letter-spacing="4" fill="{fg}" opacity="0.8">AZADI.ASIA</text>'
            + (f'<text x="{w-80}" y="{h-76}" text-anchor="end" font-family="{SANS}" font-size="24" fill="{fg}" opacity="0.8">{n} / {of}</text>' if of else ""))


def lines(x, y, txt, n, size, font, fill, lh=1.12, weight=400, anchor="start", op=1):
    """Wrapped text block; returns (svg, y after)."""
    out, ls = [], wrap(txt, n)
    for i, l in enumerate(ls):
        out.append(f'<text x="{x}" y="{y + i*size*lh:.0f}" text-anchor="{anchor}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{fill}" opacity="{op}">{esc(l)}</text>')
    return "".join(out), y + len(ls) * size * lh


def cover(kicker, headline, deck, theme="paper", w=1080, h=1350, of=6):
    bg, fg, ac, mu = frame(theme)
    a, y = lines(80, 380, headline, 17, 108, SERIF, fg, 1.02, 600)
    b, _ = lines(80, y + 70, deck, 44, 36, SANS, fg, 1.35, 400, op=0.9)
    sig = f'<g transform="translate({w-430},{h-560}) scale({520/512:.3f})" opacity="0.12">{v.mark_southasia(512, land_col=fg, sea=bg, contours=bg, ink=bg, ring=False)}</g>'
    return svg((w, h), sig + chrome(w, h, theme, kicker, 1, of) + a + f'<rect x="80" y="{y+10:.0f}" width="96" height="6" fill="{ac}"/>' + b
               + f'<text x="{w-80}" y="{h-160}" text-anchor="end" font-family="{SANS}" font-size="26" fill="{ac}">swipe  →</text>', bg, "azadi.asia carousel cover")


def context(kicker, title, body, theme="paper", n=2, of=6, w=1080, h=1350):
    bg, fg, ac, mu = frame(theme)
    a, y = lines(80, 300, title, 24, 66, SERIF, fg, 1.08, 600)
    b, _ = lines(80, y + 50, body, 50, 34, SANS, fg, 1.45)
    return svg((w, h), chrome(w, h, theme, kicker, n, of) + a + b, bg, "azadi.asia context slide")


def big_number(kicker, number, unit, caption, source, theme="indigo", n=3, of=6, w=1080, h=1350):
    bg, fg, ac, mu = frame(theme)
    c, y = lines(80, 860, caption, 40, 40, SANS, fg, 1.35)
    return svg((w, h), chrome(w, h, theme, kicker, n, of)
               + f'<text x="72" y="640" font-family="{SERIF}" font-weight="600" font-size="300" style="font-variant-numeric: lining-nums" fill="{ac}">{esc(number)}</text>'
               + f'<text x="84" y="730" font-family="{SANS}" font-weight="600" font-size="44" fill="{fg}">{esc(unit)}</text>' + c
               + f'<text x="80" y="{h-160}" font-family="{SANS}" font-size="24" fill="{mu}">{esc(source)}</text>', bg, "azadi.asia number")


def demands(kicker, title, items, theme="paper", n=4, of=6, w=1080, h=1350):
    bg, fg, ac, mu = frame(theme)
    a, y = lines(80, 290, title, 24, 70, SERIF, fg, 1.05, 600)
    out, y = [a], y + 40
    for i, it in enumerate(items[:5], 1):
        out.append(f'<circle cx="112" cy="{y+4:.0f}" r="32" fill="{ac}"/><text x="112" y="{y+18:.0f}" text-anchor="middle" font-family="{SANS}" font-weight="600" font-size="38" fill="{bg}">{i}</text>')
        t, y2 = lines(172, y + 14, it, 40, 34, SANS, fg, 1.3)
        out.append(t); y = y2 + 34
    return svg((w, h), chrome(w, h, theme, kicker, n, of) + "".join(out), bg, "azadi.asia demands")


def sources(kicker, refs, theme="paper", n=5, of=6, w=1080, h=1350):
    bg, fg, ac, mu = frame(theme)
    out, y = [f'<text x="80" y="300" font-family="{SERIF}" font-weight="600" font-size="70" fill="{fg}">Sources</text>'], 390
    for r in refs:
        t, y = lines(80, y, r, 56, 28, SANS, fg, 1.35, op=0.9); out.append(t); y += 26
    return svg((w, h), chrome(w, h, theme, kicker, n, of) + "".join(out), bg, "azadi.asia sources")


def act(kicker, actions, theme="indigo", n=6, of=6, w=1080, h=1350):
    bg, fg, ac, mu = frame(theme)
    out, y = [f'<text x="80" y="300" font-family="{SERIF}" font-weight="600" font-size="80" fill="{fg}">What you can do</text>'], 410
    for a_ in actions:
        out.append(f'<rect x="80" y="{y-38}" width="14" height="44" fill="{ac}"/>')
        t, y = lines(122, y, a_, 42, 38, SANS, fg, 1.3); out.append(t); y += 44
    out.append(f'<text x="80" y="{h-180}" font-family="{SANS}" font-size="30" fill="{ac}">Read the full piece: azadi.asia</text>')
    return svg((w, h), chrome(w, h, theme, kicker, n, of) + "".join(out), bg, "azadi.asia action")


def event(kind, title, day, month, weekday, time, place, city, note, theme="indigo", w=1080, h=1350):
    """Event poster: date block, place and time readable at thumbnail size."""
    bg, fg, ac, mu = frame(theme)
    a, y = lines(80, 640, title, 19, 92, SERIF, fg, 1.05, 600)
    b, _ = lines(80, y + 140, note, 46, 30, SANS, fg, 1.35, op=0.85)
    return svg((w, h), chrome(w, h, theme, kind)
               + f'<rect x="80" y="200" width="300" height="320" fill="{ac}"/>'
               + f'<text x="230" y="390" text-anchor="middle" font-family="{SANS}" font-weight="600" font-size="170" fill="{bg}">{day}</text>'
               + f'<text x="230" y="460" text-anchor="middle" font-family="{SANS}" font-weight="600" font-size="44" letter-spacing="6" fill="{bg}">{month.upper()}</text>'
               + f'<text x="430" y="300" font-family="{SANS}" font-weight="600" font-size="42" fill="{fg}">{esc(weekday)}  ·  {esc(time)}</text>'
               + f'<text x="430" y="370" font-family="{SANS}" font-size="38" fill="{fg}" opacity="0.9">{esc(place)}</text>'
               + f'<text x="430" y="430" font-family="{SANS}" font-size="38" fill="{fg}" opacity="0.9">{esc(city)}</text>'
               + a + f'<rect x="80" y="{y+30:.0f}" width="96" height="6" fill="{ac}"/>' + b, bg, "azadi.asia event")


def on_this_day(date, year, title, body, credit, theme="paper", w=1080, h=1350):
    """History card: a frame for an archive photograph (credited), date, two lines of context."""
    bg, fg, ac, mu = frame(theme)
    a, y = lines(80, 860, title, 26, 62, SERIF, fg, 1.06, 600)
    b, _ = lines(80, y + 30, body, 50, 30, SANS, fg, 1.35, op=0.9)
    return svg((w, h), chrome(w, h, theme, "On this day")
               + f'<rect x="80" y="180" width="{w-160}" height="520" fill="{mu}" opacity="0.25"/>'
               + f'<rect x="80" y="180" width="{w-160}" height="520" fill="none" stroke="{fg}" stroke-width="2" opacity="0.4"/>'
               + f'<text x="{w/2}" y="450" text-anchor="middle" font-family="{SANS}" font-size="28" fill="{fg}" opacity="0.55">archive photograph here (credit below)</text>'
               + f'<text x="80" y="790" font-family="{SANS}" font-weight="600" font-size="40" letter-spacing="3" fill="{ac}">{esc(date.upper())}  {year}</text>'
               + a + b + f'<text x="80" y="{h-160}" font-family="{SANS}" font-size="22" fill="{mu}">{esc(credit)}</text>', bg, "azadi.asia on this day")


def quote(text, who, role, theme="indigo", w=1080, h=1350):
    """Quote card with a round portrait frame (photograph or drawing, credited)."""
    bg, fg, ac, mu = frame(theme)
    a, y = lines(80, 560, text, 26, 64, SERIF, fg, 1.12, 600)
    return svg((w, h), chrome(w, h, theme, "In their words")
               + f'<text x="64" y="520" font-family="{SERIF}" font-size="260" fill="{ac}" opacity="0.9">“</text>' + a
               + f'<circle cx="160" cy="{y+120:.0f}" r="80" fill="{mu}" opacity="0.3"/><circle cx="160" cy="{y+120:.0f}" r="80" fill="none" stroke="{ac}" stroke-width="4"/>'
               + f'<text x="270" y="{y+110:.0f}" font-family="{SANS}" font-weight="600" font-size="38" fill="{fg}">{esc(who)}</text>'
               + f'<text x="270" y="{y+158:.0f}" font-family="{SANS}" font-size="30" fill="{fg}" opacity="0.8">{esc(role)}</text>', bg, "azadi.asia quote")


def statement(title, body, signers, theme="paper", w=1080, h=1350):
    """Joint statement with a row of co-signers (names as text; logos only with permission)."""
    bg, fg, ac, mu = frame(theme)
    a, y = lines(80, 300, title, 22, 74, SERIF, fg, 1.05, 600)
    b, y = lines(80, y + 40, body, 50, 32, SANS, fg, 1.4, op=0.92)
    out = [f'<text x="80" y="{h-380}" font-family="{SANS}" font-weight="600" font-size="26" letter-spacing="4" fill="{ac}">SIGNED BY</text>']
    yy = h - 330
    for i, s_ in enumerate(signers[:8]):
        x = 80 + (i % 2) * 470; yy2 = yy + (i // 2) * 48
        out.append(f'<text x="{x}" y="{yy2}" font-family="{SANS}" font-size="30" fill="{fg}">{esc(s_)}</text>')
    return svg((w, h), chrome(w, h, theme, "Joint statement") + a + b + "".join(out), bg, "azadi.asia statement")


def masthead(w=1640, h=624):
    """Facebook cover: mark, AZADI in six scripts, the line; map as a quiet field."""
    k = (h * 1.7) / (2 * v.RADIUS)
    tx = lambda x, y: (w * 1.08 + x * k, h * 0.62 - y * k)
    field = f'<path d="{v.d_poly(v.LAND, tx)}" fill="{PAPER}" opacity="0.07"/><path d="{v.d_line(v.RIVERS, tx)}" fill="none" stroke="{MARIGOLD}" stroke-width="2" opacity="0.35"/>'
    sc = "".join(f'<text x="{w*0.5 - 300 + i*165:.0f}" y="{h*0.47 + 150:.0f}" font-family="{f}" font-size="{38 if i else 44}" fill="{MARIGOLD}" opacity="0.95">{t}</text>'
                 for i, (t, f) in enumerate(SCRIPTS))
    body = (field + f'<g transform="translate({w*0.5 - 560:.0f},{(h-230)/2:.0f}) scale({230/512:.3f})">{mark(512)}</g>'
            f'<text x="{w*0.5 - 300:.0f}" y="{h*0.43:.0f}" font-family="{SERIF}" font-weight="600" font-size="112" letter-spacing="14" fill="{PAPER}">AZADI</text>'
            f'<text x="{w*0.5 - 296:.0f}" y="{h*0.43 + 56:.0f}" font-family="{SANS}" font-size="27" letter-spacing="6" fill="{PAPER}" opacity="0.9">SOUTH ASIAN SOCIALIST SOLIDARITIES</text>' + sc)
    return svg((w, h), body, INDIGO, "azadi.asia cover")


def story(kicker, headline, w=1080, h=1920):
    a, _ = lines(w / 2, 1080, headline, 18, 92, SERIF, INK, 1.08, 600, "middle")
    return svg((w, h), f'<g transform="translate({(w-520)/2:.0f},300) scale({520/512:.3f})">{mark(512)}</g>'
               f'<text x="{w/2}" y="970" text-anchor="middle" font-family="{SANS}" font-weight="600" font-size="34" letter-spacing="8" fill="{MADDER}">{esc(kicker.upper())}</text>'
               + a + f'<text x="{w/2}" y="{h-190}" text-anchor="middle" font-family="{SANS}" font-size="30" letter-spacing="6" fill="{INK}" opacity="0.8">AZADI.ASIA</text>', PAPER, "azadi.asia story")


def highlight(name):
    g = v.glyph(name, c=PAPER, r=MARIGOLD).replace(f'fill="{v.INK}"', f'fill="{INDIGO}"')
    return g.replace(v.mark_southasia(512, sea=v.INK, contours=v.INK, ink=v.PAPER, ring=False),
                     v.mark_southasia(512, land_col=MADDER, sea=INDIGO, contours=INDIGO, ink=PAPER, ring=False))


def render(svg_file, png_file, w, h):
    """Chromium render with all scripts' fonts loaded."""
    from playwright.sync_api import sync_playwright
    fam = ("Cormorant+Garamond:wght@600&family=Source+Sans+3:wght@400;600&family=Noto+Nastaliq+Urdu&family=Noto+Sans+Devanagari"
           "&family=Noto+Sans+Bengali&family=Noto+Sans+Gurmukhi&family=Noto+Sans+Tamil")
    html = (f'<html><head><link href="https://fonts.googleapis.com/css2?family={fam}&display=block" rel="stylesheet">'
            f'<style>html,body{{margin:0;background:transparent}}</style></head><body>{svg_file.read_text(encoding="utf-8")}</body></html>')
    tmp = svg_file.with_suffix(".render.html"); tmp.write_text(html, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h})
        pg.goto(tmp.resolve().as_uri()); pg.wait_for_timeout(3000)
        pg.screenshot(path=str(png_file), omit_background=True); b.close()
    tmp.unlink()


if __name__ == "__main__":
    P = 1080, 1350
    items = {  # layout examples: every real post replaces this text with its own, sourced in the caption
        "profile-instagram": (svg(1080, f'<g transform="scale({1080/512:.4f})">{mark(512)}</g>', PAPER, "azadi.asia"), 1080, 1080),
        "profile-reverse": (svg(1080, f'<g transform="scale({1080/512:.4f})">{mark(512, sea=INDIGO)}</g>', INDIGO, "azadi.asia"), 1080, 1080),
        "facebook-cover": (masthead(), 1640, 624),
        "facebook-event-cover": (masthead(1920, 1005), 1920, 1005),
        "story-template": (story("South Asian socialist solidarities", "Headline of the story in two lines"), 1080, 1920),
        "carousel-1-cover": (cover("Kashmir", "Power to the people's committees", "How the Awami Action Committees grew from the price of flour and electricity into a movement for self-rule."), *P),
        "carousel-2-context": (context("Kashmir", "What happened", "Two or three short paragraphs of context go here: who, where, when and why it matters, in plain words, with each claim sourced on the sources slide."), *P),
        "carousel-3-number": (big_number("Kashmir", "00", "unit of the number", "One sentence that says what the number means and why it matters.", "Source: name, year"), *P),
        "carousel-4-demands": (demands("Kashmir", "Our demands", ["First demand, short and specific", "Second demand, with who must act", "Third demand", "Fourth demand"]), *P),
        "carousel-5-sources": (sources("Kashmir", ["1. Author, title, publisher, year, link.", "2. Author, title, publisher, year, link.", "3. Official data set, year, table."]), *P),
        "carousel-6-act": (act("Kashmir", ["Share this post with one person", "Write to your representative (template in bio)", "Come to the next meeting"]), *P),
        "event-poster": (event("Public meeting", "Title of the meeting in a few words", "07", "Dec", "Sunday", "15:00", "Venue name", "City", "Speakers, languages spoken, access and childcare, and how to book."), *P),
        "on-this-day": (on_this_day("7 December", "1959", "Title of the event remembered", "Two lines on what happened and why it still matters.", "Photograph: archive, photographer, licence"), *P),
        "quote-card": (quote("A short quotation, fifteen to twenty-five words, from the person's own speech or writing.", "Name of the speaker", "Role, place, year"), *P),
        "joint-statement": (statement("Title of the joint statement", "A short summary of the statement in two or three sentences. The full text and the complete list of signatories are linked in the caption.",
                                      ["Organisation one", "Organisation two", "Organisation three", "Organisation four", "Organisation five", "and 20 more"]), *P),
        "post-template-indigo": (cover("Labour · Sialkot", "Who is paid what for a world-cup football", "Workshop wages against world-market prices, in rupees and dollars.", theme="indigo", of=1), *P),
    }
    for g in ("essays", "kashmir", "labour", "climate", "energy", "air", "solidarity", "maps"):
        items[f"highlight-{g}"] = (highlight(g), 1080, 1080)
    for name, (text, w, h) in items.items():
        f = OUT / f"{name}.svg"; f.write_text(text, encoding="utf-8"); render(f, f.with_suffix(".png"), w, h)
    print(len(items), "rendered to", OUT)
