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
FIT = "<script>document.fonts.ready.then(()=>document.querySelectorAll('[data-w]').forEach(e=>{e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*e.dataset.w/e.offsetWidth+'px'}))</script>"
def at(x, y, inner, st="", cls="", w=None):
    d = f' data-w="{w}"' if w else ''
    return f'<div class="abs {cls}" style="left:{x}px;top:{y}px;white-space:nowrap;width:max-content;{st}"{d}>{inner}</div>'
def frame(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body><div class="slide">{body}<div class="grain"></div></div>{FIT}</body></html>'
G = ".slide{background:radial-gradient(90% 70% at 50% 30%,#5f9150,#33683a 55%,#1b4427);color:#fff6df}"
M = ".slide{background:radial-gradient(90% 70% at 50% 30%,#fff6df,#f7e3b5 65%,#e9c985);color:#1b3d25}"
R = random.Random(8)
full = lambda b, st="": f'<svg class="abs" style="left:0;top:0;overflow:visible;{st}" width="1080" height="1350">{b}</svg>'
swipe = '<div class="abs" style="right:80px;top:56px;display:flex;align-items:center;gap:10px"><span class="s" style="font-size:66px">swipe</span>%s</div>' % arrow(120, 60, "M6 36 C36 18 70 50 112 30", "#fff6df", 5, (114, 30, -22))
def foil(w, h, seed):                                         # crinkled foil on a lying cylinder: light on top, dark below
    r = random.Random(seed); nx, ny = max(3, int(w/24)), 13; s = ""
    pt = [[(i*w/nx + (r.uniform(-9, 9) if 0 < i < nx else 0), j*h/ny + (r.uniform(-8, 8) if 0 < j < ny else 0)) for i in range(nx+1)] for j in range(ny+1)]
    for j in range(ny):
        for i in range(nx):
            a, b, c, d = pt[j][i], pt[j][i+1], pt[j+1][i+1], pt[j+1][i]; u = (j+.5)/ny
            for t in ((a, b, c), (a, c, d)):
                v = int(max(92, min(254, 226 - abs(u-.3)*165 + 26*math.exp(-((u-.24)/.08)**2) + r.uniform(-20, 20)))); q = f"rgb({v},{v+1},{min(255, v+8)})"
                s += f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in t)}" fill="{q}" stroke="{q}"/>'
    return s
def burrito(x, y, w, h, frac, rot, k):
    """One burrito that is also the chart: `frac` of its length is unwrapped."""
    rx = h*.2; cut = w*frac; r = random.Random(k+3)
    body = f'M{rx} 0 H{w-h*.42} Q{w} 0 {w} {h*.5} Q{w} {h} {w-h*.42} {h} H{rx} A{rx} {h/2} 0 0 1 {rx} 0Z'
    zz = f'M{cut} 0 ' + ' '.join(f'L{cut + (17 if j % 2 else -17) + r.uniform(-6, 6):.0f} {h*j/9:.0f}' for j in range(1, 9)) + f' L{cut} {h} H{w+30} V0Z'
    char = ''.join(f'<ellipse cx="{r.uniform(rx*2.3, max(rx*2.4, cut)):.0f}" cy="{r.uniform(18, h-24):.0f}" rx="{r.uniform(7, 24):.0f}" ry="{r.uniform(5, 13):.0f}" fill="#9c5724" opacity="{r.uniform(.25, .55):.2f}"/>' for _ in range(int(7+frac*56)))
    P = ["#5a2b1c", "#fff3d6", "#7fb14a", "#d8432f", "#f2b632", "#5a2b1c", "#fff3d6", "#8a3f22", "#4f8a34"]; fil = ''
    for _ in range(150):
        a, q = r.uniform(0, 6.28), r.random()**.5; fx, fy = rx + math.cos(a)*q*rx*.8, h/2 + math.sin(a)*q*h*.41; z = r.uniform(9, 19); c = r.choice(P)
        fil += f'<ellipse cx="{fx:.0f}" cy="{fy:.0f}" rx="{z*.8:.0f}" ry="{z:.0f}" fill="{c}" stroke="rgba(60,20,5,.35)" stroke-width="2" transform="rotate({r.uniform(0, 180):.0f} {fx:.0f} {fy:.0f})"/>'
    return (f'<g transform="translate({x} {y}) rotate({rot} {w/2} {h/2})"><defs><clipPath id="b{k}"><path d="{body}"/></clipPath><clipPath id="z{k}"><path d="{zz}"/></clipPath><clipPath id="e{k}"><ellipse cx="{rx}" cy="{h/2}" rx="{rx*.86}" ry="{h*.44}"/></clipPath>'
            f'<linearGradient id="t{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9bf7c"/><stop offset=".25" stop-color="#fdecc4"/><stop offset=".65" stop-color="#e6b872"/><stop offset="1" stop-color="#a86a30"/></linearGradient></defs>'
            f'<g clip-path="url(#b{k})"><rect width="{w}" height="{h}" fill="url(#t{k})"/>{char}<path d="{zz}" fill="#3a3a48" opacity=".45" transform="translate(-9 6)"/><g clip-path="url(#z{k})">{foil(w, h, k)}</g></g>'
            f'<ellipse cx="{rx}" cy="{h/2}" rx="{rx}" ry="{h/2}" fill="#f4d79c"/><ellipse cx="{rx}" cy="{h/2}" rx="{rx*.88}" ry="{h*.45}" fill="#4a2010"/><g clip-path="url(#e{k})">{fil}</g></g>')
