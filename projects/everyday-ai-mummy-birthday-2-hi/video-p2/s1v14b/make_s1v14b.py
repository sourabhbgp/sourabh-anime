# S1 v14b (2026-10-08, Sourabh on v14: "give one more second at the start, focus on mom eye"): as v14 with the opening wt
# shot 1.0 s longer (the clang 0.60 -> 1.60, everything after +1.00) and framed TIGHT ON HER EYES (whole-panel scale 1.50 -> 1.60 on
# her eyes, panel 1440 px wide: native at 1.333, so 1.14 to 1.21x upscale with the overscan), a slow push in. No blink:
# the E1/E2 blink panels are edits of bed-side, which is drawn differently from bed-wet (hands, pillow, face position): a jump.
# v14 (make_s1v14.py) untouched.
# ---- the v14 header follows:
# S1 v14 "CRASH FIRST" (2026-10-08, Sourabh approved the plan; derived from video-p2/s1v13/make_s1v13.py, which is untouched):
# the hook opens ON her wet-eyed face (wt), the clang at CRASH 0.60, the startle, the rise, "Beta? Kya hua?" on sit-talk,
# then the PART 2 freeze with ONLY the narrator's "Ek ghanta pehle..." (s1n2 take B, standalone), short hold, hard cut to S2.
# No music anywhere. Dropped from v13: room wide, window, bed foot, bed-side blink, "Part 1 nahi dekha? Toh pehle wo dekhiye".
# BRIGHT=1: the bed shots before the title lifted (CSS brightness, BRIGHT_K) -> video/compositions/s1v14-bright.html.
# ---- the v13 header follows:
# Generates video/compositions/s1v13.html (part 2, S1 v13 "THE CRASH" hook: her dark room, the scold in her head (B/W),
# the clang, "Beta? Kya hua?", the PART 2 freeze + "Ek ghanta pehle"). Spec: video-p2/s1v13/STORYBOARD.md.
# Also writes times.json (mix.sh, music.py), states-her.json and states-scold.json (scripts/lipflap.py).
# Run from anywhere (plain python3, no numpy):  python3 video-p2/s1v13/make_s1v13.py
# Panel heights are read from the PNGs in video/assets/img/ (sync_art.py copies the art there), so a redrawn panel needs
# no edit here. S1 v12 (video-p2/s1/, s1.html) is NOT touched: every id here is prefixed "s1v14-".
import json, os, struct, subprocess, sys
BRIGHT = os.environ.get("BRIGHT") == "1"; BRIGHT_K = float(os.environ.get("BRIGHT_K", "1.28"))
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]                       # P2
REPO = ROOT.parents[1]
IMG = ROOT / "video/assets/img"
P1 = ROOT.parent / "everyday-ai-mummy-birthday-hi"
FPS = 30

# ---------------- audio clock (measured 2026-10-07) ----------------
HER_WAV = ROOT / "media/voice/s1x/approved/beta-kya-hua.wav"   # take L: 1.41 s file, speech 0.05 to 1.30 (> -40 dB)
HER_SPEECH = (0.05, 1.30)
# draft5: the narrator line is SHORT ("Part 1 nahi dekha? Toh pehle wo dekhiye...", the link part removed), then a 0.6 s
# natural pause, then "Ek ghanta pehle..." (s1n2 take, A for now: the creator may pick B or C, change NARR2_TAKE only)
NARR_WAV = ROOT / "media/voice/s1n3/approved/narr-short.wav"            # 3.15 s, speech 0.34 to 2.99
NARR_SPEECH = (0.34, 2.99)
NARR2_TAKE = "B"   # picked by the creator 2026-10-07: media/voice/s1n2/approved/ek-ghanta-pehle.wav
NARR2_WAV = ROOT / "media/voice/s1n2/approved/ek-ghanta-pehle.wav"    # cut to the line already: A 1.90 s (speech 0.31 to 1.70), B 1.76 (0.30 to 1.44), C 1.68 (0.31 to 1.44)
NARR2_PAUSE = 0.60

