r"""Render an azadi.asia post from its slides.tex, and re-render changed slides each time the file is saved.

    python build/azadi_post.py web/brand/azadi/posts/2026-11-air            # render slides that changed
    python build/azadi_post.py web/brand/azadi/posts/2026-11-air --all      # render every slide
    python build/azadi_post.py web/brand/azadi/posts/2026-11-air --watch    # keep running; re-render on every save

slides.tex format (see the file itself): \\slide{type}{figure} starts a slide (types cover, text, figure, number), then
\\kicker{}, \\title{}, \\source{}, \\number{}, \\unit{} and paragraphs separated by blank lines; {{name}} takes a value from
numbers.json; lines starting with % are ignored.

Post-level fields (anywhere outside a slide, before the first \slide): \caption{...} (the Instagram caption,
paragraphs separated by blank lines) and \tags{one, two, three} (up to five; written as hashtags). Every build writes
caption.txt from them and rebuilds all_slides.jpg, every slide on one page, whenever any slide changed.
\keywords{a, b, c} (at most 15) adds a bracketed keyword line to the caption: Instagram search reads plain words, and
posts carry at most five hashtags. lt{...} on each slide is its alt text (what the slide shows and its finding),
collected into alt_text.txt; a build lists slides that have none.

Outputs per slide NN: instagram/NN.png at 1080 x 1350 (Instagram portrait size: upload these), instagram/jpg/NN.jpg (same, JPEG),
large/NN.png at 2160 x 2700 (web, print, talks) and svg/NN.svg (vector, editable). Old layout files (NN.png, NN_ig.*) are not used.
NN_ig.jpg at 1080 x 1350 (Instagram's portrait format, quality 95). A slide is re-rendered only when its text, its
figure file or numbers.json changed (hashes in .render_cache.json). The text on each slide is set at the largest size
(42 down to 25 px) at which its paragraphs fill the space under the title and figure without overflowing; if a slide
cannot fit at 25 px the run stops and names it, so the text is trimmed rather than made unreadable.
"""
import base64
import hashlib
import json
import re
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace"); sys.stderr.reconfigure(encoding="utf-8", errors="replace")   # Windows console: Urdu and other scripts in warnings
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_azadi_social_v3 as k  # noqa: E402

W, H, X0, X1 = 1080, 1350, 80, 1000
BOTTOM = H - 175
SIZES = tuple(range(42, 24, -1))
ENGINE = hashlib.sha1((Path(__file__).read_bytes() + Path(k.__file__).read_bytes())).hexdigest()   # layout code changes re-render all


# ---------- parsing ----------
def parse(text, numbers):
    text = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("%"))
    for key, val in numbers.items():
        text = text.replace("{{" + key + "}}", str(val))
    missing = re.findall(r"\{\{(\w+)\}\}", text)
    if missing:
        raise KeyError(f"numbers.json has no value for: {sorted(set(missing))}")
    head, *chunks = re.split(r"^\\slide", text, flags=re.M)
    meta = {}
    c = re.search(r"\\caption\{(.*?)\}\s*(?=\\tags|\\keywords|\Z)", head, flags=re.S)
    kw = re.search(r"\\keywords\{([^}]*)\}", head)
    if kw:
        words = [x.strip() for x in kw.group(1).split(",") if x.strip()]
        if len(words) > 15:
            raise ValueError("keep keywords to 15 or fewer: long lists read as spam")
        meta["keywords"] = words
    if c:
        meta["caption"] = "\n\n".join(" ".join(p.split()) for p in re.split(r"\n\s*\n", c.group(1)) if p.strip())
    t = re.search(r"\\tags\{([^}]*)\}", head)
    if t:
        tags = [x.strip().lstrip("#").replace(" ", "") for x in t.group(1).split(",") if x.strip()]
        if len(tags) > 5:
            raise ValueError("at most five tags")
        meta["tags"] = tags
    slides = []
    for chunk in chunks:
        m = re.match(r"\{(\w+)\}\{([^}]*)\}", chunk)
        s = {"type": m.group(1), "figure": m.group(2).strip()}
        body = chunk[m.end():]
        for field in ("kicker", "title", "urdu", "bangla", "source", "number", "unit", "alt"):
            f = re.search(r"\\" + field + r"\{((?:[^{}]|\{[^{}]*\})*)\}", body)
            if f:
                s[field] = f.group(1).strip(); body = body.replace(f.group(0), "")
        s["paragraphs"] = [" ".join(p.split()) for p in re.split(r"\n\s*\n", body) if p.strip()]
        slides.append(s)
    return slides, meta


