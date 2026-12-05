#!/usr/bin/env python3
"""Render the Iryna Zarutska memorial X ads (family-released portrait only; never any frame from the attack video, nothing graphic, no suspect imagery).
Usage: python3 scripts/make_ads.py [site_url]. Output: ads/*.png at 1200x675 and 1080x1080."""
import os, sys, shutil, html
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = sys.argv[1] if len(sys.argv) > 1 else "(link in post)"
PHOTO = "file://" + os.path.join(ROOT, "ads", "img", "iryna-zarutska-portrait.jpg")
FLAG = "file://" + os.path.join(ROOT, "assets", "flag.svg")
CSS = """
*{box-sizing:border-box}body{margin:0;width:%(w)dpx;height:%(h)dpx;overflow:hidden;position:relative;font-family:'Oswald','Impact','Arial Narrow',sans-serif;color:#fff}
.bg{position:absolute;inset:0;background:#0a1f44}
.str{position:absolute;left:0;right:0;bottom:0;height:%(sh)dpx;background:repeating-linear-gradient(180deg,#b22234 0 %(s)dpx,#fff %(s)dpx %(s2)dpx)}
.stars{display:%(stdisp)s;position:absolute;right:%(pad)dpx;top:%(pad)dpx;font-size:%(st)dpx;letter-spacing:8px;opacity:.9}
.wrap{position:absolute;left:%(pad)dpx;right:%(pad)dpx;top:%(top)dpx}
.kick{font-family:Arial,sans-serif;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:#ffd6d9;font-size:%(k)dpx}
.name{font-size:%(n)dpx;line-height:1;text-transform:uppercase;margin:.12em 0 .05em;letter-spacing:1px}
.date{font-family:Arial,sans-serif;font-size:%(d)dpx;font-weight:700;color:#fff}
.dove{font-size:%(d)dpx}
.line{width:120px;height:6px;background:#b22234;margin:.6em 0}
.head{font-size:%(hd)dpx;line-height:1.05;text-transform:uppercase}
.head em{font-style:normal;color:#ff4d5e}
.cta{position:absolute;left:%(pad)dpx;bottom:%(cb)dpx;background:#fff;color:#0a1f44;font-size:%(c)dpx;padding:.25em .6em;font-weight:700;text-transform:uppercase;box-shadow:0 6px 20px #0006}
.flag{position:absolute;right:%(pad)dpx;%(fpos)s;width:%(fw)dpx;border:3px solid #fff}
.cand{position:absolute;inset:0;background:radial-gradient(circle at 80%% 30%%,#1f3d7a 0,#0a1f44 60%%)}
.seal{position:absolute;right:%(pad)dpx;bottom:%(sealb)dpx;display:flex;align-items:center;gap:8px;background:#fff;color:#0a1f44;border-radius:999px;padding:4px 14px 4px 6px;font-size:%(sealf)dpx;text-transform:uppercase;letter-spacing:1px;font-weight:700}.seal img{width:%(sealw)dpx;border:0}
.src{position:absolute;left:%(pad)dpx;bottom:%(srcb)dpx;font-family:Arial,sans-serif;font-size:%(sr)dpx;color:#c9d3e8}
.photo{position:absolute;%(phpos)s;width:%(phw)dpx;height:%(phw)dpx;border-radius:%(phr)dpx;overflow:hidden;border:6px solid #fff;box-shadow:0 18px 50px #0009,0 0 0 8px #b2223466}
.photo img{width:100%%;height:100%%;object-fit:cover;object-position:50%% 35%%;display:block}
.credit{position:absolute;left:50%%;bottom:10px;transform:translateX(-50%%);white-space:nowrap;font-family:Arial,sans-serif;font-size:%(crf)dpx;color:#fff;background:#0a1f44cc;padding:3px 12px;border-radius:999px}
.wrap{right:%(wrapr)dpx}
%(sqx)s
"""
ADS = {
 "a1-buried": dict(kick="In memory", head="They buried her story.<br><em>We won't.</em>", cta="See what they're not telling you →"),
 "a2-silence": dict(kick="Charlotte, NC · LYNX Blue Line", head="National media waited<br><em>more than two weeks.</em>", cta="See the coverage timeline →"),
 "a3-remember": dict(kick="Ukrainian refugee · age 23", head="Say her name.<br><em>Read what they skipped.</em>", cta="Today's Blackout Report →"),
}
def page(w, h, a):
    sq = w == h
    v = dict(w=w, h=h, pad=60 if not sq else 70, top=70 if not sq else 230, k=26 if not sq else 30, n=96 if not sq else 120, d=34 if not sq else 40,
             hd=60 if not sq else 92, c=34 if not sq else 40, cb=70 if not sq else 120, fw=150 if not sq else 170, sh=60 if not sq else 70, s=10, st=40, srcb=20 if not sq else 84, sr=18 if not sq else 22)
    v["s2"] = v["s"] * 2
    if sq: v.update(phw=360, phr=48, phpos="left:70px;top:56px", crf=15, wrapr=70, top=450, n=100, hd=72, d=36, k=26)
    else: v.update(phw=330, phr=44, phpos="right:60px;top:60px", crf=15, wrapr=60+330+36, n=84, hd=56)
    v.update(sealb=(v["cb"] + 90) if not sq else (v["cb"] + 110), sealf=22 if not sq else 28, sealw=34 if not sq else 42); v["sealb"] = v["sealb"]; v["sqx"] = ".seal{top:78px;bottom:auto}" if sq else ""; v["fpos"] = "top:70px" if sq else "bottom:%dpx" % v["cb"]; v["stdisp"] = "none" if sq else "block"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS % v}</style></head><body><div class="cand"></div><div class="photo"><img src="{PHOTO}" alt="Portrait of Iryna Zarutska"><span class="credit">Photo: family via James Funeral Home</span></div>
<div class="wrap"><div class="kick">{a['kick']}</div><div class="name">Iryna Zarutska</div><div class="date"><span class="dove">🕊</span> Aug 22, 2025</div><div class="line"></div><div class="head">{a['head']}</div></div>
<div class="cta">{html.escape(a['cta'])} {html.escape(SITE)}</div><img class="flag" src="{FLAG}" style="{"display:none" if sq else ""}"><div class="seal"><img src="{FLAG}">No Targets. Just Truth.</div><div class="src">Coverage dates: see the site's sourced timeline.</div><div class="str"></div></body></html>"""
exe = shutil.which("google-chrome") or shutil.which("chromium")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    for key, a in ADS.items():
        for (w, h) in [(1200, 675), (1080, 1080)]:
            f = os.path.join(ROOT, "ads", f"iryna-{key}-{w}x{h}")
            open(f + ".html", "w").write(page(w, h, a))
            pg = b.new_page(viewport={"width": w, "height": h}); pg.goto("file://" + f + ".html"); pg.wait_for_timeout(300)
            pg.screenshot(path=f + ".png"); pg.close(); print(f + ".png")
    b.close()
