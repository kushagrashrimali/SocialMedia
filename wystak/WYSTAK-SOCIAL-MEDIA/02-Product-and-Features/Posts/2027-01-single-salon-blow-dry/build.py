"""Single image for salons: a real messy bun with the phone and its pass still tucked in. Type: Playfair Display + Poppins. Ground: dusty blue.
Hair photo: Pexels 8092943."""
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
BG = ".slide{background:radial-gradient(75% 60% at 55% 55%,#c4d0d8,#9fb1bd 60%,#7f94a3);color:#13212c}"
slides = [frame(BG, '''
  <div class="abs d" style="left:72px;top:78px;font-size:106px;letter-spacing:-.02em">The blow-dry won't<br>survive <i>Monday.</i></div>
  <div class="abs d" style="left:74px;top:318px;font-size:66px;color:#fffaf2">Your salon's pass will.</div>
  <div class="abs" style="left:598px;top:424px;width:300px;height:560px;border-radius:50px;padding:9px;background:linear-gradient(120deg,#77716b,#24211f 22%,#4a4541 60%,#191715);transform:rotate(11deg);box-shadow:-20px 34px 44px -8px rgba(20,35,48,.55)"><div style="position:relative;height:100%;border-radius:42px;background:linear-gradient(165deg,#f6f4f1,#ded9d2);padding:62px 13px 0"><div style="position:absolute;left:50%;top:14px;width:80px;height:23px;margin-left:-40px;border-radius:12px;background:#0a0a0a"></div>
    <div style="height:222px;border-radius:20px;background:linear-gradient(150deg,#7c2f45,#4d1426);color:#fdeee6;padding:20px 20px;box-shadow:0 12px 18px -8px rgba(60,10,25,.6)"><div style="font-family:D;font-size:26px;line-height:1.05;white-space:nowrap">The Saffron Room</div><div style="font-size:16px;margin-top:16px;opacity:.85">Points</div><div style="font-family:D;font-size:60px;line-height:1">240</div></div></div></div>
  <img class="abs" src="assets/hair.webp" style="left:-60px;top:418px;width:1180px;filter:contrast(1.06) saturate(1.05) drop-shadow(0 10px 18px rgba(20,35,48,.35))">
  <div class="abs" style="left:76px;top:470px;width:320px;font-size:29px;line-height:1.45">It stays in<br>Apple Wallet or<br>Google Wallet.<br>No app needed.</div>
  <img class="abs" src="assets/logo-full.png" style="left:62px;top:1172px;width:140px">
  <div class="abs" style="right:40px;top:1306px;font-size:17px;opacity:.75">Example salon</div>''')]
render(slides, HERE, "salon-blow-dry", sys.argv[1:])
