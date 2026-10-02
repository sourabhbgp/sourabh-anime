# Generates video/compositions/s7.html (S7, the turn: the voice note). Run from the project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-v8/s7/make_s7.py
# Also writes the derived images S7 needs into video/assets/img/v8/ (panels, screen masks, s7b-guilt2 with the
# painted tear drop retouched out: Sourabh's note "no tears", 2026-10-02).
# Shot table, screen quads, phone UI and flashes live here; the HTML is written out in full (no DOM built at runtime).
import json, shutil
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
ART, V8 = ROOT / "media/art", ROOT / "video/assets/img/v8"
DUR = 16.86                      # reel 96.06 to 112.92 (assembly.json)
ST = json.load(open(ROOT / "video-v8/s7/states.json"))["states"]

# ---------- derived images ----------
for n in ["s7a-game", "s7a-phone", "s7a-freeze", "s7b-cover-closed", "s7b-cover-lifted"]:
    shutil.copy(ART / f"{n}-hd.png", V8 / f"{n}.png")
for n in ["s7a-game", "s7a-phone", "s7a-freeze", "s7b-guilt2"]:
    shutil.copy(ART / f"screens/{n}-screen-mask.png", V8 / f"{n}-scr.png")
g2 = Image.open(ART / "s7b-guilt2-hd.png").convert("RGB")
# the small painted tear drop under his right eye (hd 909..914, 1045..1054): cover it with skin from just below
src = g2.crop((900, 1062, 924, 1082))
m = Image.new("L", (24, 20), 0); ImageDraw.Draw(m).ellipse((3, 2, 21, 18), fill=255); m = m.filter(ImageFilter.GaussianBlur(2.5))
g2.paste(src, (900, 1040), m); g2.save(V8 / "s7b-guilt2.png")

H = {"s7a-game": 2554, "s7a-phone": 2554, "s7a-freeze": 2598, "s7b-cover-closed": 2598, "s7b-cover-lifted": 2598, "s7b-guilt2": 2598,
     "s1a-twirl": 2562, "s3h-give": 2567, "s5r-angry": 2552}
def fit(h):  # object-fit: cover of a 1440 x h panel into 1080 x 1920
    s = max(1080 / 1440, 1920 / h)
    return s, (1440 * s - 1080) / 2, (h * s - 1920) / 2

def hom(dst, gw, gh):
    """CSS matrix3d mapping a gw x gh div (origin 0 0) onto quad dst = TL, TR, BR, BL."""
    src = [(0, 0), (gw, 0), (gw, gh), (0, gh)]
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y, -u]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y, -v])
    _, _, V = np.linalg.svd(np.array(A, float)); Hm = V[-1].reshape(3, 3); Hm /= Hm[2, 2]
    mm = [Hm[0,0], Hm[1,0], 0, Hm[2,0], Hm[0,1], Hm[1,1], 0, Hm[2,1], 0, 0, 1, 0, Hm[0,2], Hm[1,2], 0, Hm[2,2]]
    return "matrix3d(" + ",".join(f"{x:.8g}" for x in mm) + ")", Hm

# ---------- his monitor: only a sliver shows at the right edge ----------
# Quads fitted to the screen masks (top, bottom and left mask edges as lines), the right edge put at x 1470 (30 px past
# the panel), so the virtual screen (VW x 1200 units, square units) is just the visible part: a left-aligned HUD and a
# left-aligned ELIMINATED fit inside it. VIS = units visible before the panel edge (minus the mask feather).
SLIV = {  # TL, TR, BR, BL (hd px), VW, VIS, game pan x
    "game":   ([(1337, 927), (1470, 909), (1470, 1361), (1329, 1309)], 394, 290, -760),
    "freeze": ([(1253, 830), (1470, 797), (1470, 1280), (1262, 1216)], 586, 480, -620),
    "guilt2": ([(1304, 850), (1470, 824), (1470, 1240), (1305, 1190)], 524, 410, -660),
}
BEB = ImageFont.truetype(str(ROOT / "video/assets/fonts/bebasneue-regular.ttf"), 100)
def elim_size(vis):
    return round(100 * (0.84 * vis - 24) / BEB.getlength("ELIMINATED"))

