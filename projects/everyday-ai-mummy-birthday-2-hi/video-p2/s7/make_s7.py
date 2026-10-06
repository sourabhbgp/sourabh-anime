# Generates video/compositions/s7.html AND video-p2/s7/foley.txt (part 2, S7: her door, 11:55; the sorry he cannot say,
# the card).   python3 video-p2/s7/make_s7.py   (--dur prints the scene length, --lead the voice offset, --start <shot>)
# Plan: video-p2/s7/STORYBOARD.md (shot table, sound list, music plan). Audio APPROVED and FIXED:
# media/voice/s7/approved/s7-audio.mp3 (the six beats back to back, 26.00 s) laid at LEAD = 5.24. Every cut and flap
# window is on the voice windows RE-MEASURED on the beat wavs (20 ms RMS, speech over -40 dBFS, any sound over -45;
# they match the storyboard's table to 0.02 s), scene time:
#   01 MUMMY "Khaana kha liya, beta?" 5.50-7.00 | 02 BETA (off) "Abhi" 7.65-8.17 "nahi..." 8.51-9.51
#   03 BETA gulp 10.80-10.92, "Mummy," 11.44-11.96, "woh..." 12.22-12.68, "shaam ko..." 13.06-14.10, "main..." 14.44-15.00
#   04 MUMMY "Arre," 15.37-15.81 "koi baat nahi, beta..." 16.21-17.37 "busy the na tum." 17.93-18.95 "Sab theek hai." 19.51-20.19
#   05 MUMMY "Achha..." 21.59-23.07, soft laugh 23.19-23.79, "ye peeche kya chhupa rahe ho?" 24.11-25.83
#   06 BETA hesitation breath 27.15-27.57, "Happy birthday... Mummy." 28.19-29.37, the hold to 31.24
# Lip flap: states.json = scripts/lipflap.py on s7-audio.mp3 (voice time; frame 0 = LEAD) with the laugh capped at 2
#   (.venv-voice/bin/python scripts/lipflap.py media/voice/s7/approved/s7-audio.mp3 30 --cap 17.95 18.55 2),
#   gated to the ON-SCREEN speaker's windows; mouth0 everywhere else. Mummy's soft lines never open to the wide
#   "aa" (3 -> 2): a whisper-level tender voice. No mouth overlay on a shot that dissolves to a face edit.
# SAD / quiet mode: no stickers, no pops, sine easing only, every shot one whole-panel push; pose changes are drawn panels
# (two face-only dissolves, the other pose changes hard swaps, see the note above SHOTS). The card art (front composite, thumb, inside
# words) is baked by make_art.py. The clock hands are our own SVG on the blank dial (P1 s8.html recipe), 11:55.
import json, math, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
P1 = ROOT.parent / "everyday-ai-mummy-birthday-hi"
sys.path.insert(0, str(HERE.parent))
from p2lib import fit, BASE_CSS, FW, FH

SID = "s7"
IMG = ROOT / "video/assets/img"
# v2 (review 1, Sourabh 2026-10-06): the KNOCK is a visible action in silence. The music is out by the end of the clock
# shot; fist back -> hit (knock 1) -> back -> hit (knock 2), 0.70 s apart, hard swaps with the sound on the hit frame,
# then a held beat of silence before her side. The opening grows by SH; everything from the old 2.10 (her side) on is
# shifted by SH. The table below keeps the storyboard's (v1) times; X() maps them to v2 scene time.
SH = 1.35
KNOCK = [("back", 1.20), ("hit", 1.75), ("back", 2.00), ("hit", 2.45), ("back", 2.70)]   # pose changes; the knocks on the hits
HITS = [t for k, t in KNOCK if k == "hit"]
# v2 G (Sourabh): after her side, HIS side waiting: p2s7-stepback (he has stepped back to the middle of the hall) in
# silence with the clock, then her latch and a 0.4 s dissolve to p2s7-dooropen (a hand's width, her warm light over him,
# her shape in the gap) with a very soft creak, then her face. This inserts DOOR_SB + DOOR_OPEN before the old 4.55.
DOOR_SB, DOOR_OPEN = 1.80, 1.20
SH2 = SH + DOOR_SB + DOOR_OPEN
XMAP = [(2.10, SH), (4.55, SH2)]                          # v1 time from which each shift applies
def X(t):
    d = 0.0
    for a, k in XMAP:
        if t >= a - 1e-9: d = k
    return round(t + d, 3)
