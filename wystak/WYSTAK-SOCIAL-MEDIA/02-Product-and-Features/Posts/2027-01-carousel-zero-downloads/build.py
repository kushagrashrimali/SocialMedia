"""Zero-downloads carousel (the cobwebbed app poster). Type: Bricolage Grotesque + Space Mono + Poppins. Grounds: lilac and deep violet."""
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
def web(cx, cy, r, a0, a1, n=6, rings=5, c="#fff", w=3):
    P = lambda a, q: (cx + math.cos(math.radians(a))*q, cy + math.sin(math.radians(a))*q); A = [a0 + (a1-a0)*k/(n-1) for k in range(n)]; s = ""
    for k, a in enumerate(A): x, y = P(a, r*(1 if k % 2 else .86)); s += f'<path d="M{cx} {cy} L{x:.0f} {y:.0f}"/>'
    for j in range(1, rings+1):
        q = r*.84*j/rings
        for a, b in zip(A, A[1:]): x, y = P(a, q); X, Y = P(b, q); mx, my = P((a+b)/2, q*.84); s += f'<path d="M{x:.0f} {y:.0f} Q{mx:.0f} {my:.0f} {X:.0f} {Y:.0f}"/>'
    return f'<g fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round">{s}</g>'
def spider(x, y0, y, k=1, c="#2a0f4a", th="#fff"):
    legs = ''.join(f'<path d="M{sx*14} {-2+q*9} Q{sx*(46+q*3)} {-34+q*17} {sx*(52+q*2)} {4+q*20}"/>' for sx in (-1, 1) for q in range(4))
    return (f'<path d="M{x} {y0} V{y}" stroke="{th}" stroke-width="3.5"/><g transform="translate({x} {y}) scale({k})"><g fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round">{legs}</g><ellipse cy="26" rx="27" ry="31" fill="{c}"/><circle cy="-10" r="20" fill="{c}"/>'
            f'<circle cx="-8" cy="-12" r="7.5" fill="#fff"/><circle cx="8" cy="-12" r="7.5" fill="#fff"/><circle cx="-7" cy="-10" r="3.4" fill="#111"/><circle cx="9" cy="-10" r="3.4" fill="#111"/></g>')
full = lambda b, st="": f'<svg class="abs" style="left:0;top:0;{st}" width="1080" height="1350">{b}</svg>'
counter = '<div class="abs" style="left:0;right:0;top:%dpx;height:400px;background:linear-gradient(180deg,#5b2f8f,#36165f);box-shadow:inset 0 12px 0 #8b5ac6,0 -14px 30px rgba(40,10,80,.18)"></div>'
def join(k=1): return f'''<div style="width:{104*k}px;height:{104*k}px;margin:0 auto;border-radius:{26*k}px;background:linear-gradient(160deg,#13a0a3,#06737c);display:flex;align-items:center;justify-content:center">{bean(70*k)}</div><div style="font-weight:700;font-size:{31*k}px;margin-top:{16*k}px">Bean Theory</div><div style="font-size:{23*k}px;color:#6d6480">Become a member</div><div style="margin-top:{22*k}px;height:{66*k}px;border-radius:{33*k}px;background:#111;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:{24*k}px">Add to Wallet</div>'''
slides = []
# 01 cover: the old app poster nobody scans, next to the stand that works
slides.append(frame(L, f'''
  <div class="abs" style="right:80px;top:66px;display:flex;align-items:center;gap:12px"><span class="s" style="font-size:32px;color:#6b2ba6">swipe</span>{arrow(120, 60, "M6 30 L112 30", "#6b2ba6", 6, (114, 30, 0))}</div>
  {at(76, 118, "Zero", "font-size:228px;line-height:.86", "d")}{at(76, 306, "downloads.", "font-size:176px;line-height:.9", "d")}
  <div class="abs" style="left:84px;top:494px;font-size:46px;line-height:1.5;font-weight:600">Your customer still joins<br><span style="font-family:S;background:#6b2ba6;color:#fff;padding:0 16px">at the counter.</span></div>
  {counter % 1180}
  <div class="abs" style="left:500px;top:676px;width:500px;height:540px;background:linear-gradient(150deg,#a88b63,#77593a);padding:24px;transform:rotate(3deg);box-shadow:0 40px 50px -20px rgba(40,10,80,.6)"><div style="position:relative;height:100%;background:linear-gradient(160deg,#efe5cd,#d8c9a6);color:#7b6a52;text-align:center;box-shadow:inset 0 0 50px rgba(90,60,20,.35);padding-top:44px">
    <div class="d" style="font-size:66px;line-height:1.02;color:#8d5a4a">Download<br>our app!</div>
    <svg width="130" height="130" viewBox="0 0 130 130" style="margin-top:20px"><rect x="4" y="4" width="122" height="122" rx="30" fill="#b9a98a"/><path d="M65 28 V76 M44 58 L65 79 L86 58 M38 98 H92" stroke="#efe5cd" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <div class="s" style="font-size:42px;margin-top:22px;transform:rotate(-4deg);color:#7b6a52">please?</div></div></div>
  {full(web(1012, 690, 250, 88, 192, 7, 6) + web(486, 1200, 190, -92, 4, 6, 5) + web(505, 668, 150, 2, 92, 5, 4) + spider(884, 440, 604, 1.15, th="#8d6cc4"), "filter:drop-shadow(0 3px 2px rgba(60,30,90,.4))")}
  <div class="abs" style="left:92px;top:850px;width:300px;height:350px;border-radius:34px;background:linear-gradient(160deg,#19b5ab,#06737c);box-shadow:0 40px 46px -18px rgba(20,0,60,.65),inset 0 4px 0 rgba(255,255,255,.35);color:#fff;text-align:center;padding-top:34px"><div style="width:176px;height:176px;margin:0 auto;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center">{nfc(116, "#06737c")}</div><div class="d" style="font-size:52px;margin-top:22px">Tap to join</div></div>
  <div class="abs" style="left:66px;top:1186px;width:352px;height:44px;border-radius:16px;background:linear-gradient(180deg,#0e8a8c,#04484f);box-shadow:0 22px 22px -8px rgba(10,0,40,.6)"></div>
  {full('<g stroke="#ffc93c" stroke-width="11" stroke-linecap="round"><path d="M100 812 L76 778 M176 796 L164 754 M316 796 L330 754 M392 812 L416 778"/></g>')}'''))
