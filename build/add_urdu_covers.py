"""Add an Urdu title (\\urdu{...}) under each post's cover title. Translations are plain and descriptive, matching the
English. Bangla (Dhaka, Bangladesh) and Nepali covers would serve those readers better; Urdu is used throughout for now
because it is read across Pakistan and by many in north India; a reader fluent in each language should review these.

    python build/add_urdu_covers.py
"""
import re
from pathlib import Path

POSTS = Path(__file__).resolve().parents[1] / "web/brand/azadi/posts"
U = {"2026-11-air": "دونوں پنجابوں پر سردیوں کی سموگ",
     "2026-12-air-map": "جنوبی ایشیا میں باریک ذرات کی آلودگی",
     "2026-12-astore": "نانگا پربت کے دامن میں استور کی سڑک",
     "2026-12-bangladesh": "بنگلہ دیش میں دریا، ساحل اور زمین کی تبدیلی",
     "2026-12-cop31": "کوپ 31 اور تیسرا قطب",
     "2026-12-cryosphere": "برف اور گلیشیئر کہاں بدل رہے ہیں",
     "2026-12-dhaka": "ڈھاکہ اور اس کے چار دریا",
     "2026-12-groundwater": "خلا سے زیرِ زمین پانی کی پیمائش",
     "2026-12-indus-dams": "تربیلا، نیلم جہلم اور دیامر بھاشا",
     "2026-12-karachi": "کراچی: پانی، سیلاب، گرمی اور زمین کے مسائل",
     "2026-12-karachi-commons": "سمندری دیوار کس کی حفاظت کرے گی",
     "2026-12-karachi-plan": "کراچی کے لیے ریل اور رہائش کا منصوبہ",
     "2026-12-karachi-rivers": "کراچی کے لیاری اور ملیر دریاؤں کے طاس",
     "2026-12-military-land": "پاکستان کی مسلح افواج کے زیرِ قبضہ زمین",
     "2026-12-orange-line": "لاہور کی اورنج لائن",
     "2026-12-subsidence": "کراچی اور لاہور میں زمین کا دھنسنا"}

for post, u in U.items():
    p = POSTS / post / "slides.tex"; s = p.read_text(encoding="utf-8")
    m = re.search(r"\\slide\{cover\}\{\}\s*\\kicker\{[^}]*\}\s*\\title\{[^}]*\}", s)
    if m and "\\urdu{" not in s[m.end():m.end() + 80]:
        s = s[:m.end()] + "\n\\urdu{" + u + "}" + s[m.end():]
        p.write_text(s, encoding="utf-8"); print("added", post)
