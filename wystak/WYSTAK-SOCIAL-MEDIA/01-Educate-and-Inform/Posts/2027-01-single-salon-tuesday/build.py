"""Single image for salons (teal): a week in the salon diary. Tuesday is overfull, every other day is blank.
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


DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
BOOK = ["Haircut", "Colour", "Haircut", "Hair spa", "Facial", "Haircut", "Blow-dry", "Colour"]
cols = ""
for i, d in enumerate(DAYS):
    hot = d == "Tue"
    lines = "".join(f'<div style="height:54px;border-bottom:2px solid rgba(6,115,124,.22);position:relative">'
        + (f'<span class="s" style="position:absolute;left:{10 + (k * 7) % 12}px;top:9px;font-size:46px;color:#0a4a72;transform:rotate({(-3, 1, -2, 2)[k % 4]}deg)">{BOOK[k]}</span>' if hot else "") + '</div>' for k in range(8))
    cols += (f'<div style="flex:{1.25 if hot else 1};border-left:{"0" if i == 0 else "2px solid rgba(6,115,124,.3)"};{"background:rgba(255,200,170,.38)" if hot else ""}">'
             f'<div class="d" style="height:66px;text-align:center;font-size:38px;padding-top:12px;border-bottom:3px solid #06737c;color:{"#d3342a" if hot else "#16343a"}">{d}</div>{lines}</div>')
rings = "".join(f'<div class="abs" style="left:{46 + k * 62}px;top:-26px;width:16px;height:54px;border-radius:9px;background:linear-gradient(90deg,#8f9ea3,#f4f8f9 45%,#7d8c92);box-shadow:0 5px 6px rgba(0,0,0,.35)"></div><div class="abs" style="left:{42 + k * 62}px;top:18px;width:24px;height:16px;border-radius:50%;background:rgba(0,40,45,.55);z-index:-1"></div>' for k in range(15))
slides = [frame("t", f'''
  <div class="abs d" style="left:84px;top:96px;font-size:122px">Don't give<br>20% off every</div>
  <div class="abs s" style="left:100px;top:334px;font-size:196px;transform:rotate(-5deg)">Tuesday.</div>
  <div class="abs d" style="left:694px;top:420px;font-size:43px;line-height:1.14">Your clients will<br>wait for Tuesday.</div>
  <div class="abs" style="left:64px;top:626px;width:960px;height:562px;transform:rotate(-2.5deg);background:#e9dcc6;border-radius:12px;box-shadow:0 50px 80px -24px rgba(0,25,30,.75)"></div>
  <div class="abs" style="left:64px;top:614px;width:960px;height:564px;transform:rotate(-2.5deg);background:linear-gradient(175deg,#fffaf0,#f7edda);border-radius:12px;color:#16343a">
    {rings}<div class="abs" style="left:24px;right:24px;top:50px;display:flex">{cols}</div>
    <div class="abs" style="left:146px;top:-58px;width:196px;height:104px;background:linear-gradient(160deg,#e5483c,#c92f26);color:#fff;transform:rotate(-5deg);box-shadow:0 16px 20px -8px rgba(60,0,0,.5);text-align:center;z-index:4"><div class="d" style="font-size:50px;padding-top:14px">20% off</div><div style="font-weight:600;font-size:17px;letter-spacing:.1em">TUESDAY ONLY</div></div>
    <div class="abs s" style="left:520px;top:262px;font-size:136px;color:#d3342a;transform:rotate(-5deg)">empty</div>
  </div>
  <div class="abs sub" style="left:84px;top:1238px;width:940px;font-size:30px">Give points on every visit instead.<br>Then every day is a good day to come.</div>''')]
render(slides, HERE, "salon-tuesday", sys.argv[1:])
