"""Render one SpeakVerse Instagram post (v2 "Notes" style) to 1080x1350 PNG(s).

Usage:  python3 make_post.py spec.json OUT_DIR [NAME]
Writes NAME.png (single post) or NAME-slide1.png, NAME-slide2.png ... (carousel). NAME defaults to "post".

Spec types (keep text short: these are big-type designs):
 note      {"type":"note","title":"COMMON MISTAKE" (optional),
            "pairs":[{"label":"Don't say","tone":"peach","text":"Let's discuss about the plan."},
                     {"label":"Say this","tone":"sage","text":"Let's discuss the plan."}]}
           2-3 pairs; label <= 22 chars; text <= 40 chars. tones: blue, sage, peach, butter, lilac.
           Mistake posts: "Don't say"(peach) / "Say this"(sage) / optional third row.
           Levels posts: "Basic English"(blue) / "Fluent English"(sage) / "Casual English"(butter).
 split     {"type":"split","top":{"word":"Very tired","note":"(Basic)"},
            "bottom":{"word":"Exhausted","note":"(Advanced)","extra":"optional italic line <= 70 chars"},
            "image":"objects/sleeping_face.png" (optional 3D emoji, path relative to this folder)}
           word <= 14 chars per line (2 short lines max); optional "size" (default 132) to shrink long words.
           Word of the day: top word + "(Word of the day)", bottom = short meaning + "(Meaning)" + example as extra.
 speaking  {"type":"speaking","prompt":"Describe your favourite place in your city.","questions":["...","...","..."]}
 genz_cover  {"type":"genz_cover","title1":"Gen Z","title2":"Slang","sub":"5 words you'll hear everywhere","pose":"tipping_hand"}
 genz_word   {"type":"genz_word","n":1,"total":5,"term":"Rizz","gloss":"= charm","meaning":"...","pose":"shrugging",
              "chat":[{"from":"in","text":"How did he get her number?"},{"from":"out","text":"Bro has serious *rizz*."}]}
 genz_end    {"type":"genz_end","question":"Which one do YOU use?","line2":"Comment below","pose":"raising_hand"}
 genz_versus {"type":"genz_versus","label1":"Normal","text1":"That's great!","label2":"Gen Z","text2":"That's fire!","pose":"photo_surprised",
              "chat":[{"from":"in","text":"How was the movie?"},{"from":"out","text":"Bro, it was *fire*!"}]}
           Gen Z types use the girl character; poses = files in girl/ (tipping_hand, raising_hand, shrugging, facepalming,
           gesturing_ok, gesturing_no, pouting, frowning, technologist, heart_hands, dancing). Limits are in templates_genz.py.
 "Cards" carousels (templates_cards.py; limits in its docstrings) - always end with an "app" slide:
 photo_cover {"type":"photo_cover","title1":"Office","title2":"Slang","pose":"photo_ok"}
 photo_card  {"type":"photo_card","n":1,"title":"Circle back","meaning":"To talk about something again later",
              "pose":"photo_pointing","example":"Let's *circle back* to this after lunch."}
 frame_cover {"type":"frame_cover","title":"Daily\nIdioms","theme":"purple"}   themes: purple, blue, teal, berry
 frame_card  {"type":"frame_card","title":"Piece of cake","meaning":"Very easy","image":"objects/cake.png",
              "example":"The test was a *piece of cake*.","theme":"purple"}
 list_cover  {"type":"list_cover","questions":["Spill the beans?","In a pickle?"],"subtitle":"Food idioms you'll actually hear","pose":"photo_surprised","part":1}
 list_card   {"type":"list_card","n":1,"total":8,"title":"Spill the beans","meaning":"To tell a secret.","example":"Come on, spill the beans! Who's the new boss?","image":"objects/beans.png"}
             (list carousel = list_cover + 8 list_card + app = 10 slides, the maximum)
 app         {"type":"app"} (white, for photo carousels) or {"type":"app","theme":"purple"} (frame carousels)
 cta       {"type":"cta"}  closing slide "Download SpeakVerse / Talk with real people" (Notes style); every 9 AM carousel ends with it
 carousel  {"type":"carousel","slides":[<any of the above specs>, ...]}  (2-10 slides MAX: Buffer/Instagram carousels take at most 10 images)

Optional top-level "handle": the tag text at the bottom of each image (default "@reel_speakverse").
LinkedIn posts use "handle":"speakverse.in".
"""
import json, os, sys, asyncio
from PIL import Image
from playwright.async_api import async_playwright
import templates_v2 as T
import templates_genz as G
import templates_cards as C