LEAD = X(5.24)
DUR = X(48.00)
# Pose changes whose start == end are HARD swaps (v1 render, frames checked at full size): him -> him-up (0.3 s) and
# recog -> read (0.5 s) dissolves showed doubled, ghosted eyes mid-way; thumb -> thumb-on showed a see-through thumb even
# at 0.15 s (S4's lesson). The face-only ots -> ots-hb (0.6 s) and palm -> palm2 (0.4 s) dissolves stay: clean mid-way.

# (shot, panel, start, end, (scale from, to), view centre from, view centre to [panel px], [(pose, t0, t1)] dissolves,
#  hard swap (pose, t) or None, mouth set or None, cool grade, note)
SB_C = (800, 900)          # between him (645,725) and the door gap, p2s7-stepback hd px
PALM_C = (790, 980)        # between their faces (him 680,975; her 905,985) in the ribbon-loose p2s7-palm
KNOCK_C = (700, 730)       # between the fist back (475,725) and the knuckles on the door (910,700), p2s7-knock-* hd px
FACE = {"door": (750, 830), "mum": (770, 930), "mumeye": (770, 890), "him": (665, 820), "himeye": (665, 780),
        "ots": (882, 930), "otseye": (882, 890), "otschin": (882, 1000)}
SHOTS = [
    ("ck", "p1/s8a-clock",       0.00,  1.20, (1.03, 1.06), (801, 840), (801, 840), [], None, None, .10, "the hall clock, 11:55 (white sliver right: from 1.03)"),
    ("kc", "p2/p2s1-knock-close", 1.20, 2.10, (1.03, 1.06), (1000, 640), (1000, 640), [], None, None, 0, "the knock: back, hit, back, hit, then the held silence"),
    ("pl", "p2/p2s1-pillow",     2.10,  2.95, (1.00, 1.04), (620, 1350), (620, 1350), [], None, None, .10, "her side: the knocks, the phone face down"),
    ("dp", "p2/p2s7-dupatta",    2.95,  4.55, (1.00, 1.04), (700, 1000), (700, 1000), [], None, None, .06, "the dupatta pulled on, eyes closed, one breath"),
    ("d1", "p2/p2s7-door",       4.55,  7.53, (1.00, 1.04), FACE["door"], FACE["door"], [], None, "door", .04, "the put-on smile; Khaana kha liya, beta?"),
    ("m1", "p2/p2s7-mum",        7.53, 10.70, (1.00, 1.03), FACE["mumeye"], FACE["mumeye"], [], None, None, .03, "listening: Abhi... nahi..."),
    ("h1", "p2/p2s7-him",       10.70, 13.00, (1.00, 1.07), FACE["him"], FACE["him"], [], None, "him", .06, "the gulp; Mummy, woh..."),
    ("m2", "p2/p2s7-mum",       13.00, 17.40, (1.00, 1.05), FACE["mum"], FACE["mum"], [], None, "mum", .03, "LONG HOLD 1: shaam ko... main... / Arre, koi baat nahi, beta..."),
    ("h2", "p2/p2s7-him",       17.40, 18.60, (1.04, 1.10), FACE["him"], FACE["him"], [], None, None, .06, "her kindness lands on him"),
    ("m3", "p2/p2s7-mum",       18.60, 20.85, (1.02, 1.05), FACE["mumeye"], FACE["mumeye"], [], None, "mum", .03, "...tum. Sab theek hai. Then the silent hold"),
    ("d2", "p2/p2s7-door",      20.85, 25.95, (1.00, 1.05), FACE["door"], (FACE["door"][0] - 40, FACE["door"][1] + 40), [], None, "door", .04, "concern, then the tease (drift 30 frame px left and down)"),
    ("h3", "p2/p2s7-him",       25.95, 28.05, (1.03, 1.10), FACE["himeye"], FACE["himeye"], [("p2/p2s7-him-up", 26.90, 26.90)], None, None, .06, "caught; he looks up"),
    ("ot", "p2/p2s7-ots",       28.05, 31.30, (1.00, 1.05), FACE["otseye"], FACE["otseye"], [("p2/p2s7-ots-hb", 29.45, 30.05)], None, None, .03, "LONG HOLD 2: Happy birthday... Mummy."),
    ("hd", "p2/p2s7-hand",      31.30, 32.80, (1.03, 1.06), (730, 1050), (730, 1050), [], None, None, 0, "the handover (sliver left: from 1.03)"),
    ("c1", "p2/p2s7-thumb",     32.80, 34.00, (1.00, 1.03), (700, 760), (700, 760), [], None, None, 0, "THE CARD FRONT: the viewer first"),
    ("rc", "p2/p2s7-ots-recog", 34.00, 37.40, (1.00, 1.03), FACE["otseye"], FACE["otseye"], [], ("p2/p2s7-ots-read", 36.30), None, .03, "LONG HOLD 3: recognition, the near-silence"),
    ("c2", "p2/p2s7-thumb",     37.40, 38.90, (1.03, 1.07), (700, 760), (559, 904), [("p2/p2s7-thumb-on", 37.90, 37.90)], None, None, 0, "her thumb on the drawn boy's face"),
    ("in", "p2/p2s7-inside",    38.90, 41.80, (1.20, 1.24), (435, 730), (435, 730), [], None, None, 0, "the inside, legible (POV insert pushed for a 56 px cap)"),
    ("rd", "p2/p2s7-ots-read",  41.80, 44.60, (1.00, 1.04), FACE["otschin"], FACE["otschin"], [], None, None, .03, "she reads: the long blink held (review 1: no reset to the recognition face)"),
    ("pm", "p2/p2s7-palm",      44.60, 48.00, (1.00, 1.10), PALM_C, PALM_C, [("p2/p2s7-palm2", 46.30, 46.70)], None, None, .04, "THE PALM; cut before any hug"),
]
# v1 times -> v2 scene time; the knock shot runs from 1.20 to the shifted start of her side
SHOTS = [(sid, pan, X(a) if sid != "kc" else a, X(b), sc, c0, c1, [(q, X(da), X(db)) for q, da, db in dis],
          (sw[0], X(sw[1])) if sw else None, ms, cool, note) for sid, pan, a, b, sc, c0, c1, dis, sw, ms, cool, note in SHOTS]