# draft4 (creator, 2026-10-07): the B/W flashback is GONE (the scold was already shown in part 1). Hook = her moonlit room,
# her sad face (eyes open / close), the crash, she reacts ON the clang, rises and calls, freeze, PART 2, the narrator.
# draft6 (review 2): lead-up trimmed to 5.2 s; the startle face lands 2 frames after the clang (cause, then effect);
# no gasp (rejected by the creator); no fake lift: without rise-mid art she cuts straight to sit-talk.
RISE_ART = (ROOT / "media/art/p2s1v13-rise-mid-hd.png").exists()   # the rise slot: real art after 9:16 PM
CRASH = 1.60                          # v14b: 1.60 (v14 0.60); v14: the clang 0.60 into her wet-eyed face (v13 5.20); the clang (onset sample, frame 156); Sad Trio stops dead on this frame
STARTLE = round(CRASH + 2 / FPS, 4)   # 5.2667 (frame 158): the startle face
if RISE_ART:
    RISE, SIT, HER_ON = round(CRASH + 0.27, 2), round(CRASH + 0.50, 2), round(CRASH + 0.70, 2)   # 5.47 rise-mid, 5.70 sit, call 5.90
else:
    RISE, SIT, HER_ON = None, round(CRASH + 0.37, 2), round(CRASH + 0.62, 2)                      # 5.57 sit (cut on action), call 5.82
