"""Write numbers inside Urdu titles (\\urdu{...}) with Urdu (Eastern Arabic-Indic) digits: 31 becomes ۳۱.

    python build/urdu_numerals.py
"""
import re
from pathlib import Path

POSTS = Path(__file__).resolve().parents[1] / "web/brand/azadi/posts"
URDU_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
for p in sorted(POSTS.glob("20*/slides.tex")):
    s = p.read_text(encoding="utf-8")
    t = re.sub(r"\\urdu\{([^}]*)\}", lambda m: "\\urdu{" + m.group(1).translate(URDU_DIGITS) + "}", s)
    if t != s:
        p.write_text(t, encoding="utf-8"); print("updated", p.parent.name)
