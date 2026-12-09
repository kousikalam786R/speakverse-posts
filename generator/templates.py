import sys
HEAD='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,500;0,600;0,800;1,400&amp;display=swap" rel="stylesheet">
<style>
body{margin:0}
</style>
</helmet>
'''
TAIL='''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":%d,"height":1080}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
'''
LOGO="/_blob/30e8a172987705b19de27520357195ff"
def footer(dark):
    c1='#0B1F3A' if dark else '#FFFFFF'; c2='#3D5170' if dark else '#E3EEFC'
    return f'''<div style="display: flex; align-items: center; gap: 20px">
<img src="{LOGO}" alt="SpeakVerse logo" style="width: 64px; height: 72px; object-fit: contain; background: #FFFFFF; border-radius: 16px; padding: 6px">
<div style="display: flex; flex-direction: column">
<span style="font-size: 30px; font-weight: 600; color: {c1}">SpeakVerse</span>
<span style="font-size: 22px; color: {c2}">Practise speaking English daily · Play Store &amp; App Store</span>
</div>
</div>
'''
X='<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
V='<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7"/></svg>'
def mistake(title,wrong,right,tip):
    def card(bg,ic,icbg,lab,labc,txt):
        return f'''<div style="background: {bg}; border-radius: 28px; padding: 28px 36px; display: flex; align-items: center; gap: 28px">
<div style="width: 72px; height: 72px; flex: none; border-radius: 999px; background: {icbg}; display: flex; align-items: center; justify-content: center">{ic}</div>
<div style="display: flex; flex-direction: column; gap: 4px">
<span style="font-size: 22px; font-weight: 600; letter-spacing: 2px; color: {labc}">{lab}</span>
<span style="font-size: 40px; line-height: 1.3; font-weight: 600; color: #0B1F3A">{txt}</span>
</div>
</div>
'''
    body=f'''<div style="width: 1080px; height: 1080px; box-sizing: border-box; padding: 64px 80px; background: #F2F7FE; font-family: Poppins, sans-serif; color: #0B1F3A; display: flex; flex-direction: column; justify-content: space-between">
<div style="display: flex; flex-direction: column; gap: 22px">
<div style="align-self: flex-start; background: #0067DD; color: #FFFFFF; font-weight: 600; font-size: 26px; letter-spacing: 3px; padding: 12px 28px; border-radius: 999px">COMMON MISTAKE</div>
<h1 style="margin: 0; font-size: 72px; line-height: 1.1; font-weight: 800; letter-spacing: -1.5px">Stop saying this!</h1>
</div>
<div style="display: flex; flex-direction: column; gap: 22px">
{card('#FCE8E6',X,'#C5221F','DON’T SAY','#A50E0E',wrong)}{card('#E6F4EA',V,'#137333','SAY','#0D652D',right)}</div>
<div style="background: #FFFFFF; border-radius: 28px; padding: 30px 36px; font-size: 28px; line-height: 1.4; color: #24344F"><strong style="color: #0058BE">Why?</strong> {tip}</div>
{footer(True)}</div>
'''
    return HEAD%(title)+body+TAIL%1080

def carousel(title,pill,cover_h1,cover_sub,list_h,items,cta_h,cta_p):
    slide='width: 1080px; height: 1080px; flex: none; box-sizing: border-box; padding: 64px 80px; display: flex; flex-direction: column; justify-content: space-between'
    swipe='<div style="align-self: flex-end; display: flex; align-items: center; gap: 12px; font-size: 26px; font-weight: 600">Swipe <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>'
    rows=''
    for i,(ph,mn) in enumerate(items,1):
        rows+=f'''<div style="display: flex; align-items: center; gap: 28px">
<div style="width: 64px; height: 64px; flex: none; border-radius: 999px; background: #0067DD; color: #FFFFFF; font-size: 28px; font-weight: 600; display: flex; align-items: center; justify-content: center">{i}</div>
<div style="display: flex; flex-direction: column">
<span style="font-size: 36px; line-height: 1.3; font-weight: 600">{ph}</span>
<span style="font-size: 24px; line-height: 1.4; color: #3D5170">{mn}</span>
</div>
</div>
'''
    body=f'''<div style="width: 3240px; height: 1080px; display: flex; font-family: Poppins, sans-serif">
