"""Single image for premium grocery stores (cream): a short bill and a very long bill, both with the same points sticker.
Type: Archivo Black + Permanent Marker + Poppins, the same look as the grocery carousel."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "_common"))
from common import RESET, qr, nfc, arrow, render

CSS = RESET + """
@font-face{font-family:AB;src:url(assets/archivo-black-latin-400-normal.woff2)}
@font-face{font-family:PM;src:url(assets/permanent-marker-latin-400-normal.woff2)}
@font-face{font-family:P;src:url(assets/poppins-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:P;src:url(assets/poppins-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:P;src:url(assets/poppins-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:P;src:url(assets/poppins-latin-700-normal.woff2);font-weight:700}
:root{--navy:#0a2860;--aqua:#5fd4cf;--red:#e0382e;--ink:#101a33;--cream:#f2ede1;--kraft:#cfa970}
body{font-family:P,sans-serif}
.n{background:radial-gradient(90% 70% at 50% 35%,#17408a 0%,#0a2860 52%,#061a42 100%);color:#fff}
.c{background:var(--cream);color:var(--ink);background-image:radial-gradient(rgba(16,26,51,.13) 2.2px,transparent 2.6px);background-size:46px 46px}
.n .grain{opacity:.22;mix-blend-mode:soft-light}
.c .grain{opacity:.18;mix-blend-mode:multiply}
.n .vig{box-shadow:inset 0 0 220px rgba(0,10,40,.5)}
.c .vig{box-shadow:inset 0 0 200px rgba(90,70,40,.18)}
.d{font-family:AB,sans-serif;text-transform:uppercase;line-height:1.04;letter-spacing:-.012em;white-space:nowrap}
.s{font-family:PM,cursive;white-space:nowrap;line-height:1}
.n .s{color:var(--aqua)} .c .s{color:var(--red)}
.sub{font-weight:500;font-size:34px;line-height:1.35}
.n .sub{color:rgba(255,255,255,.82)} .c .sub{color:#3d4560}
"""

# icon for the fictional shop (a marigold)
FLOWER = lambda s, c="#fff": (f'<svg width="{s}" height="{s}" viewBox="0 0 40 40" fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round">'
    + ''.join(f'<ellipse cx="20" cy="9.5" rx="4.6" ry="7.5" transform="rotate({a} 20 20)"/>' for a in range(0, 360, 60))
    + '<circle cx="20" cy="20" r="3.2"/></svg>')


def frame(cls, body):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
    <div class="slide {cls}">{body}<div class="vig"></div><div class="grain"></div></div></body></html>'''


def bill(x, y, w, rot, title, items, h):
    edge = "polygon(" + ",".join(f"{k*100/24:.2f}% {'0' if k % 2 else '10px'}" for k in range(25)) + "," + ",".join(f"{k*100/24:.2f}% {'100%' if k % 2 else 'calc(100% - 10px)'}" for k in range(24, -1, -1)) + ")"
    rows = "".join(f'<div style="display:flex;justify-content:space-between;font-weight:500;font-size:25px;line-height:1;margin-top:20px"><span>{a}</span><span>{b}</span></div>' for a, b in items)
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);filter:drop-shadow(0 26px 22px rgba(70,50,20,.42))"><div style="height:100%;clip-path:{edge};background:linear-gradient(90deg,#f4f1ea,#fff 14%,#fff 84%,#efebe2);padding:42px 34px;color:#101a33">
      <div class="d" style="font-size:36px;text-align:center">{title}</div><div style="border-top:3px dashed rgba(16,26,51,.45);margin-top:22px;padding-top:4px">{rows}</div></div></div>'''
def sticker(x, y, r):
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:212px;height:212px;border-radius:50%;background:radial-gradient(circle at 35% 28%,#f0574b,#d8342a 60%,#bd2820);color:#fff;transform:rotate({r}deg);box-shadow:0 18px 22px -8px rgba(90,10,5,.6);text-align:center;z-index:5"><div class="abs" style="inset:11px;border:3px dashed rgba(255,255,255,.65);border-radius:50%"></div><div class="d" style="font-size:96px;padding-top:36px;line-height:.95">10</div><div style="font-weight:700;font-size:27px">points</div></div>'''
SMALL = [("Milk", "1"), ("Bread", "1")]
BIG = [("Basmati rice", "2"), ("Atta", "1"), ("Olive oil", "1"), ("Cheese", "3"), ("Coffee", "2"), ("Almonds", "1"), ("Pasta", "4"), ("Honey", "1"), ("Butter", "2"), ("Jam", "5"), ("Tea", "1"), ("Apples", "6"), ("Eggs", "12"), ("Paneer", "2"), ("Ghee", "1")]
slides = [frame("c", f'''
  <div class="abs d" style="left:84px;top:92px;font-size:82px">Domino's<br>doesn't ignore</div>
  <div class="abs s" style="left:84px;top:272px;font-size:128px;transform:rotate(-3deg)">small orders.</div>
  <div class="abs d" style="left:84px;top:446px;font-size:45px">Your store shouldn't either.</div>
  <div class="abs sub" style="left:84px;top:528px;width:450px;font-size:28px">In the US, Domino's gives the same 10 points for a small order or a big one. It rewards the visit, not the bill.</div>
  {bill(96, 806, 372, -4, "Small bill", SMALL, 290)}{bill(588, 560, 400, 3, "Big bill", BIG, 860)}
  {sticker(300, 1004, -10)}{sticker(700, 1004, 9)}
  <div class="abs" style="left:84px;top:1246px;width:440px;font-size:18px;line-height:1.45;color:#3d4560">Source: Domino's, September 2023.<br>Orders of $5 or more, once a day.<br>Bills are examples.</div>''')]
render(slides, HERE, "dominos-small-orders", sys.argv[1:])