def sliver(tag, key, panel):
    q, vw, vis, pan = SLIV[key]
    mtx, _ = hom(q, vw, 1200)
    fs = elim_size(vis)
    tb = min(250, vis - 60)
    return f'''<div class="gwrap" style="-webkit-mask-image:url(assets/img/v8/{panel}-scr.png);mask-image:url(assets/img/v8/{panel}-scr.png)">
    <div class="gscr" style="width:{vw}px;transform:{mtx}">
      <div class="gpan" id="s7-{tag}pan" style="left:{pan}px"><img src="assets/img/v8/s5-game.png" alt="" />
        <img class="gy" id="s7-{tag}gy" src="assets/img/v8/s5-game.png" alt="" style="opacity:0" /></div>
      <div class="flash" id="s7-{tag}fl" style="left:{1000 + pan}px"></div>
      <div class="hud" id="s7-{tag}hud">
        <div class="sq"><b>1</b> LEFT</div>
        <div class="kl">KILLS <b>7</b></div>
        <div class="team" style="width:{tb}px"><i class="ok"><u style="width:62%"></u></i><i class="dn"></i><i class="dn"></i><i class="dn"></i></div>
        <div class="ammo">24</div>
        <div class="dmg" id="s7-{tag}dmg"></div>
      </div>
      <div class="elim" id="s7-{tag}el" style="opacity:0"><div class="band"></div><div class="et" style="font-size:{fs}px">ELIMINATED</div></div>
    </div>
  </div>'''

# ---------- the phone insert: our own voice note card on the lit screen ----------
PQ0 = [(309, 1291), (659, 1197), (1013, 1694), (624, 1793)]  # TL TR BR BL (hd px), mask corners
_c = np.mean(PQ0, axis=0); PQ = [tuple(_c + (np.array(q) - _c) * 1.05) for q in PQ0]   # grown 5 % so no blank screen edge shows
PW, PHh = 600, 1000
PM, PHm = hom(PQ, PW, PHh)
inv = np.linalg.inv(PHm)
tip = inv @ np.array([838, 1548, 1.0]); tip = tip[:2] / tip[2]        # thumb tip on the screen, in UI units
BX, BY = float(min(tip[0] - 20, 520)), float(tip[1] - 10)            # play button centre, just under the thumb
NB = 22
WAVE = [0.35, 0.6, 0.85, 0.5, 0.95, 0.7, 0.4, 0.8, 1.0, 0.55, 0.75, 0.45, 0.9, 0.65, 0.3, 0.7, 0.95, 0.5, 0.8, 0.6, 0.4, 0.25]
wx0, wx1 = 54, BX - 74
bw = (wx1 - wx0) / NB
bars = "".join(f'<i id="s7-wb{i}" style="left:{wx0 + i * bw:.1f}px;width:{bw * 0.56:.1f}px;height:{20 + 120 * WAVE[i]:.0f}px;top:{BY - 10 - (20 + 120 * WAVE[i]) / 2:.0f}px"></i>' for i in range(NB))
PHONE_UI = f'''<div class="pscr" style="transform:{PM}">
      <div class="pst"><span>11:02</span><i class="bat"></i></div>
      <div class="pav">N</div><div class="pnm">Neha</div><div class="psub">voice note</div>
      <div class="pcard" style="top:{BY - 150:.0f}px"></div>
      <div class="pwave">{bars}</div>
      <div class="ptm" style="top:{BY + 66:.0f}px"><span id="s7-tm0">0:00</span><span id="s7-tm1" style="opacity:0">0:01</span><span id="s7-tm2" style="opacity:0">0:02</span><span id="s7-tm3" style="opacity:0">0:03</span></div>
      <div class="pbtn" style="left:{BX - 58:.0f}px;top:{BY - 68:.0f}px">
        <svg id="s7-play" viewBox="0 0 100 100"><path d="M38 28 L74 50 L38 72 Z" fill="#1B2240"/></svg>
        <svg id="s7-pause" viewBox="0 0 100 100" style="opacity:0"><rect x="34" y="28" width="11" height="44" rx="3" fill="#1B2240"/><rect x="55" y="28" width="11" height="44" rx="3" fill="#1B2240"/></svg>
      </div>
      <div class="ripple" id="s7-rip" style="left:{tip[0] - 90:.0f}px;top:{tip[1] - 90:.0f}px"></div>
    </div>'''

