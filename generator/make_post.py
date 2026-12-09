"""Render one SpeakVerse Instagram post to 1080x1080 PNG(s).

Usage:  python3 make_post.py spec.json OUT_DIR
spec.json examples:
 {"type":"word","word":"Eloquent","pron":"/ˈel.ə.kwənt/","pos":"adjective",
  "meaning":"...","example":"..."}
 {"type":"mistake","wrong":"...","right":"...","tip":"... (may use <em>)"}
 {"type":"speaking","prompt":"...","questions":["...","...","..."]}
 {"type":"carousel","pill":"MINI LESSON","cover_h1":"...","cover_sub":"...",
  "list_h":"...","items":[["phrase","meaning"],...],"cta_h":"...","cta_p":"..."}
Keep text lengths close to the Week 1 examples so everything fits.
Carousels have 3-5 items. Writes slide1..3.png for carousels, post.png otherwise.
"""
import json, os, re, sys, asyncio, html
from PIL import Image
from playwright.async_api import async_playwright
import templates as T

HERE = os.path.dirname(os.path.abspath(__file__))

def word_html(s):
    tpl = open(os.path.join(HERE, 'word_template.html')).read()
    e = html.escape
    return (tpl.replace('{{WORD}}', e(s['word'])).replace('{{PRON}}', e(s['pron']))
            .replace('{{POS}}', e(s['pos'])).replace('{{MEANING}}', e(s['meaning']))
            .replace('{{EXAMPLE}}', e(s['example'])))

def build(s):
    t = s['type']
    if t == 'word': return word_html(s), 1080
    if t == 'mistake': return T.mistake('Common mistake', s['wrong'], s['right'], s['tip']), 1080
    if t == 'speaking': return T.speaking('Speaking practice', s['prompt'], s['questions']), 1080
    if t == 'carousel':
        return T.carousel('Carousel', s['pill'], s['cover_h1'], s['cover_sub'], s['list_h'],
                          [tuple(i) for i in s['items']], s['cta_h'], s['cta_p']), 3240
    raise SystemExit('unknown type ' + t)

FONTS = '''<style>
@font-face{font-family:Poppins;src:url(fonts/Poppins-Regular.ttf);font-weight:400}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Italic.ttf);font-weight:400;font-style:italic}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:Poppins;src:url(fonts/Poppins-Bold.ttf);font-weight:600 900}
</style>'''

def plain(s):
    s = s.replace('<script src="./support.js"></script>', '')
    s = re.sub(r'<link[^>]*>', '', s)
    for tag in ('<x-dc>', '</x-dc>', '<helmet>', '</helmet>'): s = s.replace(tag, '')
    s = re.sub(r'<script type="text/x-dc".*?</script>', '', s, flags=re.S)
    s = s.replace(T.LOGO, 'logo.png')
    return s.replace('</head>', FONTS + '</head>')

async def render(page_html, width, out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(HERE, '_render.html'); open(path, 'w').write(page_html)
    async with async_playwright() as p:
        exe = next((x for x in ['/usr/bin/google-chrome', '/usr/bin/chromium'] if os.path.exists(x)), None)
        b = await p.chromium.launch(**({'executable_path': exe} if exe else {}), args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': width, 'height': 1080})
        await pg.goto('file://' + path); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        # overflow check: content must not spill past 1080px tall
        h = await pg.evaluate('document.body.scrollHeight')
        shot = os.path.join(out, '_full.png'); await pg.screenshot(path=shot)
        await b.close()
    os.remove(path)
    if h > 1085: print(f'WARNING: content is {h}px tall (over 1080) - shorten the text', file=sys.stderr)
    im = Image.open(shot)
    if width == 1080: im.save(os.path.join(out, 'post.png'))
    else:
        for i in range(3): im.crop((i*1080, 0, (i+1)*1080, 1080)).save(os.path.join(out, f'slide{i+1}.png'))
    os.remove(shot)

if __name__ == '__main__':
    spec = json.load(open(sys.argv[1])); out = os.path.abspath(sys.argv[2])
    h, w = build(spec)
    asyncio.run(render(plain(h), w, out))
    print('wrote', sorted(os.listdir(out)))
