# Generates video/compositions/s5.html AND video-p2/s5/foley.txt (part 2, S5 with the merged S6: ChatGPT whispered,
# then the card).   python3 video-p2/s5/make_s5.py   (--dur prints the scene length, --lead the voice offset)
# Script: ../../script-roman.txt S5 + S6 (LOCKED). Audio APPROVED: media/voice/s5/approved/s5-audio.mp3 (13.55 s), laid
# at LEAD. Every cut is timed to word onsets MEASURED on the approved mp3 (silencedetect -40 dB, 50 ms RMS), voice time:
#   his whisper 0.26 to 7.04: "Mummy ka birthday hai" 0.26-1.40, "ek ghanta bacha hai" 1.78-2.67, "card banana hai"
#   3.20-4.05, "par na chart paper hai" 4.32-5.46 ("na" about 4.73), "na glue" 5.59-6.09 ("glue" about 5.91),
#   "Kya karun?" 6.55-7.04;
#   ChatGPT (already filtered, in his headphones) 7.58 to 13.33: "Purana shaadi card kholo" 7.58-8.92, "ek clean piece
#   kaat lo" 9.38-10.55, "glue nahi hai" 11.09-11.97, "toh ribbon se baandh do" 12.19-13.33.
# Still the sad block (script header: quiet, sine easing only, no pops; the ONE S5 sticker). The montage (S6 merged) is
# fast, a little warmer (hope). Every shot moves (a whole-panel push); pose changes are drawn panels (hard swaps);
# nothing cut out of a panel ever moves. The card's front letters and the inside words are baked by make_art.py; the
# inside words are revealed line by line here (write-on, clip of the written copy over the blank page).
# Our own voice-mode screen (no logo, "ChatGPT" as plain text) is a POV insert (the phone's face toward HIM, so we see it
# only from his eyes); its orb and the phone glow on his face in the listen shot follow ChatGPT's loudness frame by frame.
import json, math, subprocess, sys
from array import array
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from p2lib import fit, ell, glow, BASE_CSS, FW, FH

SID = "s5"
IMG = ROOT / "video/assets/img/p2"
VOICE = ROOT / "media/voice/s5/approved/s5-audio.mp3"
LEAD = 0.50                     # the hard cut from S4's phone shot: half a second on his face before the whisper (0.26 in)
V = lambda v: round(v + LEAD, 3)  # voice time -> scene time

# (shot, panel, start, end) in SCENE time, from the measured onsets above
CUTS = [
    ("w1", "p2s5-whisper",       0.00,      V(4.62)),   # headphones ON, phone low, whisper (lip flap) up to "par"
    ("i1", "p2s4-ins-glue",      V(4.62),   V(5.40)),   # INSERT: what he has (old wedding cards, gift paper, ribbon roll, sketch pens), S4's pen-tin insert, upper half
    ("g",  "p2s4-ins-glue",      V(5.40),   V(6.40)),   # INSERT: the glue stick, then (swap on "glue") the cracked one
    ("w2", "p2s5-whisper",       V(6.40),   V(7.40)),   # "Kya karun?" back on his face
    ("scr", "p2s5-listen",       V(7.40),   V(9.15)),   # POV: our own voice-mode screen, the orb follows ChatGPT
    ("l",  "p2s5-listen",        V(9.15),   V(12.19)),  # he listens, hand on the ear cup; the sticker on "glue nahi hai"
    ("n",  "p2s5-nod",           V(12.19),  V(13.93)),  # "ribbon se baandh do": he pulls the ribbon off the roll, decided (HOLD 0.6)
    ("c",  "p2s5-cut",           V(13.93),  V(15.03)),  # MONTAGE: cuts a clean piece from the old wedding card
    ("d",  "p2s5-draw",          V(15.03),  V(16.23)),  # copies the class 2 drawing (colours her saree)
    ("wr", "p2s5-write0",        V(16.23),  V(17.43)),  # writes the same words inside, in his grown-up hand
    ("t",  "p2s5-tie",           V(17.43),  V(18.53)),  # ties the ribbon round the gift paper (no glue)
    ("h",  "p2s5-card-hero",     V(18.53),  V(20.63)),  # CLOSE-UP: the finished card, about 2 s
]
SHOTS = [(s, p, round(a, 2), round(b, 2)) for s, p, a, b in CUTS]
START = {s: a for s, _, a, _ in SHOTS}
DUR = SHOTS[-1][3]

