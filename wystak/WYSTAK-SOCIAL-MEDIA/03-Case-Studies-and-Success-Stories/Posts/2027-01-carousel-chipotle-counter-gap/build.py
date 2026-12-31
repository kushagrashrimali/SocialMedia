"""Chipotle counter-gap carousel (food objects, no brand art). Type: Alfa Slab One + Reenie Beanie + Poppins. Grounds: avocado and masa cream."""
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
G = ".slide{background:radial-gradient(90% 70% at 50% 30%,#5f9150,#33683a 55%,#1b4427);color:#fff6df}"
M = ".slide{background:radial-gradient(90% 70% at 50% 30%,#fff6df,#f7e3b5 65%,#e9c985);color:#1b3d25}"
R = random.Random(8)
def foil(w, h, seed):
    r = random.Random(seed); s = ""; nx, ny = 13, 34
    pt = [[(i*w/nx + (r.uniform(-6, 6) if 0 < i < nx else 0), j*h/ny + (r.uniform(-6, 6) if 0 < j < ny else 0)) for i in range(nx+1)] for j in range(ny+1)]
    for j in range(ny):
        for i in range(nx):
            a, b, c, d = pt[j][i], pt[j][i+1], pt[j+1][i+1], pt[j+1][i]
            for t in ((a, b, c), (a, c, d)):
                u = (i+.5)/nx; base = 222 - abs(u-.36)*150 + 24*math.exp(-((u-.3)/.09)**2); v = int(max(104, min(253, base + r.uniform(-17, 17))))
                p = ' '.join(f'{x:.0f},{y:.0f}' for x, y in t); s += f'<polygon points="{p}" fill="rgb({v},{v+2},{min(255,v+7)})" stroke="rgb({v},{v+2},{min(255,v+7)})" stroke-width="1"/>'
    return s
def burrito(x, y, seed, opened=False, w=184, h=520):
    shape = f'M0 {w*.45} Q0 0 {w/2} 0 Q{w} 0 {w} {w*.45} L{w} {h-w*.35} Q{w} {h} {w/2} {h} Q0 {h} 0 {h-w*.35}Z'
    if not opened:
        body = f'<g clip-path="url(#k{seed})">{foil(w, h, seed)}</g>'
    else:
        fill = ''.join(f'<circle cx="{R.uniform(24, w-24):.0f}" cy="{R.uniform(18, 74):.0f}" r="{R.uniform(9, 17):.0f}" fill="{R.choice(["#5a2b1c","#fff3d6","#7fb14a","#d8432f","#f2b632","#5a2b1c","#fff3d6"])}"/>' for _ in range(60))
        char = ''.join(f'<ellipse cx="{R.uniform(16, w-16):.0f}" cy="{R.uniform(110, 300):.0f}" rx="{R.uniform(6, 17):.0f}" ry="{R.uniform(4, 10):.0f}" fill="#a8642c" opacity=".5"/>' for _ in range(17))
        body = (f'<g clip-path="url(#k{seed})"><rect width="{w}" height="{h}" fill="url(#t)"/>{char}<ellipse cx="{w/2}" cy="46" rx="{w/2-6}" ry="44" fill="#6d3a20"/><g clip-path="url(#e)">{fill}</g><ellipse cx="{w/2}" cy="46" rx="{w/2-6}" ry="44" fill="none" stroke="#f6dca6" stroke-width="13"/></g>'
                f'<g clip-path="url(#k{seed})"><g clip-path="url(#z)">{foil(w, h, seed)}</g></g>')
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;overflow:visible;filter:drop-shadow(10px 26px 16px rgba(10,30,10,.45))" width="{w}" height="{h}"><defs><clipPath id="k{seed}"><path d="{shape}"/></clipPath>'
            f'<clipPath id="e"><ellipse cx="{w/2}" cy="46" rx="{w/2-12}" ry="38"/></clipPath><clipPath id="z"><path d="M0 310 L38 282 L74 318 L112 276 L150 312 L{w} 288 V{h} H0Z"/></clipPath>'
            f'<linearGradient id="t"><stop offset="0" stop-color="#d9a65c"/><stop offset=".4" stop-color="#f8e0ae"/><stop offset="1" stop-color="#c98e48"/></linearGradient></defs>{body}</svg>')
