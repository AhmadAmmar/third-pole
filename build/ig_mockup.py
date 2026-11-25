"""Phone mock-ups of a post, to judge legibility as people will see it on Instagram.

    python build/ig_mockup.py web/brand/azadi/posts/<post> [slide numbers]

Writes <post>/mockup/feed_NN.png (a 1080 x 2340 Android screen: status bar, account row, the slide at full width,
action row, caption) and <post>/mockup/grid.png (the profile grid: three columns of 3:4 thumbnails, as Instagram has
shown them since 2025). At 1080 px across a 6.1-6.8 inch screen, text under about 22 px tall in the slide is hard to
read; the feed mock-up draws a 22 px ruler in the margin for comparison.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 2340
FONT = "C:/Windows/Fonts/segoeui.ttf"
BOLD = "C:/Windows/Fonts/segoeuib.ttf"


def f(size, bold=False):
    try:
        return ImageFont.truetype(BOLD if bold else FONT, size)
    except OSError:
        return ImageFont.load_default()


def feed(slide, post, n, total, caption):
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    d.text((40, 22), "9:41", font=f(34, True), fill="black"); d.text((W - 190, 22), "5G  82%", font=f(30), fill="black")
    d.text((40, 110), "Instagram", font=f(56, True), fill="black")
    d.line([(0, 200), (W, 200)], fill="#dbdbdb", width=2)
    d.ellipse([30, 225, 110, 305], fill="#9a3b32"); d.text((130, 238), "azadi.asia", font=f(36, True), fill="black")
    s = Image.open(slide).convert("RGB").resize((W, int(W * 1350 / 1080)), Image.LANCZOS); im.paste(s, (0, 330))
    y = 330 + s.height + 25
    d.text((40, y), "\u2661   \u25cb   \u27a4", font=f(48), fill="black")
    for i in range(total):                                    # carousel dots
        cx = W // 2 - (total - 1) * 11 + i * 22; d.ellipse([cx - 6, y + 22, cx + 6, y + 34], fill="#0095f6" if i == n - 1 else "#c7c7c7")
    y += 90; d.text((40, y), "azadi.asia", font=f(34, True), fill="black")
    words, line, yy = caption.split(), "", y + 48
    for w in words[:60]:
        if d.textlength(line + " " + w, font=f(32)) > W - 80:
            d.text((40, yy), line, font=f(32), fill="black"); yy += 44; line = w
            if yy > H - 120:
                break
        else:
            line = (line + " " + w).strip()
    d.text((40, yy), line + " ... more", font=f(32), fill="#737373")
    for k, h in enumerate((22, 28, 36)):                       # legibility rulers
        x = W - 30 - k * 26; d.rectangle([x, 340, x + 14, 340 + h], fill="#0095f6")
    out = post / "mockup"; out.mkdir(exist_ok=True)
    im.save(out / f"feed_{n:02d}.png")


def grid(post, covers):
    tw = (W - 8) // 3; th = tw * 4 // 3
    im = Image.new("RGB", (W, 380 + th * 2 + 8), "white"); d = ImageDraw.Draw(im)
    d.text((40, 30), "azadi.asia", font=f(48, True), fill="black")
    d.ellipse([40, 110, 220, 290], fill="#9a3b32")
    for i, c in enumerate(covers[:6]):
        t = Image.open(c).convert("RGB"); r = t.width / t.height
        t = t.resize((tw, int(tw / r)), Image.LANCZOS); top = (t.height - th) // 2
        t = t.crop((0, max(top, 0), tw, max(top, 0) + th))
        im.paste(t, (i % 3 * (tw + 4), 380 + i // 3 * (th + 4)))
    out = post / "mockup"; out.mkdir(exist_ok=True); im.save(out / "grid.png")


def main():
    post = Path(sys.argv[1]).resolve(); ig = sorted((post / "instagram").glob("[0-9][0-9].png"))
    cap = (post / "caption.txt").read_text(encoding="utf-8") if (post / "caption.txt").exists() else ""
    pick = [int(a) for a in sys.argv[2:]] or range(1, len(ig) + 1)
    for n in pick:
        feed(ig[n - 1], post, n, len(ig), cap)
    covers = [sorted((p / "instagram").glob("01.png"))[0] for p in sorted(post.parent.glob("2026-12-*")) if (p / "instagram/01.png").exists()]
    grid(post, covers[-6:])
    print("mock-ups in", post / "mockup")


if __name__ == "__main__":
    main()