# camera: (scale from, scale to, view centre in PANEL px). The view is clamped so no panel edge ever shows.
# HIM panels (w, l, n; at most half the frame) stay at or under 1.08 and start at 1.03 (one-pixel white sliver on the
# right of whisper and nod). Inserts and the POV may go closer: `/* framing-ok */`.
CAM = {"w1": (1.03, 1.07, (720, 1150)), "i1": (1.40, 1.47, (950, 640)), "g": (1.00, 1.03, (560, 1000)),
       "w2": (1.05, 1.08, (720, 1100)), "scr": (1.00, 1.03, (720, 1284)), "l": (1.03, 1.07, (720, 1200)),
       "n": (1.03, 1.07, (760, 1250)), "c": (1.00, 1.06, (900, 1200)), "d": (1.00, 1.06, (760, 1200)),
       "wr": (1.30, 1.36, (520, 1150)), "t": (1.00, 1.06, (620, 1050)), "h": (1.00, 1.05, (730, 1150))}
CLOSE = {"i1", "wr"}
COOL = {"w1": .22, "w2": .22, "l": .22, "n": .20, "i1": .16, "g": .14, "scr": 0, "c": .08, "d": .08, "wr": .08, "t": .08, "h": .05}
SWAP = {"g": ("p2s4-ins-glue-crack", V(5.91))}         # the dry stick shows its broken top on the word "glue"

# lip flap: whisper only (states.json = scripts/lipflap.py on the approved mp3 cut at 7.30, capped at state 2: small)
ST = json.load(open(HERE / "states.json"))["states"]
FACE = (610, 790, 380)                                   # media/art/mouths/p2s5-whisper/box.json crop box, hd px

# the sticker: the ONE S5 sticker (script), on "glue nahi hai" to the end of the answer
STK_IN, STK_OUT = V(11.05), V(13.55)

# ChatGPT's loudness per frame (30 fps, scene time), 0..1, for the orb and the screen glow
def gpt_env():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(VOICE), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = array("h"); a.frombytes(raw); hop = 16000 // 30; out = {}
    for f in range(int(7.40 * 30), int(13.60 * 30)):
        seg = a[f * hop:(f + 1) * hop]
        if not seg: break
        db = 20 * math.log10(math.sqrt(sum(x * x for x in seg) / len(seg)) / 32768 + 1e-9)
        out[f] = max(0.0, min(1.0, (db + 48) / 30))
    sm, prev = {}, 0.0
    for f in sorted(out):                                  # fast attack, slower release: a breathing light, not a flicker
        v = out[f]; prev = v if v > prev else prev * 0.72 + v * 0.28; sm[f] = round(prev, 3)
    return [(round(f / 30 + LEAD, 3), v) for f, v in sm.items()]

def img(src, extra=""):
    if not (IMG / f"{src}.png").exists():
        return f'<div class="panel" style="position:absolute;inset:0;background:#141826;color:#8892b0;font:700 48px sans-serif;display:flex;align-items:center;justify-content:center">MISSING {src}</div>'
    return f'<img class="panel" src="assets/img/p2/{src}.png" alt=""{extra} />'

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

def mouths(sid):
    s, ox, oy = fit(panel_h("p2s5-whisper")); x, y, sz = FACE
    L, T, S = x * s - ox, y * s - oy, sz * s
    return "".join(f'<img class="mouth" id="s5-{sid}m{k}" src="assets/img/mouths/p2s5-whisper/mouth{k}.png" style="left:{L:.1f}px;top:{T:.1f}px;width:{S:.1f}px;height:{S:.1f}px;opacity:{1 if k == 0 else 0}" alt="" />' for k in range(4))