KBACK, KHIT = "p2/p2s7-knock-back", "p2/p2s7-knock-hit"
KNOCK_ART = (IMG / f"{KBACK}.png").exists() and (IMG / f"{KHIT}.png").exists()
if KNOCK_ART:   # the drawn knock: base = fist back, the hit pose hard-swapped on and off
    SHOTS = [(s[0], KBACK) + s[2:5] + (KNOCK_C, KNOCK_C) + s[7:] if s[0] == "kc" else s for s in SHOTS]
# G: his side waiting, then the door opens (new panels; until they land, `him` stands in for both, no dissolve)
SB, DO = "p2/p2s7-stepback", "p2/p2s7-dooropen"
t_sb = X(4.55) - DOOR_SB - DOOR_OPEN; t_do = t_sb + DOOR_SB
DOOR_ART = (IMG / f"{SB}.png").exists() and (IMG / f"{DO}.png").exists()
LATCH_T = t_do - 0.08
sb = ("sb", SB if DOOR_ART else "p2/p2s7-him", t_sb, X(4.55), (1.00, 1.05), SB_C, SB_C,
      [(DO, t_do, t_do + 0.40)] if DOOR_ART else [], None, None, .06, "his side: he waits mid-hall; the latch; the door opens a hand's width")
SHOTS.insert([s[0] for s in SHOTS].index("d1"), sb)
# H: the tease shot opens on her concern (she sees he is unhappy) and dissolves to the put-on brightness as "Achha..." starts
CON, TEA = "p2/p2s7-door-concern", "p2/p2s7-door-tease"
TEASE_ART = (IMG / f"{CON}.png").exists() and (IMG / f"{TEA}.png").exists()
# a HARD swap 0.05 s before "Achha..." (v2 draft: the asked 0.4 s dissolve doubled her eyes and face outline mid-way;
# the edit moved her head a little)
TEASE_DIS = (X(21.59) - 0.05, X(21.59) - 0.05)
if TEASE_ART:
    SHOTS = [(s[0], CON) + s[2:7] + ([(TEA, *TEASE_DIS)],) + s[8:9] + ("tease",) + s[10:] if s[0] == "d2" else s for s in SHOTS]