slides = []
row = burrito(52, 770, 1, True) + ''.join(burrito(52 + 198*i, 790, i+1) for i in range(1, 5))
slides.append(frame(G, f'''
  <div class="abs" style="right:80px;top:56px;display:flex;align-items:center;gap:10px"><span class="s" style="font-size:66px">swipe</span>{arrow(120, 60, "M6 36 C36 18 70 50 112 30", "#fff6df", 5, (114, 30, -22))}</div>
  <div class="d abs" style="left:76px;top:176px;font-size:250px;line-height:1;color:#ffc93c;letter-spacing:-.02em">20%</div>
  <div class="d abs" style="left:78px;top:104px;font-size:72px;line-height:1.1">Only</div><div class="d abs" style="left:78px;top:424px;font-size:59px;line-height:1.16">of Chipotle's counter<br>orders earn points.</div>
  <div class="s abs" style="left:80px;top:568px;font-size:92px;color:#ffc93c;transform:rotate(-2deg)">Your café can do better.</div>
  <div class="abs" style="left:650px;top:222px;width:370px;font-size:29px;line-height:1.36">Chipotle is a big American burrito chain. Members earn points for free food.</div>
  <div class="abs" style="left:0;right:0;top:1212px;height:150px;background:linear-gradient(180deg,#b9763c,#7f4a20);box-shadow:inset 0 8px 0 #d79a5c"></div>
  {row}
  <div class="s abs" style="left:60px;top:694px;font-size:60px;color:#fff6df">earns points</div>
  <div class="s abs" style="left:560px;top:712px;font-size:64px;color:#fff6df">these don't</div>
  <div class="abs" style="right:40px;bottom:14px;font-size:19px;color:#fff6df">Source: Chipotle, April 2026 (about 20%)</div>'''))
items = ''.join(f'<div style="display:flex;align-items:center;gap:20px;height:49px;margin-top:6px;padding:0 20px;border-radius:8px;{"background:#ffd84a" if i < 9 else ""}"><b style="font-size:27px;font-weight:700">Order {i+1}</b><span style="margin-left:auto;font-weight:600;font-size:25px;{"" if i < 9 else "color:#b3392b"}">{"points added" if i < 9 else "no points"}</span></div>' for i in range(10))
slides.append(frame(M, f'''
  <div class="d abs" style="left:76px;top:110px;font-size:104px;line-height:1.02">Online, it's</div>
  <div class="d abs" style="left:76px;top:222px;font-size:104px;line-height:1.02">almost</div>
  <div class="s abs" style="left:530px;top:150px;font-size:300px;color:#d8432f;transform:rotate(-4deg)">90%.</div>
  <div class="sub abs" style="left:80px;top:388px;width:420px">The points get added for them.</div>
  <svg class="abs" style="left:130px;top:760px;filter:drop-shadow(0 40px 30px rgba(110,70,10,.45))" width="820" height="620"><defs><linearGradient id="k"><stop offset="0" stop-color="#b98149"/><stop offset=".12" stop-color="#d8a368"/><stop offset=".85" stop-color="#cf985c"/><stop offset="1" stop-color="#a56f3a"/></linearGradient></defs><path d="M0 0 L820 0 L800 620 L20 620Z" fill="#8a5a2c"/></svg>
  <div class="abs" style="left:255px;top:500px;width:570px;height:800px;background:#fffdf6;transform:rotate(-2.5deg);box-shadow:0 24px 36px -10px rgba(90,60,10,.5);padding:22px 28px">
    <div style="font-weight:700;font-size:28px;letter-spacing:.12em;text-align:center;padding-bottom:6px;border-bottom:4px dashed #1b3d25">ONLINE ORDERS</div>{items}</div>
  <svg class="abs" style="left:130px;top:1130px" width="820" height="240"><defs><linearGradient id="k2"><stop offset="0" stop-color="#b98149"/><stop offset=".12" stop-color="#d8a368"/><stop offset=".85" stop-color="#cf985c"/><stop offset="1" stop-color="#a56f3a"/></linearGradient></defs><path d="M8 70 L60 40 L812 60 L806 240 L14 240Z" fill="url(#k2)"/></svg>
  <div class="s abs" style="left:380px;top:1218px;font-size:92px;color:#5b3512">order up!</div>
  <div class="abs" style="right:40px;bottom:14px;font-size:19px">Source: Chipotle, April 2026</div>'''))
render(slides, HERE, "chipotle-gap", sys.argv[1:])