# the listen shot: the phone in his lap lights his face and hands (screen-blend), panel px
LISTEN_GLOW = [(690, 880, 200, 190, "185,210,255", .16, False), (700, 1470, 170, 120, "185,210,255", .22, False)]

def write_boxes():
    """the three line boxes of the inside words, panel px -> frame px (the written copy is revealed left to right)"""
    b = json.load(open(HERE / "write-lines.json"))["panel_px_boxes"]
    s, ox, oy = fit(panel_h("p2s5-write0"))
    return [[x0 * s - ox, y0 * s - oy, x1 * s - ox, y1 * s - oy] for x0, y0, x1, y1 in b]

SCREEN_UI = '''<div class="pov-bg"></div>
  <div class="phone" id="s5-phone"><div class="pscr">
    <div class="pname">ChatGPT</div>
    <div class="orbglow" id="s5-orbglow"></div><div class="orb" id="s5-orb"></div>
    <div class="pbtn pb1"><svg viewBox="0 0 60 60" width="60" height="60"><rect x="22" y="10" width="16" height="26" rx="8" fill="none" stroke="#E8ECF5" stroke-width="4"/><path d="M15 30 a15 15 0 0 0 30 0 M30 45 v7" fill="none" stroke="#E8ECF5" stroke-width="4" stroke-linecap="round"/></svg></div>
    <div class="pbtn pb2"><svg viewBox="0 0 60 60" width="60" height="60"><path d="M18 18 L42 42 M42 18 L18 42" stroke="#E8ECF5" stroke-width="5" stroke-linecap="round"/></svg></div>
  </div></div>'''