# 02 seen from above: cup, tap disc, phone, QR card
slides.append(frame(V, f'''
  {at(76, 104, "Tap the stand.", "font-size:150px;line-height:1", "d", 900)}
  {at(76, 250, "Or scan the", "font-size:118px;line-height:1", "d")}{at(702, 250, "QR.", "font-size:112px;background:#5fe0cf;color:#2a0f4a;padding:0 22px 8px;letter-spacing:-.04em;transform:rotate(-3deg)", "s")}
  <div class="sub abs" style="left:80px;top:402px;font-size:38px">That's how a customer joins. No app needed.</div>
  <div class="abs" style="left:-150px;top:820px;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle at 42% 38%,#fff,#efe7fb 60%,#cbbbe6);box-shadow:0 50px 60px -20px rgba(15,0,40,.7)"></div>
  <div class="abs" style="left:350px;top:1040px;width:150px;height:70px;border-radius:35px;background:linear-gradient(180deg,#fff,#cdbfe6);transform:rotate(-14deg);box-shadow:0 14px 16px -6px rgba(15,0,40,.5)"></div>
  <div class="abs" style="left:-60px;top:910px;width:420px;height:420px;border-radius:50%;background:#fff;box-shadow:0 26px 34px -8px rgba(40,10,80,.55)"><div style="position:absolute;inset:24px;border-radius:50%;background:radial-gradient(circle at 45% 40%,#c58a55,#8a5028 75%,#5f3215)"><svg width="372" height="372" viewBox="0 0 100 100"><path d="M50 78 C14 54 20 26 38 28 C46 29 50 38 50 38 C50 38 54 29 62 28 C80 26 86 54 50 78Z" fill="#fbeedb"/><path d="M50 66 C28 50 32 36 41 38 C47 39 50 46 50 46 C50 46 53 39 59 38 C68 36 72 50 50 66Z" fill="#c58a55"/></svg></div></div>
  {full(''.join(f'<circle cx="610" cy="830" r="{q}" fill="none" stroke="#5fe0cf" stroke-width="{w}" opacity="{o}"/>' for q, w, o in ((268, 7, .8), (326, 6, .45), (386, 5, .22))))}
  <div class="abs" style="left:400px;top:620px;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#22c1b6,#06737c);box-shadow:0 36px 46px -12px rgba(15,0,40,.7),inset 0 5px 0 rgba(255,255,255,.35)"></div><div class="abs" style="left:432px;top:762px">{nfc(140, "#fff")}</div>
  <div class="abs" style="left:592px;top:560px;width:336px;height:660px;border-radius:58px;padding:12px;background:linear-gradient(145deg,#8d8798,#2b2733 30%,#5d5768 70%,#1a1720);transform:rotate(13deg);box-shadow:0 60px 70px -20px rgba(15,0,40,.8)"><div style="position:relative;height:100%;border-radius:48px;background:linear-gradient(170deg,#f4eefc,#d9c9f3);color:#17121f;text-align:center;padding:130px 24px 0"><div style="position:absolute;left:50%;top:18px;width:94px;height:28px;margin-left:-47px;border-radius:14px;background:#000"></div><div style="background:#fff;border-radius:34px;padding:34px 20px 26px;box-shadow:0 14px 24px -10px rgba(60,20,110,.35)">{join(.92)}</div></div></div>
  <div class="abs" style="left:420px;top:1068px;width:210px;height:250px;border-radius:20px;background:#fff;transform:rotate(-9deg);box-shadow:0 26px 30px -10px rgba(15,0,40,.65);padding:22px;text-align:center;color:#2a0f4a">{qr(166, 9, "#2a0f4a")}<div class="s" style="font-size:26px;margin-top:10px">SCAN</div></div>
  {at(56, 1290, "Example café", "font-size:22px;color:#2a0f4a;opacity:0")}'''))