HER_AT = round(HER_ON - HER_SPEECH[0], 2)       # file start
HER_END = round(HER_AT + HER_SPEECH[1], 2)      # 9.20
FREEZE = round(HER_END + 0.25, 2)               # 9.45
NARR_AT = NARR_END = None                       # v14: the short "Part 1 nahi dekha" line is dropped
def speech(wav):   # first / last 10 ms window above -40 dBFS (plain python: decode with ffmpeg to s16)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-ac", "1", "-ar", "48000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = struct.unpack(f"<{len(raw) // 2}h", raw); hop = 480; on = []
    for i in range(len(x) // hop):
        w = x[i * hop:(i + 1) * hop]
        if (sum(v * v for v in w) / hop) ** 0.5 > 32768 * 10 ** (-40 / 20): on.append(i)
    return on[0] / 100, (on[-1] + 1) / 100
N2_ON, N2_OFF = speech(NARR2_WAV)
# "Ek ghanta pehle..." speech starts NARR2_PAUSE after the short line's speech ends; the text lands on that word
NARR2_ON = round(FREEZE + 0.35, 2)              # v14: "Ek ghanta pehle..." 0.35 into the freeze (PART 2 starts to read first)
NARR2_AT = round(NARR2_ON - N2_ON, 3)            # file start
NARR2_LEN = round(N2_OFF - N2_ON, 2)
EKG_AT = NARR2_ON
HOLD = 0.15                                      # v14: a short hold after the word, then the hard cut to S2
DUR = round(round((NARR2_ON + NARR2_LEN + HOLD) * FPS) / FPS, 4)

# ---------------- shots ----------------
# draft3 B1: a horizontal flip of sit-talk was tested (snap/b1-flip-check.jpg) and NOT used: door and wardrobe stay in the
# wrong order and her eye-line turns left against the startle (door screen right). sit-talk needs a redraw.
# id, panel key (dir/name), t0, t1, grey (memory), mouth tag or None
SHOTS = [
    ("wt",  "p2/p2s1v13-bed-wet",    0.00, STARTLE, False, None),  # 5 eyes open again, wet-shining, blanket pulled up; the clang + jolt hit at CRASH on this face
    ("st",  "p2/p2s1v13-bed-startle-wet", STARTLE, RISE or SIT, False, None),   # 6 the startle face, 2 frames after the clang
] + ([("rm", "p2/p2s1v13-rise-mid", RISE, SIT, False, None)] if RISE_ART else []) + [   # 7 the rise (slot, only with art)
    ("tk",  "p2/p2s1v13-sit-talk",   SIT, DUR, False, "p2s1v13-sit-talk"),  # 8 sat up, "Beta? Kya hua?"; FREEZE from FREEZE
]
BLINK = [(2.90, "open"), (3.30, "half"), (3.42, "closed"), (3.70, "half"), (3.82, "open"), (4.08, "half"), (4.20, "closed")]
JOLT = CRASH
PILL_OUT = (1.00, 1.40)

# whole-panel moves: (scale from, to, origin frame px, drift px). Every scale <= 1.09 (storyboard cap 1.08 + the 0.01 creep).
MOVES = {
    "rw": (1.03, 1.065, (160, 1010), (0, 0)),
    "win": (1.02, 1.05, (600, 470), (-18, 0)),
    "ft": (1.00, 1.05, (285, 760), (0, 0)),
    "bs": (1.02, 1.08, (290, 860), (0, 0)),
    "wt": (1.50, 1.60, (300, 822), (178, 0)),   # v14b: her eyes (panel 400, 1115 = frame 300, 822), the push in; x drift keeps the panel edge in frame
    "st": (1.08, 1.085, (290, 860), (0, 0)),   # x the 1.012 overscan = 1.098 (under 1.10)
    "rm": (1.00, 1.03, (345, 765), (0, 0)),   # rise-mid face (measured on the panel)
    "tk": (1.00, 1.04, (577, 680), (0, 0)),   # draft7: the redrawn sit-talk (face about 577, 664)   # then the freeze creep 1.04 -> 1.08 (FREEZE to DUR)
}
WT_X0 = 148  # v14b: x at scale 1.50 (the panel left edge stays at -2 px: 300 * 0.50 = 150; at 1.60 the limit is 180)
COLD = {"bs", "wt", "st"}   # full-frame cool (these panels were drawn warm)
# draft7: p2s1v13-head-lift NOT used: it is drawn from a wider camera than bed-side, so a 4-frame flinch jumps the framing
# twice in 0.13 s (busy, reads as a glitch); the startle face alone, 2 frames after the clang, stays cleaner.
# draft6: the warm face in the room-wide and bed-foot cooled to the bed-side grade (face ellipse only, the room untouched)
FACE_COOL = {"rw": (150, 965, 115, 95), "ft": (310, 790, 160, 130),   # face centres measured on the draft6 frames
             "rm": (345, 765, 140, 120), "tk": (577, 664, 130, 120)}   # draft7: face-only on the new panels (already drawn blue; a full-frame grade went too dark)   # bed-side + E1/E2 (in bs), E3 wet, E4 startle
COOL = 0.20                            # night grade on every present shot (storyboard: COOL ~.20)
# moonlight: soft steady screen-blend lift on the drawn moonlit band and her face (frame px, before the push)
MOON = {
    "rw": "radial-gradient(ellipse 190px 120px at 150px 1020px, rgba(170,200,255,.20) 0%, rgba(150,185,255,0) 100%), radial-gradient(ellipse 360px 160px at 420px 1180px, rgba(150,185,255,.10) 0%, rgba(150,185,255,0) 100%)",
    "win": "radial-gradient(ellipse 150px 150px at 720px 440px, rgba(200,220,255,.22) 0%, rgba(170,200,255,0) 100%), radial-gradient(ellipse 300px 160px at 300px 1380px, rgba(150,185,255,.12) 0%, rgba(150,185,255,0) 100%)",
    "ft": "radial-gradient(ellipse 170px 130px at 285px 750px, rgba(170,200,255,.16) 0%, rgba(150,185,255,0) 100%)",
    "bs": "radial-gradient(ellipse 230px 170px at 285px 860px, rgba(170,200,255,.14) 0%, rgba(150,185,255,0) 100%)",
    "wt": "radial-gradient(ellipse 230px 170px at 285px 860px, rgba(170,200,255,.14) 0%, rgba(150,185,255,0) 100%)",
    "rm": "radial-gradient(ellipse 200px 170px at 345px 765px, rgba(170,200,255,.14) 0%, rgba(150,185,255,0) 100%)",
    "st": "radial-gradient(ellipse 230px 170px at 285px 860px, rgba(170,200,255,.14) 0%, rgba(150,185,255,0) 100%)",
    "dd": "radial-gradient(ellipse 260px 90px at 640px 1250px, rgba(160,190,255,.12) 0%, rgba(150,185,255,0) 100%)",
    "tk": "radial-gradient(ellipse 200px 180px at 577px 664px, rgba(170,200,255,.14) 0%, rgba(150,185,255,0) 100%)",
}
FACE = {"p2s1v13-sit-talk": (590, 710, 360)}     # draft7 redraw     # media/art/mouths/p2s1v13-sit-talk/box.json (align_mouths.py crop box)

# ---------------- helpers ----------------
def png_size(p):
    d = open(p, "rb").read(24); return struct.unpack(">II", d[16:24])
PANEL_H = {}
for _, key, *_ in SHOTS:
    PANEL_H[key] = png_size(IMG / f"{key}.png")[1]
for k in ("p2/p2s1v13-bed-half", "p2/p2s1v13-bed-closed"):
    PANEL_H[k] = png_size(IMG / f"{k}.png")[1]
PH = json.load(open(HERE / "placeholders.json")) if (HERE / "placeholders.json").exists() else []   # written by sync_art.py

def fit(h, w=1440):
    s = max(1080 / w, 1920 / h); return s, (w * s - 1080) / 2, (h * s - 1920) / 2

def img(key, extra=""):
    return f'<img class="panel" src="assets/img/{key}.png" alt=""{extra} />'

def lipflap(wav, tmp_slice=None):
    py = str(REPO / ".venv-voice/bin/python")
    r = subprocess.run([py, str(REPO / "scripts/lipflap.py"), str(wav), str(FPS)], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)["states"]

# lip flap states (fresh, from the approved files)
ST_HER = lipflap(HER_WAV)
json.dump({"fps": FPS, "at": HER_AT, "states": ST_HER}, open(HERE / "states-her.json", "w"))

json.dump({"NARR_WAV": None, "NARR2_WAV": str(NARR2_WAV.relative_to(ROOT)), "NARR2_AT": NARR2_AT, "DUR": DUR, "CRASH": CRASH, "STARTLE": STARTLE, "RISE": RISE, "SIT": SIT, "HER_ON": HER_ON, "NARR2_ON": NARR2_ON, "NARR2_LEN": NARR2_LEN, "HER_AT": HER_AT, "HER_END": HER_END, "FREEZE": FREEZE,
           "NARR_AT": NARR_AT, "NARR_END": NARR_END, "EKG_AT": EKG_AT,
           "SHOTS": [[s[0], s[1], s[2], s[3]] for s in SHOTS]}, open(HERE / "times.json", "w"), indent=1)

def mouths(sid, key, tag):
    s, ox, oy = fit(PANEL_H[key])
    if tag == "s5r-angry":
        L, T, S = 630.3, 677.1, 255.8          # part 1 S5 numbers (s5r-angry-b keeps the mouth area)
    else:
        x, y, sz = FACE[tag]; L, T, S = x * s - ox, y * s - oy, sz * s
    return "".join(f'<img class="mouth" id="s1v14-{sid}m{k}" src="assets/img/mouths/{tag}/mouth{k}.png" style="left:{L:.1f}px;top:{T:.1f}px;width:{S:.1f}px;height:{S:.1f}px;opacity:{1 if k == 0 else 0}" alt="" />' for k in range(4))

# ---------------- HTML ----------------
TITLE = "PART 2"
GLYPHS = "".join(f'<span class="tg" id="s1v14-tg{k}">{"&nbsp;" if c == " " else c}</span>' for k, c in enumerate(TITLE))
html_shots = []
for sid, key, t0, t1, grey, tag in SHOTS:
    body = [img(key)]
    if sid == "bs":   # E1 half, E2 closed: separately drawn face edits, hard swaps on the same push (never a dissolve)
        body.append(img("p2/p2s1v13-bed-half", ' id="s1v14-bshalf" style="opacity:0"'))
        body.append(img("p2/p2s1v13-bed-closed", ' id="s1v14-bsclosed" style="opacity:0"'))
    if tag:
        body.append(mouths(sid, key, tag))
    if grey:
        body.append('<div class="mem"></div>')
    else:
        if MOON.get(sid):
            body.append(f'<div class="glow" id="s1v14-{sid}moon" style="background:{MOON[sid]}"></div>')
        if sid in COLD:   # draft2: the lying faces read warm against the moonlit room; pull them into the blue light
            body.append('<div style="position:absolute;inset:0;mix-blend-mode:multiply;background:rgb(170,198,255)"></div>')
            body.append('<div style="position:absolute;inset:0;mix-blend-mode:color;background:#5A6FB0;opacity:.16"></div>')
        if sid in FACE_COOL:
            cx, cy, rx, ry = FACE_COOL[sid]
            body.append(f'<div style="position:absolute;inset:0;mix-blend-mode:multiply;background:radial-gradient(ellipse {rx}px {ry}px at {cx}px {cy}px, rgb(150,180,255) 0%, rgba(160,190,255,.9) 50%, rgba(255,255,255,0) 100%)"></div>')
            body.append(f'<div style="position:absolute;inset:0;mix-blend-mode:color;background:radial-gradient(ellipse {rx}px {ry}px at {cx}px {cy}px, rgba(90,111,176,.28) 0%, rgba(90,111,176,.2) 50%, rgba(90,111,176,0) 100%)"></div>')
        body.append(f'<div class="cool" style="opacity:{COOL}"></div><div class="vig"></div>')
    if sid == "rw":   # the passing cloud: our overlay only, a slow 15 percent dim 0.8 to 1.8
        body.append('<div class="cloud" id="s1v14-rwcloud" style="opacity:0"></div>')
    cls = "shot grey" if grey else "shot"
    ph = " PLACEHOLDER" if key.split("/")[-1] in PH else ""
    inner = "\n  ".join(body)
    if sid == "tk":   # the freeze filter wraps the panel + mouths; the vignette sits outside it
        html_shots.append(f'<!-- {sid}: {key}{ph} {t0:.2f} to {t1:.2f} -->\n<div class="{cls}" id="s1v14-{sid}" style="opacity:0"><div id="s1v14-tkf" style="position:absolute;inset:0"><div id="s1v14-tkbr" style="position:absolute;inset:0"><div class="kb" id="s1v14-{sid}kb">\n  {inner}\n</div></div></div>'
                          '<div id="s1v14-tkfv" style="position:absolute;inset:0;opacity:0;background:radial-gradient(ellipse 620px 1000px at 50% 42%, rgba(0,0,0,0) 45%, rgba(0,0,0,.45) 100%)"></div></div>')
    else:
        html_shots.append(f'<!-- {sid}: {key}{ph} {t0:.2f} to {t1:.2f} -->\n<div class="{cls}" id="s1v14-{sid}" style="opacity:{1 if sid == SHOTS[0][0] else 0}{(";filter:brightness(" + str(BRIGHT_K) + ")") if BRIGHT and sid in ("wt", "st", "rm") else ""}"><div class="kb" id="s1v14-{sid}kb">\n  {inner}\n</div></div>')

shots_js = [[s[0], s[2], s[3]] for s in SHOTS]
move_lines = []
for sid, t0, t1 in shots_js:
    a, b, (ox, oy), (dx, dy) = MOVES[sid]
    te = FREEZE if sid == "tk" else t1
    x0 = WT_X0 if sid == "wt" else 0   # v14b: the eye framing starts already moved toward frame centre
    move_lines.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "{ox}px {oy}px" }}); set0(P("{sid}kb"), {{ scale: {a:.3f}, x: {x0}, y: 0 }});')
    move_lines.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.3f}, x: {dx}, y: {dy}, duration: {te - t0:.2f}, ease: "sine.inOut" }}, {t0:.2f});')
