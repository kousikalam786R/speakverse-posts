"""Render one SpeakVerse LinkedIn card ("Sky" style) to a 1080x1350 PNG.

Usage (from the generator folder):  python3 make_linkedin.py spec.json OUT_DIR [NAME]

Common optional fields: "theme": "sky" (light blue with clouds, black text; default for product/headline)
or "night" (deep blue, white text; default for stat); "objects": up to 4 names of 3D emoji in
objects/linkedin/ (e.g. "telephone_receiver", "sparkles", "trophy", "wrapped_gift", "graduation_cap",
"fire", "rocket", "speech_balloon", "glowing_star", "crown", "1st_place_medal", "studio_microphone",
"books", "bullseye", "party_popper", "cloud"); place 2-3 per card. "size" changes the headline size.

Spec types (short, punchy text; the script warns if text spills outside the card):
 product   {"type":"product","label":"Product spotlight","headline":"Find a partner in one tap",
            "sub":"Optional line, <= 70 chars","screenshot":"screenshots/speaking-partners.png",
            "objects":["telephone_receiver","sparkles"]}
           headline <= 34 chars. Big tilted phone with a REAL app screenshot (generator/screenshots/).
           Without "screenshot" it becomes a headline card.
 headline  {"type":"headline","label":"For teachers","headline":"Teach English. Earn from it.",
            "sub":"<= 110 chars","points":["up to 3 short chips"],"objects":["graduation_cap","sparkles"]}
 stat      {"type":"stat","label":"Milestone","headline":"Thank you!","sub":"...",
            "stats":[{"value":"1K+","caption":"downloads on Google Play"},{"value":"4.7★","caption":"Play Store rating"}]}
           1-3 stats, ONLY real numbers verified on the Play Store listing.
"""
import json, os, sys, asyncio
import templates_linkedin as L
from make_post import render


def build(s):
    t = s["type"]
    objs = s.get("objects")
    if t == "product":
        return L.product(s["label"], s["headline"], s.get("sub"), s.get("screenshot"), objs,
                         theme=s.get("theme", "sky"), size=s.get("size", 104), tilt=s.get("tilt", -6))
    if t == "headline":
        return L.headline_card(s["label"], s["headline"], s.get("sub"), s.get("points"), objs,
                               theme=s.get("theme", "sky"), size=s.get("size", 118))
    if t == "stat":
        return L.stat(s["label"], s["stats"], s.get("headline"), s.get("sub"), objs, theme=s.get("theme", "night"))
    raise SystemExit("unknown type " + t)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    out = os.path.abspath(sys.argv[2])
    name = sys.argv[3] if len(sys.argv) > 3 else "post"
    print("wrote", asyncio.run(render([build(spec)], out, name)))