def lime(x, y, q, rot=0): return f'<g transform="translate({x} {y}) rotate({rot})"><circle r="{q}" fill="#4f9a2f"/><circle r="{q*.88}" fill="#eaf5c4"/>' + ''.join(f'<path d="M0 {-q*.1} L{q*.25} {-q*.74} Q0 {-q*.86} {-q*.25} {-q*.74}Z" fill="#a8d84f" transform="rotate({k*45})"/>' for k in range(8)) + '</g>'
def chilli(x, y, k, rot): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M0 0 C40 -34 130 -30 210 26 C140 16 70 40 6 34Z" fill="#d8291f"/><path d="M20 0 C60 -14 110 -10 150 4" stroke="#ff8f7c" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M6 -4 Q-16 16 8 38 Q26 16 6 -4Z M-6 16 Q-34 4 -44 -16" fill="#3f8a33" stroke="#3f8a33" stroke-width="9" stroke-linecap="round"/></g>'
def brace(x0, x1, y, c): return f'<path d="M{x0} {y} v22 H{x1} v-22" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
SH = "filter:drop-shadow(0 34px 24px rgba(20,20,5,.45))"
slides = []
# 01 cover: one burrito, 20% unwrapped
slides.append(frame(G, f'''{swipe}
  {at(78, 104, "Only", "font-size:72px;line-height:1.1", "d")}{at(76, 176, "20%", "font-size:250px;line-height:1;color:#ffc93c;letter-spacing:-.02em", "d")}
  {at(78, 424, "of Chipotle's counter<br>orders earn points.", "font-size:62px;line-height:1.16", "d")}
  {at(80, 580, "Your café can do better.", "font-size:100px;color:#ffc93c;transform:rotate(-2deg)", "s")}
  <div class="abs" style="left:650px;top:222px;width:360px;font-size:30px;line-height:1.36">Chipotle is a big American burrito chain. Members earn points for free food.</div>
  <div class="abs" style="left:-40px;right:-40px;top:1120px;height:300px;background:repeating-linear-gradient(178deg,rgba(90,45,10,.16) 0 4px,transparent 4px 26px),linear-gradient(180deg,#c98a4c,#8a5326);box-shadow:inset 0 10px 0 #e0ab6e"></div>
  {full(burrito(50, 800, 980, 330, .2, 0, 1), SH)}
  {full(brace(54, 236, 1160, "#fff6df") + brace(262, 1026, 1160, "#fff6df") + lime(1000, 1312, 56, 20))}
  {at(54, 1190, "20% earn", "font-size:58px", "s")}{at(54, 1238, "points", "font-size:58px", "s")}{at(400, 1190, "80% don't. Still wrapped up.", "font-size:62px", "s")}
  {at(54, 1310, "Source: Chipotle, April 2026 (about 20%)", "font-size:20px")}'''))
