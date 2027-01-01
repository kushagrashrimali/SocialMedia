"""Single image for premium grocery stores: a half-packed bag, and the points already on the phone. Type: Newsreader + Poppins. Ground: ochre. Bag photo: Pexels 31031843."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "_common"))
from common import RESET, render

CSS = RESET + """
@font-face{font-family:D;src:url(assets/d.woff2)}
@font-face{font-family:S;src:url(assets/s.woff2)}
@font-face{font-family:H;src:url(assets/h.woff2)}
@font-face{font-family:P;src:url(assets/poppins-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:P;src:url(assets/poppins-latin-600-normal.woff2);font-weight:600}
body{font-family:P,sans-serif;font-weight:500}
.d{font-family:D;line-height:1.02;white-space:nowrap}.d i{font-family:S;font-style:normal}
.grain{opacity:.10;mix-blend-mode:multiply}
"""
def frame(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body><div class="slide">{body}<div class="grain"></div></div></body></html>'
slides = [frame(".slide{background:radial-gradient(75% 60% at 48% 62%,#ecc988,#d3a455 58%,#b4823a);color:#2c1a08}", '''
  <div class="abs d" style="left:70px;top:76px;font-size:104px;letter-spacing:-.03em;line-height:1"><i>Bag not packed yet?</i></div>
  <div class="abs d" style="left:72px;top:196px;font-size:82px;letter-spacing:-.025em;line-height:1.04">Your customer already<br>has 20 points.</div>
  <div class="abs" style="left:76px;top:392px;width:920px;font-size:31px;line-height:1.45">Scan their pass. The points show on their lock screen<br>within seconds. No app needed.</div>
  <div class="abs" style="left:-30px;top:1222px;width:1080px;height:90px;border-radius:50%;background:radial-gradient(closest-side,rgba(70,35,0,.5),transparent)"></div>
  <img class="abs" src="assets/bag.webp" style="left:-34px;top:452px;width:1040px;filter:drop-shadow(-14px 12px 18px rgba(80,40,0,.35))">
  <div class="abs" style="left:690px;top:694px;width:316px;height:576px;border-radius:54px;padding:9px;background:linear-gradient(120deg,#77716b,#24211f 22%,#4a4541 60%,#191715);transform:rotate(5deg);box-shadow:-20px 28px 40px -6px rgba(70,35,0,.6)"><div style="position:relative;height:100%;border-radius:46px;background:linear-gradient(170deg,#3f5a4a,#22382d 55%,#15251d);color:#fff;text-align:center;padding-top:70px"><div style="position:absolute;left:50%;top:14px;width:84px;height:24px;margin-left:-42px;border-radius:12px;background:#050505"></div>
    <div style="font-size:18px;opacity:.9">Friday 8 January</div><div style="font-weight:600;font-size:78px;line-height:1.1">6:42</div>
    <div style="margin:44px 11px 0;border-radius:24px;background:rgba(255,255,255,.93);color:#1d1a17;padding:16px 15px;text-align:left"><div style="font-size:16px;color:#5f5a54;white-space:nowrap">Marigold Lane Grocers</div><div style="font-weight:600;font-size:37px;line-height:1.25;color:#22503a;white-space:nowrap">+20 points</div><div style="font-size:17px">Your balance is now 180</div></div></div></div>
  <img class="abs" src="assets/logo-full.png" style="left:916px;top:88px;width:112px">
  <div class="abs" style="left:918px;top:1312px;font-size:17px;opacity:.75">Example store</div>''')]
render(slides, HERE, "grocery-bag", sys.argv[1:])
