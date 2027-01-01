"""Single image for premium grocery stores: a real wedge of cheese with a price tag that says 0 rupees. Type: Gloock + Instrument Serif Italic + Poppins. Ground: bottle green.
Cheese photo: Pexels 821365."""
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
BG = ".slide{background:radial-gradient(70% 55% at 52% 62%,#2f6650,#174534 55%,#0b2a1f);color:#fbf3e0}"
slides = [frame(BG, '''
  <div class="abs d" style="left:72px;top:84px;font-size:112px;letter-spacing:-.01em">No app can give<br>your customer</div>
  <div class="abs d" style="left:80px;top:334px;font-size:112px;letter-spacing:-.01em"><i style="font-size:148px;color:#f6cf6a;line-height:.7">1 free slice</i></div>
  <div class="abs d" style="left:72px;top:468px;font-size:112px;letter-spacing:-.01em">of cheese.</div>
  <img class="abs" src="assets/cheese.webp" style="left:392px;top:392px;height:930px;transform:rotate(15deg);filter:drop-shadow(-34px 40px 34px rgba(0,14,8,.6))">
  <div class="abs" style="left:640px;top:1000px;width:330px;height:236px;border-radius:8px;background:linear-gradient(160deg,#fffdf5,#efe6d0);transform:rotate(-6deg);box-shadow:-12px 22px 26px -4px rgba(0,14,8,.55),inset 0 0 0 9px #fbf6e8,inset 0 0 0 11px #1c4a38;color:#143a2c;text-align:center;padding-top:32px"><div style="font-size:19px;letter-spacing:.2em">SWISS CHEESE</div><div style="font:600 106px/1.08 P;letter-spacing:-.03em">₹0</div><div style="font-family:S;font-size:34px;line-height:1">for your first slice</div></div>
  <div class="abs" style="left:76px;top:1106px;width:330px;font-size:32px;line-height:1.45">Delivery apps<br>are fast.<br>Your store is<br>worth the walk.</div>''')]
render(slides, HERE, "grocery-cheese", sys.argv[1:])