START = {s[0]: s[2] for s in SHOTS}
CLOSE = {"in"}                                            # POV insert pushed past 1.10 for legibility: /* framing-ok */

# lip flap: per mouth set, the panel's face box (hd px, media/art/mouths/<panel>/box.json), the speaker's windows
# (scene s, the measured onsets), the max state
MOUTH = {"door": ("p2s7-door", (560, 640, 380), [(5.50, 7.00), (21.59, 23.07), (23.19, 23.79), (24.11, 25.83)], 2),
         "mum":  ("p2s7-mum",  (580, 750, 380), [(15.37, 15.81), (16.21, 17.37), (17.93, 18.95), (19.51, 20.19)], 2),
         "him":  ("p2s7-him",  (515, 690, 300), [(11.44, 11.96), (12.22, 12.68)], 3)}
_TB = ROOT / "media/art/mouths/p2s7-door-tease/box.json"
MOUTH["tease"] = ("p2s7-door-tease", tuple(json.load(open(_TB))["box"]) if _TB.exists() else (560, 650, 380), MOUTH["door"][2][1:], 2)
MOUTH = {k: (n, b, [(X(a), X(c)) for a, c in w], cap) for k, (n, b, w, cap) in MOUTH.items()}
# a mouth set is used only when its own grid exists for the CURRENT face (v2 redrew `him` and added `door-tease`; another
# face's mouths would paste the old face back): without it the shot plays without flap and the build says so
MOUTH_OK = {k: (ROOT / f"media/art/mouths/{v[0]}/mouth3.png").exists() and (ROOT / f"media/art/mouths/{v[0]}/box.json").exists()
            and json.load(open(ROOT / f"media/art/mouths/{v[0]}/box.json"))["box"] == list(v[1]) for k, v in MOUTH.items()}
if not all(MOUTH_OK.values()): print("NO FLAP (mouth set missing):", [k for k, ok in MOUTH_OK.items() if not ok])
ST = json.load(open(HERE / "states.json"))["states"]

def flap_states(key, t0, t1):
    _, _, wins, cap = MOUTH[key]; out = []
    for k in range(round((t1 - t0) * 30)):
        t = t0 + k / 30; f = round((t - LEAD) * 30)
        on = any(a - 1 / 30 <= t < b for a, b in wins) and 0 <= f < len(ST)
        out.append(min(ST[f], cap) if on else 0)
    return out

_H = {}
def panel_h(panel):
    if panel not in _H:
        from PIL import Image
        _H[panel] = Image.open(IMG / f"{panel}.png").size[1]
    return _H[panel]

def view(panel, s, c):
    """translate (x, y) for transformOrigin 0 0 and scale s, the panel point c centred, clamped to the frame"""
    h = panel_h(panel); sc, ox, oy = fit(h)
    X, Y = c[0] * sc - ox, c[1] * sc - oy
    x = min(0, max(FW - FW * s, FW / 2 - s * X)); y = min(0, max(FH - FH * s, FH / 2 - s * Y))
    return round(x, 1), round(y, 1)

def img(src, extra=""):
    if not (IMG / f"{src}.png").exists():
        return f'<div class="panel" style="position:absolute;inset:0;background:#141826;color:#8892b0;font:700 48px sans-serif;display:flex;align-items:center;justify-content:center">MISSING {src}</div>'
    return f'<img class="panel" src="assets/img/{src}.png" alt=""{extra} />'