# ---------- layout ----------
def chars(size):
    return int((X1 - X0) / (0.43 * size))


def text_block(y0, paragraphs, fg, bottom=BOTTOM, name="", sizes=SIZES):
    for size in sizes:
        y = y0 + size; out = []
        for p in paragraphs:
            for line in k.wrap(p, chars(size)):
                out.append(f'<text x="{X0}" y="{y:.0f}" font-family="{k.SANS}" font-size="{size}" fill="{fg}" opacity="0.95">{k.esc(line)}</text>')
                y += size * 1.42
            y += size * 0.55
        if y - size * 0.55 <= bottom:
            return "".join(out)
    raise ValueError(f"slide '{name}' does not fit at {SIZES[-1]} px: shorten its text or its figure")


def image(path, x, y, w, h):
    b64 = base64.b64encode(Path(path).read_bytes()).decode()
    return f'<image x="{x}" y="{y:.0f}" width="{w}" height="{h:.0f}" href="data:image/png;base64,{b64}" preserveAspectRatio="xMidYMid meet"/>'


def trim(path):
    """Crop uniform margins (the figure's own background colour) from a figure, so the map or chart itself spans the
    full slide width. Only whole rows and columns of background are removed, never content, and the aspect ratio of
    what remains is kept, so maps are enlarged without distortion. Cached in <post>/.trim/ by file content."""
    from PIL import Image, ImageChops
    path = Path(path); out = path.parent / ".trim" / path.name
    if out.exists() and out.stat().st_mtime >= path.stat().st_mtime:
        return out
    im = Image.open(path).convert("RGB"); bg = Image.new("RGB", im.size, im.getpixel((0, 0)))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 10 else 0)
    box = diff.getbbox()
    out.parent.mkdir(exist_ok=True)
    (im.crop(box) if box else im).save(out, dpi=im.info.get("dpi", (240, 240)))
    return out


def fig_height(path, width):
    from PIL import Image
    im = Image.open(path); return width * im.height / im.width


def legibility(path, placed_h, width):
    """Phone check: how tall 10-pt text in the figure appears on a 1080 px screen. The figure is shown at most `width`
    px wide and `placed_h` tall; text of f pt drawn on a figure W inches wide ends up about f/72 * shown_px / W px. Below
    22 px it is hard to read in the Instagram feed (see build/ig_mockup.py). Root fix: draw slide figures about 6.5-7.5
    inches wide with text of 11 pt or more, instead of shrinking a large figure."""
    from PIL import Image
    im = Image.open(path); dpi = (im.info.get("dpi") or (240, 240))[0] or 240
    shown = min(width, placed_h * im.width / im.height); inches = im.width / dpi
    px = 10 / 72 * shown / inches
    if px < 22:
        print(f"  legibility, {Path(path).name}: 10-pt text appears {px:.0f} px on a phone (want 22 or more); "
              f"drawn {inches:.1f} in wide, redraw it about {inches * px / 22:.1f} in wide or enlarge its text", flush=True)


def title_fit(title, size):
    """Descriptive titles (subject, place, period) run longer than slogans; keep them to two lines by setting them
    smaller (down to 42 px, still larger than any body text) instead of shortening the wording."""
    for px in (size, 50, 46, 42):
        chars = int(27 * size / px)
        if len(k.wrap(title, chars)) <= 2:
            return chars, px
    return int(27 * size / 42), 42


THEME = __import__("os").environ.get("AZADI_THEME", "v4")
# v4 (2026-11-25): "humane" theme. The v3 look (beige paper, display serif, letter-spaced kicker with middle dots,
# red rule, swipe arrow, faded globe) matched the template that AI design tools now produce by default. v4 removes the
# ornaments and lets the content carry the slide: near-white paper, one plain typeface (Source Sans 3), no kicker,
# figures edge to edge, an optional Urdu title (\urdu{...}) in Nastaliq, and a quiet bilingual footer. Colour is left to
# the maps and charts, where it encodes data. Set AZADI_THEME=v3 to build the old look for comparison.
V4 = {"bg": "#f7f7f4", "fg": "#1b1b1a", "mu": "#5d5d58", "ac": "#9a3b32", "num_bg": "#22303f", "num_fg": "#f7f7f4"}
try:                                   # one Urdu font choice for slides, books and maps (research-helpers)
    from research_helpers.fonts import css_urdu
    URDU = css_urdu()
