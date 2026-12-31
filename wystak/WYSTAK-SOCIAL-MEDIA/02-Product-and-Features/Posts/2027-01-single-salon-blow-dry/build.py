"""Single image for salons: Saturday, Sunday and Monday hair, with the pass still in the bun. Type: Fraunces + Sedgwick Ave Display + Poppins. Ground: plum."""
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
BG = ".slide{background:radial-gradient(85% 65% at 50% 40%,#8c2f55,#651a3c 60%,#430d27);color:#fff3e6}.d{letter-spacing:-.03em}"
HC = ["#2a130c", "#3a1a10", "#4c2415", "#5f2f1a", "#7a4022", "#9a572f"]
def strand(r, pts, w, light=0):
    c = r.choice(HC[light:] if light else HC[:5]); return f'<path d="{pts}" fill="none" stroke="{c}" stroke-width="{w:.1f}" stroke-linecap="round"/>'
def body(top, dk, skin="#c98d62"):
    return (f'<path d="M-210 420 Q-206 196 -70 176 H70 Q206 196 210 420Z" fill="{top}"/><path d="M-210 420 Q-206 196 -70 176 H-30 Q-150 210 -150 420Z" fill="{dk}" opacity=".5"/>'
            f'<path d="M-46 60 H46 V170 Q0 214 -46 170Z" fill="{skin}"/><path d="M-46 110 Q0 150 46 110 V84 H-46Z" fill="#7d4a2c" opacity=".45"/>')
def long_hair(seed, W, H, flare, shine, mess):
    """Hair seen from behind: strands fall from the crown, `W` wide and `H` long, with a band of light."""
    r = random.Random(seed); s = f'<path d="M0 -112 C{-W*.9} -118 {-W} -10 {-W*.98} {H*.5} C{-W} {H*.8} {-W-flare} {H*.9} {-W*.8} {H} Q0 {H+26} {W*.8} {H} C{W+flare} {H*.9} {W} {H*.8} {W*.98} {H*.5} C{W} -10 {W*.9} -118 0 -112Z" fill="#2a130c"/>'
    for k in range(230):
        u = r.uniform(-1, 1); a = abs(u)**.8*(1 if u > 0 else -1); e = r.uniform(-16, 14)
        s += strand(r, f"M{u*16:.0f} {-108+abs(u)*6:.0f} C{a*W*.95:.0f} {-112+abs(u)*30:.0f} {a*W+r.uniform(-mess, mess):.0f} {H*.25:.0f} {a*W*.96+r.uniform(-mess, mess):.0f} {H*.6:.0f} S{a*(W+flare)+r.uniform(-mess, mess):.0f} {H*.86:.0f} {a*W*.82+r.uniform(-8, 8):.0f} {H+e:.0f}", r.uniform(3, 7))
    for k in range(int(70*shine)):                          # the band of light
        u = r.uniform(-.92, .92); a = abs(u)**.8*(1 if u > 0 else -1); y = -14 + u*u*46 + r.uniform(-14, 14)
        s += f'<path d="M{a*W*.86:.0f} {y:.0f} Q{a*W*.95:.0f} {y+26:.0f} {a*W*.97:.0f} {y+r.uniform(40, 74):.0f}" fill="none" stroke="#f0b47c" stroke-width="{r.uniform(3, 6):.1f}" opacity="{r.uniform(.35, .8):.2f}" stroke-linecap="round"/>'
    for k in range(int(mess*1.2)):
        d = r.choice((-1, 1)); y = r.uniform(0, H*.9); s += strand(r, f"M{d*W*.9:.0f} {y:.0f} q{d*r.uniform(14, 34):.0f} {r.uniform(-20, 10):.0f} {d*r.uniform(20, 44):.0f} {r.uniform(8, 44):.0f}", 2.6)
    return s
def bun(card):
    r = random.Random(3); s = '<ellipse cx="-84" cy="6" rx="15" ry="25" fill="#c98d62"/><ellipse cx="84" cy="6" rx="15" ry="25" fill="#c98d62"/><path d="M-84 20 Q-96 -112 0 -116 Q96 -112 84 20 Q66 92 0 100 Q-66 92 -84 20Z" fill="#2a130c"/>'
    for k in range(120):
        u = r.uniform(-1, 1); y0 = 96 - abs(u)**2*84; s += strand(r, f"M{u*82:.0f} {y0:.0f} C{u*92:.0f} {y0-70:.0f} {u*62:.0f} -74 {u*24:.0f} -112", r.uniform(2.6, 5))
    for k in range(9): s += strand(r, f"M{r.uniform(-50, 50):.0f} 92 q{r.uniform(-16, 16):.0f} 22 {r.uniform(-26, 26):.0f} {r.uniform(30, 58):.0f}", 2.6)
    def ball(n, lo, hi, w=(4, 8)):
        o = ''
        for k in range(n):
            q = r.uniform(.25, 1); a0 = r.uniform(lo, hi); a1 = a0 + r.uniform(50, 130); rx, ry = 98*q, 76*q; t = r.uniform(-12, 12)
            P = lambda a: (rx*math.cos(math.radians(a)), -168 + ry*math.sin(math.radians(a))); x, y = P(a0); X, Y = P(a1)
            o += f'<path d="M{x:.0f} {y:.0f} A{rx:.0f} {ry:.0f} {t:.0f} 0 1 {X:.0f} {Y:.0f}" fill="none" stroke="{r.choice(HC)}" stroke-width="{r.uniform(*w):.1f}" stroke-linecap="round"/>'
        return o
    s += '<ellipse cy="-168" rx="98" ry="76" fill="#2a130c"/>' + ball(110, 0, 360)
    for k in range(20):
        a = math.radians(r.uniform(150, 390)); x, y = 88*math.cos(a), -168 + 68*math.sin(a); s += strand(r, f"M{x:.0f} {y:.0f} q{math.cos(a)*30+r.uniform(-14, 14):.0f} {math.sin(a)*30+r.uniform(-14, 14):.0f} {math.cos(a)*r.uniform(26, 58):.0f} {math.sin(a)*r.uniform(26, 58)+r.uniform(-8, 22):.0f}", 2.6)
    front = '<path d="M-98 -160 A98 76 0 0 0 98 -160 Q40 -128 0 -132 Q-50 -128 -98 -160Z" fill="#2a130c"/>' + ''.join(
        strand(r, f"M{-97+k*.5:.0f} {-166+k*.4:.0f} Q{r.uniform(-20, 20):.0f} {-120+k*1.25+r.uniform(-6, 6):.0f} {97-k*.5:.0f} {-166+k*.4:.0f}", r.uniform(4, 8)) for k in range(46)) + ''.join(
        f'<path d="M{-50+k*6} {-118+abs(k-5)*-1.4+j*12:.0f} q14 5 30 4" fill="none" stroke="#e0a06a" stroke-width="3.4" opacity=".5" stroke-linecap="round"/>' for k in range(0, 11, 2) for j in range(2))
    return s + card + front