def mouths(sid, key, panel):
    name, (x, y, sz), _, _ = MOUTH[key]
    s, ox, oy = fit(panel_h(panel)); L, T, S = x * s - ox, y * s - oy, sz * s
    return "".join(f'<img class="mouth" id="s7-{sid}m{k}" src="assets/img/mouths/{name}/mouth{k}.png" style="left:{L:.1f}px;top:{T:.1f}px;width:{S:.1f}px;height:{S:.1f}px;opacity:{1 if k == 0 else 0}" alt="" />' for k in range(4))

# ---- the clock (shot 1): P1 s8.html's own SVG (ticks, numerals, shadowed hands), hands set to 11:55
def clock_svg():
    src = (P1 / "video/compositions/s8.html").read_text()
    a = src.index('<div class="hdsp" style="width:1440px;height:2592px'); b = src.index("</svg>", a) + len("</svg>")
    svg = src[a:b] + "\n  </div>"
    svg = svg.replace("s8-", "s7-")
    svg = re.sub(r"<!-- hour hand: 11:05[^>]*-->", "<!-- hour hand: 11:55 = 357.5 degrees (visibly short of the 12); minute hand: 330 degrees (on the 11) -->", svg)
    svg = svg.replace("translate(801 840) rotate(332.5)", "translate(801 840) rotate(357.5)")
    svg = svg.replace("translate(801 840) rotate(30)", "translate(801 840) rotate(330)")
    assert "rotate(357.5)" in svg and "rotate(330)" in svg
    return svg
TICKS = [0.25, 1.10]                                      # the second hand's two steps (6 degrees each, from :20)

# S1's warm line under her door (the knock-close shot, steady) and the cool multiply per shot
KC_GLOW = "radial-gradient(ellipse 330px 70px at 600px 1800px, rgba(255,170,80,.28) 0%, rgba(255,160,70,0) 100%)"

