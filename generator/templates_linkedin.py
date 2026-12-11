"""SpeakVerse LinkedIn card templates ("Sky" style).

Inspired by playful App Store screenshot sets: soft sky-blue gradient with clouds (or a deep "night"
variant), huge rounded black headlines (Nunito Black), a big tilted phone showing a real app screen,
and glossy 3D emoji objects (Microsoft Fluent Emoji, MIT) floating around it.
Deliberately different from the Instagram "Notes" style. All cards are 1080x1350 (4:5).
"""
import html

W, H = 1080, 1350
e = html.escape

FONTS = """
@font-face{font-family:Nunito;src:url(fonts/nunito-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:Nunito;src:url(fonts/nunito-latin-900-normal.woff2);font-weight:900}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Bold.ttf);font-weight:700}
"""

THEMES = {
    "sky": {"bg": "linear-gradient(180deg,#7CC6EA 0%,#A9DDF3 55%,#D6F0FA 100%)", "ink": "#0E1525",
            "sub": "#1F3550", "cloud": "rgba(255,255,255,.85)", "chip": "rgba(255,255,255,.75)", "chipink": "#0E1525"},
    "night": {"bg": "radial-gradient(circle at 70% 18%,#3B5BDB 0,transparent 55%),linear-gradient(180deg,#1C2E7A 0%,#0B1440 100%)",
              "ink": "#FFFFFF", "sub": "#C9D6FF", "cloud": "rgba(140,170,255,.18)", "chip": "rgba(255,255,255,.14)", "chipink": "#FFFFFF"},
}

# where floating 3D objects go: (left, top, size, rotation)
SPOTS = [(40, 470, 170, -12), (860, 380, 170, 10), (870, 1010, 190, 8), (30, 1060, 180, -8)]
CORNER_SPOTS = [(70, 150, 160, -12), (860, 150, 150, 10), (850, 1090, 180, 8), (60, 1110, 170, -8)]


def clouds(t):
    c = t["cloud"]
    blobs = [(-120, 820, 520, 260), (640, 900, 600, 300), (180, 1180, 760, 300), (-60, 300, 360, 160), (760, 260, 420, 180)]
    return "".join(
        f'<div data-bleed style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:50%;'
        f'background:{c};filter:blur(38px)"></div>' for x, y, w, h in blobs)


def page(body, theme="sky"):
    t = THEMES[theme]
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Nunito,Arial,sans-serif;color:{t['ink']};background:{t['bg']}}}
.h1{{font-weight:900;letter-spacing:-1.5px;line-height:1.0;text-align:center;color:{t['ink']}}}
.sub{{font-family:Poppins,Arial,sans-serif;font-weight:500;text-align:center;color:{t['sub']};line-height:1.35}}
.chip{{display:inline-flex;align-items:center;gap:12px;padding:10px 26px 10px 12px;border-radius:999px;background:{t['chip']};
  font-family:Poppins,Arial,sans-serif;font-weight:700;font-size:26px;color:{t['chipink']}}}
.chip img{{width:44px;height:48px;object-fit:contain}}
.phone{{position:absolute;border-radius:78px;background:#0A0F1C;padding:18px;
  box-shadow:0 50px 90px rgba(10,30,70,.35),inset 0 0 0 3px #2A3245}}
.phone img{{display:block;width:100%;height:100%;object-fit:cover;object-position:top;border-radius:62px}}
.obj{{position:absolute;filter:drop-shadow(0 22px 26px rgba(10,30,70,.28))}}
</style></head><body><div style="position:relative;width:{W}px;height:{H}px">{clouds(t)}{body}</div></body></html>"""


def chip(label):
    return f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center"><span class="chip"><img src="logo.png" alt="">{e(label)}</span></div>'


def objects(objs, spots=SPOTS):
    out = ""
    for i, name in enumerate(objs or []):
        x, y, s, r = spots[i % len(spots)]
        out += f'<img class="obj" src="objects/linkedin/{e(name)}.png" style="left:{x}px;top:{y}px;width:{s}px;transform:rotate({r}deg)" alt="">'
    return out


def product(label, headline, sub=None, screenshot=None, objs=None, theme="sky", size=104, tilt=-6):
    """Headline on top, big tilted phone below (bleeds off the bottom edge), 3D objects around.
    headline <= 34 chars (2-3 short lines), sub <= 70 chars."""
    if not screenshot:
        return headline_card(label, headline, sub, objs=objs, theme=theme, size=size + 10)
    text = (f'<div style="position:absolute;left:70px;right:70px;top:150px">'
            f'<div class="h1" style="font-size:{size}px">{e(headline)}</div>'
            + (f'<div class="sub" style="font-size:32px;margin-top:22px">{e(sub)}</div>' if sub else "")
            + '</div>')
    top = 520 if sub else 470
    phone = (f'<div class="phone" data-bleed style="left:262px;top:{top}px;width:520px;height:1110px;transform:rotate({tilt}deg)">'
             f'<img src="{e(screenshot)}" alt=""></div>')
    return page(chip(label) + text + phone + objects(objs), theme)


def headline_card(label, headline, sub=None, points=None, objs=None, theme="sky", size=118):
    """Big centred headline with 3D objects. headline <= 40 chars, sub <= 110, up to 3 short points."""
    pts = "".join(
        f'<div style="display:inline-block;margin:10px 8px;padding:14px 30px;border-radius:999px;background:{THEMES[theme]["chip"]};'
        f'font-family:Poppins;font-weight:700;font-size:30px;color:{THEMES[theme]["chipink"]}">{e(p)}</div>' for p in (points or []))
    body = (f'<div style="position:absolute;left:90px;right:90px;top:0;bottom:60px;display:flex;flex-direction:column;justify-content:center">'
            f'<div class="h1" style="font-size:{size}px">{e(headline)}</div>'
            + (f'<div class="sub" style="font-size:36px;margin-top:30px">{e(sub)}</div>' if sub else "")
            + (f'<div style="text-align:center;margin-top:34px">{pts}</div>' if pts else "")
            + '</div>')
    return page(chip(label) + objects(objs, CORNER_SPOTS) + body, theme)


def stat(label, stats, headline=None, sub=None, objs=None, theme="night"):
    """Milestone card: 1-3 big numbers (only real, verified ones). value <= 6 chars, caption <= 30."""
    t = THEMES[theme]
    tiles = "".join(
        f'<div style="flex:1;background:{t["chip"]};border-radius:44px;padding:40px 20px;text-align:center">'
        f'<div style="font-weight:900;font-size:136px;line-height:1;letter-spacing:-3px;color:{t["ink"]}">{e(s["value"])}</div>'
        f'<div style="font-family:Poppins;font-weight:500;font-size:30px;color:{t["sub"]};margin-top:14px">{e(s["caption"])}</div></div>'
        for s in stats)
    body = (f'<div style="position:absolute;left:80px;right:80px;top:0;bottom:40px;display:flex;flex-direction:column;justify-content:center">'
            + (f'<div class="h1" style="font-size:104px">{e(headline)}</div>' if headline else "")
            + (f'<div class="sub" style="font-size:34px;margin-top:22px">{e(sub)}</div>' if sub else "")
            + f'<div style="display:flex;gap:28px;margin-top:56px">{tiles}</div></div>')
    return page(chip(label) + objects(objs, CORNER_SPOTS) + body, theme)
