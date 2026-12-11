"""SpeakVerse LinkedIn card templates ("Brand" style).

Deliberately different from the Instagram "Notes" style: clean sans-serif (Poppins), deep-blue brand
background, product-first layouts with a phone mockup of a real app screenshot.
All cards are 1080x1350 (4:5). Each function returns a complete HTML page.
"""
import html

W, H = 1080, 1350
BLUE = "#1F3F7A"
BLUE_2 = "#2C5BB0"
SKY = "#8FB4F2"
ACCENT = "#FFC857"   # warm yellow accent
WHITE = "#FFFFFF"
SOFT = "#DCE6F7"

e = html.escape

FONTS = """
@font-face{font-family:Poppins;src:url(fonts/Poppins-Regular.ttf);font-weight:400}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Bold.ttf);font-weight:700}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Italic.ttf);font-weight:400;font-style:italic}
"""


def page(body):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Poppins,Arial,sans-serif;color:{WHITE};
  background:radial-gradient(circle at 85% 12%,{BLUE_2} 0,transparent 55%),linear-gradient(160deg,{BLUE} 0%,#16305F 100%)}}
.label{{display:inline-block;padding:10px 26px;border-radius:999px;background:{ACCENT};color:#1B2A44;
  font-weight:700;font-size:26px;letter-spacing:2.5px;text-transform:uppercase}}
.h1{{font-weight:700;line-height:1.12;letter-spacing:-1px}}
.sub{{font-weight:400;color:{SOFT};line-height:1.4}}
.pt{{display:flex;gap:18px;align-items:flex-start;font-size:32px;line-height:1.35;color:{WHITE};margin-top:22px}}
.pt b{{flex:none;width:40px;height:40px;border-radius:50%;background:{ACCENT};color:#1B2A44;font-size:24px;
  display:flex;align-items:center;justify-content:center;margin-top:2px}}
.foot{{position:absolute;left:80px;right:80px;bottom:56px;display:flex;align-items:center;justify-content:space-between;
  font-size:28px;color:{SOFT}}}
.foot .brand{{display:flex;align-items:center;gap:16px;font-weight:700;color:{WHITE};font-size:32px}}
.foot img{{width:52px;height:56px;object-fit:contain}}
.phone{{position:absolute;border-radius:58px;background:#0B1730;padding:16px;
  box-shadow:0 40px 80px rgba(0,0,0,.45),0 0 0 3px rgba(255,255,255,.12)}}
.phone img{{display:block;width:100%;height:100%;object-fit:cover;object-position:top;border-radius:44px}}
</style></head><body><div style="position:relative;width:{W}px;height:{H}px">{body}</div></body></html>"""


def foot(right="Google Play · App Store"):
    return (f'<div class="foot"><div class="brand"><img src="logo.png" alt="">SpeakVerse</div>'
            f'<div>{e(right)}</div></div>')


def points_html(points, size=32):
    return "".join(f'<div class="pt" style="font-size:{size}px"><b>✓</b><div>{e(p)}</div></div>' for p in points)


def product(label, headline, sub=None, points=None, screenshot=None, size=68):
    """Feature card: text on the left, phone mockup with a real screenshot on the right.
    headline <= 40 chars, sub <= 90, up to 3 points of <= 34 chars each."""
    if not screenshot:
        return headline_card(label, headline, sub, points, size=size + 8)
    text = (f'<div style="position:absolute;left:80px;top:0;bottom:150px;width:500px;display:flex;flex-direction:column;justify-content:center"><div>'
            f'<div class="label">{e(label)}</div>'
            f'<div class="h1" style="font-size:{size}px;margin-top:40px">{e(headline)}</div>'
            + (f'<div class="sub" style="font-size:31px;margin-top:28px">{e(sub)}</div>' if sub else "")
            + (f'<div style="margin-top:20px">{points_html(points or [], 29)}</div>' if points else "")
            + '</div></div>')
    phone = (f'<div class="phone" style="left:604px;top:112px;width:416px;height:916px">'
             f'<img src="{e(screenshot)}" alt=""></div>')
    return page(text + phone + foot())


def headline_card(label, headline, sub=None, points=None, size=84):
    """Text-only brand card. headline <= 60 chars, sub <= 120, up to 4 points of <= 48 chars."""
    body = (f'<div style="position:absolute;left:80px;right:80px;top:0;bottom:150px;display:flex;flex-direction:column;justify-content:center"><div>'
            f'<div class="label">{e(label)}</div>'
            f'<div class="h1" style="font-size:{size}px;margin-top:48px">{e(headline)}</div>'
            + (f'<div class="sub" style="font-size:36px;margin-top:34px">{e(sub)}</div>' if sub else "")
            + (f'<div style="margin-top:30px">{points_html(points or [], 34)}</div>' if points else "")
            + '</div></div>')
    return page(body + foot())


def stat(label, stats, headline=None, sub=None):
    """Milestone card: 1-3 big numbers. Use only real, verifiable numbers.
    stats: [{"value":"1K+","caption":"downloads on Google Play"}, ...]; value <= 6 chars, caption <= 32."""
    tiles = "".join(
        f'<div style="background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.14);border-radius:36px;'
        f'padding:34px 44px;margin-top:28px"><div style="font-weight:700;font-size:118px;line-height:1;color:{ACCENT}">'
        f'{e(s["value"])}</div><div style="font-size:34px;color:{SOFT};margin-top:12px">{e(s["caption"])}</div></div>'
        for s in stats)
    body = (f'<div style="position:absolute;left:80px;right:80px;top:0;bottom:150px;display:flex;flex-direction:column;justify-content:center"><div>'
            f'<div class="label">{e(label)}</div>'
            + (f'<div class="h1" style="font-size:64px;margin-top:44px">{e(headline)}</div>' if headline else "")
            + (f'<div class="sub" style="font-size:32px;margin-top:20px">{e(sub)}</div>' if sub else "")
            + f'<div style="margin-top:20px">{tiles}</div></div></div>')
    return page(body + foot())