def build():
    shots = []
    for sid, panel, t0, t1, sc, c0, c1, dis, swap, mset, cool, note in SHOTS:
        body = [img(panel)]
        if sid == "ck": body.append(clock_svg())
        if sid == "kc":
            if KNOCK_ART: body.append(f'<div id="s7-khit" style="position:absolute;inset:0;opacity:0">{img(KHIT)}</div>')
            else: body.append(f'<div class="glow" style="background:{KC_GLOW}"></div>')
        for k, (pose, a, b) in enumerate(dis):
            inner = mouths(sid, mset, pose) if mset == "tease" and MOUTH_OK[mset] else ""
            body.append(f'<div id="s7-{sid}d{k}" style="position:absolute;inset:0;opacity:0">{img(pose)}{inner}</div>')
        if swap: body.append(f'<div id="s7-{sid}sw" style="position:absolute;inset:0;opacity:0">{img(swap[0])}</div>')
        if mset and mset != "tease" and MOUTH_OK[mset]: body.append(mouths(sid, mset, panel))
        if cool: body.append(f'<div class="cool" style="opacity:{cool}"></div>')
        body.append('<div class="vig"></div>')
        shots.append(f'<!-- {sid}: {panel} {t0:.2f} to {t1:.2f}: {note} -->\n<div class="shot" id="s7-{sid}" style="opacity:{1 if sid == SHOTS[0][0] else 0}"><div class="kb" id="s7-{sid}kb">\n  '
                     + "\n  ".join(body) + "\n</div></div>")

    move, poses, flaps = [], [], []
    for sid, panel, t0, t1, (a, b), c0, c1, dis, swap, mset, cool, note in SHOTS:
        xa, ya = view(panel, a, c0); xb, yb = view(panel, b, c1)
        ok = " /* framing-ok */" if sid in CLOSE else ""
        move.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "0px 0px" }}); set0(P("{sid}kb"), {{ scale: {a:.2f}, x: {xa}, y: {ya} }});{ok}')
        move.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.2f}, x: {xb}, y: {yb}, duration: {t1 - t0:.2f}, ease: "sine.inOut" }}, {t0:.2f});{ok}')
        for k, (pose, da, db) in enumerate(dis):
            if db - da < 1e-6: poses.append(f'  set0(P("{sid}d{k}"), {{ opacity: 0 }}); tl.set(P("{sid}d{k}"), {{ opacity: 1 }}, {da:.3f});')
            else: poses.append(f'  set0(P("{sid}d{k}"), {{ opacity: 0 }}); tl.to(P("{sid}d{k}"), {{ opacity: 1, duration: {db - da:.3f}, ease: "sine.inOut" }}, {da:.3f});')
        if swap: poses.append(f'  set0(P("{sid}sw"), {{ opacity: 0 }}); tl.set(P("{sid}sw"), {{ opacity: 1 }}, {swap[1]:.2f});')
        if mset and MOUTH_OK[mset]: flaps.append([sid, t0, flap_states(mset, t0, t1)])
    shots_js = [[s[0], s[2], s[3]] for s in SHOTS]

    JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s7/make_s7.py (edit there). {DUR} s; S7 0.00 = the end of S5; the approved voice at {LEAD} s.
  // SAD / quiet: sine easing only, no pops, no stickers; hard cuts; pose changes are drawn panels (dissolves, one swap).
  const SID = "{SID}", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};

  // ---- hard cuts
  const SHOTS = {json.dumps(shots_js)};
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }});

  // ---- one slow whole-panel move per shot (character panels <= 1.05; the inside insert closer, marked)
{chr(10).join(move)}

  // ---- the clock: the second hand from :20, one 6 degree step on each tick
  set0(P("sec"), {{ rotation: 120, svgOrigin: "801 840" }});
  {json.dumps(TICKS)}.forEach((t, i) => tl.to(P("sec"), {{ rotation: 120 + 6 * (i + 1), duration: 0.07, ease: "power2.out", svgOrigin: "801 840" }}, t));

  // ---- the knock: fist back / knuckles on the door, hard swaps, the knock sound on each hit frame
  {"" if not KNOCK_ART else "set0(P('khit'), { opacity: 0 }); " + " ".join(f"tl.set(P('khit'), {{ opacity: {1 if k == 'hit' else 0} }}, {t:.2f});" for k, t in KNOCK)}

  // ---- drawn poses: face-only dissolves, the thumb's short dissolve, the recognition's hard swap into the blink
{chr(10).join(poses)}

  // ---- lip flap: only the on-screen speaker, only on her or his own words; mouth0 otherwise
  const FLAPS = {json.dumps(flaps)};
  FLAPS.forEach(([s, t0, st]) => {{
    const el = [0, 1, 2, 3].map((k) => P(s + "m" + k));
    el.forEach((e, k) => set0(e, {{ opacity: k === 0 ? 1 : 0 }}));
    let prev = 0;
    st.forEach((v, f) => {{ if (v === prev) return; el.forEach((e, k) => tl.set(e, {{ opacity: k === v ? 1 : 0 }}, t0 + f / 30)); prev = v; }});
    el.forEach((e, k) => tl.set(e, {{ opacity: k === 0 ? 1 : 0 }}, t0 + st.length / 30));
  }});

  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

    html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
[id="s7-root"] {{ position: absolute; inset: 0; }}
{BASE_CSS}
.mouth {{ position: absolute; display: block; }}
</style>
<div id="s7-root" data-composition-id="s7" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s7.html"
    out.write_text(html)
    (ROOT / "video/specs").mkdir(exist_ok=True); (ROOT / "video/specs/s7.json").write_text(json.dumps({"duration": DUR}) + "\n")
    print("wrote", out, len(html), "bytes;", sum(len(f[2]) for f in flaps), "flap frames")

