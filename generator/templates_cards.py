"""SpeakVerse "Cards" carousel templates (inspired by the structure of big English-learning accounts).

Two looks, both 1080x1350 (4:5), plus an app slide that closes every carousel:
  * Photo cards  - white background with soft pastel colour blobs, coloured title per slide,
                   short meaning, a large cut-out photo (generator/girl/photo_*.png) and an
                   example sentence in a frosted pill.
  * Frame cards  - saturated gradient (purple / blue / teal / berry) with a thin white rounded
                   frame, title + meaning top-left, a 3D emoji illustration (generator/objects/)
                   in the middle and the example sentence at the bottom.
Example sentences: wrap the key phrase in *stars* to make it bold.
"""
import html
import templates_v2 as V

W, H = V.W, V.H
e = html.escape

POPPINS = """
@font-face{font-family:Poppins;src:url(fonts/Poppins-Regular.ttf);font-weight:400}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Bold.ttf);font-weight:700}
"""

# title colours for photo cards (cycled per slide)
INKS = ["#D6336C", "#7CB518", "#3B5BDB", "#F59F00", "#AE3EC9", "#0CA678", "#E8590C"]

THEMES = {  # frame cards: gradient top -> bottom
    "purple": ("#8E3FD1", "#5B1A9E"),
    "blue":   ("#4F46E5", "#1E2A9E"),
    "teal":   ("#14A3A3", "#0B5F73"),
    "berry":  ("#D6336C", "#86134A"),
}


def bold_stars(text):
    parts = e(text).split("*")
    return "".join(f"<b>{p}</b>" if i % 2 else p for i, p in enumerate(parts))


def page(body, bg):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{V.FONTS}{POPPINS}
html,body{{margin:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Poppins,sans-serif;background:{bg}}}
.mark{{position:absolute;right:60px;bottom:52px;width:58px;height:62px;object-fit:contain}}
</style></head><body><div style="position:relative;width:{W}px;height:{H}px;overflow:hidden">{body}</div></body></html>"""


def blobs(seed=0):
    """Soft blurred pastel blobs on white (positions shift per slide)."""
    sets = [
        [("#F8C8DC", -160, -120, 620), ("#D9F2B4", 700, 380, 560), ("#C9DAFF", -120, 900, 600)],
        [("#E5D4FF", 640, -160, 640), ("#FFE3B3", -200, 520, 560), ("#F8C8DC", 680, 980, 560)],
        [("#C9DAFF", -180, -100, 600), ("#F8C8DC", 720, 520, 600), ("#D9F2B4", -100, 1000, 520)],
        [("#FFE3B3", 660, -120, 600), ("#C9DAFF", -200, 600, 600), ("#E5D4FF", 640, 1000, 560)],
    ][seed % 4]
    return "".join(f'<div data-bleed style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;'
                   f'border-radius:50%;background:{c};filter:blur(90px);opacity:.9"></div>' for c, x, y, s in sets)


def photo_img(pose, height, maxw, bottom=0):
    return (f'<img data-bleed src="girl/{e(pose)}.png" alt="" style="position:absolute;left:50%;transform:translateX(-50%);'
            f'bottom:{bottom}px;height:{height}px;width:{maxw}px;object-fit:contain;object-position:center bottom">')


def photo_cover(title1, title2, pose, seed=0):
    """Cover of a photo-card carousel. title1 (pink) + title2 (dark) <= 12 chars each."""
    body = f"""{blobs(seed)}
<div style="position:absolute;top:64px;right:64px;display:flex;align-items:center;gap:12px;font-size:30px;font-weight:500;color:#222">
 <img src="logo.png" style="width:48px;height:52px;object-fit:contain" alt="">SpeakVerse</div>
<div style="position:absolute;left:72px;top:150px;font-size:124px;font-weight:700;line-height:1.02;letter-spacing:-2px">
 <span style="color:{INKS[0]}">{e(title1)}</span> <span style="color:#2B2B33">{e(title2)}</span></div>
{photo_img(pose, 1000, 980, bottom=0)}"""
    return page(body, "#FFFFFF")


def photo_card(n, title, meaning, pose, example):
    """One photo card. title <= 16 chars; meaning <= 60 chars; example <= 70 chars with *key phrase*."""
    ink = INKS[n % len(INKS)]
    body = f"""{blobs(n)}
<div style="position:absolute;left:72px;right:72px;top:70px">
 <div style="font-size:86px;font-weight:700;color:{ink};line-height:1.05;letter-spacing:-1px">{e(title)}</div>
 <div style="font-size:36px;color:#3A3A44;margin-top:14px;line-height:1.35">{e(meaning)}</div>