if os.environ.get("V3D") == "1":   # v3d (2026-10-08): word-smooth flap, opened on the word's onset frame, never closed inside a word
    sys.path.insert(0, str(HERE.parent)); from p2lib import frame_db2, gate_flap3
    _en = frame_db2(HER_WAV); ST_HER = gate_flap3(ST_HER, [_en[f] if f < len(_en) else None for f in range(len(ST_HER))])[0]
flaps = [["tk", HER_AT, ST_HER]]
blink_js = []
for t, pose in BLINK:
    blink_js.append(f'  tl.set(P("bshalf"), {{ opacity: {1 if pose == "half" else 0} }}, {t:.2f}); tl.set(P("bsclosed"), {{ opacity: {1 if pose == "closed" else 0} }}, {t:.2f});')

CSS = '''@font-face { font-family: "Baloo 2"; font-weight: 800; src: url("assets/fonts/baloo2-latin-800.woff2") format("woff2"); }
@font-face { font-family: "Baloo 2"; font-weight: 600; src: url("assets/fonts/baloo2-latin-600.woff2") format("woff2"); }
[id="s1v14-root"] { position: absolute; inset: 0; }
.stage { position: absolute; inset: 0; overflow: hidden; background: #05060C; }
.shk { position: absolute; inset: 0; transform: scale(1.012); }   /* overscan: the 8 px clang jolt never shows an edge */
.shot { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
.kb { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
.kb img.panel { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; }
.mouth { position: absolute; display: block; }
.glow { position: absolute; inset: 0; mix-blend-mode: screen; }
.cool { position: absolute; inset: 0; background: #6E7FB8; mix-blend-mode: multiply; }
.vig { position: absolute; inset: 0; background: radial-gradient(ellipse 760px 1150px at 50% 52%, rgba(6,8,20,0) 58%, rgba(6,8,20,.42) 100%); }
.cloud { position: absolute; inset: 0; background: #04060F; }
/* the memory (S4 / part 1 S7 look) */
.shot.grey { filter: grayscale(.9) brightness(.78) contrast(.88); }
.mem { position: absolute; inset: 0; background: radial-gradient(ellipse 640px 1020px at 50% 46%, rgba(40,40,44,0) 52%, rgba(30,30,34,.62) 100%); }
.dip { position: absolute; inset: 0; background: #4A4D54; opacity: 0; }
/* hook C spoon rig (part 1 hook-c.html) */
.sp { position: absolute; left: 0; top: 0; width: 0; height: 0; transform-origin: 0 0; }
.spimg { position: absolute; left: -578.5px; top: -562px; width: 1157px; height: 1124px; max-width: none; transform: scaleX(-1); display: block; }
/* his monitor (part 1 S5 game, our own art and HUD) */
.hdsp { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
.gwrap { position: absolute; inset: 0; -webkit-mask-size: 100% 100%; mask-size: 100% 100%; }
.gscr { position: absolute; left: 0; top: 0; width: 1600px; height: 1200px; transform-origin: 0 0; overflow: hidden; background: #6FA0D8; }
.gpan { position: absolute; left: 0; top: 0; width: 2133px; height: 1200px; }
.gpan img { position: absolute; left: 0; top: 0; width: 2133px; height: 1200px; display: block; }
.hud { position: absolute; inset: 0; font-family: "Baloo 2", sans-serif; font-weight: 800; color: #fff; }
.sq { position: absolute; left: 470px; top: 46px; padding: 6px 34px 0; height: 128px; line-height: 128px; font-size: 96px; letter-spacing: 2px; background: rgba(10,14,20,.62); border-radius: 18px; text-shadow: 0 3px 0 rgba(0,0,0,.6); }
.sq b { color: #FFD43A; }
.mm { position: absolute; left: 1270px; top: 40px; width: 300px; height: 300px; overflow: hidden; border: 6px solid rgba(255,255,255,.85); border-radius: 8px; background: radial-gradient(circle at 30% 40%, #8DB35A 0%, #6E9447 45%, #5B7E3C 100%); }
.mmz { position: absolute; left: 160px; top: 150px; width: 280px; height: 280px; margin: -140px 0 0 -140px; border-radius: 50%; border: 7px solid #3D8BFF; box-shadow: 0 0 0 600px rgba(40,90,220,.45); }
.mmw { position: absolute; left: 118px; top: 100px; width: 104px; height: 104px; border-radius: 50%; border: 5px solid #fff; }
.mmp { position: absolute; left: 140px; top: 168px; width: 26px; height: 26px; border-radius: 50%; background: #FFD43A; border: 4px solid #111; }
.team { position: absolute; left: 470px; top: 215px; width: 300px; }
.team i { display: block; position: relative; height: 30px; margin-bottom: 16px; background: rgba(10,14,20,.6); border-radius: 6px; }
.team i.ok u { position: absolute; left: 0; top: 0; bottom: 0; background: #E4453A; border-radius: 6px; }
.team i.dn { background: rgba(120,120,120,.55); }
.team i.dn::after { content: ""; position: absolute; left: 124px; top: -8px; width: 46px; height: 46px; background: linear-gradient(45deg, transparent 43%, #E4453A 43%, #E4453A 57%, transparent 57%), linear-gradient(-45deg, transparent 43%, #E4453A 43%, #E4453A 57%, transparent 57%); }
.ammo { position: absolute; left: 640px; top: 1030px; font-size: 104px; line-height: 1; text-shadow: 0 4px 0 rgba(0,0,0,.6); }
.ammo s { text-decoration: none; color: rgba(255,255,255,.7); font-size: 70px; }
.xh { position: absolute; left: 790px; top: 590px; width: 40px; height: 40px; background: linear-gradient(#fff,#fff) center/6px 40px no-repeat, linear-gradient(#fff,#fff) center/40px 6px no-repeat; opacity: .85; }
.sglow { position: absolute; inset: 0; mix-blend-mode: screen; }
/* frame 0: the "Part 2" pill (v4 spec) */
.txt { position: absolute; font-family: "Baloo 2", sans-serif; font-weight: 800; color: #FFF4E6; }
.pill { left: 80px; top: 250px; padding: 14px 34px 8px; font-size: 58px; line-height: 68px; letter-spacing: 1px; border-radius: 40px; background: rgba(58,34,70,.82); border: 2px solid rgba(255,230,200,.35); }
/* the v10/v12 PART 2 title moment over the freeze (stage layer, outside every push) */
.lb { position: absolute; left: 0; width: 1080px; height: 211px; background: #000; }
.lbt { top: 0; } .lbb { bottom: 0; }
.ttlsc { position: absolute; inset: 0; background: radial-gradient(ellipse 660px 360px at 540px 1210px, rgba(0,0,0,.46) 0%, rgba(0,0,0,.20) 60%, rgba(0,0,0,0) 100%); }
.ttl2 { position: absolute; left: 0; top: 1000px; width: 1080px; text-align: center; font-family: "Baloo 2", sans-serif; transform-origin: 540px 150px; }
.ttl2 .t1 { font-weight: 800; font-size: 190px; line-height: 1; letter-spacing: 2px; color: #FFF4E6; text-shadow: 0 6px 28px rgba(0,0,0,.65); }
.ttl2 .tg { display: inline-block; }
.ttl2 .rule { height: 6px; width: 0; margin: 20px auto 0; border-radius: 3px; background: #FFC46B; }
.ttl2 .t2 { font-weight: 600; font-size: 60px; line-height: 70px; margin-top: 14px; color: rgba(255,214,170,.92); text-shadow: 0 3px 14px rgba(0,0,0,.6); }
.ekg { position: absolute; left: 0; top: 1350px; width: 1080px; text-align: center; font-family: "Baloo 2", sans-serif; font-weight: 800; font-size: 72px; line-height: 80px; color: #FFC46B; text-shadow: 0 3px 14px rgba(0,0,0,.5); }'''

JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s1v14b/make_s1v14b.py (edit there). S1 v14 "CRASH FIRST" hook. DUR {DUR}.
  // Voice: her take L at {HER_AT} (speech {HER_AT + HER_SPEECH[0]:.2f} to {HER_END}), the narrator at {NARR_AT}.
  // Sad mode: sine easing only, no pops; the two exceptions are the clang jolt ({CRASH}) and the hard music stop (audio).
  const SID = "s1v14", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};
  const tw = (el, a, b, t, d, ease) => tl.fromTo(el, a, Object.assign({{ duration: d, ease: ease || "none", immediateRender: false }}, b), t);

  // ---- hard cuts (every cut sits in silence or on the clang)
  const SHOTS = {json.dumps(shots_js)};
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }});

  // ---- one slow whole-panel move per shot (all scales <= 1.09)
{chr(10).join(move_lines)}
  // the freeze creep (never fully still under the narrator)
  tl.to(P("tkkb"), {{ scale: 1.08, duration: {DUR - FREEZE:.2f}, ease: "sine.inOut" }}, {FREEZE});

  // ---- frame 0: the Part 2 pill, out by opacity only
  // (draft10, creator 2026-10-07: the small "Part 2" pill at frame 0 is REMOVED; only the big PART 2 on the freeze stays)
  // ---- lip flap: the scold on s5r-angry-b, her line on sit-talk (scripts/lipflap.py on the approved files)
  const FLAPS = {json.dumps(flaps)};
  FLAPS.forEach(([s, t0, st]) => {{
    const el = [0, 1, 2, 3].map((k) => P(s + "m" + k));
    el.forEach((e, k) => set0(e, {{ opacity: k === 0 ? 1 : 0 }}));
    let prev = 0;
    st.forEach((v, f) => {{ if (v === prev) return; el.forEach((e, k) => tl.set(e, {{ opacity: k === v ? 1 : 0 }}, t0 + f / 30)); prev = v; }});
    el.forEach((e, k) => tl.set(e, {{ opacity: k === 0 ? 1 : 0 }}, t0 + st.length / 30));
  }});


  // ---- shot 11: THE CLANG: a whole-frame jolt, 3 frames (8 px down, back)
  set0(P("shk"), {{ y: 0 }});
  tl.set(P("shk"), {{ y: 8 }}, {JOLT}); tl.to(P("shk"), {{ y: 0, duration: {3 / FPS:.4f}, ease: "sine.out" }}, {JOLT + 1 / FPS:.4f});

  // ---- 14: FREEZE on her, half up, eyes on the door: 1-frame flash, colour drains, freeze vignette
  set0(P("tkbr"), {{ filter: "brightness({BRIGHT_K if BRIGHT else 1})" }}); tl.to(P("tkbr"), {{ filter: "brightness(1)", duration: 0.10, ease: "sine.out" }}, {FREEZE + 1 / FPS:.4f});   // v14 BRIGHT: the lift goes under the freeze flash
  set0(P("tkf"), {{ filter: "brightness(1) saturate(1) contrast(1)" }});
  tl.set(P("tkf"), {{ filter: "brightness(1.18) saturate(1) contrast(1)" }}, {FREEZE});
  tl.to(P("tkf"), {{ filter: "brightness(0.85) saturate(0.4) contrast(1.06)", duration: 0.10, ease: "sine.out" }}, {FREEZE + 1 / FPS:.4f});
  set0(P("tkfv"), {{ opacity: 0 }}); tl.to(P("tkfv"), {{ opacity: 1, duration: 0.3, ease: "sine.out" }}, {FREEZE});
  // the title moment (approved v10/v12 look): bars, PART 2, the rule, the subtitle; then "Ek ghanta pehle"; HOLD; hard cut
  set0(P("lbt"), {{ y: -215 }}); set0(P("lbb"), {{ y: 215 }});
  tl.to(P("lbt"), {{ y: 0, duration: 0.6, ease: "sine.inOut" }}, {FREEZE}); tl.to(P("lbb"), {{ y: 0, duration: 0.6, ease: "sine.inOut" }}, {FREEZE});
  set0(P("ttl2"), {{ opacity: 0, scale: 1.04 }}); tl.to(P("ttl2"), {{ opacity: 1, scale: 1.0, duration: 0.7, ease: "sine.out" }}, {FREEZE + 0.20:.2f});
  // the v12 letter-spacing spread (2 to 14 px) as per-glyph x moves (lint: letterSpacing snaps to device pixels)
  for (let k = 0; k < {len(TITLE)}; k++) {{ const g = P("tg" + k); set0(g, {{ x: 0 }}); tl.to(g, {{ x: (k - {(len(TITLE) - 1) / 2}) * 12, duration: 2.2, ease: "sine.out" }}, {FREEZE + 0.20:.2f}); }}
  set0(P("ttlr"), {{ width: 0 }}); tl.to(P("ttlr"), {{ width: 360, duration: 0.7, ease: "sine.inOut" }}, {FREEZE + 0.50:.2f});
  set0(P("ttl2b"), {{ opacity: 0, y: 8 }}); tl.to(P("ttl2b"), {{ opacity: 1, y: 0, duration: 0.6, ease: "sine.out" }}, {FREEZE + 0.60:.2f});
  set0(P("ttlsc"), {{ opacity: 0 }}); tl.to(P("ttlsc"), {{ opacity: 1, duration: 0.7, ease: "sine.out" }}, {FREEZE + 0.20:.2f});
  set0(P("ekg"), {{ opacity: 0, y: 8 }}); tl.to(P("ekg"), {{ opacity: 1, y: 0, duration: 0.5, ease: "sine.out" }}, {EKG_AT});

  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
{CSS}
</style>
<div id="s1v14-root" data-composition-id="s1v14" data-width="1080" data-height="1920">
<div class="stage"><div class="shk" id="s1v14-shk">
{chr(10).join(html_shots)}
</div>
<div class="ttlsc" id="s1v14-ttlsc"></div>
<div class="lb lbt" id="s1v14-lbt"></div><div class="lb lbb" id="s1v14-lbb"></div>
<div class="ttl2" id="s1v14-ttl2"><div class="t1" id="s1v14-ttlt">{GLYPHS}</div><div class="rule" id="s1v14-ttlr"></div><div class="t2" id="s1v14-ttl2b">Mummy ka birthday</div></div>
<div class="ekg" id="s1v14-ekg">Ek ghanta pehle</div>
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
out = ROOT / ("video/compositions/s1v14b-bright.html" if BRIGHT else "video/compositions/s1v14b.html")
out.write_text(html)
print("wrote", out.relative_to(ROOT), len(html), "bytes; DUR", DUR, "FREEZE", FREEZE, "NARR_AT", NARR_AT, "EKG_AT", EKG_AT,
      "; placeholders:", PH or "none")
