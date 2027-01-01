"""Single image for premium grocery stores: a bottle of milk and a full basket with the same points tag. Type: Spectral + Poppins. Ground: ink blue. Photos: Pexels 36183642 (milk), 3952051 (basket)."""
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
tag = lambda x, y, r: f'<svg class="abs" style="left:{x+74}px;top:{y-84}px" width="60" height="110" fill="none" stroke="#e9dcc0" stroke-width="3"><path d="M22 108 C4 60 24 20 30 2 C40 30 42 70 26 108"/></svg><div class="abs" style="left:{x}px;top:{y}px;width:196px;height:150px;transform:rotate({r}deg);filter:drop-shadow(-6px 12px 10px rgba(0,5,20,.5))"><div style="height:100%;background:linear-gradient(160deg,#e2c08c,#c99c62);clip-path:polygon(16% 0,84% 0,100% 22%,100% 100%,0 100%,0 22%);color:#2b1a08;text-align:center;padding-top:30px"><div style="position:absolute;left:50%;top:12px;width:16px;height:16px;margin-left:-8px;border-radius:50%;background:#1b2a45"></div><div style="font-family:D;font-size:74px;line-height:.9">10</div><div style="font-size:24px">points</div></div></div>'
slides = [frame(".slide{background:radial-gradient(75% 58% at 50% 66%,#3b5378,#1f3050 58%,#101b32);color:#f8f1e2}", f'''
  <div class="abs d" style="left:70px;top:78px;font-size:98px;letter-spacing:-.035em;line-height:1.02">Domino’s doesn’t<br>ignore <i style="color:#f2c27c">small orders.</i></div>
  <div class="abs d" style="left:72px;top:304px;font-size:60px;letter-spacing:-.02em">Your store shouldn’t either.</div>
  <div class="abs" style="left:76px;top:396px;width:940px;font-size:30px;line-height:1.45">In the US, Domino's gives the same 10 points for a small order<br>or a big one. It rewards the visit, not the bill.</div>
  <div class="abs" style="left:70px;top:1092px;width:330px;height:70px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,4,18,.85),transparent)"></div><div class="abs" style="left:440px;top:1082px;width:600px;height:84px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,4,18,.85),transparent)"></div>
  <img class="abs" src="assets/milk.webp" style="left:96px;top:540px;height:640px;filter:saturate(.5) brightness(1.07) drop-shadow(-14px 10px 18px rgba(0,5,20,.45))">
  <img class="abs" src="assets/basket.webp" style="left:410px;top:508px;width:650px;filter:drop-shadow(-14px 10px 18px rgba(0,5,20,.45))">
  {tag(156, 912, -4)}{tag(640, 940, 4)}
  <div class="abs d" style="left:96px;top:1212px;width:330px;text-align:center;font-size:40px"><i>a small order</i></div>
  <div class="abs d" style="left:410px;top:1212px;width:650px;text-align:center;font-size:40px"><i>a big order</i></div>
  <div class="abs" style="left:76px;top:1300px;font-size:18px;opacity:.8">Source: Domino's, September 2023. Orders of $5 or more, once a day.</div>''')]
render(slides, HERE, "dominos-small-orders", sys.argv[1:])