# desk phones lit by the buzz (hd px quads of the dark phone screens on the wide panels)
DESK = {"game": [(1012, 1630), (1106, 1623), (1176, 1688), (1078, 1704)],
        "freeze": [(1010, 1474), (1093, 1471), (1170, 1517), (1086, 1529)]}
def desk_glow(tag, key):
    pts = " ".join(f"{x},{y}" for x, y in DESK[key])
    cx = sum(x for x, _ in DESK[key]) / 4; cy = sum(y for _, y in DESK[key]) / 4
    return (f'<svg class="dsk" id="s7-{tag}ph" viewBox="0 0 1440 3000" style="width:1440px;height:3000px">'
            f'<defs><radialGradient id="s7-{tag}rg"><stop offset="0" stop-color="rgba(170,205,255,.55)"/><stop offset="1" stop-color="rgba(170,205,255,0)"/></radialGradient>'
            f'<filter id="s7-{tag}bl"><feGaussianBlur stdDeviation="1.6"/></filter></defs>'
            f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="170" ry="110" fill="url(#s7-{tag}rg)" style="mix-blend-mode:screen"/>'
            f'<polygon points="{pts}" fill="#BFD6FF" filter="url(#s7-{tag}bl)" opacity=".92"/></svg>')

# echo flashes: approved panels, grey, with their mouth sets (exact S1 / S3 / S5 overlay boxes, same cover crop)
MOUTH = {"s1a-twirl": (405.0, 246.8, 300.0), "s3h-give": (202.5, 657.4, 247.5), "s5r-angry": (630.3, 677.1, 255.8)}
ANGRY_Q = [(1386, 950), (1760, 925), (1760, 1385), (1380, 1352)]   # S5 quads.py "angry"

# shots: id, panel, start, end
LIFT = 11.70                       # the lift cut, on the steel clink (foley.txt 107.76); 11.25 was too close to the 11.20 cut
SHOTS = [
    ("a", "s7a-game", 0.00, 0.80),     # loud: he is winning; buzz, the desk phone lights
    ("b", "s7a-phone", 0.80, 3.15),    # insert: our voice note card "Neha", playing (her voice 0.80 to 4.11)
    ("c", "s7a-freeze", 3.15, 4.85),   # he froze, headphones slid off; "Kya gift diya?"; ELIMINATED behind him
    ("d", "s1a-twirl", 4.85, 6.92),    # echo e1 "kaisi lag rahi hoon?" (grey)
    ("e", "s3h-give", 6.92, 9.37),     # echo e2 "kaju katli bhi laayi hoon" (grey)
    ("f", "s5r-angry", 9.37, 11.20),   # echo e3 his own "dimaag kha rahi ho!" (grey, a little stronger; voice ends 11.36)
    ("g", "s7b-cover-closed", 11.20, LIFT),  # the covered thali, his hand on the dome's knob
    ("i", "s7b-cover-lifted", LIFT, 12.60),  # HARD CUT on the clink: dome raised, kheer and two kaju katli
    ("h", "s7b-guilt2", 12.60, DUR),   # silent: hands on his head, head bowed (no tear)
]
FLASH = {"d": "s1a-twirl", "e": "s3h-give", "f": "s5r-angry"}
# whole-panel moves: origin (frame px), scale from, to, ease. Every push starts at 1.03 (gutter lines), none over 1.10.
MOVE = {
    "a": ((930, 900), 1.03, 1.05, "none"),
    "b": ((560, 1110), 1.03, 1.07, "sine.inOut"),
    "c": ((980, 720), 1.03, 1.06, "sine.inOut"),
    "d": ((560, 420), 1.04, 1.075, "sine.inOut"),
    "e": ((330, 820), 1.04, 1.075, "sine.inOut"),
    "f": ((760, 800), 1.04, 1.08, "sine.inOut"),
    "g": ((420, 920), 1.03, 1.07, "sine.inOut"),
    "i": ((420, 920), 1.03, 1.07, "sine.inOut"),
    "h": ((820, 760), 1.03, 1.07, "sine.inOut"),
}
DRIFT = {"d": -14, "e": 14, "f": -12}        # slow sideways drift (frame px over the flash) on the memories
GUN = [0.08, 0.33, 0.58]                      # gunfire on the loud opening (scene time)
BUZZ = 0.40
DMG = [3.30, 3.50]                            # he is being shot while frozen (soft red edge), then
ELIM = 3.66                                   # ELIMINATED, unnoticed
DIPS = [(4.55, 4.85, 5.15), (6.62, 6.92, 7.22), (9.07, 9.37, 9.67)]   # grey in, cut, grey out (between the grey memories)
# the return to the present (memory e3 to the covered thali): a direct 0.5 s cross-dissolve, no grey frame (full review, 2026-10-02:
#   the old grey dip here held a flat grey frame at about 11.2 to 11.45)
XF = {"g": (10.95, 11.45)}
COOL = {"c": (0.0, 0.14), "g": (0.34, 0.34), "i": (0.34, 0.34), "h": (0.20, 0.22)}   # sad grade (multiply #2E4A6B): start, end