except ImportError:
    URDU = "'Noto Nastaliq Urdu', serif"


def title4(title, size, max_lines=2):
    """Sans titles: about 0.5 em per character; keep to max_lines by stepping the size down to 40 px."""
    for px in sorted({size, 72, 64, 58, 52, 48, 44, 40}, reverse=True):
        if px > size:
            continue
        c = int((X1 - X0) / (0.5 * px))
        if len(k.wrap(title, c)) <= max_lines:
            return c, px
    return int((X1 - X0) / 20), 40


FREEDOM = [("آزادی", "'Noto Nastaliq Urdu'", "rtl"), ("ازادي", "'Noto Naskh Arabic'", "rtl"), ("आज़ादी", "'Noto Sans Devanagari'", "ltr"),
           ("ਆਜ਼ਾਦੀ", "'Noto Sans Gurmukhi'", "ltr"), ("স্বাধীনতা", "'Noto Sans Bengali'", "ltr"), ("स्वतन्त्रता", "'Noto Sans Devanagari'", "ltr"),
           ("නිදහස", "'Noto Sans Sinhala'", "ltr"), ("விடுதலை", "'Noto Sans Tamil'", "ltr"), ("རང་དབང", "'Noto Serif Tibetan'", "ltr"), ("озодӣ", "'Source Sans 3'", "ltr")]
# freedom in Urdu, Pashto, Hindi, Punjabi (Gurmukhi), Bangla, Nepali, Sinhala, Tamil, Dzongkha (Bhutan; Tibetan script,
# also read by Tibetan speakers) and Tajik. The footer is an HTML row
# (foreignObject) laid out with justify-content: space-between, so the gaps between azadi.asia, each word and the page
# number are equal whatever the width of each script; each word is its own span with its own font and direction.


def chrome4(n, of, fg, mu):
    items = ['<span style="font-family:\'Source Sans 3\';font-size:22px">azadi.asia</span>']
    items += [f'<span dir="{d}" style="font-family:{f};font-size:19px;line-height:1">{w}</span>' for w, f, d in FREEDOM]
    if of:
        items.append(f'<span style="font-family:\'Source Sans 3\';font-size:22px">{n}/{of}</span>')
    return (f'<foreignObject x="{X0}" y="{H - 104}" width="{X1 - X0}" height="60">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" style="display:flex;justify-content:space-between;align-items:center;'
            f'height:60px;color:{mu}">{"".join(items)}</div></foreignObject>')


def heading4(s, y0, size, fg, mu, max_lines=2):
    a, y = k.lines(X0, y0, s["title"], *title4(s["title"], size, max_lines), k.SANS, fg, 1.12, 600)
    if s.get("bangla"):                                   # Bangla title for posts about Bangladesh, left to right
        a += f'<text x="{X0}" y="{y + 22:.0f}" font-family="Noto Sans Bengali" font-size="32" fill="{mu}">{k.esc(s["bangla"])}</text>'
        y += 58
    if s.get("urdu"):
        a += f'<text x="{X1}" y="{y + 18:.0f}" text-anchor="end" font-family="{URDU}" font-size="34" fill="{mu}">{k.esc(s["urdu"])}</text>'
        y += 62
    return a, y


