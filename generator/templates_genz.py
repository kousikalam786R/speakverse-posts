"""SpeakVerse "Gen Z" post templates.

Bright pastel gradient cards with a recurring girl character (Microsoft Fluent Emoji 3D,
MIT licence, files in girl/) and chat-bubble examples. 1080x1350 (4:5).
Reuses fonts, page size and the handle tag from templates_v2.
"""
import html
import templates_v2 as V

W, H = V.W, V.H
e = html.escape
VIOLET = "#3B1C78"
PINK = "#FF4D8D"
LIME = "#DDF46A"
LILAC = "#EDE4FF"
BLUSH = "#FFE3EE"
PHOTO_SCALE = 1.25
PHOTOS = ["photo_cheer", "photo_surprised"]  # real Pexels photos (free licence), cut out
POSES = ["tipping_hand", "raising_hand", "shrugging", "facepalming", "gesturing_ok", "gesturing_no",
         "pouting", "frowning", "technologist", "heart_hands", "dancing"]

POPPINS = """
@font-face{font-family:Poppins;src:url(fonts/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Bold.ttf);font-weight:700}
"""


def page(body, bg=None):
    bg = bg or f"linear-gradient(160deg,{LILAC} 0%,#F6E9FF 45%,{BLUSH} 100%)"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{V.FONTS}{POPPINS}
