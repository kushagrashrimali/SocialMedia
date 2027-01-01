"""Single image for salons: a real amber bottle whose label says "Repeat visit". Type: Bodoni Moda + Nothing You Could Do + Poppins. Ground: clay rose.
Bottle photo: Pexels 8167117."""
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
BG = ".slide{background:radial-gradient(70% 60% at 68% 48%,#e9bba9,#d3937f 60%,#b8705e);color:#35120c}.step{display:flex;align-items:baseline;gap:18px;font-family:D;font-size:56px;line-height:1.38}.step b{font:500 24px P;color:#a2523f;width:18px}"
slides = [frame(BG, '''
  <div class="abs" style="left:470px;top:1236px;width:640px;height:80px;border-radius:50%;background:radial-gradient(closest-side,rgba(60,15,5,.6),transparent)"></div>
  <img class="abs" src="assets/bottle.webp" style="left:402px;top:66px;height:1250px;filter:drop-shadow(-26px 20px 30px rgba(70,20,8,.35))">
  <div class="abs" style="left:541px;top:690px;width:397px;height:436px;background:linear-gradient(90deg,#c9bfae,#ece6da 14%,#fbf8f1 34%,#f6f1e7 66%,#ded6c8 88%,#b5a998);box-shadow:0 1px 3px rgba(0,0,0,.4);padding:44px 0 0 58px">
    <div style="font-size:19px;letter-spacing:.22em;color:#a2523f;margin-bottom:16px">HOW TO USE</div>
    <div class="step"><b>1</b>Lather</div><div class="step"><b>2</b>Rinse</div><div class="step"><b>3</b>Repeat</div>
    <div style="position:absolute;left:168px;top:318px;font-family:H;font-size:72px;line-height:1;color:#c2281b;transform:rotate(-7deg)">visit</div>
    <svg style="position:absolute;left:86px;top:296px" width="200" height="26" fill="none" stroke="#c2281b" stroke-width="4.5" stroke-linecap="round"><path d="M6 14 C60 6 130 8 186 5"/></svg></div>
  <div class="abs" style="left:541px;top:690px;width:397px;height:436px;background:linear-gradient(90deg,rgba(40,15,5,.28),transparent 16%,rgba(255,255,255,.06) 30%,transparent 40%,transparent 82%,rgba(40,15,5,.32))"></div>
  <div class="abs d" style="left:72px;top:92px;font-size:124px">Lather.<br>Rinse.</div>
  <div class="abs d" style="left:74px;top:400px;font-size:68px;line-height:1.12">Don't let<br>your client<br>forget</div>
  <div class="abs d" style="left:70px;top:634px;font-size:112px;color:#fff6ee"><i>the<br>repeat.</i></div>
  <div class="abs" style="left:76px;top:1160px;width:340px;font-size:32px;line-height:1.45">Give every client<br>a reason to<br>come back.</div>''')]
render(slides, HERE, "salon-repeat", sys.argv[1:])