# 03 two phones in a pocket
def phone(x, y, rot, title, hole):
    return f'''<div class="abs" style="left:{x}px;top:{y}px;width:372px;height:760px;border-radius:62px;padding:13px;background:linear-gradient(145deg,#8d8798,#2b2733 30%,#5d5768 70%,#1a1720);transform:rotate({rot}deg);box-shadow:0 40px 50px -16px rgba(50,15,90,.6)"><div style="position:relative;height:100%;border-radius:50px;background:#fff;color:#17121f;padding:76px 20px 0">{hole}<div style="font-weight:700;font-size:34px;padding-left:8px;white-space:nowrap">{title}</div>
    <div style="margin-top:18px;height:310px;border-radius:28px;background:linear-gradient(160deg,#17aaa8,#06737c 70%,#04545c);color:#fff;padding:24px;box-shadow:0 16px 22px -10px rgba(0,60,70,.6)"><div style="display:flex;align-items:center;gap:12px;font-weight:700;font-size:28px">{bean(44)}Bean Theory</div><div style="font-size:21px;margin-top:22px;opacity:.85">Points</div><div style="font-weight:700;font-size:78px;line-height:1.05">120</div></div></div></div>'''
slides.append(frame(L, f'''
  {at(76, 104, "Your pass goes", "font-size:134px;line-height:1", "d", 900)}{at(76, 240, "into their", "font-size:134px;line-height:1", "d")}{at(638, 244, "phone.", "font-size:100px;background:#6b2ba6;color:#fff;padding:0 20px 10px;letter-spacing:-.06em;transform:rotate(-3deg)", "s")}
  <div class="sub abs" style="left:80px;top:400px;width:900px;font-size:36px">It sits in Apple Wallet or Google Wallet, with your café's name on it.</div>
  {phone(150, 556, -7, "Apple Wallet", '<div style="position:absolute;left:50%;top:20px;width:106px;height:31px;margin-left:-53px;border-radius:16px;background:#000"></div>')}
  {phone(560, 556, 7, "Google Wallet", '<div style="position:absolute;left:50%;top:20px;width:28px;height:28px;margin-left:-14px;border-radius:50%;background:#000"></div>')}
  <svg class="abs" style="left:0;top:960px;filter:drop-shadow(0 -10px 16px rgba(40,10,80,.35))" width="1080" height="390"><defs><pattern id="dn" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><rect width="7" height="7" fill="#33448f"/><rect width="2.6" height="7" fill="#46589f"/><rect y="4" width="7" height="1.3" fill="#2a397c"/></pattern><linearGradient id="ds" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#0a1240" stop-opacity=".45"/></linearGradient></defs><path d="M0 60 Q540 150 1080 60 V390 H0Z" fill="url(#dn)"/><path d="M0 60 Q540 150 1080 60 V390 H0Z" fill="url(#ds)"/><g fill="none" stroke="#ffb347" stroke-width="6" stroke-dasharray="22 12"><path d="M0 92 Q540 182 1080 92"/><path d="M0 122 Q540 212 1080 122"/><path d="M200 390 Q360 262 540 352 Q720 262 880 390"/></g><circle cx="52" cy="112" r="21" fill="#d9925a"/><circle cx="52" cy="112" r="9" fill="#8d4f22"/><circle cx="1028" cy="112" r="21" fill="#d9925a"/><circle cx="1028" cy="112" r="9" fill="#8d4f22"/></svg>
  {at(56, 1296, "Example café", "font-size:22px;color:#fff;opacity:.85")}'''))
