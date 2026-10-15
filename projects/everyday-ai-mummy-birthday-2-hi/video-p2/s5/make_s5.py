# Generates video/compositions/s5.html AND video-p2/s5/foley.txt (part 2, S5 v2: ChatGPT with the live camera, then
# the copy; CARD REWORK).   python3 video-p2/s5/make_s5.py   (--dur scene length, --lead voice offset, --start <shot>)
# Plan: STORYBOARD-v2.md. Audio APPROVED: media/voice/s5/v2/approved/s5-audio.mp3 (14.76 s), laid at LEAD 1.30. Onsets
# re-measured 2026-10-07 (silencedetect -40 dB, 0.18 s), file time:
#   BETA whisper: "Mummy ka birthday hai," 0.27-1.42, "ek ghanta bacha hai..." 1.71-2.68, "ye dekho," 2.91-3.36,
#   "mere paas bas ye hai." 3.66-4.90, "Kya banaun?" 5.20-5.59;
#   CHATGPT (already filtered, in his headphones): "Shaadi card ka safed hissa lo," 6.46-8.25, "aur bachpan wali wahi
#   drawing phir se banao." 8.59-10.88, "Perfect nahi chahiye..." 11.21-12.16, "wahi is card ki jaan hogi." 12.48-14.07.
# Sad block, a little warmer once ChatGPT answers; the montage is fast (hope). Sine easing, no pops, no sticker.
# Every shot moves (a whole-panel push); pose changes are drawn panels or baked states (hard swaps); nothing cut out of
# a panel ever moves. Card faces and the camera feed are BAKED by make_art.py (static panels).
# Our own voice-mode screen (no logo, "ChatGPT" as plain text) with the LIVE CAMERA as its background: the feed (the
# real run's image + the old card) is its own layer clipped to the screen, drifting as he moves the phone. The orb
# breathes with the voice in his ears (and a little with his own whisper); the listen shot's phone glow too.
import json, math, re, subprocess, sys
from array import array
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from p2lib import fit, glow, BASE_CSS, FW, FH

SID = "s5"
IMG = ROOT / "video/assets/img/p2"
VOICE = ROOT / "media/voice/s5/v2/approved/s5-audio.mp3"
LEAD = 1.30                     # the headphones go on first; the whisper starts 1.57

# (shot, panel, start, end) in SCENE time (STORYBOARD-v2 shot table)
SHOTS = [
    ("hp",   "p2s5-hpon",      0.00,  1.30),   # 1 he lifts the headphones from his neck onto his ears, phone face down
    ("w1",   "p2s5-whisper",   1.30,  4.15),   # 2 cut on the action: cups on, phone up, whisper (lip flap)
    ("cam1", "p2s5-listen",    4.15,  6.40),   # 3 POV: the live camera drifts over his things ("ye dekho...")
    ("w2",   "p2s5-whisper",   6.40,  7.55),   # 4 "Kya banaun?"
    ("cam2", "p2s5-listen",    7.55,  9.75),   # 5 POV: ChatGPT answers, the feed rests on the cream page
    ("l",    "p2s5-listen",    9.75, 12.40),   # 6 he listens, hand on the ear cup
    ("cam3", "p2s5-listen",   12.40, 15.55),   # 7 POV: the feed travels onto the old card, in on the boy and Mummy
    ("cut",  "p2s5-cut-land", 15.55, 16.35),   # 8 MONTAGE: a clean landscape piece cut from the cream inside
    ("cp",   "p2s5-copy-0",   16.35, 17.35),   # 9 the copy beside the old card: sun, then + heart (swap 16.85)
    ("cpb",  "p2s5-copy-b-0", 17.35, 18.35),   # 10 + boy, then + Mummy and the grass (swap 17.85)
    ("side", "p2s5-side-v2",  18.35, 20.55),   # 11 the two side by side, held
]
START = {s: a for s, _, a, _ in SHOTS}
END_ = {s: b for s, _, _, b in SHOTS}
DUR = SHOTS[-1][3]
POV = {"cam1", "cam2", "cam3"}
SWAP = {"cp": ("p2s5-copy-1", 16.85), "cpb": ("p2s5-copy-b-1", 17.85)}

