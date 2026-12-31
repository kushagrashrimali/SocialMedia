"""Make-the-QR-count-twice carousel (payment speaker). Type: Unbounded + Covered By Your Grace + Poppins. Grounds: mint and coral."""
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
T = ".slide{background:radial-gradient(90% 70% at 50% 30%,#dcfaf2,#a5ecdc 60%,#6fd3c0);color:#0a2860}.d{font-weight:800;letter-spacing:-.05em}"
C = ".slide{background:radial-gradient(90% 70% at 50% 30%,#ff8a66,#ff6242 55%,#de3f22);color:#fff}.d{font-weight:800;letter-spacing:-.05em}"
def speaker(x, y, s=1):
    holes = ''.join(f'<circle cx="{170+math.cos(a)*r:.1f}" cy="{150+math.sin(a)*r:.1f}" r="6" fill="#071a40"/>' for r, n in ((0, 1), (24, 6), (48, 12), (72, 18), (96, 24)) for a in [2*math.pi*k/n for k in range(n)])
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;overflow:visible;filter:drop-shadow(0 34px 24px rgba(0,30,50,.45))" width="{340*s}" height="{400*s}" viewBox="0 0 340 400"><defs><linearGradient id="sp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f62bd"/><stop offset=".5" stop-color="#123a80"/><stop offset="1" stop-color="#081f4d"/></linearGradient></defs>'
            f'<rect width="340" height="400" rx="64" fill="url(#sp)"/><rect x="5" y="5" width="330" height="390" rx="60" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="4"/><circle cx="170" cy="150" r="116" fill="#0c2c66"/>{holes}'
            f'<rect x="70" y="300" width="200" height="58" rx="29" fill="#071a40"/><circle cx="106" cy="329" r="11" fill="#45e08a"/><rect x="134" y="322" width="100" height="14" rx="7" fill="#3d62a5"/></svg>')
