"""Single image for salons: wedding flowers that have dried, with a bridal appointment tag and an empty next visit. Type: Cormorant Garamond + Poppins. Ground: blush. Flower photo: Pexels 33448490."""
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
slides = [frame(".slide{background:radial-gradient(80% 65% at 60% 50%,#f6e3da,#e6c6bb 60%,#cfa398);color:#3d1420}", '''
  <img class="abs" src="assets/roses.jpg" style="left:262px;top:228px;width:900px;mix-blend-mode:multiply;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 130px)">
  <div class="abs d" style="left:70px;top:72px;font-size:118px;letter-spacing:-.03em;line-height:.94">Don't lose your<br>wedding season<br>clients in <i style="color:#a3203f">February.</i></div>
  <svg class="abs" style="left:400px;top:640px" width="260" height="170" fill="none" stroke="#8a5a4a" stroke-width="3"><path d="M21 149 C40 80 130 70 226 16"/></svg>
  <div class="abs" style="left:74px;top:772px;width:392px;height:272px;border-radius:6px;background:linear-gradient(160deg,#fffdf7,#f1e6d6);transform:rotate(-5deg);box-shadow:-10px 22px 28px -6px rgba(90,30,30,.45);padding:36px 36px"><div style="position:absolute;right:26px;top:22px;width:18px;height:18px;border-radius:50%;background:#dcb9ad;box-shadow:inset 0 2px 3px rgba(0,0,0,.35)"></div>
    <div style="font-size:17px;letter-spacing:.2em;color:#a3203f">BRIDAL HAIR</div><div style="font-family:D;font-size:52px;line-height:1.1;margin-top:4px">12 December</div>
    <div style="font-size:22px;margin-top:28px">Next visit:</div><div style="position:relative;border-bottom:2.5px solid #3d1420;height:42px"><span style="position:absolute;left:112px;top:-34px;font-family:H;font-size:78px;line-height:1;color:#a3203f">?</span></div></div>
  <div class="abs" style="left:76px;top:1112px;width:400px;font-size:31px;line-height:1.45">Give them your pass<br>today. See who<br>comes back.<br><b style="font-weight:600">DM us "STACK".</b></div>
  <img class="abs" src="assets/logo-full.png" style="left:900px;top:84px;width:118px">
  <div class="abs" style="left:76px;top:1312px;font-size:17px;opacity:.75">Example appointment</div>''')]
render(slides, HERE, "salon-wedding-season", sys.argv[1:])