passcard = '''<g transform="translate(56 -250) rotate(-13) scale(.86)"><rect x="-124" y="-84" width="248" height="190" rx="18" fill="#000" opacity=".25" transform="translate(6 8)"/><rect x="-124" y="-84" width="248" height="190" rx="18" fill="url(#pc)"/><rect x="-124" y="-84" width="248" height="190" rx="18" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
<g fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"><circle cx="-98" cy="-46" r="7"/><circle cx="-98" cy="-26" r="7"/><path d="M-92 -42 L-68 -26 M-92 -30 L-68 -46"/></g><text x="-54" y="-42" font-family="D" font-size="25" fill="#fff">The Saffron</text><text x="-54" y="-14" font-family="D" font-size="25" fill="#fff">Room</text><text x="-104" y="18" font-family="P" font-weight="500" font-size="16" fill="#fff" opacity=".9">Points</text><text x="-104" y="58" font-family="P" font-weight="700" font-size="42" fill="#fff">240</text></g>'''
def page(x, y, w, h, day, bg, fig, scale, cx, cy, rot, ds=64):
    rings = ''.join(f'<rect x="{w*k/6-7:.0f}" y="-22" width="14" height="46" rx="7" fill="#e9dcd0"/><rect x="{w*k/6-7:.0f}" y="-22" width="5" height="46" rx="2.5" fill="#fff"/>' for k in range(1, 6))
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;overflow:visible;transform:rotate({rot}deg);filter:drop-shadow(0 26px 24px rgba(20,0,10,.5))" width="{w}" height="{h}"><defs><clipPath id="c{day}"><rect width="{w}" height="{h}" rx="16"/></clipPath><linearGradient id="pc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#19b3a8"/><stop offset="1" stop-color="#05606a"/></linearGradient></defs>'
            f'<rect x="7" y="9" width="{w}" height="{h}" rx="16" fill="#dccab8"/><rect width="{w}" height="{h}" rx="16" fill="{bg}"/><g clip-path="url(#c{day})"><g transform="translate({cx} {cy}) scale({scale})">{fig}</g></g>'
            f'<text x="26" y="{ds+22}" font-family="D" font-size="{ds}" fill="#4a0f2b" letter-spacing="-2">{day}</text>{rings}</svg>')
sat = body("#f2a33a", "#a85f0c") + long_hair(1, 158, 300, 34, 1, 4)
sun = body("#4f9fb0", "#1f5f70") + long_hair(2, 104, 268, -6, .28, 13)
mon = body("#f6efe6", "#c9b8a4") + bun(passcard)
slides = [frame(BG, f'''
  {at(68, 76, "The blow-dry won't", "font-size:110px", "d", 944)}{at(68, 190, "survive", "font-size:112px", "d")}
  {at(480, 158, "Monday.", "font-size:178px;color:#ffb27d;transform:rotate(-4deg)", "s", 500)}
  {at(70, 330, "Your salon's pass will.", "font-size:80px;color:#ffd9b8", "d", 800)}
  {page(64, 486, 396, 350, "Sat", "#ffd3a6", sat, .86, 226, 142, -2, 56)}
  {page(64, 876, 396, 320, "Sun", "#f9b9a4", sun, .86, 226, 132, 1.5, 56)}
  {page(508, 486, 508, 710, "Mon", "#ffe9d2", mon, 1.36, 262, 520, 1.5, 76)}
  <div class="abs" style="left:70px;top:1234px;width:740px;font-weight:600;font-size:32px;line-height:1.36">It stays in Apple Wallet or Google Wallet.<br>No app needed.</div>
  <div class="abs" style="right:64px;top:1222px;background:#fff;border-radius:22px;padding:10px 20px;box-shadow:0 14px 20px -8px rgba(20,0,10,.5)"><img src="assets/logo-full.png" style="height:86px;display:block"></div>
  {at(70, 1322, "Example salon", "font-size:17px;opacity:.7")}''')]
render(slides, HERE, "salon-blow-dry", sys.argv[1:])