# camera: (scale from, scale to, view centre in PANEL px). HIM panels at or under 1.08 (about half the frame).
# Inserts may go closer (`/* framing-ok */`): the cut insert is pushed in so the ribbon roll top right stays out.
CAM = {"hp": (1.03, 1.05, (660, 860)), "w1": (1.03, 1.06, (700, 950)), "w2": (1.06, 1.08, (700, 950)),
       "l": (1.03, 1.07, (720, 1200)), "cam1": (1.00, 1.03, (720, 1284)), "cam2": (1.00, 1.03, (720, 1284)),
       "cam3": (1.02, 1.08, (720, 1284)), "cut": (1.18, 1.24, (610, 1150)), "cp": (1.00, 1.04, (720, 1150)),
       "cpb": (1.04, 1.07, (720, 1150)), "side": (1.00, 1.05, (720, 1170))}
CLOSE = {"cut"}
COOL = {"hp": .22, "w1": .22, "w2": .22, "l": .22, "cam1": 0, "cam2": 0, "cam3": 0, "cut": .08, "cp": .08, "cpb": .08, "side": .06}

# lip flap: whisper only (states.json = scripts/lipflap.py on the approved mp3 cut at file 6.10, capped at 2: small)
ST = json.load(open(HERE / "states.json"))["states"]
FACE = (610, 790, 380)                                   # media/art/mouths/p2s5-whisper/box.json crop box, hd px

# ---- the camera feed inside the phone screen. Feed image = video/assets/img/p2/p2s5-camview.png (941 x 1672 px).
# Screen 580 x 1180 (the .pscr box); the feed covers it at z = 1 (scale 0.7057). Keys: (time, focus x, focus y, z) in
# feed px, the focus put at the screen point ANCHOR (above the orb, which sits in the lower third). Clamped: no edge.
FEED_W, FEED_H, SCR_W, SCR_H = 941, 1672, 580, 1180
ANCHOR = (290, 500)
FEED = {
    "cam1": [(4.15, 520, 330, 1.50), (5.25, 260, 950, 1.50), (6.40, 560, 1130, 1.46)],   # card's cream inside -> pens -> old card
    "cam2": [(7.55, 600, 360, 1.50), (9.75, 600, 380, 1.56)],                           # rests on the cream page, 4 percent in
    "cam3": [(12.40, 280, 1000, 1.50), (13.70, 585, 1150, 1.55), (15.55, 585, 1180, 1.65)],  # pens -> old card -> in on the hands
}
COVER = max(SCR_W / FEED_W, SCR_H / FEED_H)

def feed_xy(fx, fy, z):
    S = COVER * z
    x = min(0, max(SCR_W - FEED_W * S, ANCHOR[0] - fx * S)); y = min(0, max(SCR_H - FEED_H * S, ANCHOR[1] - fy * S))
    return round(x, 1), round(y, 1), round(S, 4)

# voice loudness per frame (30 fps, scene time), 0..1, for the orb and the screen glow
def voice_env():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(VOICE), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = array("h"); a.frombytes(raw); hop = 16000 // 30; out = {}
    for f in range(0, int(14.76 * 30)):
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

CAM_ICON = ('<svg viewBox="0 0 60 60" width="62" height="62"><rect x="8" y="18" width="34" height="26" rx="6" fill="#E8ECF5"/>'
            '<path d="M42 27 L54 20 L54 42 L42 35 Z" fill="#E8ECF5"/></svg>')
X_ICON = ('<svg viewBox="0 0 60 60" width="60" height="60"><path d="M18 18 L42 42 M42 18 L18 42" stroke="#E8ECF5" '
          'stroke-width="5" stroke-linecap="round"/></svg>')

