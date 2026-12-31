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
FIT = "<script>document.fonts.ready.then(()=>document.querySelectorAll('[data-w]').forEach(e=>{e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*e.dataset.w/e.offsetWidth+'px'}))</script>"
def at(x, y, inner, st="", cls="", w=None):
    d = f' data-w="{w}"' if w else ''
    return f'<div class="abs {cls}" style="left:{x}px;top:{y}px;white-space:nowrap;width:max-content;{st}"{d}>{inner}</div>'
def frame(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body><div class="slide">{body}<div class="grain"></div></div>{FIT}</body></html>'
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
# 02 the two cards
LT = ".slide{background:radial-gradient(90% 70% at 50% 35%,#fff,#dff3fc 60%,#b5e0f5);color:#0a2860}"
stamp = '<div style="width:%dpx;height:%dpx;border-radius:50%%;background:#f2433d;color:#fff;display:flex;align-items:center;justify-content:center;font-family:D;font-size:%dpx;transform:rotate(-12deg);box-shadow:inset 0 0 0 5px #f2433d,inset 0 0 0 9px #fff">FREE</div>'
def card(y, rot, tag, col, n, free, cols, d, line):
    cells = ''.join(stamp % (d, d, d*.27) if k < free else f'<div style="width:{d}px;height:{d}px;border-radius:50%;border:5px dashed #1c93d6;background:#eaf7fd"></div>' for k in range(n))
    return (f'<div class="abs" style="left:100px;top:{y}px;width:880px;height:372px;border-radius:30px;background:#fffdf4;transform:rotate({rot}deg);box-shadow:0 36px 50px -24px rgba(10,60,110,.55);padding:28px 44px">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:5px dashed #0a2860;padding-bottom:12px"><span class="d" style="font-size:52px;color:{col}">{tag}</span><span style="font-weight:700;font-size:29px">{line}</span></div>'
            f'<div style="display:grid;grid-template-columns:repeat({cols},{d}px);justify-content:space-between;row-gap:14px;margin-top:20px">{cells}</div></div>')
slides.append(frame(LT, f'''
  {at(80, 104, "Same prize.", "font-size:140px;line-height:1", "d")}
  {at(80, 246, "Two different", "font-size:104px;line-height:1", "d")}
  {at(690, 214, "cards.", "font-size:132px;color:#0b63ad;transform:rotate(-5deg)", "s")}
  {card(432, -2.5, "CARD A", "#0b63ad", 8, 0, 4, 104, "8 empty stamps")}
  {card(842, 2, "CARD B", "#f2433d", 10, 2, 5, 104, "10 stamps, 2 already filled")}
  {svg(foam(-10, 210, 1330, 34, 13, 24, 60) + foam(860, 1090, 1335, 30, 12, 24, 56) + clear(1010, 420, 34) + clear(52, 800, 26))}
  <div class="abs" style="left:0;width:1080px;top:1246px;text-align:center"><span style="display:inline-block;background:#ffc21a;font-weight:700;font-size:38px;padding:12px 32px;border-radius:18px;transform:rotate(-1.5deg)">Both needed 8 paid washes.</span></div>'''))
# 03 the result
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
# 04 half-washed car
def car(c, cd, gl, lamp, gr):
    return (f'<path d="M282 836 L196 800 Q176 796 172 816 L176 858 Q180 872 200 870 L282 866Z M798 836 L884 800 Q904 796 908 816 L904 858 Q900 872 880 870 L798 866Z" fill="{cd}"/><rect x="206" y="1086" width="140" height="96" rx="24" fill="#1c1a2c"/><rect x="734" y="1086" width="140" height="96" rx="24" fill="#1c1a2c"/>'
            f'<path d="M160 1060 Q140 870 254 850 L322 688 Q340 640 396 640 H684 Q740 640 758 688 L826 850 Q940 870 920 1060Z" fill="{c}"/><path d="M160 1060 Q150 960 180 910 H900 Q930 960 920 1060Z" fill="{cd}" opacity=".55"/>'
            f'<path d="M344 838 L386 712 Q392 694 412 694 H668 Q688 694 694 712 L736 838Z" fill="{gl}"/><circle cx="262" cy="944" r="54" fill="{gr}"/><circle cx="262" cy="944" r="40" fill="{lamp}"/><circle cx="818" cy="944" r="54" fill="{gr}"/><circle cx="818" cy="944" r="40" fill="{lamp}"/>'
            f'<rect x="376" y="912" width="328" height="74" rx="36" fill="#1c1a2c"/>' + ''.join(f'<rect x="{412+k*42}" y="922" width="9" height="54" rx="4" fill="{gr}"/>' for k in range(7)) + f'<rect x="130" y="1040" width="820" height="68" rx="34" fill="{gr}"/>')
RM = random.Random(12)
mud = ''.join(f'<ellipse cx="{RM.uniform(150, 530):.0f}" cy="{RM.uniform(690, 1100):.0f}" rx="{RM.uniform(8, 46):.0f}" ry="{RM.uniform(6, 28):.0f}" fill="{RM.choice(["#5d3a1c", "#6e4826", "#4c2f16"])}" opacity="{RM.uniform(.5, .95):.2f}"/>' for _ in range(64))
star = lambda x, y, q: f'<path d="M{x} {y-q} Q{x} {y} {x+q} {y} Q{x} {y} {x} {y+q} Q{x} {y} {x-q} {y} Q{x} {y} {x} {y-q}Z" fill="#fff"/>'
half = (f'<defs><clipPath id="L"><rect x="0" y="0" width="540" height="1350"/></clipPath><clipPath id="S"><path d="M160 1060 Q140 870 254 850 L322 688 Q340 640 396 640 H540 V1108 H130 V1060Z"/></clipPath><clipPath id="Q"><rect x="540" y="0" width="540" height="1350"/></clipPath><linearGradient id="red" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff6a5c"/><stop offset=".5" stop-color="#ef2f2f"/><stop offset="1" stop-color="#b8121f"/></linearGradient></defs>'
        f'<ellipse cx="540" cy="1184" rx="440" ry="34" fill="#7a4b00" opacity=".4"/><g clip-path="url(#L)">{car("#94693f", "#6a4524", "#b8a07c", "#cbb486", "#a08055")}<g clip-path="url(#S)">{mud}</g></g><g clip-path="url(#Q)">{car("url(#red)", "#a30f1c", "#c9efff", "#fffbe0", "#eef3f7")}'
        '<path d="M560 706 H610 L560 826Z M640 706 H662 L600 838 H576Z" fill="#fff" opacity=".7"/><path d="M842 880 Q890 896 898 960" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round" opacity=".75"/></g><path d="M540 640 V1108" stroke="#fff" stroke-width="7" stroke-dasharray="22 16"/>')
slides.append(frame(Y, f'''
  {at(80, 100, "People like to finish", "font-size:128px;line-height:1", "d", 910)}
  {at(84, 232, "what they start.", "font-size:150px;color:#0b63ad;transform:rotate(-3deg);transform-origin:0 50%", "s", 760)}
  <div class="sub abs" style="left:84px;top:458px;width:800px;font-weight:600;font-size:35px">Zero feels far away. Two stamps feels like you have already begun.</div>
  {svg(half + star(880, 690, 52) + star(960, 790, 30) + star(790, 604, 26) + foam(640, 960, 1190, 34, 15, 26, 60) + foam(548, 640, 640, 12, 6, 22, 44) + clear(1000, 620, 32))}
  {at(96, 580, "just like this", "font-size:58px;transform:rotate(-5deg)", "s")}
  <div class="abs" style="left:320px;top:640px">{arrow(110, 80, "M6 10 C40 14 70 34 88 62", "#0a2860", 6, (90, 66, 62))}</div>'''))
# 05 the tip on a car air freshener
slides.append(frame(W, f'''
  <div class="abs" style="left:-200px;top:520px;width:1600px;height:190px;background:linear-gradient(180deg,rgba(255,255,255,.17),rgba(255,255,255,.03));transform:rotate(-32deg)"></div>
  {at(80, 96, "Try it in your shop", "font-size:112px;line-height:1", "d", 920)}
  {at(84, 208, "this week.", "font-size:140px;color:#ffd84a;transform:rotate(-4deg)", "s")}
  <svg class="abs" style="left:0;top:400px;filter:drop-shadow(0 24px 20px rgba(5,40,80,.45))" width="1080" height="330"><defs><linearGradient id="mr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dff5ff"/><stop offset=".5" stop-color="#8cc9e6"/><stop offset="1" stop-color="#e9f9ff"/></linearGradient></defs><rect x="510" y="0" width="60" height="40" rx="14" fill="#1a1830"/><path d="M200 60 Q200 26 250 26 H830 Q880 26 880 60 L856 156 Q846 186 806 186 H274 Q234 186 224 156Z" fill="#1a1830"/><path d="M222 64 Q222 44 252 44 H828 Q858 44 858 64 L838 148 Q832 168 804 168 H276 Q248 168 242 148Z" fill="url(#mr)"/><path d="M330 44 H430 L360 168 H276Z" fill="#fff" opacity=".45"/><path d="M540 186 L556 300" stroke="#fffdf4" stroke-width="8"/></svg>
  <div class="abs" style="left:216px;top:640px;width:648px;height:560px;border-radius:70px;background:#ffc21a;color:#0a2860;transform:rotate(-4deg);box-shadow:0 44px 50px -18px rgba(0,30,70,.6),inset 0 0 0 14px #ffc21a,inset 0 0 0 20px #fff6d8;text-align:center">
    <div style="position:absolute;left:50%;top:34px;width:44px;height:44px;margin-left:-22px;border-radius:50%;background:#1c86c8;box-shadow:inset 0 6px 8px rgba(0,0,0,.4)"></div>
    <div style="margin-top:104px;font-weight:700;font-size:36px">Is your reward at 100 points?</div>
    <div class="d" style="font-size:100px;line-height:1.1;margin-top:14px">Make it 120.</div>
    <div style="display:inline-block;margin-top:14px;background:#f2433d;color:#fff;border-radius:26px;padding:8px 38px 14px;transform:rotate(2deg)"><span class="d" style="font-size:90px;line-height:1.1">Give 20 free</span></div>
    <div style="font-weight:700;font-size:36px;margin-top:18px">on the first visit.</div></div>
  {svg(foam(-20, 250, 1330, 44, 17) + foam(840, 1100, 1330, 44, 17) + clear(130, 760, 44) + clear(960, 850, 34) + clear(90, 1010, 22))}
  <div class="abs" style="left:0;width:1080px;top:1254px;display:flex;justify-content:center;align-items:center;gap:20px;font-weight:700;font-size:38px"><svg width="34" height="44" viewBox="0 0 34 44"><path d="M4 3 H30 V41 L17 29 L4 41Z" fill="#ffd84a"/></svg>Save this post for later.</div>'''))
render(slides, HERE, "head-start", sys.argv[1:])