<div style="{slide}; background: #0067DD; color: #FFFFFF">
<div style="align-self: flex-start; background: #FFC531; color: #0B1F3A; font-weight: 600; font-size: 26px; letter-spacing: 3px; padding: 12px 28px; border-radius: 999px">{pill}</div>
<div style="display: flex; flex-direction: column; gap: 28px">
<h1 style="margin: 0; font-size: 104px; line-height: 1.08; font-weight: 800; letter-spacing: -2.5px">{cover_h1}</h1>
<p style="margin: 0; font-size: 40px; color: #E3EEFC">{cover_sub}</p>
</div>
{swipe}
</div>
<div style="{slide}; background: #F2F7FE; color: #0B1F3A">
<h2 style="margin: 0; font-size: 56px; line-height: 1.15; font-weight: 800; letter-spacing: -1px">{list_h}</h2>
<div style="display: flex; flex-direction: column; gap: 24px">
{rows}</div>
{footer(True)}</div>
<div style="{slide}; background: #0067DD; color: #FFFFFF">
<div style="align-self: flex-start; background: #FFC531; color: #0B1F3A; font-weight: 600; font-size: 26px; letter-spacing: 3px; padding: 12px 28px; border-radius: 999px">YOUR TURN</div>
<div style="display: flex; flex-direction: column; gap: 28px">
<h2 style="margin: 0; font-size: 88px; line-height: 1.1; font-weight: 800; letter-spacing: -2px">{cta_h}</h2>
<p style="margin: 0; font-size: 36px; line-height: 1.4; color: #E3EEFC">{cta_p}</p>
<div style="align-self: flex-start; background: #FFFFFF; color: #0058BE; font-size: 30px; font-weight: 600; padding: 20px 36px; border-radius: 999px">Download SpeakVerse · Play Store &amp; App Store</div>
</div>
{footer(False)}</div>
</div>
'''
    return HEAD%(title)+body+TAIL%3240

def speaking(title,prompt,qs):
    lis=''.join(f'<li style="margin: 0">{q}</li>\n' for q in qs)
    body=f'''<div style="width: 1080px; height: 1080px; box-sizing: border-box; padding: 64px 80px; background: #0B1F3A; font-family: Poppins, sans-serif; color: #FFFFFF; display: flex; flex-direction: column; justify-content: space-between">
<div style="display: flex; flex-direction: column; gap: 24px">
<div style="align-self: flex-start; background: #FFC531; color: #0B1F3A; font-weight: 600; font-size: 26px; letter-spacing: 3px; padding: 12px 28px; border-radius: 999px">SPEAKING PRACTICE</div>
<p style="margin: 0; font-size: 34px; font-weight: 500; color: #8FBCF7">Talk for 60 seconds:</p>
<h1 style="margin: 0; font-size: 68px; line-height: 1.15; font-weight: 800; letter-spacing: -1.5px">{prompt}</h1>
</div>
<div style="background: #13305A; border-radius: 28px; padding: 28px 40px; display: flex; flex-direction: column; gap: 12px">
<span style="font-size: 24px; font-weight: 600; letter-spacing: 2px; color: #FFC531">USE THESE QUESTIONS</span>
<ul style="margin: 0; padding-left: 32px; font-size: 30px; line-height: 1.4; display: flex; flex-direction: column; gap: 8px">
{lis}</ul>
</div>
<div style="display: flex; align-items: center; justify-content: space-between; gap: 24px">
{footer(False)}<div style="background: #0067DD; color: #FFFFFF; font-size: 24px; font-weight: 600; padding: 16px 28px; border-radius: 999px; flex: none">Record it on SpeakVerse</div>
</div>
</div>
'''
    return HEAD%(title)+body+TAIL%1080
