"""Single image for premium grocery stores: a giant cheese slice over a tiny delivery scooter. Type: Passion One + Nanum Pen Script + Poppins. Ground: tomato red."""
import sys, pathlib, random, math
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "_common"))
from common import RESET, qr, nfc, arrow, render

CSS = RESET + """
@font-face{font-family:D;src:url(assets/d.woff2)}
@font-face{font-family:S;src:url(assets/s.woff2)}
@font-face{font-family:P;src:url(assets/poppins-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:P;src:url(assets/poppins-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:P;src:url(assets/poppins-latin-700-normal.woff2);font-weight:700}
body{font-family:P,sans-serif;font-weight:500}
.d{font-family:D,P;line-height:1}.s{font-family:S;line-height:1}
.grain{opacity:.16;mix-blend-mode:multiply}
"""
FIT = "<script>document.fonts.ready.then(()=>document.querySelectorAll('[data-w]').forEach(e=>{e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*e.dataset.w/e.offsetWidth+'px'}))</script>"
def at(x, y, inner, st="", cls="", w=None):
    d = f' data-w="{w}"' if w else ''
    return f'<div class="abs {cls}" style="left:{x}px;top:{y}px;white-space:nowrap;width:max-content;{st}"{d}>{inner}</div>'
def frame(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body><div class="slide">{body}<div class="grain"></div></div>{FIT}</body></html>'
full = lambda b, st="": f'<svg class="abs" style="left:0;top:0;{st}" width="1080" height="1350">{b}</svg>'
BG = ".slide{background:radial-gradient(85% 60% at 50% 55%,#ff5a45,#e8301f 60%,#b91a12);color:#fff4dc}"
def hole(x, y, rx, ry, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><ellipse rx="{rx}" ry="{ry}" fill="url(#ho)"/><path d="M{-rx} 0 A{rx} {ry} 0 0 1 {rx} 0 A{rx} {ry*.78} 0 0 0 {-rx} 0Z" fill="#a85a00" opacity=".55"/><path d="M{-rx*.86} {ry*.5} A{rx} {ry} 0 0 0 {rx*.86} {ry*.5}" fill="none" stroke="#fff3b0" stroke-width="6" stroke-linecap="round" opacity=".85"/></g>')
# front face of the slice, then the thick right and lower edges behind it
face = "M196 640 Q190 604 226 598 L812 520 Q852 516 860 552 L934 960 Q940 1000 900 1006 L292 1084 Q252 1088 246 1050Z"
cheese = f'''<defs><linearGradient id="fa" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe884"/><stop offset=".45" stop-color="#ffcf3d"/><stop offset="1" stop-color="#f5ae14"/></linearGradient>
<linearGradient id="ho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c77a06"/><stop offset="1" stop-color="#f0ab1e"/></linearGradient><linearGradient id="pk"><stop offset="0" stop-color="#f3d7a2"/><stop offset=".5" stop-color="#dcb273"/><stop offset="1" stop-color="#a87a3e"/></linearGradient><clipPath id="fc"><path d="{face}"/></clipPath></defs>
<g>{''.join(f'<path d="{face}" transform="translate({k*1.1:.1f} {k*1.35:.1f})" fill="{"#c67d08" if k > 38 else "#de9410"}"/>' for k in range(42, 0, -2))}</g>
<path d="{face}" fill="url(#fa)"/><path d="M214 632 Q212 616 230 613 L812 536 Q838 534 844 556" fill="none" stroke="#fff6c4" stroke-width="9" stroke-linecap="round" opacity=".9"/>
<g clip-path="url(#fc)">{hole(350, 720, 62, 56, -8)}{hole(742, 640, 78, 70, -8)}{hole(470, 940, 86, 78, -8)}{hole(790, 900, 54, 48, -8)}{hole(640, 1020, 34, 30)}{hole(262, 900, 38, 34)}{hole(470, 640, 28, 25)}{hole(880, 740, 40, 60)}{hole(610, 806, 30, 27)}{hole(330, 1070, 46, 40)}</g>'''
stick = '''<path d="M548 356 L562 356 L566 700 L556 730 L546 700Z" fill="url(#pk)"/><ellipse cx="556" cy="702" rx="30" ry="12" fill="#a85a00" opacity=".55"/><path d="M548 640 h16 v62 h-16z" fill="url(#pk)"/>
<path d="M562 372 L850 398 L800 446 L846 500 L562 480Z" fill="#1f8a52"/><path d="M562 372 L620 377 L620 484 L562 480Z" fill="#000" opacity=".14"/>'''
sc = '''<g fill="none" stroke="#ffd9c9" stroke-width="5" stroke-linecap="round" opacity=".9"><path d="M-150 -20 h70 M-186 -48 h96 M-140 -74 h54"/></g><circle cx="-34" cy="0" r="18" fill="#1d1420"/><circle cx="-34" cy="0" r="7" fill="#cfc7d2"/><circle cx="62" cy="0" r="18" fill="#1d1420"/><circle cx="62" cy="0" r="7" fill="#cfc7d2"/>
<path d="M-62 -14 Q-60 -44 -22 -44 H8 L16 -16 H38 L48 -72 H60 L66 -22 Q80 -20 82 -8 H44 Q40 -4 20 -4 H-14 Q-16 -24 -34 -24 Q-50 -24 -54 -10Z" fill="#fff4dc"/><path d="M44 -78 L30 -84" stroke="#1d1420" stroke-width="6" stroke-linecap="round"/>
<rect x="-72" y="-98" width="54" height="50" rx="7" fill="#2f6fd0"/><path d="M-72 -82 h54" stroke="#1b4a96" stroke-width="4"/><path d="M-10 -46 Q-14 -92 8 -94 Q24 -92 22 -66 L38 -76 M6 -46 L28 -44 L26 -16" fill="none" stroke="#1d1420" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="-114" r="18" fill="#ffcf3d"/><path d="M14 -116 h18 v10 h-16z" fill="#1d1420"/>'''
slides = [frame(BG, f'''
  {at(68, 60, "No app can give", "font-size:150px", "d", 944)}
  {at(68, 226, "your customer", "font-size:118px", "d", 490)}
  {full(cheese, "filter:drop-shadow(0 46px 34px rgba(90,0,0,.5))")}
  {full(stick, "filter:drop-shadow(8px 14px 8px rgba(90,0,0,.35))")}
  {at(588, 392, "taste me", "font-size:76px;color:#fff4dc;transform:rotate(5deg)", "s")}
  {at(586, 196, "1 free slice", "font-size:170px;color:#ffd84a;-webkit-text-stroke:5px #ffd84a;transform:rotate(-4deg)", "s", 430)}
  {at(68, 334, "of cheese.", "font-size:118px", "d", 440)}
  <div class="abs" style="left:0;right:0;top:1216px;height:140px;background:#3a1116;box-shadow:inset 0 7px 0 #6e2a2c"></div>
  {full(f'<g transform="translate(270 1218) scale(.92)">{sc}</g>')}
  <div class="abs" style="left:430px;top:1244px;width:610px;font-weight:600;font-size:33px;line-height:1.34">Delivery apps are fast.<br>Your store is worth the walk.</div>''')]
render(slides, HERE, "grocery-cheese", sys.argv[1:])