out = []
for sid, panel, t0, t1 in SHOTS:
    s, ox, oy = fit(H[panel])
    hd = f'<div class="hdsp" style="width:1440px;height:{H[panel]}px;transform:translate({-ox:.2f}px,{-oy:.2f}px) scale({s:.6f})">'
    body = [f'<img class="panel" src="assets/img/v8/{panel}.png" alt="" />']
    if sid == "a":
        body.append(hd + desk_glow("a", "game") + sliver("a", "game", panel) + "</div>")
        body.append('<div class="sglow" id="s7-agl" style="background:radial-gradient(ellipse 300px 520px at 1080px 860px, rgba(150,200,255,.55) 0%, rgba(150,200,255,0) 100%)"></div>')
    elif sid == "b":
        body.append(hd + f'<div class="gwrap" style="-webkit-mask-image:url(assets/img/v8/{panel}-scr.png);mask-image:url(assets/img/v8/{panel}-scr.png)">' + PHONE_UI + "</div></div>")
        body.append('<div class="sglow" id="s7-bgl" style="opacity:.5;background:radial-gradient(ellipse 380px 420px at 500px 1150px, rgba(160,190,255,.45) 0%, rgba(160,190,255,0) 100%)"></div>')
    elif sid == "c":
        body.append(hd + desk_glow("c", "freeze") + sliver("c", "freeze", panel) + "</div>")
        body.append('<div class="sglow" id="s7-cgl" style="opacity:.5;background:radial-gradient(ellipse 260px 520px at 1080px 760px, rgba(150,200,255,.5) 0%, rgba(150,200,255,0) 100%)"></div>')
        body.append('<div class="sglow" id="s7-cred" style="opacity:0;background:radial-gradient(ellipse 240px 480px at 1080px 760px, rgba(255,70,60,.55) 0%, rgba(255,70,60,0) 100%)"></div>')
    elif sid == "h":
        body.append(hd + sliver("h", "guilt2", panel) + "</div>")
        body.append('<div class="sglow" style="opacity:.6;background:radial-gradient(ellipse 220px 460px at 1080px 760px, rgba(220,90,90,.35) 0%, rgba(220,90,90,0) 100%)"></div>')
    elif sid == "f":
        mtx, _ = hom(ANGRY_Q, 1600, 1200)
        body.append(hd + f'<div class="gwrap" style="-webkit-mask-image:url(assets/img/v8/s5r-angry-scr.png);mask-image:url(assets/img/v8/s5r-angry-scr.png)">'
                    f'<div class="gscr" style="width:1600px;transform:{mtx}"><div class="gpan" style="left:-130px"><img src="assets/img/v8/s5-game.png" alt="" /></div>'
                    f'<div class="hud"><div class="sq" style="left:470px">SQUAD: <b>1 LEFT</b></div></div></div></div></div>')
    if sid in FLASH:
        x, y, sz = MOUTH[panel]
        for k in range(4):
            body.append(f'<img class="mouth" id="s7-{sid}m{k}" src="assets/img/mouths/{panel}/mouth{k}.png" style="left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;opacity:{1 if k == 0 else 0}" alt="" />')
        body.append('<div class="mem"></div>')
    body.append(f'<div class="cool" id="s7-{sid}cool"></div>')
    cls = "shot cov" if sid in ("g", "i") else "shot grey3" if sid == "f" else ("shot grey" if sid in FLASH else "shot")
    out.append(f'<!-- {sid}: {panel} {t0:.2f} to {t1:.2f} -->\n<div class="{cls}" id="s7-{sid}" style="opacity:{1 if sid == "a" else 0}"><div class="kb" id="s7-{sid}kb">\n  ' + "\n  ".join(body) + "\n</div></div>")

