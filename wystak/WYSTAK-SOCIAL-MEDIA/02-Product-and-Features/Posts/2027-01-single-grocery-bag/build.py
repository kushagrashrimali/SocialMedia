"""Single image for premium grocery stores (navy): a paper bag still being packed, and the points already on the phone.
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


leaf = lambda x, y, h, r, c: f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0 C-46 {-h*.3} -40 {-h*.8} 0 {-h} C40 {-h*.8} 46 {-h*.3} 0 0Z" fill="{c}"/><path d="M0 0 L0 {-h*.88}" stroke="rgba(255,255,255,.28)" stroke-width="4"/></g>'
zig = " ".join(f"L{40 + k * 20} {250 if k % 2 else 264}" for k in range(1, 25))
BAG = f'''<svg class="abs" style="left:52px;top:640px;overflow:visible;filter:drop-shadow(0 34px 30px rgba(0,8,30,.55))" width="600" height="720" viewBox="0 0 600 720">
  <defs><linearGradient id="k" x1="0" x2="1"><stop offset="0" stop-color="#b98f55"/><stop offset=".12" stop-color="#d7b27a"/><stop offset=".8" stop-color="#cfa76c"/><stop offset="1" stop-color="#ad834a"/></linearGradient>
  <linearGradient id="m" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset=".62" stop-color="#eef3fa"/><stop offset=".63" stop-color="#cfdbea"/><stop offset="1" stop-color="#bccbdf"/></linearGradient>
  <linearGradient id="b" x1="0" x2="1"><stop offset="0" stop-color="#b9702f"/><stop offset=".45" stop-color="#e9b26a"/><stop offset="1" stop-color="#a65f25"/></linearGradient></defs>
  <path d="M44 262 L70 236 L500 236 L520 262Z" fill="#8a6433"/>
  {leaf(118, 290, 220, -22, "#1f7a45")}{leaf(150, 290, 262, -6, "#2f9a58")}{leaf(192, 290, 210, 12, "#237f4a")}
  <g transform="translate(240 60)"><path d="M0 62 L26 8 L128 8 L152 62 L152 260 L0 260Z" fill="url(#m)"/><path d="M26 8 L128 8 L128 -12 L26 -12Z" fill="#dfe8f4"/><path d="M0 62 L96 62 L152 62" stroke="#b4c4da" stroke-width="3"/><rect x="0" y="92" width="152" height="74" fill="#17408a"/><text x="76" y="141" font-family="AB" font-size="34" fill="#fff" text-anchor="middle">MILK</text></g>
  <g transform="translate(452 290) rotate(14)"><rect x="-38" y="-300" width="76" height="320" rx="38" fill="url(#b)"/>{"".join(f'<path d="M-24 {y} Q4 {y-26} 26 {y-12}" stroke="#ffe3b0" stroke-width="11" stroke-linecap="round" fill="none" opacity=".45"/>' for y in (-236, -182, -128, -74))}</g>
  <path d="M40 262 {zig} L520 262 L532 712 L28 712Z" fill="url(#k)"/>
  <path d="M96 268 L88 712 M470 268 L478 712" stroke="rgba(90,55,15,.28)" stroke-width="3"/><path d="M28 712 L88 600 M532 712 L478 600" stroke="rgba(90,55,15,.22)" stroke-width="3"/>
  <path d="M40 266 L520 266 L521 300 L39 300Z" fill="rgba(90,55,15,.14)"/></svg>
  <div class="abs" style="left:136px;top:1010px;width:396px;text-align:center;color:#3a2408">{FLOWER(62, "#3a2408")}<div style="font-family:AB;font-size:35px;letter-spacing:.02em;margin-top:6px">MARIGOLD LANE</div><div style="font-weight:600;font-size:19px;letter-spacing:.3em;margin-top:4px">GROCERS</div><div class="s" style="font-size:44px;color:#c42f25;transform:rotate(-4deg);margin-top:22px">still packing...</div></div>'''
PHONE = f'''<div class="abs" style="left:628px;top:668px;width:366px;height:760px;border-radius:62px;padding:11px;background:linear-gradient(120deg,#5a6070,#171b28 25%,#39404f 60%,#0f121c);transform:rotate(6deg);box-shadow:0 50px 70px -20px rgba(0,5,25,.85)"><div style="position:relative;height:100%;border-radius:52px;background:linear-gradient(170deg,#d9d2fb,#a79bea 45%,#6d5ccb);color:#101a33;text-align:center;padding-top:80px">
  <div class="abs" style="left:50%;top:18px;width:104px;height:30px;margin-left:-52px;border-radius:16px;background:#06070c"></div>
  <div style="font-weight:600;font-size:21px">Friday 8 January</div><div style="font-weight:700;font-size:92px;line-height:1.08">6:42</div>
  <div style="margin:34px 14px 0;border-radius:28px;background:#fff;padding:20px 18px;text-align:left;box-shadow:0 20px 30px -14px rgba(20,10,80,.6)"><div style="display:flex;gap:13px;align-items:center"><div style="width:54px;height:54px;border-radius:14px;background:#0a2860;display:grid;place-items:center">{FLOWER(36, "#ffc84a")}</div><div style="font-weight:600;font-size:22px;line-height:1.2">Marigold Lane<br><span style="font-weight:500;font-size:17px;color:#6b7186">now</span></div></div><div style="font-family:AB;font-size:38px;margin-top:12px;color:#0a2860;white-space:nowrap">+20 points</div></div></div></div>'''
slides = [frame("n", f'''
  <div class="abs d" style="left:84px;top:90px;font-size:100px">Bag not<br>packed yet?</div>
  <div class="abs d" style="left:84px;top:322px;font-size:47px">Your customer already has</div>
  <div class="abs s" style="left:84px;top:372px;font-size:142px;transform:rotate(-3deg)">20 points.</div>
  <div class="abs sub" style="left:84px;top:548px;width:930px;font-size:30px">Scan their pass. The points show on their lock screen<br>within seconds. No app needed.</div>
  {BAG}{PHONE}
  <div class="abs" style="right:70px;top:84px;width:150px;height:150px;border-radius:22px;background:#fff;display:grid;place-items:center;transform:rotate(4deg);box-shadow:0 18px 26px -10px rgba(0,5,25,.6)"><img src="assets/logo-full.png" style="width:122px"></div>
  <div class="abs" style="left:136px;width:396px;text-align:center;top:1314px;font-size:18px;color:#3a2408;z-index:6">Example store</div>''')]
render(slides, HERE, "grocery-bag", sys.argv[1:])