# ---- foley.txt (the cue format of s5/mix.sh: time file gain [src_start src_dur] [filter]); scene time
S7S = "video-p2/s7/sfx"
CLOCK_G, TICK_G = float(__import__("os").environ.get("CLOCK_G", "0.03")), 0.06
KNOCK_G = (0.085, 0.077)
SILENCE = (X(34.00), X(35.50))                           # the ONE true silence (the recognition): no clock, no music
FOLEY = [  # (time in v2 scene time, file, gain, extra, note); review 1: the card's sounds up about 9.5 dB (x3)
    (HITS[0], "P1/media/sfx/knock.mp3", KNOCK_G[0], "", "KNOCK 1: knuckles on her door, a clear wooden tuk, on the hit frame (P1's knuckle knock)"),
    (HITS[1], "P1/media/sfx/knock.mp3", KNOCK_G[1], "", "KNOCK 2, a little softer"),
    (X(2.68), "P1/media/sfx/swish-soft.mp3", 0.04, "0 0.15 1500", "the phone set face down on the pillow (soft cloth)"),
    (X(3.05), "P1/media/sfx/swish-soft.mp3", 0.05, "0 0.49 2500", "the dupatta pulled round her shoulders"),
    (X(3.70), "P1/media/sfx/swish-soft.mp3", 0.03, "0 0.49 1200", "a breath in (no voice)"),
    (LATCH_T, "video-p2/s3/sfx/latch-soft.wav", 6.3, "", "her door latch, heard from his side in the silence (S3's, about -32 dBFS)"),
    (t_do + 0.02, "P1/media/sfx/door-creak.mp3", 0.03, "0 1.13 2000", "the door opens a hand's width: a very soft creak (Sourabh, v2), low-passed"),
    (t_do + 0.05, f"{S7S}/door-swing.wav", 1.0, "", "soft low air as it swings"),
    (X(20.70), "P1/media/sfx/swish-soft.mp3", 0.03, "0 0.49 2000", "she smooths her dupatta"),
    (X(31.45), "P1/media/sfx/paper-rustle.mp3", 0.12, "0 0.20 hp800", "the card passes between their fingers"),
    (X(32.10), f"{S7S}/bangle.wav", 3.0, "", "her bangles, one touch"),
    (X(38.95), "video-p2/s5/sfx/ribbon-pull.wav", 0.55, "0 0.30", "the ribbon slides off"),
    (X(39.15), "P1/media/sfx/paper-open.mp3", 0.15, "", "the card opens"),
    (X(43.30), "P1/media/sfx/swish-soft.mp3", 0.02, "0 0.12 800", "a swallow, felt (cloth band only)"),
    (X(44.75), f"{S7S}/bangle.wav", 3.0, "", "her bangles, one touch"),
]
def write_foley():
    L = ["# GENERATED by make_s7.py (edit FOLEY / CLOCK_G there). Part 2 S7 foley: time file gain [src_start src_dur] [filter]",
         "# (scene time; P1 = part 1 project dir; filter: a number = low-pass Hz, hpN = high-pass, lpN = low-pass).",
         "# The house is asleep: every sound small and real. No room tone, no fan, no creak, nothing on the card or the thumb.",
         f"# The hall clock: the second hand's tick and tock at 0.25 and 1.10 (gain {TICK_G}); nothing under the two knocks; then once",
         f"# a second from 0.70 s after knock 2 (gain {CLOCK_G}, low-passed 1.5 kHz, about -45 dB RMS in the joined mix); OUT",
         f"# {SILENCE[0]:.2f} to {SILENCE[1]:.2f} (the recognition, the one silence)."]
    L.append(f"{TICKS[0]:<6.2f} P1/media/sfx/clock-tick.mp3 {TICK_G} 0.40 0.30"); L.append(f"{TICKS[1]:<6.2f} P1/media/sfx/clock-tick.mp3 {TICK_G} 0.90 0.30")
    t, k = round(HITS[1] + 0.70, 2), 0
    while t < DUR - 0.05:
        if not (SILENCE[0] - 0.3 <= t < SILENCE[1]):
            L.append(f"{t:<6.2f} P1/media/sfx/clock-tick.mp3 {CLOCK_G} {'0.40' if k % 2 == 0 else '0.90'} 0.30 1500")
        t = round(t + 1, 2); k += 1
    for t, f, g, ex, note in FOLEY:
        L.append(f"# {note}"); L.append(f"{t:<6.2f} {f} {g} {ex}".rstrip())
    (HERE / "foley.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--lead" in sys.argv: print(f"{LEAD:.2f}")
    elif "--sh" in sys.argv: print(f"{SH:.2f}")
    elif "--xmap" in sys.argv: print(json.dumps(XMAP))
    elif "--start" in sys.argv: print(f"{START[sys.argv[sys.argv.index('--start') + 1]]:.2f}")
    else: build(); write_foley(); print("wrote foley.txt;", " ".join(f"{s[0]}:{s[2]:.2f}" for s in SHOTS), "end", DUR)