html = '''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
@font-face { font-family: "Baloo 2"; font-weight: 800; src: url("assets/fonts/baloo2-latin-800.woff2") format("woff2"); }
@font-face { font-family: "Baloo 2"; font-weight: 600; src: url("assets/fonts/baloo2-latin-600.woff2") format("woff2"); }
@font-face { font-family: "Bebas Neue"; src: url("assets/fonts/bebasneue-regular.ttf") format("truetype"); }
[id="s7-root"] { position: absolute; inset: 0; }
.stage { position: absolute; inset: 0; overflow: hidden; background: #0E0C12; }
.shot { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
.shot.grey { filter: grayscale(.9) brightness(.78) contrast(.88); }
.shot.cov { filter: saturate(.5) brightness(.88); }   /* the cover pair: cooled toward the guilt shot */
.shot.grey3 { filter: grayscale(.8) brightness(.82) contrast(.95); }
.kb { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
.kb img.panel { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; }
.mouth { position: absolute; display: block; }
.hdsp { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
.gwrap { position: absolute; inset: 0; -webkit-mask-size: 100% 100%; mask-size: 100% 100%; }
.dsk { position: absolute; left: 0; top: 0; opacity: 0; overflow: visible; }
/* his monitor sliver: VW x 1200 units, left-aligned HUD (our own, BGMI/PUBG at a glance, no real UI or logo) */
.gscr { position: absolute; left: 0; top: 0; height: 1200px; transform-origin: 0 0; overflow: hidden; background: #6FA0D8; }
.gpan { position: absolute; top: 0; width: 2133px; height: 1200px; }
.gpan img { position: absolute; left: 0; top: 0; width: 2133px; height: 1200px; display: block; }
.gpan img.gy { filter: grayscale(1) brightness(.42) contrast(.9); }
.flash { position: absolute; top: 690px; width: 90px; height: 90px; border-radius: 50%; opacity: 0;
  background: radial-gradient(circle, rgba(255,250,210,1) 0%, rgba(255,200,80,.85) 35%, rgba(255,140,30,0) 72%); }
.hud { position: absolute; inset: 0; font-family: "Baloo 2", "Arial Black", sans-serif; font-weight: 800; color: #fff; }
.sq { position: absolute; left: 28px; top: 40px; padding: 4px 26px 0; height: 116px; line-height: 116px; font-size: 84px;
  background: rgba(10,14,20,.66); border-radius: 16px; text-shadow: 0 3px 0 rgba(0,0,0,.6); white-space: nowrap; }
.sq b { color: #FFD43A; }
.kl { position: absolute; left: 34px; top: 176px; font-size: 56px; line-height: 1; text-shadow: 0 3px 0 rgba(0,0,0,.7); }
.kl b { color: #FFD43A; }
.team { position: absolute; left: 30px; top: 270px; }
.team i { display: block; position: relative; height: 30px; margin-bottom: 16px; background: rgba(10,14,20,.6); border-radius: 6px; }
.team i.ok u { position: absolute; left: 0; top: 0; bottom: 0; background: #F2F2F2; border-radius: 6px; }
.team i.dn { background: rgba(120,120,120,.55); }
.ammo { position: absolute; left: 34px; top: 1040px; font-size: 104px; line-height: 1; text-shadow: 0 4px 0 rgba(0,0,0,.6); }
.dmg { position: absolute; inset: 0; box-shadow: inset 0 0 140px 46px rgba(230,30,30,.85); opacity: 0; }
.elim { position: absolute; inset: 0; }
.elim .band { position: absolute; left: 0; right: 0; top: 470px; height: 250px; background: linear-gradient(180deg, rgba(110,8,12,.88), rgba(150,14,18,.92)); }
.elim .et { position: absolute; left: 24px; top: 480px; height: 230px; line-height: 236px; font-family: "Bebas Neue", sans-serif; color: #FFFFFF;
  letter-spacing: 2px; white-space: nowrap; text-shadow: 0 0 18px rgba(255,80,80,.6), 0 4px 0 rgba(0,0,0,.5); }
.sglow { position: absolute; inset: 0; mix-blend-mode: screen; opacity: 0; }
/* the phone insert: our own voice note card (no messenger look: no green, no ticks, no mic bubble) */
.pscr { position: absolute; left: 0; top: 0; width: 600px; height: 1000px; transform-origin: 0 0; overflow: hidden;
  background: linear-gradient(170deg, #34457A 0%, #24305A 55%, #1C2649 100%); font-family: "Baloo 2", sans-serif; color: #fff; }
.pst { position: absolute; left: 0; right: 0; top: 50px; height: 40px; font-weight: 600; font-size: 34px; line-height: 40px; padding: 0 60px; }
.pst .bat { position: absolute; right: 60px; top: 8px; width: 46px; height: 22px; border: 3px solid #fff; border-radius: 5px; }
.pst .bat::after { content: ""; position: absolute; left: 3px; top: 3px; width: 26px; height: 10px; background: #fff; border-radius: 2px; }
.pav { position: absolute; left: 50px; top: 150px; width: 124px; height: 124px; border-radius: 50%; background: #E9857A;
  font-weight: 800; font-size: 74px; line-height: 136px; text-align: center; }
.pnm { position: absolute; left: 200px; top: 150px; font-weight: 800; font-size: 82px; line-height: 1; }
.psub { position: absolute; left: 202px; top: 236px; font-weight: 600; font-size: 40px; line-height: 1; color: #B9C8F0; }
.pcard { position: absolute; left: 28px; right: 28px; height: 300px; border-radius: 48px; background: rgba(255,255,255,.12); }
.pwave i { position: absolute; display: block; border-radius: 8px; background: #8C9CCB; }
.ptm { position: absolute; left: 56px; height: 50px; font-weight: 600; font-size: 44px; line-height: 50px; color: #D6DEF7; }
.ptm span { position: absolute; left: 0; top: 0; }
.pbtn { position: absolute; width: 116px; height: 116px; border-radius: 50%; background: #FFB547; box-shadow: 0 6px 18px rgba(0,0,0,.35); }
.pbtn svg { position: absolute; inset: 0; width: 116px; height: 116px; }
.ripple { position: absolute; width: 180px; height: 180px; border-radius: 50%; border: 8px solid rgba(255,255,255,.75); opacity: 0; }
/* memory flashes */
.mem { position: absolute; inset: 0; background: radial-gradient(ellipse 640px 1020px at 50% 46%, rgba(40,40,44,0) 52%, rgba(30,30,34,.62) 100%); }
.cool { position: absolute; inset: 0; background: #2E4A6B; mix-blend-mode: multiply; opacity: 0; }
.dip { position: absolute; inset: 0; background: #4A4D54; opacity: 0; }
.vig { position: absolute; inset: 0; opacity: 0; background: radial-gradient(ellipse 760px 1150px at 50% 50%, rgba(6,8,20,0) 58%, rgba(6,8,20,.45) 100%); }
.shade { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,8,14,.22) 0%, rgba(10,8,14,0) 14%, rgba(10,8,14,0) 78%, rgba(10,8,14,.26) 100%); }
</style>
<div id="s7-root" data-composition-id="s7" data-width="1080" data-height="1920">
<div class="stage">
''' + "\n".join(out) + '''
<div class="dip" id="s7-dip"></div>
<div class="vig" id="s7-vig"></div>
<div class="shade"></div>
</div></div>
<script>
window.__timelines = window.__timelines || {};
(function () {
  // generated by video-v8/s7/make_s7.py (edit there). Scene time 0 = reel 96.06, DUR 16.86.
  // voice (scene time, silencedetect -40 dB): Neha (phone-filtered) "Bhaiya!" 0.80 to 1.26, "Mummy ko birthday wish kiya na?"
  // 1.45 to 3.02, "Kya gift diya?" 3.42 to 4.11; echoes e1 5.01 to 6.75, e2 7.10 to 9.20, e3 9.54 to 11.36 (his own, louder);
  // silence 11.23 to 16.86 (cover lift, then the silent guilt).
  const SID = "s7", DUR = ''' + str(DUR) + ''';
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({ paused: true });
  const set0 = (el, v) => { gsap.set(el, v); tl.set(el, v, 0); };
  const ST = ''' + json.dumps(ST) + ''';
  function lipflap(tag, t0, t1) {
    const el = [0, 1, 2, 3].map((k) => P(tag + "m" + k));
    el.forEach((e, k) => set0(e, { opacity: k === 0 ? 1 : 0 }));
    const f0 = Math.round(t0 * 30), f1 = Math.min(ST.length, Math.round(t1 * 30));
    let prev = 0;
    for (let f = f0; f < f1; f++) { const s = ST[f]; if (s === prev) continue; el.forEach((e, k) => tl.set(e, { opacity: k === s ? 1 : 0 }, f / 30)); prev = s; }
    el.forEach((e, k) => tl.set(e, { opacity: k === 0 ? 1 : 0 }, f1 / 30));
  }
  const SHOTS = ''' + json.dumps([[s[0], s[2], s[3]] for s in SHOTS]) + ''';
  const MOVE = ''' + json.dumps(MOVE) + ''', DRIFT = ''' + json.dumps(DRIFT) + ''', COOL = ''' + json.dumps(COOL) + ''';
  const FLASH = ''' + json.dumps(list(FLASH)) + ''', SHOTS_G0 = 11.20, XF = ''' + json.dumps(XF) + ''';
  // ---- cuts: hard cuts; the flashes cut under a full grey dip; the return to the present (g) is a 0.5 s cross-dissolve ----
  const SPAN = { g: [SHOTS_G0, 12.60], i: [SHOTS_G0, 12.60] };   // the cover pair shares one push and one grade, so the cut reads as the lift
  SHOTS.forEach(([s, t0, t1], i) => {
    if (i > 0 && XF[s]) { const [x0, x1] = XF[s]; tl.to(P(s), { opacity: 1, duration: x1 - x0, ease: "sine.inOut" }, x0); tl.set(P(SHOTS[i - 1][0]), { opacity: 0 }, x1); }
    else if (i > 0) { tl.set(P(s), { opacity: 1 }, t0); tl.set(P(SHOTS[i - 1][0]), { opacity: 0 }, t0); }
    const [o, a, b, ease] = MOVE[s];
    gsap.set(P(s + "kb"), { transformOrigin: o[0] + "px " + o[1] + "px" }); set0(P(s + "kb"), { scale: a, x: 0 });
    const [p0, p1] = SPAN[s] || [t0, t1];
    tl.to(P(s + "kb"), { scale: b, duration: p1 - p0, ease: ease }, p0);
    if (DRIFT[s] !== undefined) tl.to(P(s + "kb"), { x: DRIFT[s], duration: t1 - t0, ease: "sine.inOut" }, t0);
    if (FLASH.includes(s)) lipflap(s, t0, t1);
    set0(P(s + "cool"), { opacity: 0 });
    if (COOL[s]) { set0(P(s + "cool"), { opacity: COOL[s][0] }); tl.to(P(s + "cool"), { opacity: COOL[s][1], duration: Math.min(1.2, p1 - p0), ease: "sine.inOut" }, p0); }
  });
  ''' + f'''const DIPS = {json.dumps(DIPS)}, GUN = {json.dumps(GUN)}, BUZZ = {BUZZ}, DMG = {json.dumps(DMG)}, ELIM = {ELIM}, NB = {NB};''' + '''
  set0(P("dip"), { opacity: 0 });
  DIPS.forEach(([a, m, b]) => { tl.to(P("dip"), { opacity: 1, duration: m - a, ease: "sine.inOut" }, a); tl.to(P("dip"), { opacity: 0, duration: b - m, ease: "sine.inOut" }, m); });
  // a soft vignette comes in for the sad half and stays
  set0(P("vig"), { opacity: 0 }); tl.to(P("vig"), { opacity: 1, duration: 1.5, ease: "sine.inOut" }, 3.15);

  // ---- a. loud game: muzzle flashes, the screen light flickers; the phone buzzes and lights up on the desk ----
  set0(P("apan"), { x: 0 }); tl.to(P("apan"), { x: -40, duration: 0.8, ease: "none" }, 0);
  set0(P("afl"), { opacity: 0 }); set0(P("agl"), { opacity: 0.55 });
  GUN.forEach((g) => { tl.set(P("afl"), { opacity: 1 }, g); tl.set(P("afl"), { opacity: 0 }, g + 0.07);
    tl.set(P("agl"), { opacity: 0.85 }, g); tl.to(P("agl"), { opacity: 0.55, duration: 0.18, ease: "none" }, g + 0.03); });
  set0(P("aph"), { opacity: 0 }); tl.to(P("aph"), { opacity: 1, duration: 0.12, ease: "sine.out" }, BUZZ);

  // ---- b. the voice note: tap (ripple under the thumb), play turns to pause, the waveform fills, the timer counts ----
  set0(P("rip"), { opacity: 0, scale: 0.5 });
  tl.to(P("rip"), { opacity: 0.9, scale: 0.8, duration: 0.08, ease: "none" }, 0.80);
  tl.to(P("rip"), { opacity: 0, scale: 1.25, duration: 0.45, ease: "sine.out" }, 0.88);
  set0(P("play"), { opacity: 1 }); set0(P("pause"), { opacity: 0 });
  tl.set(P("play"), { opacity: 0 }, 0.84); tl.set(P("pause"), { opacity: 1 }, 0.84);
  for (let i = 0; i < NB; i++) { set0(P("wb" + i), { backgroundColor: "#8C9CCB" }); tl.set(P("wb" + i), { backgroundColor: "#FFB547" }, 0.84 + (i + 0.5) / NB * 3.27); }
  [0, 1, 2, 3].forEach((k) => { set0(P("tm" + k), { opacity: k === 0 ? 1 : 0 }); if (k) { tl.set(P("tm" + (k - 1)), { opacity: 0 }, 0.84 + k); tl.set(P("tm" + k), { opacity: 1 }, 0.84 + k); } });

  // ---- c. frozen: the voice note still lit on the desk; behind him the game: hit twice, then ELIMINATED (unnoticed) ----
  set0(P("cph"), { opacity: 1 }); tl.to(P("cph"), { opacity: 0.6, duration: 1.0, ease: "sine.inOut" }, 3.9);
  set0(P("cpan"), { x: 0 }); tl.to(P("cpan"), { x: -30, duration: ELIM - 3.15, ease: "none" }, 3.15);
  set0(P("cdmg"), { opacity: 0 });
  DMG.forEach((d) => { tl.to(P("cdmg"), { opacity: 0.75, duration: 0.06, ease: "none" }, d); tl.to(P("cdmg"), { opacity: 0, duration: 0.3, ease: "sine.out" }, d + 0.08); });
  set0(P("cgy"), { opacity: 0 }); tl.to(P("cgy"), { opacity: 1, duration: 0.35, ease: "sine.inOut" }, ELIM);
  set0(P("chud"), { opacity: 1 }); tl.to(P("chud"), { opacity: 0, duration: 0.25, ease: "sine.inOut" }, ELIM);
  set0(P("cel"), { opacity: 0 }); tl.to(P("cel"), { opacity: 1, duration: 0.3, ease: "sine.out" }, ELIM + 0.1);
  set0(P("cgl"), { opacity: 0.5 }); tl.to(P("cgl"), { opacity: 0.15, duration: 0.35, ease: "sine.inOut" }, ELIM);
  set0(P("cred"), { opacity: 0 }); tl.to(P("cred"), { opacity: 1, duration: 0.4, ease: "sine.out" }, ELIM + 0.1);

  // ---- h. the guilt: the dead game stays on his screen, dim ----
  set0(P("hgy"), { opacity: 1 }); set0(P("hhud"), { opacity: 0 }); set0(P("hel"), { opacity: 0.85 });

  tl.set({}, {}, DUR);
  window.__timelines[SID] = tl;
})();
</script>
</template></body></html>
'''
assert "\u2014" not in html and "\u2013" not in html
(ROOT / "video/compositions/s7.html").write_text(html)
(ROOT / "video/specs/s7.json").write_text(json.dumps({"duration": DUR}) + "\n")
print("wrote s7.html", len(html), "thumb tip (ui units)", tip.round(1), "button", round(BX), round(BY), "elim font", {k: elim_size(v[2]) for k, v in SLIV.items()})