# 02 online: the same burrito, 90% unwrapped
slides.append(frame(M, f'''
  {at(76, 110, "Online, it's", "font-size:104px;line-height:1.02", "d")}{at(76, 222, "almost", "font-size:104px;line-height:1.02", "d")}{at(520, 150, "90%.", "font-size:320px;color:#d8432f;transform:rotate(-4deg)", "s")}
  <div class="sub abs" style="left:80px;top:372px;font-size:38px;font-weight:600">The points get<br>added for them.</div>
  <svg class="abs" style="left:230px;top:520px;{SH}" width="620" height="800"><defs><linearGradient id="k"><stop offset="0" stop-color="#b98149"/><stop offset=".1" stop-color="#d8a368"/><stop offset=".84" stop-color="#cf985c"/><stop offset="1" stop-color="#a56f3a"/></linearGradient></defs><path d="M10 26 {' '.join(f'L{10+(k+1)*25} {26 if k % 2 else 4}' for k in range(24))} L612 800 L6 800Z" fill="url(#k)"/><path d="M10 70 H610" stroke="#8a5a2c" stroke-width="3" opacity=".5"/><path d="M90 30 L70 800 M534 30 L556 800" stroke="#8a5a2c" stroke-width="3" opacity=".35"/></svg>
  <div class="abs" style="left:370px;top:630px;width:350px;height:150px;border-radius:14px;background:#fffdf6;transform:rotate(-4deg);box-shadow:0 10px 14px -6px rgba(90,60,10,.5);text-align:center;padding-top:22px"><div style="font-weight:700;font-size:25px;letter-spacing:.12em">ONLINE ORDER</div><div class="s" style="font-size:76px;color:#d8432f">points added</div></div>
  {full(burrito(50, 830, 980, 320, .9, 0, 2), SH)}
  {full(brace(54, 922, 1176, "#1b3d25") + brace(942, 1026, 1176, "#1b3d25") + chilli(880, 1284, .75, -6))}
  {at(290, 1200, "almost 90% earn points", "font-size:70px;color:#1b3d25", "s")}
  {at(54, 1310, "Source: Chipotle, April 2026", "font-size:20px")}'''))
# 03 the queue: everyone thinks of lunch
def person(x, y, k, hair, top, skin, kind):
    h = {"short": '<path d="M-74 -18 Q-80 -108 0 -110 Q80 -108 74 -18 Q70 34 48 50 H-48 Q-70 34 -74 -18Z"/>', "bun": '<circle cy="-128" r="38"/><path d="M-76 -14 Q-80 -108 0 -110 Q80 -108 76 -14 Q72 40 40 56 H-40 Q-72 40 -76 -14Z"/>', "long": '<path d="M-80 -14 Q-84 -110 0 -112 Q84 -110 80 -14 L92 130 Q0 160 -92 130Z"/>', "cap": '<path d="M-74 -8 Q-80 -108 0 -110 Q80 -108 74 -8 Q70 34 48 50 H-48 Q-70 34 -74 -8Z"/>'}[kind]
    cap = '<path d="M-80 -26 Q-82 -116 0 -118 Q82 -116 80 -26 Q0 -4 -80 -26Z" fill="#d8432f"/><path d="M-34 -26 Q0 -58 34 -26" fill="none" stroke="#fff6df" stroke-width="8"/>' if kind == "cap" else ''
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M-190 420 Q-196 130 -84 104 H84 Q196 130 190 420Z" fill="{top}"/><path d="M-190 420 Q-196 130 -84 104 H-40 Q-140 150 -130 420Z" fill="#000" opacity=".12"/><rect x="-36" y="30" width="72" height="92" rx="30" fill="{skin}"/><ellipse cx="-78" cy="-16" rx="15" ry="22" fill="{skin}"/><ellipse cx="78" cy="-16" rx="15" ry="22" fill="{skin}"/><g fill="{hair}">{h}</g>{cap}</g>'
cloud = '<g fill="#fff6df"><circle cx="330" cy="640" r="120"/><circle cx="470" cy="570" r="140"/><circle cx="640" cy="560" r="150"/><circle cx="780" cy="640" r="125"/><circle cx="650" cy="720" r="125"/><circle cx="450" cy="720" r="125"/><rect x="330" y="560" width="440" height="200"/><circle cx="330" cy="860" r="26"/><circle cx="296" cy="906" r="16"/><circle cx="560" cy="866" r="26"/><circle cx="560" cy="912" r="16"/><circle cx="786" cy="836" r="26"/><circle cx="820" cy="880" r="16"/></g>'
coin = '<g transform="translate(985 420) rotate(16)"><circle r="62" fill="#d99a12"/><circle r="62" cy="-7" fill="#ffc93c"/><circle r="47" cy="-7" fill="none" stroke="#d99a12" stroke-width="6"/><path d="M0 -36 l8 18 20 2 -15 13 5 20 -18 -11 -18 11 5 -20 -15 -13 20 -2z" fill="#d99a12"/></g>'
slides.append(frame(G, f'''
  {at(78, 104, "At the counter,", "font-size:94px;line-height:1.1", "d", 830)}{at(78, 220, "people", "font-size:98px;line-height:1.1", "d")}{at(530, 186, "forget.", "font-size:186px;color:#ffc93c;transform:rotate(-4deg)", "s")}
  <div class="sub abs" style="left:80px;top:366px;font-size:35px;font-weight:600">They're hungry, and there's a queue.</div>
  {full(cloud, "filter:drop-shadow(0 20px 18px rgba(5,30,10,.35))")}{full(burrito(330, 560, 450, 160, .36, -9, 5), "filter:drop-shadow(0 12px 8px rgba(60,40,10,.35))")}
  {full(person(170, 1090, .92, "#241812", "#f2b632", "#c98a5b", "short") + person(910, 1090, .92, "#2a1a14", "#e2ab7f", "#a06a45", "long") + person(400, 1120, 1.06, "#17110d", "#d8432f", "#8d5a3a", "bun") + person(690, 1120, 1.06, "#3a2a22", "#2f7fb0", "#d59a6c", "cap"), "filter:drop-shadow(0 -6px 14px rgba(5,30,10,.35))")}
  {full(coin, "filter:drop-shadow(0 10px 8px rgba(5,30,10,.4))")}{at(800, 474, "points?", "font-size:60px;transform:rotate(5deg)", "s")}'''))