html,body{{margin:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Poppins,sans-serif;color:{VIOLET};background:{bg}}}
.d{{font-family:Fraunces,serif;font-weight:900;letter-spacing:-1px}}
.tag{{position:absolute;top:56px;right:64px;display:flex;align-items:center;gap:12px;font-size:28px;font-weight:500;color:{VIOLET}}}
.tag img{{width:46px;height:50px;object-fit:contain}}
.pill{{display:inline-block;border-radius:999px;padding:10px 30px;font-weight:700}}
.girl{{position:absolute;object-fit:contain;filter:drop-shadow(0 18px 30px rgba(59,28,120,.18))}}
.blob{{position:absolute;border-radius:50%;background:rgba(255,255,255,.65)}}
.bub{{max-width:660px;padding:24px 36px;border-radius:40px;font-size:44px;line-height:1.3;font-weight:500}}
.in{{background:#fff;color:#2A2A2E;border-bottom-left-radius:10px;align-self:flex-start;box-shadow:0 6px 18px rgba(59,28,120,.08)}}
.out{{background:{VIOLET};color:#fff;border-bottom-right-radius:10px;align-self:flex-end}}
.out b{{color:{LIME}}}
</style></head><body><div style="position:relative;width:{W}px;height:{H}px">{body}</div></body></html>"""


def tag():
    return f'<div class="tag"><img src="logo.png" alt="">{e(V.HANDLE)}</div>'


def girl(pose, size, right=None, left=None, bottom=-20, center=False, maxw=None):
    """pose: a file name in girl/. 3D poses are square (size = width = height);
    photo_* poses are real cut-out photos, drawn at height size*PHOTO_SCALE with natural width."""
    pos = f"right:{right}px" if right is not None else f"left:{left}px"
    if center:
        pos = "left:50%;transform:translateX(-50%)"
    if pose.startswith("photo_"):
        dims = f"height:{int(size * PHOTO_SCALE)}px;width:auto"
        if maxw:
            pos_x = "right" if (right is not None and not center) else ("center" if center else "left")
            dims = (f"height:{int(size * PHOTO_SCALE)}px;width:{maxw}px;object-fit:contain;"
                    f"object-position:{pos_x} bottom")
    else:
        dims = f"width:{size}px;height:{size}px"
    return f'<img class="girl" data-bleed src="girl/{e(pose)}.png" style="{dims};{pos};bottom:{bottom}px" alt="">'


def cover(title1, title2, sub, pose="tipping_hand", cta="Swipe"):
    """Carousel cover. title1 (violet) + title2 (pink) <= 10 chars each; sub <= 34 chars."""
    body = f"""{tag()}
<div style="position:absolute;left:80px;top:150px;right:80px">
 <div class="d" style="font-size:176px;line-height:.95">{e(title1)}<br><span style="color:{PINK}">{e(title2)}</span></div>
 <div class="pill" style="background:{LIME};font-size:40px;margin-top:40px;position:relative;z-index:3">{e(sub)}</div>
</div>
<div class="blob" data-bleed style="width:760px;height:760px;right:-120px;bottom:-260px"></div>
{girl(pose, 640, right=-10, bottom=-60, maxw=640) if pose.startswith("photo_") else girl(pose, 760, right=0, bottom=-60)}
<div class="pill" style="position:absolute;left:80px;bottom:70px;background:{VIOLET};color:#fff;font-size:36px">{e(cta)} &rarr;</div>"""
    return page(body)


def word(n, total, term, gloss, meaning, chat, pose="shrugging"):
    """One slang word.
    term <= 12 chars; gloss <= 22 chars (e.g. "= charm"); meaning <= 70 chars;
    chat: [{"from":"in"|"out","text":"..."}] 2-3 bubbles, <= 45 chars each; wrap the slang word in *stars* to highlight it.
    """
    photo = pose.startswith("photo_")
    bubbles = ""
    for c in chat:
        t = e(c["text"])
        parts = t.split("*")
        t = "".join(f"<b>{p}</b>" if i % 2 else p for i, p in enumerate(parts))
        bubbles += f'<div class="bub {"out" if c.get("from") == "out" else "in"}"{' style="max-width:590px"' if photo else ''}>{t}</div>'
    body = f"""{tag()}
<div class="pill" style="position:absolute;left:80px;top:52px;background:#fff;font-size:30px">{n}/{total}</div>
<div style="position:absolute;left:80px;right:80px;top:170px">
 <div class="d" style="font-size:168px;line-height:1">{e(term)}</div>
 <div style="font-size:58px;font-weight:700;color:{PINK};margin-top:18px">{e(gloss)}</div>
 <div style="font-family:Lora,serif;font-size:46px;line-height:1.4;color:#3A3550;margin-top:22px;max-width:900px">{e(meaning)}</div>
 <div style="display:flex;flex-direction:column;gap:26px;margin-top:56px;max-width:{600 if photo else 720}px;position:relative;z-index:2">{bubbles}</div>
</div>
{girl(pose, 560, right=10, bottom=-30, maxw=480) if photo else girl(pose, 470, right=-20, bottom=-30)}"""
    return page(body)


def ending(question, line2, pose="raising_hand", line3="Practise speaking on SpeakVerse"):
    """Closing slide. question <= 30 chars; line2 <= 24 chars; line3 <= 36 chars."""
    body = f"""{tag()}
<div style="position:absolute;left:80px;right:80px;top:200px;text-align:center">
 <div class="d" style="font-size:118px;line-height:1.02">{e(question)}</div>
 <div class="pill" style="background:{LIME};font-size:46px;margin-top:44px">{e(line2)}</div>
 <div style="font-size:36px;font-weight:500;margin-top:30px;color:#5B4C8A">{e(line3)}</div>
</div>
<div class="blob" data-bleed style="width:640px;height:640px;left:220px;bottom:-240px"></div>
{girl(pose, 540, bottom=-40, center=True, maxw=700) if pose.startswith("photo_") else girl(pose, 600, bottom=-40, center=True)}"""
    return page(body)


def bubbles_html(chat, maxw=590):
    out = ""
    for c in chat:
        parts = e(c["text"]).split("*")
        t = "".join(f"<b>{p}</b>" if i % 2 else p for i, p in enumerate(parts))
        out += f'<div class="bub {"out" if c.get("from") == "out" else "in"}" style="max-width:{maxw}px">{t}</div>'
    return out


def versus(label1, text1, label2, text2, pose="photo_surprised", title=None, chat=None):
    """Normal vs Gen Z single post. labels <= 12 chars; text1 <= 22 chars; text2 <= 18 chars;
    chat: optional 2 bubbles (<= 32 chars each, *stars* highlight) shown bottom-left as an example."""
    head = f'<div class="d" style="font-size:64px;margin-bottom:40px">{e(title)}</div>' if title else ""
    body = f"""{tag()}
<div style="position:absolute;left:80px;right:80px;top:170px">{head}
 <div class="pill" style="background:#fff;font-size:38px">{e(label1)}</div>
 <div class="d" style="font-size:92px;line-height:1.05;margin:22px 0 56px;color:#6B6290">{e(text1)}</div>
 <div class="pill" style="background:{PINK};color:#fff;font-size:38px">{e(label2)}</div>
 <div class="d" style="font-size:104px;line-height:1.05;margin-top:22px;max-width:620px">{e(text2)}</div>
</div>
{girl(pose, 600, right=-10, bottom=-30, maxw=500) if pose.startswith("photo_") else girl(pose, 520, right=-20, bottom=-30)}
{f'<div style="position:absolute;left:80px;bottom:110px;width:600px;display:flex;flex-direction:column;gap:22px;z-index:2">{bubbles_html(chat, 560)}</div>' if chat else ""}"""
    return page(body)
