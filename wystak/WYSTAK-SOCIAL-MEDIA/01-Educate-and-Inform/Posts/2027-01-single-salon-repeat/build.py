"""Single image for salons: the shampoo bottle with "Repeat visit". Type: Dela Gothic One + Gochi Hand + Poppins. Ground: pink."""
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
BG = ".slide{background:radial-gradient(85% 65% at 60% 62%,#ff9dbb,#ff6a98 55%,#ee3f78);color:#4a0a2a}"
R = random.Random(5)
def bub(x, y, r): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="url(#fo)"/>'
def foam(pts): return ''.join(bub(x + R.uniform(-s*.5, s*.5), y + R.uniform(-s*.35, s*.35), R.uniform(s*.4, s*.8)) for x, y, s in pts for _ in range(4))
def clear(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".18" stroke="#fff" stroke-opacity=".8" stroke-width="3"/><path d="M{x-r*.6} {y-r*.1} Q{x-r*.5} {y-r*.6} {x-r*.05} {y-r*.65}" stroke="#fff" stroke-width="{r*.16:.1f}" fill="none" stroke-linecap="round"/>'
bottle = f'''<defs>
<radialGradient id="fo" cx=".36" cy=".3" r=".75"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fdf3fa"/><stop offset="1" stop-color="#e3bfdb"/></radialGradient>
<linearGradient id="bo"><stop offset="0" stop-color="#c9500a"/><stop offset=".1" stop-color="#ff8a1f"/><stop offset=".22" stop-color="#ffc36a"/><stop offset=".34" stop-color="#ff9630"/><stop offset=".78" stop-color="#ff7a10"/><stop offset=".94" stop-color="#cf4e06"/><stop offset="1" stop-color="#e87630"/></linearGradient>
<linearGradient id="ca"><stop offset="0" stop-color="#2d0519"/><stop offset=".25" stop-color="#8d2a5a"/><stop offset=".5" stop-color="#5a1036"/><stop offset="1" stop-color="#2d0519"/></linearGradient>
<linearGradient id="lb"><stop offset="0" stop-color="#d9c7a8"/><stop offset=".14" stop-color="#fff9ea"/><stop offset=".8" stop-color="#fff6e2"/><stop offset="1" stop-color="#cdb893"/></linearGradient></defs>
<ellipse cx="690" cy="1318" rx="370" ry="36" fill="#a0104a" opacity=".45"/>
<path d="M664 520 h52 v96 h-52z" fill="url(#ca)"/>
<path d="M560 470 Q560 442 590 442 H770 Q800 442 800 472 V520 Q800 534 786 534 H626 Q596 534 584 512 L520 528 Q500 532 498 512 Q497 498 514 494 L560 482Z" fill="url(#ca)"/>
<path d="M590 454 H770" stroke="#d987ae" stroke-width="7" stroke-linecap="round" opacity=".6"/>
<rect x="592" y="596" width="196" height="64" rx="16" fill="url(#ca)"/>{''.join(f'<path d="M{606+k*14} 604 V652" stroke="#2d0519" stroke-width="4" opacity=".5"/>' for k in range(13))}
<path d="M592 656 H788 Q800 690 884 706 Q972 726 972 812 V1246 Q972 1316 902 1316 H478 Q408 1316 408 1246 V812 Q408 726 496 706 Q580 690 592 656Z" fill="url(#bo)"/>
<path d="M408 830 H972 V1236 H408Z" fill="url(#lb)"/><path d="M408 838 H972 M408 1228 H972" stroke="#4a0a2a" stroke-width="5"/>
<path d="M452 790 Q456 746 512 734" stroke="#fff" stroke-width="16" stroke-linecap="round" fill="none" opacity=".75"/>'''
drip = foam([(516, 548, 44), (500, 600, 40), (520, 652, 34), (506, 700, 40), (470, 738, 44), (432, 776, 40), (420, 822, 30)])
floor = foam([(x, 1330 - 26*math.sin(x/90), 62) for x in range(-10, 1100, 74)])
step = lambda y, n, t: at(456, y, f'<span style="display:inline-block;width:74px;height:74px;border-radius:50%;background:#4a0a2a;color:#fff6e2;text-align:center;line-height:72px;font-size:42px;margin-right:22px;vertical-align:middle">{n}</span><span style="vertical-align:middle">{t}</span>', "font-size:62px;color:#4a0a2a", "d")
slides = [frame(BG, f'''
  {at(70, 84, "Lather. Rinse.", "font-size:120px;color:#fff;letter-spacing:-.02em", "d", 940)}
  {at(74, 220, "Don't let your client", "font-size:70px;letter-spacing:-.01em", "d", 800)}{at(74, 304, "forget", "font-size:70px", "d")}
  {at(350, 290, "the repeat.", "font-size:176px;color:#fff;transform:rotate(-4deg)", "s", 600)}
  {full(bottle, "filter:drop-shadow(0 26px 26px rgba(130,0,60,.35))")}
  {at(456, 858, "HOW TO USE", "font-weight:700;font-size:26px;letter-spacing:.2em;color:#c8266a")}
  {step(902, 1, "Lather")}{step(990, 2, "Rinse")}{step(1078, 3, "Repeat")}
  {at(792, 1144, "visit!", "font-size:88px;color:#e01f62;transform:rotate(-9deg)", "s")}
  {full('<path d="M572 1082 C690 1064 836 1066 838 1118 C840 1174 660 1184 574 1172 C518 1160 526 1098 600 1078" fill="none" stroke="#e01f62" stroke-width="8" stroke-linecap="round"/>')}
  <div class="abs" style="left:74px;top:560px;width:310px;font-weight:600;font-size:38px;line-height:1.34">Give every client a reason to come back.</div>
  <div class="abs" style="left:120px;top:800px">{arrow(300, 330, "M20 10 C-6 150 60 290 262 296", "#fff", 9, (272, 296, 4))}</div>
  {full(drip + floor + clear(150, 1150, 40) + clear(262, 1206, 24) + clear(1010, 610, 38) + clear(930, 560, 20), "filter:drop-shadow(0 6px 6px rgba(130,0,60,.22))")}''')]
render(slides, HERE, "salon-repeat", sys.argv[1:])