# 04 fewer points: a shorter stack
def stack(x, base, n, seed):
    r = random.Random(seed); o = ''
    for j in range(n):
        dx, y = r.uniform(-9, 9), base - j*34
        o += f'<path d="M{x-120+dx:.0f} {y-34} V{y} A120 30 0 0 0 {x+120+dx:.0f} {y} V{y-34}Z" fill="#d99a12"/>' + ''.join(f'<path d="M{x+dx+q:.0f} {y-6+(1-(q/120)**2)**.5*28:.0f} v-22" stroke="#b57c08" stroke-width="4"/>' for q in range(-100, 110, 25)) + f'<ellipse cx="{x+dx:.0f}" cy="{y-34}" rx="120" ry="30" fill="#ffc93c"/><ellipse cx="{x+dx:.0f}" cy="{y-34}" rx="92" ry="21" fill="none" stroke="#e0a21a" stroke-width="5"/>'
    return o, base - n*34
def bowl(x, y, k=1):
    r = random.Random(4); P = ["#fff3d6", "#7fb14a", "#d8432f", "#f2b632", "#5a2b1c", "#fff3d6", "#4f8a34"]
    fl = ''.join(f'<ellipse cx="{r.uniform(-112, 112):.0f}" cy="{r.uniform(-150, -112):.0f}" rx="{r.uniform(15, 30):.0f}" ry="{r.uniform(11, 20):.0f}" fill="{r.choice(P)}" stroke="rgba(60,20,5,.25)" stroke-width="2"/>' for _ in range(60))
    return f'<g transform="translate({x} {y}) scale({k})"><ellipse cy="-118" rx="146" ry="36" fill="#7a4a22"/>{fl}<path d="M-148 -120 Q-140 0 -66 6 H66 Q140 0 148 -120 Q80 -84 0 -84 Q-80 -84 -148 -120Z" fill="#c98d52"/><path d="M-148 -120 Q-140 0 -66 6 H-30 Q-104 -10 -112 -104Z" fill="#fff" opacity=".22"/></g>'