HERE = os.path.dirname(os.path.abspath(__file__))


def build(s):
    t = s["type"]
    if t == "note":
        return T.note(s["pairs"], title=s.get("title"))
    if t == "split":
        return T.split(s["top"], s["bottom"], image=s.get("image"))
    if t == "speaking":
        return T.speaking(s["prompt"], s["questions"], label=s.get("label", "60-second speaking challenge"))
    if t == "genz_cover":
        return G.cover(s["title1"], s["title2"], s["sub"], pose=s.get("pose", "tipping_hand"), cta=s.get("cta", "Swipe"))
    if t == "genz_word":
        return G.word(s["n"], s["total"], s["term"], s["gloss"], s["meaning"], s["chat"], pose=s.get("pose", "shrugging"))
    if t == "genz_end":
        return G.ending(s["question"], s["line2"], pose=s.get("pose", "raising_hand"))
    if t == "genz_versus":
        return G.versus(s["label1"], s["text1"], s["label2"], s["text2"], pose=s.get("pose", "photo_surprised"), title=s.get("title"), chat=s.get("chat"))
    if t == "photo_cover":
        return C.photo_cover(s["title1"], s["title2"], s["pose"], seed=s.get("seed", 0))
    if t == "photo_card":
        return C.photo_card(s["n"], s["title"], s["meaning"], s["pose"], s["example"])
    if t == "frame_cover":
        return C.frame_cover(s["title"], theme=s.get("theme", "purple"))
    if t == "frame_card":
        return C.frame_card(s["title"], s["meaning"], s["image"], s["example"], theme=s.get("theme", "purple"))
    if t == "cta":
        return T.cta(**{k: s[k] for k in ("headline", "sub") if k in s})
    if t == "list_cover":
        return C.list_cover(s["questions"], s["subtitle"], s["pose"], part=s.get("part"))
    if t == "list_card":
        return C.list_card(s["n"], s["total"], s["title"], s["meaning"], s["example"], s["image"])
    if t == "app":
        return C.app_slide(theme=s.get("theme"))
    raise SystemExit("unknown type " + t)


async def render(pages, out, name):
    os.makedirs(out, exist_ok=True)
    exe = next((x for x in ["/usr/bin/google-chrome", "/usr/bin/chromium"] if os.path.exists(x)), None)
    written = []
    async with async_playwright() as p:
        b = await p.chromium.launch(**({"executable_path": exe} if exe else {}), args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": T.W, "height": T.H})
        for i, html in enumerate(pages, 1):
            path = os.path.join(HERE, "_render.html")
            open(path, "w").write(html)
            await pg.goto("file://" + path)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(250)
            over = await pg.evaluate("""() => [...document.querySelectorAll('div:not([data-bleed]):not([data-bleed] *),span')].some(el => {
                const r = el.getBoundingClientRect(); return r.right > innerWidth + 1 || r.bottom > innerHeight + 1; })""")
            if over:
                print(f"WARNING: slide {i} has content outside the frame - shorten the text", file=sys.stderr)
            fn = f"{name}.png" if len(pages) == 1 else f"{name}-slide{i}.png"
            await pg.screenshot(path=os.path.join(out, fn))
            written.append(fn)
        await b.close()
    os.remove(os.path.join(HERE, "_render.html"))
    return written


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    T.HANDLE = spec.get("handle", T.HANDLE)
    out = os.path.abspath(sys.argv[2])
    name = sys.argv[3] if len(sys.argv) > 3 else "post"
    pages = [build(x) for x in spec["slides"]] if spec["type"] == "carousel" else [build(spec)]
    print("wrote", asyncio.run(render(pages, out, name)))
