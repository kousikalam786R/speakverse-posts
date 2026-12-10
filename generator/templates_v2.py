"""SpeakVerse post templates, v2 ("Notes" style).

Paper-grid background, big serif type, soft highlighter labels and two-tone split cards.
All posts are 1080x1350 (4:5 portrait). Each function returns a complete HTML page.
"""
import html

W, H = 1080, 1350
HANDLE = "@reel_speakverse"  # make_post.py sets this from the spec's optional "handle" field
INK = "#1D1D1F"
PAPER = "#FBF8F1"
GRID = "#ECE5D8"
CREAM = "#F2E8D7"
DEEP = "#23417A"      # SpeakVerse deep blue
DEEP_TEXT = "#23417A"
TONES = {               # highlighter colours
    "blue": "#DCE6F3",
    "sage": "#D5E4D0",
    "peach": "#F6DCCD",
    "butter": "#F6E8BF",
    "lilac": "#E6DEF2",
}

FONTS = """
@font-face{font-family:Fraunces;src:url(fonts/fraunces-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Fraunces;src:url(fonts/fraunces-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Fraunces;src:url(fonts/fraunces-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:Fraunces;src:url(fonts/fraunces-latin-900-normal.woff2);font-weight:900}
@font-face{font-family:Lora;src:url(fonts/lora-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:Lora;src:url(fonts/lora-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:Lora;src:url(fonts/lora-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Lora;src:url(fonts/lora-latin-400-italic.woff2);font-weight:400;font-style:italic}
@font-face{font-family:Lora;src:url(fonts/lora-latin-500-italic.woff2);font-weight:500;font-style:italic}
"""

e = html.escape


def page(body, bg="paper"):
    paper = (f"background-color:{PAPER};background-image:"
             f"linear-gradient({GRID} 1.5px,transparent 1.5px),linear-gradient(90deg,{GRID} 1.5px,transparent 1.5px);"
             "background-size:54px 54px;background-position:-1px -1px;")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Lora,Georgia,serif;color:{INK};{paper if bg == 'paper' else ''}}}
.pill{{display:inline-block;padding:6px 22px 10px;border-radius:14px;line-height:1.15}}
.handle{{position:absolute;left:80px;bottom:52px;display:flex;align-items:center;gap:14px;font-size:30px;font-style:italic;color:#5B5B60}}
.handle img{{width:44px;height:48px;object-fit:contain}}
</style></head><body><div style="position:relative;width:{W}px;height:{H}px">{body}</div></body></html>"""


def handle(light=False):
    color = "#E9E1D2" if light else "#5B5B60"
    return f'<div class="handle" style="color:{color}"><img src="logo.png" alt="">{html.escape(HANDLE)}</div>'


def note(pairs, title=None):
    """Highlighter comparison card.
    pairs: [{"label": "Instead of this", "tone": "blue", "text": "I can't come."}, ...]  (2-4 rows)
    """
    rows = ""
    for p in pairs:
        rows += f"""<div style="display:flex;flex-direction:column;align-items:flex-start;gap:22px">
<span class="pill" style="background:{TONES.get(p.get('tone','blue'), TONES['blue'])};font-size:66px;font-weight:500">{e(p['label'])}</span>
<div style="font-size:70px;line-height:1.28;padding-left:6px">{e(p['text']).replace(' …', '&nbsp;…')}</div></div>"""
    head = (f'<div style="font-family:Fraunces;font-weight:800;font-size:44px;letter-spacing:1px;color:{DEEP}">'
            f'{e(title)}</div>') if title else ""
    body = f"""<div style="position:absolute;inset:0;padding:120px 80px 150px;display:flex;flex-direction:column;justify-content:center;gap:64px">
{head}{rows}</div>{handle()}"""
    return page(body)


def split(top, bottom, image=None):
    """Two-tone split card.
    top / bottom: {"word": "Very tired", "note": "(Basic)", "extra": optional small italic line}
    image: optional picture file (e.g. "objects/x.svg") shown on the right of both halves.
    """
    def half(d, bg, fg, sub, pad="0 80px"):
        extra = (f'<div style="font-size:42px;font-style:italic;line-height:1.35;color:{sub};margin-top:22px;max-width:{560 if image else 900}px">'
                 f'{e(d["extra"])}</div>') if d.get("extra") else ""
        size = d.get("size", 132)
        return f"""<div style="height:50%;box-sizing:border-box;background:{bg};padding:{pad};display:flex;flex-direction:column;justify-content:center;position:relative">
<div style="font-family:Fraunces;font-weight:900;font-size:{size}px;line-height:1.02;color:{fg};letter-spacing:-1px;max-width:{600 if image else 920}px">{e(d['word'])}</div>
<div style="font-size:46px;color:{sub};margin-top:18px">{e(d.get('note',''))}</div>{extra}</div>"""
    img = (f'<img src="{image}" style="position:absolute;right:70px;top:50%;translate:0 -50%;width:340px;height:340px;object-fit:contain;'
           f'filter:drop-shadow(0 18px 30px rgba(0,0,0,.18))">') if image else ""
    body = (half(top, CREAM, DEEP_TEXT, "#5C5346") + half(bottom, DEEP, "#F4EBDD", "#C9D4EA", pad="0 80px 90px") + img + handle(light=True))
    return page(body, bg="none")


def speaking(prompt, questions, label="60-second speaking challenge"):
    qs = "".join(f'<div style="display:flex;gap:22px;align-items:baseline"><span style="font-family:Fraunces;font-weight:800;color:{DEEP};font-size:52px">{i}.</span><span>{e(q)}</span></div>'
                 for i, q in enumerate(questions, 1))
    body = f"""<div style="position:absolute;inset:0;padding:120px 80px 150px;display:flex;flex-direction:column;justify-content:center;gap:56px">
<span class="pill" style="align-self:flex-start;background:{TONES['butter']};font-size:50px;font-weight:500">{e(label)}</span>
<div style="font-family:Fraunces;font-weight:800;font-size:96px;line-height:1.08;color:{DEEP};letter-spacing:-1px">{e(prompt)}</div>
<div style="display:flex;flex-direction:column;gap:22px;font-size:52px;line-height:1.3">{qs}</div>
<span class="pill" style="align-self:flex-start;background:{TONES['sage']};font-size:46px">Record your answer on SpeakVerse</span>
</div>{handle()}"""
    return page(body)
