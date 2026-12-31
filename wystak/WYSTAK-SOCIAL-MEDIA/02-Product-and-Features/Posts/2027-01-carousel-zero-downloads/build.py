"""Zero-downloads carousel (one long bill). Type: Bricolage Grotesque + Space Mono + Poppins. Grounds: lilac and deep violet."""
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
L = ".slide{background:radial-gradient(90% 70% at 50% 35%,#efe9ff,#d3c4f8 65%,#b9a5ee);color:#2a0f4a}.d{font-weight:800;letter-spacing:-.045em}"
V = ".slide{background:radial-gradient(90% 70% at 50% 35%,#8a45c9,#6b2ba6 50%,#43156f);color:#fff}.d{font-weight:800;letter-spacing:-.045em}"
TOP, HT = 860, 300                                    # the bill crosses every slide at the same height
def bill(x, w, inner):
    teeth = lambda y, up: ''.join(f'<path d="M{i*24} {y} l12 {-12 if up else 12} l12 {12 if up else -12} z"/>' for i in range(w//24+1))
    return f'''<svg class="abs" style="left:{x}px;top:{TOP-14}px;filter:drop-shadow(0 30px 24px rgba(40,10,80,.38))" width="{w}" height="{HT+28}" fill="#fffef9"><rect y="13" width="{w}" height="{HT+2}"/>{teeth(14, True)}{teeth(HT+14, False)}</svg>
    <div class="abs" style="left:{x}px;top:{TOP}px;width:{w}px;height:{HT}px;overflow:hidden;color:#1b1526;font-family:S;background:linear-gradient(90deg,rgba(60,20,110,.10),transparent 12%,transparent 60%,rgba(60,20,110,.07) 76%,transparent 90%)">{inner}</div>'''
def row(x, y, t, s=30, c="#1b1526"): return f'<div style="position:absolute;left:{x}px;top:{y}px;font-size:{s}px;color:{c};white-space:nowrap">{t}</div>'
dash = '<div style="position:absolute;left:0;right:0;top:%dpx;border-top:4px dashed #b9b0c8"></div>'
bean = lambda s, c="#fff": f'<svg width="{s}" height="{s}" viewBox="0 0 40 40" fill="none" stroke="{c}" stroke-width="3.4"><ellipse cx="20" cy="20" rx="11" ry="16" transform="rotate(28 20 20)"/><path d="M26 7 C15 15 26 25 14 33"/></svg>'
slides = []
slides.append(frame(L, f'''
  <div class="abs" style="right:80px;top:66px;display:flex;align-items:center;gap:12px"><span class="s" style="font-size:32px;color:#6b2ba6">swipe</span>{arrow(120, 60, "M6 30 L112 30", "#6b2ba6", 6, (114, 30, 0))}</div>
  <div class="d abs" style="left:76px;top:128px;font-size:228px;line-height:.86">Zero</div>
  <div class="d abs" style="left:76px;top:318px;font-size:176px;line-height:.9">downloads.</div>
  <div class="abs" style="left:84px;top:512px;font-size:50px;line-height:1.5;font-weight:600">Your customer still joins<br><span style="font-family:S;background:#6b2ba6;color:#fff;padding:0 16px">at the counter.</span></div>
  {bill(430, 700, row(70, 34, "BEAN THEORY", 46) + row(70, 96, "Table 4 &nbsp; 10:42 am", 28, "#6d6480") + dash % 148 + row(70, 172, "1 x Cappuccino", 34) + row(470, 172, "&#8377;240", 34).replace("font-size:34px","font-family:P;font-weight:700;font-size:34px") + row(70, 226, "1 x New member", 34, "#6b2ba6") + row(470, 226, "FREE", 34, "#6b2ba6"))}
  <div class="abs" style="left:-60px;top:770px;width:530px;height:480px;border-radius:60px 46px 46px 60px;background:linear-gradient(160deg,#4a2b72,#24103f 60%,#170829);box-shadow:0 60px 70px -30px rgba(40,10,80,.8),inset 0 5px 0 rgba(255,255,255,.18)"></div>
  <div class="abs" style="left:432px;top:838px;width:26px;height:344px;border-radius:13px;background:#0d0418;box-shadow:10px 0 16px rgba(20,0,50,.35)"></div>
  <div class="abs" style="left:60px;top:840px;width:310px;height:170px;border-radius:22px;background:linear-gradient(160deg,#c9f7ee,#8fe3d5);box-shadow:inset 0 0 0 7px #120622;color:#0c4a45;font-family:S;font-size:32px;line-height:1.25;padding:38px 30px">PRINTING<br>YOUR BILL...</div>
  <div class="abs" style="left:66px;top:1070px;display:flex;gap:26px"><i style="width:76px;height:76px;border-radius:50%;background:#12a3a6;box-shadow:inset 0 -8px 0 rgba(0,0,0,.25)"></i><i style="width:76px;height:76px;border-radius:50%;background:#5b3b86;box-shadow:inset 0 -8px 0 rgba(0,0,0,.25)"></i><i style="width:76px;height:76px;border-radius:50%;background:#5b3b86;box-shadow:inset 0 -8px 0 rgba(0,0,0,.25)"></i></div>'''))
slides.append(frame(V, f'''
  <div class="d abs" style="left:76px;top:116px;font-size:176px;line-height:.9">They pay.</div>
  <div class="d abs" style="left:76px;top:286px;font-size:130px;line-height:1">They get</div>
  <div class="s abs" style="left:600px;top:292px;font-size:104px;background:#5fe0cf;color:#2a0f4a;padding:0 20px 10px;letter-spacing:-.06em;transform:rotate(-3deg)">points.</div>
  {bill(0, 1080, row(56, 40, "10:43 am", 28, "#6d6480") + dash % 100 + row(56, 128, "Pass", 38) + row(56, 180, "scanned", 38) + row(790, 128, "Points", 38) + row(790, 180, "+18", 74, "#6b2ba6"))}
  <div class="abs" style="left:310px;top:500px;width:430px;height:900px;border-radius:74px;padding:14px;background:linear-gradient(145deg,#8d8798,#2b2733 30%,#5d5768 70%,#1a1720);box-shadow:0 60px 80px -20px rgba(15,0,40,.75)">
    <div style="position:relative;height:100%;border-radius:62px;overflow:hidden;background:linear-gradient(170deg,#f7d9c4,#c58fd0 45%,#5a2f9a)">
      <div style="position:absolute;left:50%;top:18px;width:116px;height:34px;margin-left:-58px;border-radius:17px;background:#000"></div>
      <div style="position:absolute;top:92px;width:100%;text-align:center;font-weight:600;font-size:26px">Thursday 7 January</div>
      <div style="position:absolute;top:112px;width:100%;text-align:center;font-weight:600;font-size:124px;line-height:1.2">10:43</div>
      <div style="position:absolute;left:16px;right:16px;top:300px;border-radius:32px;background:rgba(255,255,255,.93);color:#17121f;padding:22px;display:flex;gap:18px;align-items:center;box-shadow:0 20px 30px -12px rgba(40,0,70,.5)">
        <div style="width:78px;height:78px;border-radius:20px;background:#06737c;display:flex;align-items:center;justify-content:center;flex:none">{bean(54)}</div>
        <div><div style="font-weight:700;font-size:28px">Bean Theory</div><div style="font-weight:600;font-size:30px;color:#6b2ba6">+18 points</div></div></div></div></div>
  <div class="sub abs" style="left:790px;top:560px;width:240px;font-size:32px">On the lock screen within seconds.</div>
  <div class="abs" style="left:56px;top:1285px;font-size:20px;opacity:.75">Example café</div>'''))
render(slides, HERE, "zero-downloads", sys.argv[1:])