</div>
{photo_img(pose, 960, 940, bottom=0)}
<div style="position:absolute;left:50%;transform:translateX(-50%);bottom:110px;width:780px;padding:26px 40px;border-radius:44px;
 background:rgba(255,255,255,.82);backdrop-filter:blur(8px);box-shadow:0 10px 30px rgba(0,0,0,.12);
 font-size:36px;line-height:1.35;color:#333;text-align:center;z-index:3">&ldquo;{bold_stars(example)}&rdquo;</div>
<img class="mark" src="logo.png" alt="" style="z-index:4">"""
    return page(body, "#FFFFFF")


def frame_bg(theme):
    a, b = THEMES.get(theme, THEMES["purple"])
    pattern = ("radial-gradient(circle at 20% 15%, rgba(255,255,255,.10) 0 2px, transparent 3px) 0 0/46px 46px,")
    return f"{pattern} linear-gradient(170deg,{a},{b})"


FRAME = ('<div data-bleed style="position:absolute;inset:64px;border:3px solid rgba(255,255,255,.85);'
         'border-radius:44px"></div>')


def frame_cover(title, theme="purple"):
    """Cover of a frame-card carousel. title 2-4 short lines worth (<= 34 chars), use \\n to break lines."""
    lines = "<br>".join(e(t) for t in title.split("\n"))
    body = f"""{FRAME}
<div style="position:absolute;left:100px;right:100px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;
 text-align:center;color:#fff;font-size:128px;font-weight:500;line-height:1.1">{lines}</div>
<div style="position:absolute;left:0;right:0;bottom:110px;display:flex;justify-content:center">
 <div style="display:flex;align-items:center;gap:12px;padding:0 22px;font-size:30px;font-weight:600;color:#fff">
 <img src="logo.png" style="width:40px;height:44px;object-fit:contain" alt="">SpeakVerse</div></div>"""
    return page(body, frame_bg(theme))


def frame_card(title, meaning, image, example, theme="purple"):
    """One frame card. title <= 18 chars; meaning <= 45 chars; image = objects/<file>.png;
    example <= 70 chars with *key phrase*."""
    body = f"""{FRAME}
<div style="position:absolute;left:112px;right:112px;top:112px;color:#fff">
 <div style="font-size:72px;font-weight:700;line-height:1.08">{e(title)}</div>
 <div style="font-size:36px;font-weight:400;margin-top:10px;opacity:.92">{e(meaning)}</div>
</div>
<div style="position:absolute;left:50%;top:640px;transform:translate(-50%,-50%);width:600px;height:600px;border-radius:50%;
 background:rgba(255,255,255,.10)"></div>
<img src="{e(image)}" alt="" style="position:absolute;left:50%;top:640px;transform:translate(-50%,-50%);width:440px;height:440px;
 object-fit:contain;filter:drop-shadow(0 24px 30px rgba(0,0,0,.25))">
<div style="position:absolute;left:130px;right:130px;bottom:150px;text-align:center;color:#fff;font-size:38px;line-height:1.4">
 &ldquo;{bold_stars(example)}&rdquo;</div>
