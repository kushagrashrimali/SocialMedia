"""Single image for salons: an empty salon chair under a cape, "reserved until Tuesday". Type: Libre Caslon + Poppins. Ground: burgundy. Chair photo: Pexels 19664872."""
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
slides = [frame(".slide{background:radial-gradient(70% 60% at 62% 62%,#8a3a48,#5d1f2c 58%,#3a0f19);color:#fbeee4}", '''
  <div class="abs d" style="left:70px;top:84px;font-size:90px;letter-spacing:-.03em">Don't give 20% off<br>every <i style="color:#f3bd93">Tuesday.</i></div>
  <div class="abs d" style="left:72px;top:300px;font-size:58px;letter-spacing:-.02em;line-height:1.16">Your clients will<br>wait for Tuesday.</div>
  <div class="abs" style="left:520px;top:1214px;width:480px;height:110px;border-radius:50%;background:radial-gradient(closest-side,rgba(20,0,6,.75),transparent)"></div>
  <img class="abs" src="assets/chair.webp" style="left:392px;top:424px;height:900px;filter:drop-shadow(-18px 16px 26px rgba(25,0,8,.45))">
  <svg class="abs" style="left:560px;top:520px" width="240" height="130" fill="none" stroke="#d9c6a4" stroke-width="3"><path d="M70 30 L32 106 M70 30 L204 90"/></svg>
  <div class="abs" style="left:566px;top:612px;width:238px;height:150px;border-radius:6px;background:linear-gradient(160deg,#fffdf6,#efe4cf);transform:rotate(-5deg);box-shadow:-6px 14px 18px -4px rgba(25,0,8,.5);color:#4a1520;text-align:center;padding-top:25px"><div style="font-size:17px;letter-spacing:.22em">RESERVED</div><div style="font-family:S;font-size:35px;line-height:1.15;margin-top:5px">until Tuesday</div></div>
  <div class="abs" style="left:74px;top:1090px;width:350px;font-size:31px;line-height:1.45">Give points on every visit instead. Then every day is a good day to come.</div>''')]
render(slides, HERE, "salon-tuesday", sys.argv[1:])