# 04 points on the lock screen
slides.append(frame(V, f'''
  <div class="d abs" style="left:76px;top:116px;font-size:176px;line-height:.9">They pay.</div>
  <div class="d abs" style="left:76px;top:286px;font-size:130px;line-height:1">They get</div>
  <div class="s abs" style="left:600px;top:296px;font-size:94px;background:#5fe0cf;color:#2a0f4a;padding:0 20px 10px;letter-spacing:-.06em;transform:rotate(-3deg)">points.</div>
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
# 05 the regulars' mugs; the spider moved into the one nobody uses
def mug(x, name, col, dk, when, dusty=False):
    b = (f'<path d="M196 70 Q276 66 270 134 Q264 196 190 192" fill="none" stroke="{dk}" stroke-width="26"/><path d="M12 24 H204 V190 Q204 240 152 240 H64 Q12 240 12 190Z" fill="{col}"/><path d="M160 24 H204 V190 Q204 240 152 240 H130 Q164 230 160 180Z" fill="{dk}" opacity=".6"/><rect x="34" y="52" width="13" height="130" rx="6" fill="#fff" opacity=".35"/><ellipse cx="108" cy="24" rx="96" ry="17" fill="{dk}"/><ellipse cx="108" cy="26" rx="82" ry="11" fill="{"#8b8496" if dusty else "#5a2f16"}"/>')
    steam = '' if dusty else '<path d="M80 -14 q-16 -22 0 -44 q16 -22 0 -42 M130 -14 q-16 -22 0 -44 q16 -22 0 -42" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".85"/>'
    return (f'<svg class="abs" style="left:{x}px;top:590px;overflow:visible;filter:drop-shadow(0 18px 14px rgba(40,10,80,.4))" width="230" height="200" viewBox="0 0 280 243">{b}{steam}</svg><div class="abs d" style="left:{x+8}px;top:660px;width:162px;text-align:center;font-size:44px;letter-spacing:-.02em;color:{"#2f2938" if dusty else "#fff"}">{name}</div>'
            f'<div class="abs s" style="left:{x-10}px;top:836px;width:204px;text-align:center;font-size:26px;letter-spacing:-.05em;color:{"#d3342a" if dusty else "#2a0f4a"}">{when}</div>')
slides.append(frame(L, f'''
  {at(76, 104, "You see who", "font-size:150px;line-height:1", "d")}{at(80, 254, "came back.", "font-size:122px;background:#6b2ba6;color:#fff;padding:0 24px 12px;letter-spacing:-.06em;transform:rotate(-2deg)", "s")}
  <div class="sub abs" style="left:80px;top:438px;font-weight:600;font-size:40px">You also see who stopped coming.</div>
  <div class="abs" style="left:50px;top:782px;width:980px;height:34px;border-radius:8px;background:linear-gradient(180deg,#c98f58,#8d5a2c);box-shadow:0 24px 26px -10px rgba(40,10,80,.5)"></div>
  {mug(80, "Isha", "#6b2ba6", "#4a1c78", "today")}{mug(318, "Dev", "#0f9a98", "#066168", "yesterday")}{mug(556, "Tara", "#ff7a4d", "#c94d25", "2 days ago")}{mug(794, "Arjun", "#c3bccd", "#9189a0", "26 days ago", True)}
  {full(web(1022, 606, 128, 95, 182, 6, 4) + web(800, 612, 62, 0, 92, 5, 3) + spider(924, 430, 542, .95, th="#8d6cc4"), "filter:drop-shadow(0 3px 2px rgba(60,30,90,.4))")}
  <div class="abs" style="left:300px;top:896px;width:480px;height:300px;border-radius:34px;background:#fff;transform:rotate(-2deg);box-shadow:0 36px 46px -18px rgba(40,10,80,.6);display:flex;align-items:center;justify-content:center"><img src="assets/logo-full.png" style="max-width:400px;max-height:250px"></div>
  <div class="abs" style="left:0;width:1080px;top:1232px;text-align:center;font-weight:600;font-size:40px">DM us <span style="font-family:S;background:#2a0f4a;color:#fff;padding:2px 14px">"STACK"</span> to try it at your counter.</div>
  {at(56, 1306, "Example café", "font-size:20px;opacity:.7")}'''))
render(slides, HERE, "zero-downloads", sys.argv[1:])