def stand(x, y, w, h, inner):
    return (f'<div class="abs" style="left:{x-26}px;top:{y+h-14}px;width:{w+52}px;height:44px;border-radius:14px;background:linear-gradient(180deg,#fff,#b9cfd0);box-shadow:0 26px 26px -8px rgba(0,40,50,.45)"></div>'
            f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:30px;box-shadow:0 20px 30px -14px rgba(0,40,50,.45);{inner}</div>')
counter = '<div class="abs" style="left:0;right:0;top:1200px;height:160px;background:linear-gradient(180deg,#c98f58,#8d5a2c);box-shadow:inset 0 10px 0 #e6b988"></div>'
slides = []
slides.append(frame(T, f'''
  <div class="abs" style="right:80px;top:60px;display:flex;align-items:center;gap:10px"><span class="s" style="font-size:58px">swipe</span>{arrow(120, 60, "M6 36 C36 18 70 50 112 30", "#0a2860", 6, (114, 30, -22))}</div>
  <div class="d abs" style="left:76px;top:146px;font-size:88px;line-height:1.1">Your counter<br>already has a QR.</div>
  <div class="d abs" style="left:76px;top:372px;font-size:88px;line-height:1.1">Make it count</div>
  <div class="s abs" style="left:80px;top:462px;font-size:230px;color:#6b2ba6;transform:rotate(-4deg)">twice.</div>
  <div class="sub abs" style="left:570px;top:520px;width:440px;font-weight:600;font-size:31px">One QR to get paid. One QR to bring customers back.</div>
  {counter}
  {stand(110, 770, 360, 450, f'background:#fff;padding:34px;text-align:center">{qr(292, 5)}<div class="d" style="font-size:36px;margin-top:22px">Pay here</div>')}
  {stand(610, 770, 360, 450, 'border:8px dashed #6b2ba6;background:rgba(255,255,255,.45);text-align:center"><div class="s" style="font-size:380px;line-height:1.1;color:#6b2ba6">?</div>')}'''))
slides.append(frame(C, f'''
  <div class="abs" style="left:64px;top:130px;width:952px;height:520px;border-radius:90px;background:#fff;color:#0a2860;box-shadow:0 50px 60px -30px rgba(110,20,0,.6)">
    <div style="position:absolute;left:62px;top:66px;font-weight:700;font-size:210px;line-height:1;letter-spacing:-.05em">₹240</div>
    <div class="d" style="position:absolute;left:62px;top:300px;font-size:124px;line-height:1.1">received.</div></div>
  <svg class="abs" style="left:250px;top:640px" width="170" height="150"><path d="M10 0 L150 0 L40 140Z" fill="#fff"/></svg>
  {counter}
  {speaker(80, 822)}
  <svg class="abs" style="left:430px;top:850px" width="90" height="200" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"><path d="M10 60 Q34 98 10 136"/><path d="M42 30 Q84 98 42 166"/></svg>
  <div class="s abs" style="left:530px;top:690px;font-size:158px;transform:rotate(-5deg);line-height:.86;white-space:nowrap">But who<br>paid?</div>
  <div class="abs" style="left:590px;top:1010px;width:430px;height:196px;background:#ffe37a;color:#0a2860;transform:rotate(3deg);box-shadow:0 24px 26px -12px rgba(90,20,0,.6);padding:28px 34px" ><div class="s" style="font-size:60px;line-height:1.15">&#9633; a regular<br>&#9633; someone new</div></div>'''))
# 03 the sign on the shop door
slides.append(frame(T, f'''
  {at(76, 108, "You got the money.", "font-size:84px;line-height:1.1", "d", 920)}{at(76, 216, "But will they", "font-size:84px;line-height:1.1", "d")}
  {at(76, 296, "come back?", "font-size:210px;color:#6b2ba6;transform:rotate(-3deg)", "s")}
  <svg class="abs" style="left:90px;top:560px;filter:drop-shadow(0 30px 30px rgba(0,50,60,.4))" width="900" height="800"><defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8f3f7"/><stop offset=".5" stop-color="#8fcfd9"/><stop offset="1" stop-color="#5fa9bb"/></linearGradient><linearGradient id="wd"><stop offset="0" stop-color="#a5432c"/><stop offset=".5" stop-color="#d8603f"/><stop offset="1" stop-color="#983a25"/></linearGradient></defs><rect width="900" height="800" rx="16" fill="url(#wd)"/><rect x="70" y="70" width="760" height="730" fill="url(#gl)"/><rect x="70" y="70" width="760" height="730" fill="none" stroke="#7e2d1b" stroke-width="9"/><path d="M150 70 H330 L70 420 V190Z M410 70 H480 L70 610 V520Z" fill="#fff" opacity=".35"/><rect x="22" y="330" width="28" height="200" rx="14" fill="#f3cf86"/><path d="M450 78 L200 236 M450 78 L700 236" stroke="#0a2860" stroke-width="7"/><circle cx="450" cy="78" r="17" fill="#f3cf86"/></svg>
  <div class="abs" style="left:226px;top:786px;width:628px;height:300px;border-radius:26px;background:#fffdf4;transform:rotate(-2deg);box-shadow:0 30px 36px -14px rgba(0,40,60,.6),inset 0 0 0 10px #fffdf4,inset 0 0 0 16px #ff6242;padding:56px 0 0 50px"><div class="d" style="font-size:44px">Thank you.</div><div class="d" style="font-size:60px;color:#ff6242;line-height:1.25">Come again</div><div class="s" style="position:absolute;right:36px;top:44px;font-size:250px;line-height:.8;color:#6b2ba6;transform:rotate(12deg)">?</div></div>
  <div class="abs" style="left:226px;top:1132px;width:628px;border-radius:24px;background:#0a2860;color:#fff;padding:24px 30px;font-weight:600;font-size:33px;line-height:1.36;text-align:center">The payment shows how much they paid. It doesn't show how often they visit.</div>'''))
# 04 the empty stand is filled
rays = ''.join(f'<path d="M790 905 L{790+1100*math.cos(2*math.pi*k/28):.0f} {905+1100*math.sin(2*math.pi*k/28):.0f} L{790+1100*math.cos(2*math.pi*(k+.5)/28):.0f} {905+1100*math.sin(2*math.pi*(k+.5)/28):.0f}Z" fill="#fff" opacity=".1"/>' for k in range(28))
wstand = f'background:linear-gradient(165deg,#8b45d0,#6b2ba6 60%,#4b1b86);padding:28px;text-align:center;color:#fff"><div style="background:#fff;border-radius:22px;padding:20px 20px 14px">{qr(236, 9, "#6b2ba6")}</div><div style="display:flex;align-items:center;justify-content:center;gap:12px;margin-top:22px">{nfc(56, "#fff")}<span class="d" style="font-size:33px">Tap or scan</span></div>'
slides.append(frame(C, f'''<svg class="abs" style="left:0;top:0" width="1080" height="1350">{rays}</svg>
  {at(76, 112, "Now add a", "font-size:112px;line-height:1.1", "d")}{at(72, 236, "second QR.", "font-size:250px;transform:rotate(-3deg);color:#ffe37a", "s", 780)}
  <div class="sub abs" style="left:80px;top:506px;width:930px;font-size:35px;font-weight:600">Customers tap or scan to join. Your pass goes into Apple Wallet or Google Wallet. No app needed.</div>
  {counter}
  {stand(90, 800, 336, 420, f'background:#fff;padding:32px;text-align:center;color:#0a2860">{qr(272, 5)}<div class="d" style="font-size:34px;margin-top:20px">Pay here</div>')}
  {stand(600, 716, 380, 504, wstand)}
  <div class="s abs" style="left:452px;top:950px;font-size:180px;line-height:1">+</div>
  {at(640, 1262, "brings them back", "font-size:62px;color:#fff", "s")}{at(150, 1262, "gets you paid", "font-size:62px;color:#fff", "s")}'''))
# 05 the bubble again, now it knows the customer
slides.append(frame(T, f'''
  <div class="abs" style="left:64px;top:110px;width:952px;height:500px;border-radius:90px;background:linear-gradient(165deg,#8b45d0,#6b2ba6 55%,#521c8a);color:#fff;box-shadow:0 50px 60px -30px rgba(40,10,90,.7)">
    <div class="d" style="position:absolute;left:62px;top:62px;font-size:138px;line-height:1.1">Welcome</div><div class="s" style="position:absolute;left:70px;top:206px;font-size:290px;line-height:.95;color:#ffe37a;transform:rotate(-3deg)">back.</div></div>
  <svg class="abs" style="left:660px;top:600px" width="170" height="150"><path d="M20 0 L160 0 L130 140Z" fill="#5a2096"/></svg>
  {counter}
  {stand(560, 780, 440, 440, 'background:#fff;display:flex;align-items:center;justify-content:center"><img src="assets/logo-full.png" style="max-width:380px;max-height:360px">')}
  {speaker(110, 850, .92)}
  {at(84, 660, "See who comes back", "font-size:44px;font-weight:700")}{at(84, 722, "and who stopped.", "font-size:44px;font-weight:700")}
  <div class="abs" style="left:0;width:1080px;top:1258px;text-align:center;font-weight:700;font-size:42px;color:#fff">DM us <span style="background:#ffe37a;color:#0a2860;border-radius:12px;padding:2px 16px">"STACK"</span> to get started.</div>'''))
render(slides, HERE, "qr-twice", sys.argv[1:])
