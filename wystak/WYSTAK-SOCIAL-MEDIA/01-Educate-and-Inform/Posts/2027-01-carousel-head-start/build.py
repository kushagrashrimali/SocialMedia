"""Head-start carousel (car wash). Type: Lilita One + Pacifico + Poppins. Grounds: wash yellow and soapy blue."""
import sys, pathlib, random, math
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "_common"))
from common import RESET, qr, nfc, arrow, render

CSS = RESET + """
@font-face{font-family:D;src:url(assets/d.woff2);font-weight:200 800}
@font-face{font-family:S;src:url(assets/s.woff2)}
@font-face{font-family:P;src:url(assets/poppins-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:P;src:url(assets/poppins-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:P;src:url(assets/poppins-latin-700-normal.woff2);font-weight:700}
body{font-family:P,sans-serif;font-weight:500}
.d{font-family:D,P;white-space:nowrap}.s{font-family:S;white-space:nowrap;line-height:1}
.sub{font-size:36px;line-height:1.36}.grain{opacity:.16;mix-blend-mode:multiply}
"""
def frame(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body><div class="slide">{body}<div class="grain"></div></div></body></html>'
R = random.Random(4)
Y = ".slide{background:radial-gradient(90% 70% at 50% 30%,#ffd84a,#ffc21a 60%,#f0a500);color:#0a2860}"
W = ".slide{background:linear-gradient(165deg,#5cc9f2,#1c93d6 55%,#0b63ad);color:#fff}"
def bubble(x, y, r, o=1):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="url(#b)" opacity="{o}"/>'
            f'<ellipse cx="{x-r*.34:.0f}" cy="{y-r*.4:.0f}" rx="{r*.24:.0f}" ry="{r*.14:.0f}" fill="#fff" transform="rotate(-35 {x-r*.34:.0f} {y-r*.4:.0f})"/>')
DEF = ('<defs><radialGradient id="b" cx=".36" cy=".3" r=".78"><stop offset="0" stop-color="#fff"/><stop offset=".62" stop-color="#f2fbff"/><stop offset=".86" stop-color="#cfe9f7"/><stop offset="1" stop-color="#a5d2ea"/></radialGradient>'
       '<radialGradient id="c" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#fff" stop-opacity=".1"/><stop offset=".8" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity=".85"/></radialGradient></defs>')
def foam(x0, x1, y, amp, n, rmin=26, rmax=74):
    p = [(R.uniform(x0, x1), y + R.uniform(-amp, amp), R.uniform(rmin, rmax)) for _ in range(n)]
    return ''.join(bubble(*q) for q in sorted(p, key=lambda q: -q[2]))
def clear(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#c)"/><path d="M{x-r*.6} {y-r*.2} A{r*.65} {r*.65} 0 0 1 {x-r*.1} {y-r*.62}" stroke="#fff" stroke-width="{r*.12}" fill="none" stroke-linecap="round"/>'
def svg(b): return f'<svg class="abs" style="left:0;top:0;filter:drop-shadow(0 16px 14px rgba(10,60,110,.28))" width="1080" height="1350">{DEF}{b}</svg>'
slides = []
dots = ''.join('<div style="width:126px;height:126px;border-radius:50%;border:6px dashed #1c93d6;background:#eaf7fd"></div>' for _ in range(8))
slides.append(frame(Y, f'''
  <div class="abs" style="right:80px;top:64px;display:flex;align-items:center;gap:10px"><span class="s" style="font-size:44px">swipe</span>{arrow(120, 60, "M6 36 C36 18 70 50 112 30", "#0a2860", 6, (114, 30, -22))}</div>
  <div class="d abs" style="left:80px;top:140px;font-size:136px;line-height:1.02">Don't start<br>your customers<br>at</div>
  <div class="s abs" style="left:236px;top:380px;font-size:215px;color:#0b63ad;transform:rotate(-5deg)">zero.</div>
  <div class="abs" style="left:130px;top:750px;width:830px;height:480px;border-radius:30px;background:#fffdf4;transform:rotate(-5deg);box-shadow:0 46px 60px -26px rgba(120,70,0,.65);padding:34px 48px">
    <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:5px dashed #0a2860;padding-bottom:18px"><span class="d" style="font-size:56px;color:#0b63ad">SUDSY CAR WASH</span><span style="font-weight:700;font-size:26px">8 washes = 1 free</span></div>
    <div style="display:grid;grid-template-columns:repeat(4,126px);justify-content:space-between;row-gap:22px;margin-top:28px">{dots}</div></div>
  {svg(foam(-20, 430, 1290, 60, 34) + foam(640, 1100, 1265, 85, 36) + foam(380, 700, 1335, 30, 14) + foam(930,1090,1110,60,8,22,50) + clear(1000,620,46) + clear(925,700,24) + clear(60,1040,30))}
  <div class="sub abs" style="left:84px;top:640px;font-weight:600;font-size:34px;width:700px">A car wash gave some customers<br>2 free stamps. See what happened.</div>'''))
def column(x, h, n, lab):
    t = 1290 - h
    return (f'<rect x="{x}" y="{t}" width="300" height="{h+80}" fill="#eaf7fd"/>' + ''.join(bubble(x + R.uniform(0, 300), R.uniform(t+20, 1350), R.uniform(24, 58)) for _ in range(int(h/7)))
            + foam(x+10, x+290, t+8, 26, 14, 40, 70),
            f'<div class="d abs" style="left:{x}px;width:300px;text-align:center;top:{t+70}px;font-size:170px;line-height:1;color:#0a2860;-webkit-text-stroke:22px #fff;paint-order:stroke fill">{n}</div>'
            f'<div class="abs" style="left:{x}px;width:300px;text-align:center;top:{t+246}px"><span style="display:inline-block;background:#ffc21a;color:#0a2860;font-weight:700;font-size:32px;padding:8px 20px;border-radius:14px;transform:rotate(-2deg)">{lab}</span></div>')
A, a = column(160, 34*19, 34, "2 free stamps"); B, b = column(620, 19*19, 19, "no free stamps")
slides.append(frame(W, f'''
  <div class="abs" style="left:-200px;top:200px;width:1600px;height:170px;background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,.03));transform:rotate(-32deg)"></div>
  <div class="d abs" style="left:80px;top:110px;font-size:102px;line-height:1">More people finished</div>
  <div class="d abs" style="left:80px;top:226px;font-size:116px;line-height:1">with</div>
  <div class="s abs" style="left:325px;top:206px;font-size:138px;color:#ffd84a;transform:rotate(-4deg)">free stamps.</div>
  {svg(A + B + clear(990, 760, 46) + clear(915, 850, 24) + clear(545, 760, 34) + clear(80,640,30))}{a}{b}
  <div class="sub abs" style="left:640px;top:500px;font-weight:600;width:330px">Out of every 100 people, this many got the prize.</div>'''))
render(slides, HERE, "head-start", sys.argv[1:])