def render_svg4(s, n, of, post):
    bg, fg, mu = V4["bg"], V4["fg"], V4["mu"]
    dark = r"\theme{dark}" in (post / "slides.tex").read_text(encoding="utf-8")   # Marxian-economics series: black, as the Sialkot deck
    if dark:
        bg, fg, mu = "#000000", "#ffffff", "#b8b8b8"
    name = s.get("title", s.get("number", str(n)))
    if s["type"] == "number" and not dark:
        bg, fg, mu = V4["num_bg"], V4["num_fg"], "#b9c2cc"
    chrome = chrome4(n, of, fg, mu)
    if s["type"] == "cover":
        a, y = heading4(s, 300, 84, fg, mu, max_lines=3)
        body = chrome + a + text_block(y + 60, s["paragraphs"], fg, H - 160, name)
    elif s["type"] == "number":
        num = f'<text x="{X0 - 6}" y="400" font-family="{k.SANS}" font-weight="600" font-size="210" fill="{"#e0453a" if dark else fg}">{k.esc(s["number"])}</text>'
        u, yu = k.lines(X0, 500, s.get("unit", ""), 40, 40, k.SANS, fg, 1.2, 600)
        src_lines = k.wrap(s.get("source", ""), 92)
        src, _ = k.lines(X0, BOTTOM + 10 - 25 * (len(src_lines) - 1), s.get("source", ""), 92, 20, k.SANS, mu, 1.25)
        body = chrome + num + u + text_block(yu + 50, s["paragraphs"], fg, BOTTOM - 30 - 25 * len(src_lines), name) + src
    elif s["type"] == "figure":
        a, y = heading4(s, 120, 52, fg, mu)
        FULL = W - 96 if dark else W                       # dark theme: stay inside the white box outline
        fp = trim(post / s["figure"]); natural = fig_height(fp, FULL); legibility(fp, min(natural, 960), FULL)
        for cap in (960, 920, 880, 840, 800, 760, 720, 680, 640, 600, 560, 520, 480, 440, 400):
            fh = min(natural, cap)
            src, ys = k.lines(X0, y - 10 + fh + 24, s.get("source", ""), 92, 20, k.SANS, mu, 1.25)
            try:
                txt = text_block(ys + 14, s["paragraphs"], fg, BOTTOM + 40, name)
                break
            except ValueError:
                if cap == 400:
                    raise
        if fh < 600 and natural > 600:
            print(f"  layout, {s['figure']}: shrunk to {fh} px tall to make room for text; move a paragraph to a text slide", flush=True)
        w_img = FULL * min(1, fh / natural) if natural > fh else FULL
        body = chrome + a + image(fp, (W - w_img) / 2, y - 10, w_img, fh) + src + txt
    elif s["type"] == "list":
        # a key or legend set as rows, not a paragraph: "12 [s] Muzaffarabad, 2019: what happened" per paragraph.
        # The circle colour matches the map (d disaster, s struggle, p project, n neutral).
        a, y = heading4(s, 150, 58, fg, mu)
        col = {"d": "#9a3b32", "s": "#24324a", "p": "#d39b3a", "n": "#5d5d58"}
        rows = [re.match(r"^(\d+)\s+\[(\w)\]\s+([^:]+):\s*(.*)$", p) for p in s["paragraphs"]]
        if not all(rows):
            raise ValueError(f"list slide '{name}': each line must read '12 [s] Place, year: description'")
        for size, dsize in ((32, 27), (30, 25), (28, 24), (26, 22)):
            out, yy = [], y + 40
            for r in rows:
                num, kind, head, desc = r.groups()
                out.append(f'<circle cx="{X0 + 22}" cy="{yy - size * .35:.0f}" r="22" fill="{col.get(kind, col["n"])}"/>'
                           f'<text x="{X0 + 22}" y="{yy - size * .35 + 8:.0f}" text-anchor="middle" font-family="{k.SANS}" font-weight="600" font-size="22" fill="#ffffff">{num}</text>'
                           f'<text x="{X0 + 62}" y="{yy:.0f}" font-family="{k.SANS}" font-weight="600" font-size="{size}" fill="{fg}">{k.esc(head)}</text>')
                d, yy2 = k.lines(X0 + 62, yy + dsize * 1.3, desc, int((X1 - X0 - 62) / (0.47 * dsize)), dsize, k.SANS, mu, 1.3)
                out.append(d); yy = yy2 + size * .75
            if yy <= BOTTOM + 40:
                break
        else:
            raise ValueError(f"list slide '{name}' has too many rows: split it")
        body = chrome + a + "".join(out)
    else:
        a, y = heading4(s, 150, 58, fg, mu)
        body = chrome + a + text_block(y + 30, s["paragraphs"], fg, BOTTOM + 40, name)
    if dark:                                              # white box outline, as in the Sialkot deck
        body = f'<rect x="28" y="28" width="{W - 56}" height="{H - 56}" fill="none" stroke="#ffffff" stroke-width="3"/>' + body
    return k.svg((W, H), body, bg, f"azadi.asia slide {n}")


