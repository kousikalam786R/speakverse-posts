"""Render one SpeakVerse LinkedIn card ("Brand" style) to a 1080x1350 PNG.

Usage:  python3 make_linkedin.py spec.json OUT_DIR [NAME]

Spec types (keep text short; the script warns if anything spills outside the card):
 product   {"type":"product","label":"Product spotlight","headline":"Your AI speaking partner",
            "sub":"Practise any time, even at 2 AM.", "points":["Up to 3 short points"],
            "screenshot":"screenshots/ai-partner.png"}
           headline <= 40 chars, sub <= 90, points <= 34 chars each. The screenshot is a REAL app
           screenshot from generator/screenshots/ (see screenshots/README.md). Without "screenshot"
           it falls back to a text-only headline card.
 headline  {"type":"headline","label":"Who it's for","headline":"Interview in 2 weeks?",
            "sub":"...", "points":["up to 4 points, <= 48 chars"]}   headline <= 60 chars, sub <= 120.
 stat      {"type":"stat","label":"Milestone","headline":"Thank you, learners",
            "stats":[{"value":"1K+","caption":"downloads on Google Play"},{"value":"4.7★","caption":"Play Store rating"}]}
           1-3 stats. ONLY real numbers you have verified (e.g. on the Play Store listing).
Optional "size" on product/headline changes the headline font size if a long headline needs it.
"""
import json, os, sys, asyncio
import templates_linkedin as L
from make_post import render


def build(s):
    t = s["type"]
    if t == "product":
        return L.product(s["label"], s["headline"], s.get("sub"), s.get("points"), s.get("screenshot"), size=s.get("size", 68))
    if t == "headline":
        return L.headline_card(s["label"], s["headline"], s.get("sub"), s.get("points"), size=s.get("size", 84))
    if t == "stat":
        return L.stat(s["label"], s["stats"], s.get("headline"), s.get("sub"))
    raise SystemExit("unknown type " + t)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    out = os.path.abspath(sys.argv[2])
    name = sys.argv[3] if len(sys.argv) > 3 else "post"
    print("wrote", asyncio.run(render([build(spec)], out, name)))
