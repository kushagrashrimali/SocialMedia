"""Single image for salons (blush): a wedding-style invitation that asks the client back, with the salon pass beside it.
Type: DM Serif Display + Allura + Poppins, the same look as the salon carousel."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "_common"))
from common import RESET, qr, nfc, arrow, render

CSS = RESET + """
@font-face{font-family:DS;src:url(assets/dm-serif-display-latin-400-normal.woff2)}
@font-face{font-family:AL;src:url(assets/allura-latin-400-normal.woff2)}
@font-face{font-family:P;src:url(assets/poppins-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:P;src:url(assets/poppins-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:P;src:url(assets/poppins-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:P;src:url(assets/poppins-latin-700-normal.woff2);font-weight:700}
:root{--teal:#06737c;--deep:#04484f;--blush:#f6e8df;--peach:#ffd7c2;--ink:#0a2860;--gold:#e5c58a}
body{font-family:P,sans-serif}
.t{background:radial-gradient(90% 70% at 50% 35%,#13a0a3 0%,#06737c 50%,#04484f 100%);color:#fff}
.b{background:radial-gradient(100% 80% at 50% 30%,#fbf1ea 0%,#f6e8df 60%,#ecd6ca 100%);color:#0f2a30}
.t .grain{opacity:.2;mix-blend-mode:soft-light}
.b .grain{opacity:.16;mix-blend-mode:multiply}
.t .vig{box-shadow:inset 0 0 220px rgba(0,30,35,.5)}
.b .vig{box-shadow:inset 0 0 200px rgba(120,70,50,.16)}
.d{font-family:DS,serif;line-height:1.0;letter-spacing:-.015em;white-space:nowrap}
.s{font-family:AL,cursive;white-space:nowrap;line-height:.9}
.t .s{color:var(--peach)} .b .s{color:var(--teal)}
.sub{font-weight:500;font-size:34px;line-height:1.38}
.t .sub{color:rgba(255,255,255,.86)} .b .sub{color:#2d4a50}
"""

# icon for the fictional salon (a pair of leaves)
LEAF = lambda s, c="#fff": (f'<svg width="{s}" height="{s}" viewBox="0 0 40 40" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
    '<path d="M20 34 C8 30 6 16 12 6 C22 10 26 22 20 34Z"/><path d="M20 34 C32 30 34 18 29 10 C21 13 17 24 20 34Z"/><path d="M20 34 L20 20"/></svg>')


def frame(cls, body):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
    <div class="slide {cls}">{body}<div class="vig"></div><div class="grain"></div></div></body></html>'''


ARCH = lambda m: f"M{m} {700-m} L{m} 250 C{m} 190 {70+m*.6} 176 {84+m*.6} 140 C{110+m*.5} {92+m*.4} 190 {96+m*.5} 230 {28+m} C270 {96+m*.5} {350-m*.5} {92+m*.4} {376-m*.6} 140 C{390-m*.6} 176 {460-m} 190 {460-m} 250 L{460-m} {700-m}Z"
CARD = f'''<div class="abs" style="left:84px;top:560px;width:460px;height:700px;transform:rotate(-4deg);filter:drop-shadow(0 34px 30px rgba(90,40,25,.45))">
  <svg class="abs" width="460" height="700"><defs><linearGradient id="t" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f8f95"/><stop offset=".6" stop-color="#06656d"/><stop offset="1" stop-color="#04484f"/></linearGradient><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7e3b0"/><stop offset=".5" stop-color="#c9994f"/><stop offset="1" stop-color="#f0d699"/></linearGradient></defs>
    <path d="{ARCH(4)}" fill="url(#t)"/><path d="{ARCH(20)}" fill="none" stroke="url(#g)" stroke-width="5"/><path d="{ARCH(32)}" fill="none" stroke="url(#g)" stroke-width="1.8"/></svg>
  <div class="abs" style="left:0;right:0;top:128px;text-align:center;color:#fff">{LEAF(66, "#f0d699")}
    <div style="font-weight:500;font-size:22px;letter-spacing:.05em;margin-top:14px;color:#f6e8df">The wedding is over.</div>
    <div class="s" style="font-size:90px;color:#ffd7c2;margin-top:28px">You're<br>invited back</div>
    <div style="font-weight:500;font-size:22px;margin-top:22px;color:#f6e8df">for your next visit to</div>
    <div class="d" style="font-size:43px;margin-top:10px;color:#f0d699">The Saffron Room</div>
    <div style="width:150px;height:2px;background:#c9994f;margin:20px auto 0"></div>
    <div style="font-weight:600;font-size:22px;letter-spacing:.24em;margin-top:16px">FEBRUARY</div></div></div>'''
PASS = f'''<div class="abs" style="left:596px;top:600px;width:404px;height:330px;border-radius:30px;transform:rotate(4deg);background:linear-gradient(150deg,#8b43c9,#6b2ba6 55%,#4a1a7c);color:#fff;padding:28px 30px;box-shadow:0 38px 46px -18px rgba(70,20,80,.65),inset 0 0 0 2px rgba(255,255,255,.14)">
  <div style="display:flex;align-items:center;gap:12px">{LEAF(38)}<span class="d" style="font-size:33px">The Saffron Room</span></div>
  <div style="font-weight:500;font-size:20px;opacity:.85;margin-top:42px">Points</div><div style="font-weight:700;font-size:92px;line-height:1">120</div>
  <div class="abs" style="right:28px;bottom:30px;background:#fff;border-radius:14px;padding:11px;line-height:0">{qr(112, 8, "#2b0d4d")}</div></div>'''
slides = [frame("b", f'''
  <div class="abs d" style="left:84px;top:90px;font-size:120px">Don't lose your<br>wedding season<br>clients in</div>
  <div class="abs s" style="left:566px;top:356px;font-size:136px;-webkit-text-stroke:2px #06737c;transform:rotate(-5deg)">February.</div>
  {CARD}{PASS}
  <div class="abs sub" style="left:606px;top:966px;width:420px;font-size:29px">Give them your pass today. <br>See who comes back.<br><b style="font-weight:700;color:#06737c">DM us "STACK".</b></div>
  <img class="abs" src="assets/logo-full.png" style="left:606px;top:1168px;width:156px">
  <div class="abs" style="right:70px;top:1298px;font-size:17px;opacity:.7">Example salon</div>''')]
render(slides, HERE, "salon-wedding-season", sys.argv[1:])