def render_svg(s, n, of, post):
    if THEME == "v4":
        return render_svg4(s, n, of, post)
    theme = "indigo" if s["type"] == "number" else "paper"
    bg, fg, ac, mu = k.frame(theme)
    chrome = k.chrome(W, H, theme, s.get("kicker", ""), n, of)
    name = s.get("title", s.get("number", str(n)))
    if s["type"] == "cover":
        a, y = k.lines(X0, 330, s["title"], 17, 112, k.SERIF, fg, 1.02, 600)
        sig = f'<g transform="translate({W-430},{H-560}) scale({520/512:.3f})" opacity="0.10">{k.v.mark_southasia(512, land_col=fg, sea=bg, contours=bg, ink=bg, ring=False)}</g>'
        body = sig + chrome + a + f'<rect x="{X0}" y="{y + 6:.0f}" width="96" height="6" fill="{ac}"/>' + text_block(y + 70, s["paragraphs"], fg, H - 200, name) \
            + f'<text x="{X1}" y="{H - 145}" text-anchor="end" font-family="{k.SANS}" font-size="26" fill="{ac}">swipe  →</text>'
    elif s["type"] == "number":
        # lining figures (old-style 3, 4, 5, 7, 9 drop below the baseline in Cormorant); the label starts well below
        num = (f'<text x="72" y="400" font-family="{k.SERIF}" font-weight="600" font-size="230" '
               f'style="font-variant-numeric: lining-nums; font-feature-settings: \'lnum\' 1" fill="{ac}">{k.esc(s["number"])}</text>')
        u, yu = k.lines(84, 545, s.get("unit", ""), 40, 40, k.SANS, fg, 1.2, 600)
        src_lines = k.wrap(s.get("source", ""), 92)
        src, _ = k.lines(X0, BOTTOM + 10 - 25 * (len(src_lines) - 1), s.get("source", ""), 92, 20, k.SANS, mu, 1.25)
        body = chrome + num + u + text_block(yu + 50, s["paragraphs"], fg, BOTTOM - 30 - 25 * len(src_lines), name) + src
    elif s["type"] == "figure":
        a, y = k.lines(X0, 250, s["title"], *title_fit(s["title"], 56), k.SERIF, fg, 1.06, 600)
        # figures run edge to edge (the full 1080 px slide width, no side margins) and up to 920 px tall, the largest
        # size at which the text below still fits at a readable 27 px or more; maps gain about 10% in width.
        FULL = W
        fp = post / s["figure"]; natural = fig_height(fp, FULL); legibility(fp, min(natural, 920), FULL)
        for cap in (920, 880, 840, 800, 760, 720, 680, 640, 600, 560, 520, 480, 440, 400):
            fh = min(natural, cap)
            src, ys = k.lines(X0, y - 20 + fh + 22, s.get("source", ""), 92, 20, k.SANS, mu, 1.25)
            try:
                txt = text_block(ys + 14, s["paragraphs"], fg, BOTTOM, name)
                break
            except ValueError:
                if cap == 400:
                    raise
        if fh < 600 and natural > 600:
            print(f"  layout, {s['figure']}: shrunk to {fh} px tall to make room for text; move a paragraph to a text slide", flush=True)
        w_img = FULL * min(1, fh / natural) if natural > fh else FULL
        body = chrome + a + image(fp, (FULL - w_img) / 2, y - 20, w_img, fh) + src + txt
    else:
        a, y = k.lines(X0, 250, s["title"], *title_fit(s["title"], 62), k.SERIF, fg, 1.06, 600)
        body = chrome + a + f'<rect x="{X0}" y="{y - 18:.0f}" width="96" height="6" fill="{ac}"/>' + text_block(y + 40, s["paragraphs"], fg, BOTTOM, name)
    return k.svg((W, H), body, bg, f"azadi.asia slide {n}")


# ---------- rendering ----------
def replace(src, dst, tries=20):
    """Move a finished file into place, retrying while another program (an image viewer) holds the target open."""
    import os
    import time
    for i in range(tries):
        try:
            os.replace(src, dst); return
        except OSError:
            time.sleep(.5)
    raise OSError(f"{dst} stayed locked for {tries / 2:.0f} s: close it in the image viewer and rebuild")