<img class="mark" src="logo.png" alt="" style="right:96px;bottom:92px;width:48px;height:52px">"""
    return page(body, frame_bg(theme))


def app_slide(theme=None):
    """Closing slide: download the SpeakVerse app. theme=None -> white with blobs, else a frame theme."""
    dark = theme is not None
    fg = "#fff" if dark else "#222"
    phone = f"""<div style="position:absolute;left:110px;top:300px;width:380px;height:780px;border-radius:56px;background:#111;
 box-shadow:0 30px 60px rgba(0,0,0,.3);padding:18px;box-sizing:border-box">
 <div style="width:100%;height:100%;border-radius:42px;background:linear-gradient(170deg,#EEF3FF,#FFFFFF);overflow:hidden;
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;font-family:Poppins">
  <img src="logo.png" style="width:150px;height:160px;object-fit:contain" alt="">
  <div style="font-size:40px;font-weight:700;color:#1E3A8A">SpeakVerse</div>
  <div style="font-size:24px;color:#555;text-align:center;padding:0 30px;line-height:1.4">Practise speaking English every day</div>
  <div style="margin-top:20px;width:110px;height:110px;border-radius:50%;background:#2563EB;display:flex;align-items:center;
   justify-content:center;box-shadow:0 10px 24px rgba(37,99,235,.35)">
   <div style="width:26px;height:44px;border-radius:14px;background:#fff"></div></div>
  <div style="font-size:22px;color:#2563EB;font-weight:500">Tap to speak</div>
 </div></div>"""
    btn = ("display:flex;align-items:center;gap:16px;width:330px;height:96px;border-radius:20px;background:#000;color:#fff;"
           "border:2px solid #666;padding:0 26px;box-sizing:border-box")
    store = f"""<div style="position:absolute;left:560px;top:430px;right:80px;color:{fg}">
 <div style="font-size:44px;line-height:1.3">Download the<br><b>SpeakVerse app</b><br>and start speaking<br>English today.</div>
 <div style="margin-top:54px;display:flex;flex-direction:column;gap:22px">
  <div style="{btn}"><svg width="40" height="40" viewBox="0 0 24 24"><path d="M6 3l14 9-14 9z" fill="#fff"/></svg><div><div style="font-size:18px">GET IT ON</div><div style="font-size:34px;font-weight:600;line-height:1">Google Play</div></div></div>
  <div style="{btn}"><svg width="40" height="40" viewBox="0 0 24 24"><path d="M12 3v12m0 0l-5-5m5 5l5-5M5 20h14" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div><div style="font-size:18px">Download on the</div><div style="font-size:34px;font-weight:600;line-height:1">App Store</div></div></div>
 </div></div>"""
    body = (FRAME if dark else blobs(1)) + phone + store
    return page(body, frame_bg(theme) if dark else "#FFFFFF")


# ---------------------------------------------------------------------------
# List carousels (long, simple 8-10 item series; white slides, bold title,
# meaning, example in red italics, a 3D object picture). Cover = question-style
# title + a cut-out photo + "(Part N)" + Swipe.
RED = "#C0392B"


def list_cover(questions, subtitle, pose, part=None):
    """questions: 2-3 short phrases ending in '?', each <= 22 chars; subtitle <= 40 chars; pose = photo_* file."""
    q = "<br>".join(e(x) for x in questions)
    part_html = f'<div style="font-size:34px;color:#333;margin-top:34px">(Part {e(str(part))})</div>' if part else ""
    body = f"""
<div style="position:absolute;left:80px;top:110px;right:80px;font-size:92px;font-weight:700;line-height:1.12;color:#111;letter-spacing:-1px">{q}</div>
<div style="position:absolute;left:80px;top:560px;width:430px;font-size:40px;line-height:1.35;color:#222">{e(subtitle)}{part_html}</div>
<img data-bleed src="girl/{e(pose)}.png" alt="" style="position:absolute;right:0;bottom:0;height:820px;width:560px;object-fit:contain;object-position:right bottom">
<div style="position:absolute;left:80px;bottom:90px;display:flex;align-items:center;gap:14px;font-size:38px;font-weight:700;color:#111">
 Swipe <svg width="46" height="30" viewBox="0 0 46 30"><path d="M2 15h38M28 3l12 12-12 12" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div style="position:absolute;left:80px;top:52px;display:flex;align-items:center;gap:10px;font-size:26px;font-weight:500;color:#444">
 <img src="logo.png" style="width:36px;height:40px;object-fit:contain" alt="">@reel_speakverse</div>"""
    return page(body, "#FFFFFF")


def list_card(n, total, title, meaning, example, image):
    """One item. title <= 24 chars; meaning <= 70 chars; example <= 80 chars (no stars needed); image = objects/<file>.png."""
    body = f"""
<div style="position:absolute;right:70px;top:60px;font-size:26px;font-weight:500;color:#999">{n}/{total}</div>
<div style="position:absolute;left:80px;right:80px;top:110px">
 <div style="font-size:72px;font-weight:700;color:#111;line-height:1.1;letter-spacing:-1px">{e(title)}</div>
 <div style="font-size:40px;color:#333;margin-top:22px;line-height:1.4">{e(meaning)}</div>
 <div style="font-size:40px;color:{RED};font-style:italic;margin-top:26px;line-height:1.4">&ldquo;{e(example)}&rdquo;</div>
</div>
<img src="{e(image)}" alt="" style="position:absolute;left:50%;bottom:150px;transform:translateX(-50%);width:460px;height:460px;object-fit:contain;
 filter:drop-shadow(0 22px 26px rgba(0,0,0,.18))">
<div style="position:absolute;left:80px;bottom:60px;display:flex;align-items:center;gap:10px;font-size:24px;color:#888">
 <img src="logo.png" style="width:30px;height:33px;object-fit:contain" alt="">@reel_speakverse</div>"""
    return page(body, "#FFFFFF")