def build():
    shots = []
    for sid, panel, t0, t1 in SHOTS:
        h = panel_h(panel); body = []
        if sid == "scr":
            body.append(f'<img class="panel" src="assets/img/p2/{panel}.png" alt="" style="filter:blur(16px) brightness(.42) saturate(.8)" />')
            body.append(SCREEN_UI)
        else:
            body.append(img(panel))
        if sid in ("w1", "w2"): body.append(mouths(sid))
        if sid in SWAP: body.append(f'<div id="s5-{sid}two" style="position:absolute;inset:0;opacity:0">{img(SWAP[sid][0])}</div>')
        if sid == "wr":
            for k, (x0, y0, x1, y1) in enumerate(write_boxes()):
                body.append(f'<div class="wline" id="s5-wl{k}" style="clip-path:inset({y0:.0f}px {FW - x0:.0f}px {FH - y1:.0f}px {x0:.0f}px)">{img("p2s5-write")}</div>')
        if sid == "l": body.append(f'<div class="glow" id="s5-lglow" style="background:{glow(h, LISTEN_GLOW)};opacity:.35"></div>')
        if COOL[sid]: body.append(f'<div class="cool" style="opacity:{COOL[sid]}"></div>')
        body.append('<div class="vig"></div>')
        shots.append(f'<!-- {sid}: {panel} {t0:.2f} to {t1:.2f} -->\n<div class="shot" id="s5-{sid}" style="opacity:{1 if sid == SHOTS[0][0] else 0}"><div class="kb" id="s5-{sid}kb">\n  '
                     + "\n  ".join(body) + "\n</div></div>")

    move = []
    for sid, panel, t0, t1 in SHOTS:
        a, b, c = CAM[sid]; xa, ya = view(panel, a, c); xb, yb = view(panel, b, c)
        ok = " /* framing-ok */" if sid in CLOSE else ""
        move.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "0px 0px" }}); set0(P("{sid}kb"), {{ scale: {a:.2f}, x: {xa}, y: {ya} }});{ok}')
        move.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.2f}, x: {xb}, y: {yb}, duration: {t1 - t0:.2f}, ease: "sine.inOut" }}, {t0:.2f});{ok}')

    flaps = []
    for sid in ("w1", "w2"):
        t0, t1 = START[sid], [e for s, _, _, e in SHOTS if s == sid][0]
        f0, f1 = max(0, round((t0 - LEAD) * 30)), round((t1 - LEAD) * 30)
        lead0 = [0] * max(0, round((LEAD - t0) * 30))
        flaps.append([sid, t0, (lead0 + ST[f0:f1])[:round((t1 - t0) * 30)]])

    env = gpt_env()
    scr0, scr1 = START["scr"], START["l"]; l0, l1 = START["l"], START["n"]
    orb = [(t, v) for t, v in env if scr0 <= t < scr1]
    lgl = [(t, v) for t, v in env if l0 <= t < l1]
    wb = write_boxes()
    wr0 = START["wr"]; WL = [(0.05, 0.28), (0.30, 0.66), (0.68, 1.08)]     # line reveal windows (s into the shot)
    shots_js = [[sid, t0, t1] for sid, _, t0, t1 in SHOTS]

    JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s5/make_s5.py (edit there). {DUR} s; S5 0.00 = the end of S4; the approved voice at {LEAD} s.
  // Sad block: sine easing only, no pops; hard cuts in voice gaps; pose changes are drawn panels (hard swaps).
  const SID = "{SID}", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};

  // ---- hard cuts
  const SHOTS = {json.dumps(shots_js)};
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }});

  // ---- one slow whole-panel move per shot (character panels <= 1.08; inserts closer, marked)
{chr(10).join(move)}

  // ---- the cracked glue stick: hard swap on "glue"
  set0(P("gtwo"), {{ opacity: 0 }}); tl.set(P("gtwo"), {{ opacity: 1 }}, {SWAP["g"][1]:.3f});

  // ---- lip flap: his whisper only (small shapes, capped at 2); mouth0 on whenever the whisper panel shows
  const FLAPS = {json.dumps(flaps)};
  FLAPS.forEach(([s, t0, st]) => {{
    const el = [0, 1, 2, 3].map((k) => P(s + "m" + k));
    el.forEach((e, k) => set0(e, {{ opacity: k === 0 ? 1 : 0 }}));
    let prev = 0;
    st.forEach((v, f) => {{ if (v === prev) return; el.forEach((e, k) => tl.set(e, {{ opacity: k === v ? 1 : 0 }}, t0 + f / 30)); prev = v; }});
    el.forEach((e, k) => tl.set(e, {{ opacity: k === 0 ? 1 : 0 }}, t0 + st.length / 30));
  }});

  // ---- POV: our voice-mode screen. The phone drifts in his hand; the orb breathes with ChatGPT's voice
  set0(P("phone"), {{ rotation: -2.5, x: 0, y: 26 }}); tl.to(P("phone"), {{ rotation: -1.2, x: -8, y: 0, duration: {scr1 - scr0:.2f}, ease: "sine.inOut" }}, {scr0:.2f});
  set0(P("orb"), {{ scale: 0.92 }}); set0(P("orbglow"), {{ opacity: 0.35, scale: 0.9 }});
  {json.dumps(orb)}.forEach(([t, v]) => {{ tl.to(P("orb"), {{ scale: 0.92 + 0.2 * v, duration: 1 / 30, ease: "none" }}, t); tl.to(P("orbglow"), {{ opacity: 0.35 + 0.6 * v, scale: 0.9 + 0.3 * v, duration: 1 / 30, ease: "none" }}, t); }});

  // ---- listen: the phone's light on his face and hands follows the voice in his ears
  set0(P("lglow"), {{ opacity: 0.35 }});
  {json.dumps(lgl)}.forEach(([t, v]) => tl.to(P("lglow"), {{ opacity: 0.35 + 0.65 * v, duration: 1 / 30, ease: "none" }}, t));

  // ---- write-on: the three lines of the inside appear left to right (the written copy unclipped over the blank page)
  const WB = {json.dumps([[round(v, 1) for v in b] for b in wb])}, WL = {json.dumps(WL)};
  WB.forEach(([x0, y0, x1, y1], k) => {{
    const ins = (r) => "inset(" + y0.toFixed(0) + "px " + r.toFixed(0) + "px " + ({FH} - y1).toFixed(0) + "px " + x0.toFixed(0) + "px)";
    set0(P("wl" + k), {{ clipPath: ins({FW} - x0) }});
    tl.to(P("wl" + k), {{ clipPath: ins({FW} - x1), duration: WL[k][1] - WL[k][0], ease: "none" }}, {wr0} + WL[k][0]);
  }});

  // ---- the one S5 sticker: soft in (fade and a small rise, sine), soft out
  set0(P("stk"), {{ opacity: 0, y: 22 }});
  tl.to(P("stk"), {{ opacity: 1, y: 0, duration: 0.35, ease: "sine.out" }}, {STK_IN:.2f});
  tl.to(P("stk"), {{ opacity: 0, duration: 0.30, ease: "sine.inOut" }}, {STK_OUT:.2f});

  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

    html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