class Renderer:
    def __init__(self):
        from playwright.sync_api import sync_playwright
        self.pw = sync_playwright().start(); self.b = self.pw.chromium.launch()
        self.page = self.b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        # every script used on slides must be loaded here, or Chromium falls back to a font without proper shaping
        # (Urdu letters then fail to join). Nastaliq for Urdu; Naskh for Pashto; Noto Sans for the Indic scripts.
        fam = ("Cormorant+Garamond:wght@600&family=Source+Sans+3:wght@400;600&family=Noto+Nastaliq+Urdu&family=Noto+Naskh+Arabic"
               "&family=Noto+Sans+Devanagari&family=Noto+Sans+Gurmukhi&family=Noto+Sans+Bengali&family=Noto+Sans+Tamil&family=Noto+Sans+Sinhala&family=Noto+Serif+Tibetan")
        self.head = f'<html><head><link href="https://fonts.googleapis.com/css2?family={fam}&display=block" rel="stylesheet"><style>html,body{{margin:0}}</style></head><body>'

    def png(self, svg, post, n):
        """large/NN.png at 2160 x 2700; instagram/NN.png at 1080 x 1350 (upload these); instagram/jpg/NN.jpg as JPEG."""
        for d in ("large", "instagram", "instagram/jpg"):
            (post / d).mkdir(parents=True, exist_ok=True)
        big = post / "large" / f"{n:02d}.png"
        self.page.set_content(self.head + svg + "</body></html>")
        self.page.evaluate("document.fonts.ready.then(() => true)"); self.page.wait_for_timeout(600)
        tmp = big.with_suffix(".tmp.png"); self.page.screenshot(path=str(tmp))
        from PIL import Image
        ig = Image.open(tmp).convert("RGB").resize((W, H), Image.LANCZOS)          # Instagram's exact portrait size
        for target, kw in ((post / "instagram" / f"{n:02d}.png", {"optimize": True}),              # upload this
                           (post / "instagram/jpg" / f"{n:02d}.jpg", {"quality": 95, "subsampling": 0})):
            t = target.with_name(target.stem + ".tmp" + target.suffix); ig.save(t, **kw); replace(t, target)
        replace(tmp, big)

    def close(self):
        self.b.close(); self.pw.stop()


# Words that usually hide a missing number, date, place or mechanism. Each use is reported on every build; a word that
# is meant can be allowed for one post with a line "% allow: word, word" in slides.tex.
VAGUE = ["recently", "lately", "nowadays", "long", "soon", "often", "usually", "sometimes", "many", "several", "various",
         "some", "few", "most", "much", "very", "huge", "massive", "significant", "significantly", "stillest", "dramatic",
         "dramatically", "sharply", "rapidly", "quickly", "slowly", "low", "high", "cheap", "decades", "years ago",
         "for years", "spring", "winter", "summer", "mid-june", "the season", "this year", "so far", "relatively",
         "arguably", "basically", "essentially", "clearly", "obviously"]