def screen_ui(sid):
    return (f'<div class="pov-bg"></div>\n  <div class="phone" id="s5-{sid}phone"><div class="pscr">'
            f'<img class="feed" id="s5-{sid}feed" src="assets/img/p2/p2s5-camview.png" alt="" />'
            f'<div class="pshade"></div><div class="pname">ChatGPT</div><div class="plive"><i></i>Camera</div>'
            f'<div class="orbglow" id="s5-{sid}orbglow"></div><div class="orb" id="s5-{sid}orb"></div>'
            f'<div class="pbtn pb1">{CAM_ICON}</div><div class="pbtn pb2">{X_ICON}</div></div></div>')

def build():
    shots = []
    for sid, panel, t0, t1 in SHOTS:
        h = panel_h(panel); body = []
        if sid in POV:
            body.append(f'<img class="panel" src="assets/img/p2/{panel}.png" alt="" style="filter:blur(16px) brightness(.42) saturate(.8)" />')
            body.append(screen_ui(sid))
        else:
            body.append(img(panel))
        if sid in ("w1", "w2"): body.append(mouths(sid))
        if sid in SWAP: body.append(f'<div id="s5-{sid}two" style="position:absolute;inset:0;opacity:0">{img(SWAP[sid][0])}</div>')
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

    feed = []
    for sid, keys in FEED.items():
        x, y, S = feed_xy(*keys[0][1:])
        feed.append(f'  gsap.set(P("{sid}feed"), {{ transformOrigin: "0px 0px" }}); set0(P("{sid}feed"), {{ scale: {S}, x: {x}, y: {y} }});')
        for (ta, *_), (tb, fx, fy, z) in zip(keys[:-1], keys[1:]):
            x, y, S = feed_xy(fx, fy, z)
            feed.append(f'  tl.to(P("{sid}feed"), {{ scale: {S}, x: {x}, y: {y}, duration: {tb - ta:.2f}, ease: "sine.inOut" }}, {ta:.2f});')

    flaps = []
    for sid in ("w1", "w2"):
        t0, t1 = START[sid], END_[sid]
        f0, f1 = max(0, round((t0 - LEAD) * 30)), round((t1 - LEAD) * 30)
        lead0 = [0] * max(0, round((LEAD - t0) * 30))
        flaps.append([sid, t0, (lead0 + ST[f0:f1])[:round((t1 - t0) * 30)]])

    env = voice_env()
    GPT0 = LEAD + 6.30                                     # ChatGPT's voice from file 6.46; before it, his whisper
    orbs = {sid: [(t, v if t >= GPT0 else round(v * 0.3, 3)) for t, v in env if START[sid] <= t < END_[sid]] for sid in POV}
    lgl = [(t, v) for t, v in env if START["l"] <= t < END_["l"]]
    shots_js = [[sid, t0, t1] for sid, _, t0, t1 in SHOTS]
    phone = {"cam1": (-2.5, 0, 26, -1.2, -8, 0), "cam2": (-1.0, -6, 8, -0.2, 4, -6), "cam3": (-0.6, 0, 0, 0.4, -6, -14)}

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

  // ---- the montage: baked card states, hard swaps (a jump, never a wipe)
  {json.dumps([[s, t] for s, (_, t) in SWAP.items()])}.forEach(([s, t]) => {{ set0(P(s + "two"), {{ opacity: 0 }}); tl.set(P(s + "two"), {{ opacity: 1 }}, t); }});

  // ---- lip flap: his whisper only (small shapes, capped at 2); mouth0 on whenever the whisper panel shows
  const FLAPS = {json.dumps(flaps)};
  FLAPS.forEach(([s, t0, st]) => {{
    const el = [0, 1, 2, 3].map((k) => P(s + "m" + k));
    el.forEach((e, k) => set0(e, {{ opacity: k === 0 ? 1 : 0 }}));
    let prev = 0;
    st.forEach((v, f) => {{ if (v === prev) return; el.forEach((e, k) => tl.set(e, {{ opacity: k === v ? 1 : 0 }}, t0 + f / 30)); prev = v; }});
    el.forEach((e, k) => tl.set(e, {{ opacity: k === 0 ? 1 : 0 }}, t0 + st.length / 30));
  }});

  // ---- POV: our voice-mode screen with the live camera. The phone drifts in his hand; the feed drifts inside it
  Object.entries({json.dumps({s: [START[s], END_[s], *phone[s]] for s in POV})}).forEach(([s, [t0, t1, r0, x0, y0, r1, x1, y1]]) => {{
    set0(P(s + "phone"), {{ rotation: r0, x: x0, y: y0 }});
    tl.to(P(s + "phone"), {{ rotation: r1, x: x1, y: y1, duration: t1 - t0, ease: "sine.inOut" }}, t0);
  }});
{chr(10).join(feed)}
  const ORBS = {json.dumps(orbs)};
  Object.entries(ORBS).forEach(([s, env]) => {{
    set0(P(s + "orb"), {{ scale: 0.92 }}); set0(P(s + "orbglow"), {{ opacity: 0.35, scale: 0.9 }});
    env.forEach(([t, v]) => {{ tl.to(P(s + "orb"), {{ scale: 0.92 + 0.2 * v, duration: 1 / 30, ease: "none" }}, t); tl.to(P(s + "orbglow"), {{ opacity: 0.35 + 0.6 * v, scale: 0.9 + 0.3 * v, duration: 1 / 30, ease: "none" }}, t); }});
  }});

  // ---- listen: the phone's light on his face and hands follows the voice in his ears
  set0(P("lglow"), {{ opacity: 0.35 }});
  {json.dumps(lgl)}.forEach(([t, v]) => tl.to(P("lglow"), {{ opacity: 0.35 + 0.65 * v, duration: 1 / 30, ease: "none" }}, t));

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
.pov-bg {{ position: absolute; inset: 0; background: radial-gradient(ellipse 700px 900px at 50% 55%, rgba(60,90,160,.18), rgba(0,0,0,0) 70%); }}
.phone {{ position: absolute; left: 230px; top: 330px; width: 620px; height: 1220px; border-radius: 74px; background: #0A0B0F;
  box-shadow: 0 0 0 7px #1C1416, 0 30px 80px rgba(0,0,0,.6); transform-origin: 50% 60%; }}
.pscr {{ position: absolute; inset: 20px; border-radius: 58px; overflow: hidden; background: #0C0F18; }}
.feed {{ position: absolute; left: 0; top: 0; width: {FEED_W}px; height: {FEED_H}px; display: block; }}
.pshade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,10,18,.62) 0%, rgba(8,10,18,0) 15%, rgba(8,10,18,0) 56%, rgba(8,10,18,.72) 78%, rgba(8,10,18,.86) 100%); }}
.pname {{ position: absolute; top: 64px; left: 0; right: 0; text-align: center; font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 42px; color: #E8ECF5; letter-spacing: .5px; text-shadow: 0 2px 10px rgba(0,0,0,.5); }}
.plive {{ position: absolute; top: 124px; left: 0; right: 0; text-align: center; font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 26px; color: #E8ECF5; opacity: .85; }}
.plive i {{ display: inline-block; width: 13px; height: 13px; border-radius: 50%; background: #FF5A5A; margin-right: 10px; vertical-align: 1px; }}
.orb {{ position: absolute; left: 215px; top: 790px; width: 150px; height: 150px; border-radius: 50%;
  background: radial-gradient(circle at 40% 34%, #FFFFFF 0%, #D6E8FF 26%, #8DBBFF 58%, #3E70E0 100%); }}
.orbglow {{ position: absolute; left: 140px; top: 715px; width: 300px; height: 300px; border-radius: 50%; mix-blend-mode: screen;
  background: radial-gradient(circle, rgba(130,175,255,.55) 0%, rgba(130,175,255,.18) 45%, rgba(130,175,255,0) 70%); }}
.pbtn {{ position: absolute; bottom: 70px; width: 116px; height: 116px; border-radius: 50%; background: rgba(35,38,47,.92); display: flex; align-items: center; justify-content: center; }}
.pb1 {{ left: 110px; }} .pb2 {{ right: 110px; }}
</style>
<div id="s5-root" data-composition-id="s5" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s5.html"
    out.write_text(html)
    print("wrote", out, len(html), "bytes;", sum(len(f[2]) for f in flaps), "flap frames;", sum(len(v) for v in orbs.values()) + len(lgl), "glow frames")

# ---- foley.txt (the cue format of s2/mix.sh: time file gain [src_start src_dur] [filter]), cue times from the shots
S3_CLOCK_G = 0.0105
CLOCK_G = round(S3_CLOCK_G / 2, 4)                       # S4's: the clock through his shut door
CUPS_ON = 1.25                                           # the cups are on: the clock goes further away (lp 700, x0.6)
S5S = "video-p2/s5/sfx"
FOLEY = [  # (time, file, gain, extra, note)
    (0.30, "P1/media/sfx/swish-soft.mp3", 0.03, "0 0.15 hp1000", "the headphone cups slide on"),
    (4.18, f"{S5S}/ui-tick.wav", 1.0, "", "the camera opens (a tiny UI tick, -48 dBFS)"),
    (15.60, f"{S5S}/scissors.wav", 1.0, "", "two snips: the landscape piece out of the cream inside"),
    (16.12, "P1/media/sfx/paper-rustle.mp3", 0.012, "0 0.22 hp800", "the piece comes free"),
    (16.40, f"{S5S}/pen-squeak.wav", 1.0, "", "felt tip: the sun"),
    (16.88, f"{S5S}/pen-squeak.wav", 1.0, "", "felt tip: the heart"),
    (17.40, f"{S5S}/pen-squeak.wav", 1.0, "", "felt tip: the boy"),
    (17.90, f"{S5S}/pen-squeak.wav", 1.0, "", "felt tip: Mummy and the grass"),
    (18.60, "P1/media/sfx/swish-soft.mp3", 0.02, "0 0.40 1500", "a breath out as cloth"),
]

def s4_dur():
    """S4's length: the ONE constant at the top of music.py (S4 is rebuilt in parallel; change it there after it renders)"""
    return float(re.search(r"^S4_DUR = ([0-9.]+)", open(HERE / "music.py").read(), re.M).group(1))

def write_foley():
    d3 = float(subprocess.run(["python3", str(ROOT / "video-p2/s3/make_s3.py"), "--dur"], capture_output=True, text=True, check=True).stdout)
    d4 = s4_dur()
    k = math.ceil(d3 + d4 - 0.25 - 1e-6)                 # S3's grid: ticks at S3 time 0.25 + k (k counts from S3's first)
    t = round(0.25 + k - (d3 + d4), 2)
    L = ["# GENERATED by make_s5.py (edit FOLEY / CLOCK_G there). Part 2 S5 v2 foley: time file gain [src_start src_dur] [filter]",
         "# (scene time; P1 = part 1 project dir; filter: a number = low-pass Hz, hpN = high-pass, lpN = low-pass).",
         "# Small real sounds under his whisper and ChatGPT; a little more present in the montage. No room tone.",
         f"# Hall clock through his shut door: S3's grid continued across S4 (S3 {d3:.2f} + S4 {d4:.2f} s), gain {CLOCK_G},",
         f"# low-passed 1.2 kHz; from {CUPS_ON} s (the cups are on) further away: low-pass 700 Hz, gain x0.6"]
    while t < DUR - 0.05:
        on = t >= CUPS_ON
        L.append(f"{t:<6.2f} P1/media/sfx/clock-tick.mp3 {round(CLOCK_G * (0.6 if on else 1), 4)} {'0.40' if k % 2 == 0 else '0.90'} 0.30 {700 if on else 1200}")
        t = round(t + 1, 2); k += 1
    for tt, f, g, ex, note in FOLEY:
        L.append(f"# {note}"); L.append(f"{tt:<6.2f} {f} {g} {ex}".rstrip())
    (HERE / "foley.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--lead" in sys.argv: print(f"{LEAD:.2f}")
    elif "--start" in sys.argv: print(f"{START[sys.argv[sys.argv.index('--start') + 1]]:.2f}")
    else: build(); write_foley(); print("wrote foley.txt;", " ".join(f"{s_}:{a_:.2f}" for s_, _, a_, _ in SHOTS), "end", DUR)