[id="s5-root"] {{ position: absolute; inset: 0; }}
{BASE_CSS}
@font-face {{ font-family: "Baloo 2"; font-weight: 600; src: url("assets/fonts/baloo2-latin-600.woff2") format("woff2"); }}
.mouth {{ position: absolute; display: block; }}
.wline {{ position: absolute; inset: 0; }}
.pov-bg {{ position: absolute; inset: 0; background: radial-gradient(ellipse 700px 900px at 50% 55%, rgba(60,90,160,.18), rgba(0,0,0,0) 70%); }}
.phone {{ position: absolute; left: 230px; top: 330px; width: 620px; height: 1220px; border-radius: 74px; background: #0A0B0F;
  box-shadow: 0 0 0 7px #1C1416, 0 30px 80px rgba(0,0,0,.6); transform-origin: 50% 60%; }}
.pscr {{ position: absolute; inset: 20px; border-radius: 58px; overflow: hidden; background: radial-gradient(ellipse 120% 80% at 50% 45%, #1A2033 0%, #0C0F18 70%); }}
.pname {{ position: absolute; top: 74px; left: 0; right: 0; text-align: center; font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 42px; color: #E8ECF5; letter-spacing: .5px; }}
.orb {{ position: absolute; left: 140px; top: 400px; width: 300px; height: 300px; border-radius: 50%;
  background: radial-gradient(circle at 40% 34%, #FFFFFF 0%, #D6E8FF 26%, #8DBBFF 58%, #3E70E0 100%); }}
.orbglow {{ position: absolute; left: 40px; top: 300px; width: 500px; height: 500px; border-radius: 50%; mix-blend-mode: screen;
  background: radial-gradient(circle, rgba(130,175,255,.55) 0%, rgba(130,175,255,.18) 45%, rgba(130,175,255,0) 70%); }}
.pbtn {{ position: absolute; bottom: 90px; width: 124px; height: 124px; border-radius: 50%; background: #23262F; display: flex; align-items: center; justify-content: center; }}
.pb1 {{ left: 120px; }} .pb2 {{ right: 120px; }}
/* sticker: Latin Hinglish, Baloo 2 800, soft (part 1 .stk), two lines */
.stk {{ position: absolute; left: 104px; top: 240px; width: 872px; height: 230px; display: flex; align-items: center; justify-content: center; text-align: center; line-height: 1.04;
  background: #FFFFFF; color: #2A1810; border: 6px solid #2A1810; border-radius: 30px; box-shadow: 8px 10px 0 #2A1810;
  font-family: "Baloo 2", sans-serif; font-weight: 800; font-size: 76px; }}
.stk span {{ display: block; padding-top: 8px; }}
.stk em {{ font-style: normal; color: #E8435A; }}
</style>
<div id="s5-root" data-composition-id="s5" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
<div class="stk" id="s5-stk"><span>Glue nahi?<br/><em>Ribbon</em> se baandh do</span></div>
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s5.html"
    out.write_text(html)
    print("wrote", out, len(html), "bytes;", sum(len(f[2]) for f in flaps), "flap frames;", len(orb) + len(lgl), "glow frames")

# ---- foley.txt (the cue format of s2/mix.sh: time file gain [src_start src_dur] [filter]), cue times from the shots
S3_CLOCK_G = 0.0105
CLOCK_G = round(S3_CLOCK_G / 2, 4)                       # S4's: the clock through his shut door
S5S = "video-p2/s5/sfx"; S4S = "video-p2/s4/sfx"
FOLEY = [  # (shot, offset from its start, file, gain, extra, note)
    ("w1", 0.12, f"{S5S}/screen-tap.wav", 1.0, "", "his thumb starts voice mode (a dull glass tick)"),
    ("i1", 0.05, "P1/media/sfx/paper-rustle.mp3", 0.010, "0 0.30 hp800", "the pile: dry card and paper"),
    ("g", 0.51, f"{S4S}/glue-snap.wav", 0.5, "", "the dried stick's broken top (softer than S4's snap)"),
    ("n", 0.35, f"{S5S}/ribbon-pull.wav", 0.6, "", "he pulls the ribbon off the roll"),
    ("c", 0.20, f"{S5S}/scissors.wav", 1.0, "", "two snips: a clean piece out of the wedding card"),
    ("c", 0.85, "P1/media/sfx/paper-rustle.mp3", 0.012, "0 0.25 hp800", "the offcut falls"),
    ("d", 0.08, "P1/media/sfx/marker-strokes-soft.mp3", 0.10, "0 0.75", "sketch pen colouring"),
    ("wr", 0.04, "P1/media/sfx/marker-strokes-soft.mp3", 0.09, "0 0.60", "writing, line 1 and 2"),
    ("wr", 0.66, "P1/media/sfx/marker-strokes-soft.mp3", 0.09, "0.10 0.45", "writing, line 3"),
    ("t", 0.15, f"{S5S}/ribbon-pull.wav", 1.0, "", "the bow pulled tight"),
    ("h", 0.05, "P1/media/sfx/swish-soft.mp3", 0.008, "0 0.40 2000", "the card set down (cloth soft)"),
]
def prev_dur():
    d3 = float(subprocess.run(["python3", str(ROOT / "video-p2/s3/make_s3.py"), "--dur"], capture_output=True, text=True, check=True).stdout)
    d4 = float(subprocess.run(["python3", str(ROOT / "video-p2/s4/make_s4.py"), "--dur"], capture_output=True, text=True, check=True).stdout)
    return d3, d4

def write_foley():
    d3, d4 = prev_dur()
    k = math.ceil(d3 + d4 - 0.25 - 1e-6)                 # S3's grid: ticks at S3 time 0.25 + k (k counts from S3's first)
    t = round(0.25 + k - (d3 + d4), 2)
    L = ["# GENERATED by make_s5.py (edit FOLEY / CLOCK_G there). Part 2 S5 foley: time file gain [src_start src_dur] [filter]",
         "# (scene time; P1 = part 1 project dir; filter: a number = low-pass Hz, hpN = high-pass, lpN = low-pass).",
         "# Small real sounds under his whisper and ChatGPT; a little more present in the montage. No room tone.",
         f"# Hall clock through his shut door: S3's grid continued across S4 (S3 {d3:.2f} + S4 {d4:.2f} s), gain {CLOCK_G}, low-passed 1.2 kHz"]
    while t < DUR - 0.05:
        L.append(f"{t:<6.2f} P1/media/sfx/clock-tick.mp3 {CLOCK_G} {'0.40' if k % 2 == 0 else '0.90'} 0.30 1200"); t = round(t + 1, 2); k += 1
    for sid, o, f, g, ex, note in FOLEY:
        L.append(f"# {note}"); L.append(f"{START[sid] + o:<6.2f} {f} {g} {ex}".rstrip())
    (HERE / "foley.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--lead" in sys.argv: print(f"{LEAD:.2f}")
    elif "--start" in sys.argv: print(f"{START[sys.argv[sys.argv.index('--start') + 1]]:.2f}")
    else: build(); write_foley(); print("wrote foley.txt;", " ".join(f"{s_}:{a_:.2f}" for s_, _, a_, _ in SHOTS), "end", DUR)
