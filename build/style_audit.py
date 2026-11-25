"""List every slide's title and flag figurative (poetic) phrasing across all azadi posts.

    python build/style_audit.py [titles]

Standard (docs/lessons.md, "Scientific, self-contained wording"): a title states the finding or the subject with its
place and period ("Snow-cover days fell in five of six ranges, 2001-2025"), not a metaphor ("Less snow, sooner gone").
Body text describes what was measured, where, when, in what units, and what it does not show. Figurative verbs and
images (swallow, scar, bleed, wall, crown jewel, torn, under strain) are replaced by the physical process.
"""
import re
import sys
from pathlib import Path

POSTS = Path(__file__).resolve().parents[1] / "web/brand/azadi/posts"
FIG = ["swallow", "scar", "bleed", "wound", "heart of", "crown jewel", "torn", "under strain", "choke", "chok", "starv", "thirst",
       "devour", "eat", "breath", "pays", "resist", "loose dams", "turned off", "built to fail", "cut into pieces", "who holds",
       "for loyalty", "ownership or death", "sorted by", "against the mountains", "between dams", "boom", "flooded valleys",
       "left off", "the same economy", "markets, not money", "what the water", "sooner gone", "pumped dry", "half", "visible",
       "cut in two", "above the tunnel", "gate of", "behind", "lifeline", "silent", "ghost", "dying", "killer", "monster",
       "time bomb", "ticking", "drown", "sinks", "sinking", "moving delta", "land and water, moving", "fight", "battle"]


def slides(p):
    s = p.read_text(encoding="utf-8")
    return re.findall(r"^\\title\{(.*)\}\s*$", s, re.M), s


def main():
    only_titles = "titles" in sys.argv
    n = 0
    for p in sorted(POSTS.glob("20*/slides.tex")):
        titles, s = slides(p)
        print(f"\n== {p.parent.name} ({len(titles)} slides)")
        for t in titles:
            hit = [w for w in FIG if w in t.lower()]
            print(("  * " if hit else "    ") + t + (f"   [{', '.join(hit)}]" if hit else "")); n += bool(hit)
        if not only_titles:
            body = [l for l in s.splitlines() if l and not l.startswith(("\\", "%", "}")) and len(l) > 40]
            for l in body:
                hit = [w for w in FIG if re.search(r"\b" + re.escape(w), l.lower())]
                if hit:
                    print(f"      body [{', '.join(hit)}]: {l[:150]}")
    print(f"\n{n} titles flagged")


if __name__ == "__main__":
    main()