A, ya = stack(290, 1180, 15, 1); B, yb = stack(760, 1180, 7, 2)
slides.append(frame(M, f'''
  {at(76, 104, "So Chipotle", "font-size:108px;line-height:1.1", "d")}{at(76, 226, "made it", "font-size:108px;line-height:1.1", "d")}{at(580, 180, "easier.", "font-size:220px;color:#d8432f;transform:rotate(-4deg)", "s")}
  <div class="sub abs" style="left:520px;top:440px;width:480px;font-size:40px;font-weight:600">Free food now needs fewer points.</div>
  <div class="abs" style="left:0;right:0;top:1160px;height:200px;background:repeating-linear-gradient(178deg,rgba(90,45,10,.16) 0 4px,transparent 4px 26px),linear-gradient(180deg,#c98a4c,#8a5326);box-shadow:inset 0 10px 0 #e0ab6e"></div>
  {full(A + bowl(290, ya+6, .94) + B + bowl(760, yb+6, 1.06), "filter:drop-shadow(14px 20px 14px rgba(110,70,10,.4))")}
  {at(216, 1222, "before", "font-size:84px;color:#fff6df", "s")}{at(600, 1222, "since April 2026", "font-size:84px;color:#fff6df", "s")}
  <div class="abs" style="left:462px;top:670px">{arrow(200, 160, "M8 20 C90 10 160 50 176 130", "#1b3d25", 8, (178, 136, 74))}</div>
  {at(54, 1316, "Source: Chipotle, April 2026. Coins are only a picture, not real numbers.", "font-size:20px;color:#fff6df")}'''))
# 05 a chalkboard outside your café
line = lambda n, a, b: f'<div style="display:flex;gap:30px;align-items:flex-start;margin-top:44px"><div class="s" style="flex:none;width:84px;height:84px;border-radius:50%;border:6px solid #ffc93c;color:#ffc93c;font-size:78px;line-height:.98;text-align:center">{n}</div><div class="s" style="font-size:78px;line-height:.9;color:#fdfbf2">{a}<br><span style="color:#ffc93c">{b}</span></div></div>'
slides.append(frame(G, f'''
  {at(78, 104, "What can", "font-size:112px;line-height:1.1", "d")}{at(78, 226, "your café", "font-size:112px;line-height:1.1", "d")}{at(716, 182, "do?", "font-size:240px;color:#ffc93c;transform:rotate(-4deg)", "s")}
  <div class="abs" style="left:-40px;right:-40px;top:1150px;height:260px;background:linear-gradient(180deg,#a8a294,#6f6a5f);box-shadow:inset 0 8px 0 #c6c0b2"></div>
  <svg class="abs" style="left:120px;top:420px;{SH}" width="840" height="830"><path d="M60 0 H780 L836 820 H768 L758 740 H82 L72 820 H4Z" fill="#b87a3e"/><path d="M60 0 H780 L784 40 H56Z" fill="#d79a5c"/><path d="M104 50 H736 L772 690 H68Z" fill="#20302a"/><path d="M104 50 H736 L772 690 H68Z" fill="none" stroke="#7d4d20" stroke-width="7"/><g stroke="#fff" stroke-width="26" opacity=".035" stroke-linecap="round"><path d="M150 160 L600 110 M180 330 L690 250 M140 520 L660 440 M260 640 L720 580"/></g></svg>
  <div class="abs" style="left:226px;top:520px;transform:rotate(-1deg)">{line(1, "Ask every customer", "at the counter.")}{line(2, "Show them their", "points right away.")}</div>
  {full('<g fill="none" stroke="#fdfbf2" stroke-width="6" stroke-linecap="round" opacity=".9"><path d="M690 940 h118 v52 q0 50 -50 50 h-18 q-50 0 -50 -50z M808 956 q44 -4 40 30 q-4 32 -46 30 M722 918 q-12 -18 0 -36 M760 918 q-12 -18 0 -36"/><path d="M250 1040 q90 -26 200 -6 t180 -10" stroke="#ffc93c"/></g>')}
  <div class="abs" style="left:0;width:1080px;top:1262px;text-align:center;font-weight:700;font-size:38px;color:#fff">Send this to a café owner you know.</div>'''))
render(slides, HERE, "chipotle-gap", sys.argv[1:])