def clarity(text):
    """Report vague words, slide by slide, so each is replaced by its number, date, place or mechanism, or allowed."""
    allow = {w.strip().lower() for l in text.splitlines() if l.lower().startswith("% allow:") for w in l.split(":", 1)[1].split(",")}
    body = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("%"))
    found = []
    for n, chunk in enumerate(re.split(r"^\\slide", body, flags=re.M)):
        for w in VAGUE:
            if w in allow:
                continue
            for m in re.finditer(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", chunk, flags=re.I):
                found.append((n, w, chunk[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")))
    return found


def record(post, text):
    """Keep every version of slides.tex: history/<time>.tex and a dated unified diff appended to CHANGES.md."""
    import datetime
    import difflib
    hist = post / "history"; hist.mkdir(exist_ok=True)
    versions = sorted(hist.glob("*.tex"))
    prev = versions[-1].read_text(encoding="utf-8") if versions else ""
    if prev == text:
        return False
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    (hist / (stamp.replace(":", "").replace(" ", "_") + ".tex")).write_text(text, encoding="utf-8")
    diff = "".join(difflib.unified_diff(prev.splitlines(True), text.splitlines(True), "before", "after", n=0))
    with open(post / "CHANGES.md", "a", encoding="utf-8") as f:
        f.write(f"\n## {stamp}\n\n" + ("first recorded version\n" if not prev else "```diff\n" + diff + "```\n"))
    return True


def build(post, force=False, renderer=None):
    post = Path(post); tex = post / "slides.tex"
    raw = tex.read_text(encoding="utf-8")
    record(post, raw)
    for n, w, ctx in clarity(raw):
        print(f"  check wording, slide {n}: '{w}' in ...{ctx}...")
    numbers = json.loads((post / "numbers.json").read_text(encoding="utf-8")) if (post / "numbers.json").exists() else {}
    slides, meta = parse(tex.read_text(encoding="utf-8"), numbers)
    if meta:
        tags = " ".join("#" + t for t in meta.get("tags", []))
        kw = ("\n\n[" + ", ".join(meta["keywords"]) + "]") if meta.get("keywords") else ""
        (post / "caption.txt").write_text(meta.get("caption", "") + kw + "\n\n" + tags + "\n", encoding="utf-8")
    alts = [f"Slide {n}: {s['alt']}" for n, s in enumerate(slides, 1) if s.get("alt")]
    missing_alt = [n for n, s in enumerate(slides, 1) if not s.get("alt")]
    if alts:
        (post / "alt_text.txt").write_text("Alt text, one per slide: paste into Advanced settings > Accessibility > Write alt text.\n\n"
                                           + "\n\n".join(alts) + "\n", encoding="utf-8")
    if missing_alt:
        print(f"  alt text missing for slides {missing_alt}")
    cache_f = post / ".render_cache.json"; cache = json.loads(cache_f.read_text()) if cache_f.exists() and not force else {}
    own = renderer is None; r = renderer; done = []
    for n, s in enumerate(slides, 1):
        fig = post / s["figure"] if s["figure"] else None
        key = hashlib.sha1((ENGINE + json.dumps(s, sort_keys=True) + str(len(slides)) + (hashlib.sha1(fig.read_bytes()).hexdigest() if fig else "")).encode()).hexdigest()
        if cache.get(str(n)) == key and (post / "instagram" / f"{n:02d}.png").exists():
            continue
        svg = render_svg(s, n, len(slides), post)
        (post / "svg").mkdir(exist_ok=True); (post / "svg" / f"{n:02d}.svg").write_text(svg, encoding="utf-8")
        if r is None:
            r = Renderer()
        r.png(svg, post, n); cache[str(n)] = key; done.append(n)
    for d, ext in (("instagram", "png"), ("instagram/jpg", "jpg"), ("large", "png"), ("svg", "svg")):   # slides removed from slides.tex
        for f in (post / d).glob(f"[0-9][0-9].{ext}"):
            if int(f.stem) > len(slides):
                f.unlink()
    cache_f.write_text(json.dumps(cache), encoding="utf-8")
    sheet = post / "all_slides.jpg"
    if done or not sheet.exists():
        contact_sheet(post, len(slides))
    if own and r is not None:
        r.close()
    return done


def contact_sheet(post, n, cols=4, tw=540):
    """Every slide on one page, in order, for review (all_slides.jpg)."""
    from PIL import Image, ImageDraw
    th = int(tw * H / W); rows = -(-n // cols); g = 24
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * g, rows * th + (rows + 1) * g), "#d9d2c3")
    for i in range(n):
        f = post / "instagram/jpg" / f"{i + 1:02d}.jpg"
        if f.exists():
            sheet.paste(Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS), (g + (i % cols) * (tw + g), g + (i // cols) * (th + g)))
    sheet.save(post / "all_slides.jpg", quality=90)


def watch(post):
    post = Path(post); files = [post / "slides.tex", post / "numbers.json"]
    stamp = lambda: tuple(f.stat().st_mtime if f.exists() else 0 for f in files + sorted(post.glob("fig_*.png")))
    r = Renderer(); last = None
    print(f"watching {post / 'slides.tex'}: save the file to re-render; Ctrl+C to stop", flush=True)
    try:
        while True:
            s = stamp()
            if s != last:
                last = s
                try:
                    done = build(post, renderer=r)
                    print(time.strftime("%H:%M:%S"), "rendered slides", done or "none (no change)", flush=True)
                except Exception as e:
                    print(time.strftime("%H:%M:%S"), "not rendered:", e, flush=True)
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        r.close()


if __name__ == "__main__":
    p = sys.argv[1]
    if "--watch" in sys.argv:
        watch(p)
    else:
        print("rendered slides", build(p, force="--all" in sys.argv))
