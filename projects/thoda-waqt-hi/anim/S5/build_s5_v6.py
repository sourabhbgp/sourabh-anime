"""Thoda Waqt Scene 5 v6 (worker qa45, QA B10 N7 N8 in anim/JOIN/QA-S1-S5.md): v5 with ONLY these changes:
  B10  S5-01: friend B's right hand EMPTY on his thigh (no tea glass), a Codex in-place edit pasted on the plate
       (qa45/states/b01-empty.png, one feathered mask) for the whole shot, as S5-02 and S5-04 show him.
  N7   S5-01: his head turns to his friends before the cut: him01-t1 (a small turn, eyes right) 2.00 to 2.125, then
       him01-t2 (three-quarter, toward A) to the end of the shot (Codex in-place edits, neck and jacket locked).
       S5-02 "kya chal raha hai": the "slight" dips held two frames each (were single frames that did not read).
  N8   soft cuts 4 frames (24 fps; was 8 frames at 30 = 6.4 at 24): no face held over a different face.
  S4   the dissolve's Scene 4 frames from build_s4_v5 (QA S19/N6 title timing, 15 px left; exit gone at 7.22).
Thoda Waqt Scene 5 v5 (worker s5laugh3, ANIM-BRIEF-S5-LAUGH3.md): v4 with ONLY his and A's S5-04 mouths from 10.9
changed: they follow their own new second laughs (mix_s5.py v5), env_chart; B as v4.
Thoda Waqt Scene 5 v4 (worker s5laugh, ANIM-BRIEF-S5-LAUGH2.md): v3 with ONLY S5-04's second laugh changed, over the
v4 audio (mix_s5.py v4: voices placed on their faces, A in-scene). The audio (laugh2/chart.png) has ONE voice in the second
burst (B, 11.24 to 12.16; A's laugh ends 10.62, his 10.26), so him and A take the open laughing smile ("half", held,
no flap) with B's first burst of the run at 11.21 and hold it to the end: all three read as laughing.
Thoda Waqt Scene 5 v3 (worker s5eyes, QA B8/S20/S21 in anim/JOIN/QA-S1-S5.md): v2 with ONLY S5-04 changed:
the three laugh with their eyes OPEN (faces3/ states: eyes + every mouth state redrawn, EYES-READY.md), B's squeezed-eye
states dropped, B's pause smile at 10.70 (was 10.92), his silent half-open laugh removed (smile held from 10.40).
v2 notes follow.
Thoda Waqt Scene 5 v2 (ANIM-BRIEF-S5-V2.md, worker s5v2): v1 with drawn mouth/laugh states per face and the
uncle's wiping/set-down hands (faces2/, Codex in-place edits through one fixed mask per face), stronger motion layers
(drips, sun break, cloud drift, steam curl) and Scene 4's title exit moved before the dissolve centre (s4_frame).
Report: REPORT-v2.md. v1 notes follow.

Thoda Waqt Scene 5 v1 (ANIM-BRIEF-S5.md step 2: video step 1 + step 2 in one go, worker build5, 2026-11-17).

The same tea stall months later, just after rain: he turns to A and asks, A tells a small funny story, the smile
comes inside a blink, the three laugh. Plan: board/S5-PLAN.md (cut, camera, joins); DETAILS.md "Scene 5".
Clock = the approved audio (audio/S5/timing.json): t = 0 is the centre of the Scene 4 > S5-01 dissolve; 12.0 is the
centre of the S5-04 > Scene 6 dissolve; the file covers t -0.35 to 12.35 like Scene 4's file and the audio file
(file time = t + 0.35), so the reel join lays it the same way Scene 4 was laid.

Cut (approved frames only: board/frames/S5-01, 02, 03a, 03b, 04):
  in   dissolve 0.7 s (-0.35 to 0.35): Scene 4's OWN out-handle frames (S4-v4.mp4, the bloom window, its push still
       running) under S5-01, cosine; the canopy gap of S5-01 sits where the bright window was.
  S5-01 W   the lull; the camera eases DOWN from the canopy to the bench (ease-out), then drifts.
  2.4  soft cut 8 frames (at 30 fps, 0.267 s): his first syllable at 2.30 leads the picture by 3 frames. There are no
       turn in-betweens (S5-01t / S5-02t were not drawn), so the turn is the cut itself (same moment, size x3).
  S5-02 T   push 1.00 > 1.08 between the two faces; his line with lip flap (2.30 to 4.16); A's murmur mouth from 4.96.
  5.6  soft cut 8 frames: same moment, new angle (A speaking across the cut).
  S5-03 O   push 1.00 > 1.10 into his face; S5-03a > S5-03b (the real smile) as a HARD swap at 7.0 inside a blink
       (half, closed | closed, half on 24 fps frames): the only blink in the scene (blinks only at picture changes).
  10.0 soft cut 8 frames on the laugh (the burst 9.87 = 4 frames before the cut).
  S5-04 F   pull back 1.06 > 1.00, easing through the out-dissolve to 12.35 (no rest); laugh mouths on all three.
Motion design (code layers in plate space, one scene clock, no wind on hair or cloth, no part warps): kettle and
chai steam, leaf light shimmering on walls (kept off faces), drips falling from the tarp edge, the tin roof and the
tree, puddle ripples where drips land, wet shimmer on the road and the path, two birds coming back (S5-01), a few
pink blossoms falling by the tree (S5-01).

Run (.venv-parler): python build_s5.py [--fps 30] [--still T ...] [--strip T0 T1 DIR] [--no-layers] [--no-faces]
"""
import json, math, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
ROOT = PROJ.parents[1]
FRAMES = PROJ / "board" / "frames"
FACES = HERE / "faces"
sys.path.insert(0, str(PROJ / "anim" / "S3"))
import layers_s3 as L3   # noqa: E402  (steam, drift_field, _soft_mask, _sun_mask, _sky, birds)


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


W, H = 1080, 1920
RFPS = int(arg("--fps", 24))
TAG = "v6"
OUT = HERE / (f"S5-{TAG}.mp4" if RFPS == 24 else f"S5-{TAG}-{RFPS}fps.mp4")
AUDIO = PROJ / "audio/S5/S5-FINAL-music.wav"
TJ = json.loads((PROJ / "audio/S5/timing.json").read_text())
T0, T1 = TJ["file"]["starts_at_t"], TJ["file"]["ends_at_t"]       # -0.35, 12.35
BEAT = TJ["beats"]
DX = 0.7
SOFT = 4 / 24                # v6 (QA N8): 4 frames (v5: 8 / 30)
NO_LAYERS = "--no-layers" in sys.argv
NO_FACES = "--no-faces" in sys.argv
S4_MP4 = PROJ / "anim/S4" / ("S4-v5.mp4" if RFPS == 24 else f"S4-v5-{RFPS}fps.mp4")
S4_FILE_AT = 7.60            # S4 file time = this t + 7.60 (S4 t = t + 7.25; its file starts at its -0.35)

# ================================================================ shots and camera (boxes in % of the plate's 9:16 area)
CUTS = [2.4, 5.6, 10.0]


def at_box(cx, cy, w):
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


SHOTS = [
    dict(n=1, plate="S5-01", start=-DX / 2, end=CUTS[0] + SOFT / 2, kind="descend",
         cam=([9.6, 0.0, 84.75, 84.75], [4.0, 15.25, 84.75, 84.75]),
         note="W: from the sunlit canopy (pink puffs) down to the bench, ease-out, then a slow drift"),
    dict(n=2, plate="S5-02", start=CUTS[0] - SOFT / 2, end=CUTS[1] + SOFT / 2, kind="lin",
         cam=([0.0, 0.0, 100.0, 100.0], at_box(51.0, 44.0, 100 / 1.08)),
         note="T: the S3-07a rhyme, push 1.00 > 1.08 between the faces; his line; A's first words"),
    dict(n=3, plate="S5-03", start=CUTS[1] - SOFT / 2, end=CUTS[2] + SOFT / 2, kind="lin",
         cam=([0.0, 0.0, 100.0, 100.0], [6.5, 3.1, 100 / 1.10, 100 / 1.10]),
         note="O: over A's kiosk-side shoulder; push 1.00 > 1.10 into his face; the smile at 7.0 in a blink"),
    dict(n=4, plate="S5-04", start=CUTS[2] - SOFT / 2, end=T1, kind="settle",
         cam=([2.0, 3.0, 100 / 1.06, 100 / 1.06], [0.0, 0.0, 100.0, 100.0]),
         note="F: the three-shot; pull back 1.06 > 1.00 easing through the out-dissolve; the laugh"),
]
SMILE_SWAP = 7.0             # S5-03a > S5-03b (hard, inside the blink)


def hermite(x, s0, s1):
    return (-2 * x ** 3 + 3 * x ** 2) + s0 * (x ** 3 - 2 * x ** 2 + x) + s1 * (x ** 3 - x ** 2)


def ease_io(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def profile(kind, x):
    x = min(1.0, max(0.0, x))
    if kind == "lin":
        return x
    if kind == "descend":      # already moving under the dissolve, most of the move in the first 1.5 s, then a drift
        return hermite(x, 1.9, 0.25)
    if kind == "settle":       # steady pull back easing into the full framing at the file's end, never a rest
        return hermite(x, 1.1, 0.35)
    raise ValueError(kind)


def box_at(s, t):
    f, e = s["cam"]
    u = profile(s["kind"], (t - s["start"]) / (s["end"] - s["start"]))
    w = f[2] * (e[2] / f[2]) ** u
    return [f[0] + (e[0] - f[0]) * u, f[1] + (e[1] - f[1]) * u, w, w]


for s in SHOTS:
    for bx in s["cam"]:
        assert -1e-6 <= bx[0] <= 100 - bx[2] + 1e-6 and -1e-6 <= bx[1] <= 100 - bx[3] + 1e-6, (s["n"], bx)


# ================================================================ plates
_pl = {}


def _inner(im):
    pw, ph = im.size
    if pw / ph > 9 / 16:
        bh, bw = ph, ph * 9 / 16
    else:
        bw, bh = pw, pw * 16 / 9
    return (pw - bw) / 2, (ph - bh) / 2, bw, bh


def base_plate(name):
    if name not in _pl:
        im = Image.open(FRAMES / f"{name}.png").convert("RGB")
        a = np.asarray(im, np.float32)
        if a.shape[:2] != (PH, PW):     # S5-01 is 941 x 1671: one edge row/column repeated (no resample)
            a = np.pad(a, ((0, PH - a.shape[0]), (0, PW - a.shape[1]), (0, 0)), mode="edge")
            im = Image.fromarray(a.astype(np.uint8))
        _pl[name] = (a, *_inner(im))
    return _pl[name]


# ================================================================ faces: blink plates, mouth charts
F24 = 1 / 24


def f24(t):
    """the 24 fps frame covering t (30 fps shows the covering 24 fps frame's drawing, as Scene 3)."""
    return int(math.floor(t * 24 + 1e-6))


def _rgba(p):
    a = np.asarray(Image.open(p).convert("RGBA"), np.float32)
    return a[..., :3], a[..., 3:] / 255


_patch = {}


def patch(p):
    if p not in _patch:
        _patch[p] = _rgba(p)
    return _patch[p]


MB = {k: v["xy"] for k, v in json.loads((FACES / "mouths" / "boxes.json").read_text()).items()}
LID_BOX = (360, 620)
SW = f24(SMILE_SWAP)          # 168: the first 03b frame
BLINK = {SW - 2: ("S5-03a", "half"), SW - 1: ("S5-03a", "closed"), SW: ("S5-03b", "closed"), SW + 1: ("S5-03b", "half")}


def lay(arr, rgb_a, xy):
    rgb, a = rgb_a
    x, y = xy
    h, w = rgb.shape[:2]
    reg = arr[y:y + h, x:x + w]
    arr[y:y + h, x:x + w] = reg * (1 - a) + rgb * a


def load_mono(p, start=0.0, dur=None, sr=16000):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, start)}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", "1", "-ar", str(sr), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def flap_chart(t0, dur, mapping):
    """scripts/lipflap.py on the approved voice stem (as placed) from t0: {24 fps frame: state name}."""
    seg = HERE / "work" / "_flap.wav"
    seg.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0 - T0:.4f}", "-t", f"{dur}", "-i",
                    str(PROJ / "audio/S5/stems/voice.wav"), str(seg)], check=True)
    st = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(seg), "24"],
                                   capture_output=True, check=True, text=True).stdout)["states"]
    seg.unlink()
    f0 = f24(t0 + 1e-6) if abs(t0 * 24 - round(t0 * 24)) > 1e-6 else round(t0 * 24)
    return {f0 + i: mapping[x] for i, x in enumerate(st)}


def laugh_env(clips, t_lo, t_hi):
    """per 24 fps frame the summed level (0..1) of take clips placed as audio/S5/mix_s5.py placed them."""
    n = f24(t_hi) - f24(t_lo) + 1
    acc = np.zeros(n)
    for take, a, b, on_at in clips:
        x = load_mono(PROJ / "audio/S5/takes" / take, a, b - a)
        thr = np.abs(x).max() * 0.06
        on = np.argmax(np.abs(x) > thr) / 16000
        start = on_at - on
        for i in range(n):
            tt = (f24(t_lo) + i) / 24 + 1 / 48 - start
            j0, j1 = int(tt * 16000) - 400, int(tt * 16000) + 400
            if j1 > 0 and j0 < len(x):
                seg = x[max(0, j0):min(len(x), j1)]
                acc[i] += np.sqrt(np.mean(seg ** 2))
    if acc.max() > 0:
        acc = acc / acc.max()
    return {f24(t_lo) + i: float(v) for i, v in enumerate(acc)}


def hold2(ch, order):
    """every shape held at least two frames (anime flap on twos)."""
    ks = sorted(ch)
    out = dict(ch)
    i = 0
    while i < len(ks):
        k = ks[i]
        if i + 1 < len(ks) and out[ks[i + 1]] != out[k]:
            out[ks[i + 1]] = out[k]
        i += 2
    return out


CHART = {}
F2 = HERE / "faces2"
F2BOX = json.loads((F2 / "boxes.json").read_text())        # face: [plate, x, y, size] (plate px)
F3 = HERE / "faces3"                                        # v3: S5-04's open-eyed laugh states (every state pasted)
F3_FACES = ("him04", "a04", "b04")
PLATE_STATE = {"him02": "aa", "a02": "closed", "him04": "-", "a04": "-", "b04": "-",
               "unc01": "w1", "unc02": "w1", "unc04": "w1"}   # the state the approved plate itself shows (no paste)


def bp_chart(points, f_lo, f_hi):
    """breakpoints [(t, state)] -> {24 fps frame: state}: the state whose time is at or before the frame's start.
    Breakpoints are set about one frame ahead of the sound (the mouth leads the voice)."""
    out = {}
    for f in range(f_lo, f_hi + 1):
        st = points[0][1]
        for t, s in points:
            if t <= f / 24 + 1e-6:
                st = s
        out[f] = st
    return out


# His line on S5-02, "Aur suna, tera kya chal raha hai?", syllables from the voice stem envelope (as placed, 20 ms
# steps; hand-checked against the words): Aur 2.32-2.50 | su 2.62-2.72 | na 2.72-2.95 | pause 2.98-3.28 | te 3.30-3.38 |
# ra 3.38-3.50 | (k) | kya 3.56-3.66 | (ch) | chal 3.72-3.84 | raha 3.86-4.00 | hai 4.00-4.12 | closed from 4.14.
HIM02 = [(0, "closed"), (2.27, "o"), (2.46, "slight"), (2.56, "o"), (2.69, "aa"), (2.90, "slight"), (2.96, "closed"),
         (3.25, "ee"), (3.35, "aa"), (3.455, "slight"), (3.54, "aa"), (3.62, "slight"), (3.70, "aa"), (3.83, "slight"),
         (3.87, "aa"), (3.99, "ee"), (4.08, "slight"), (4.13, "closed"), (4.54, "smile")]
# v6 (QA N7): the dips of "kya chal" held two frames each (24 fps frames 83-84 and 87-88; v5 had single frames 84, 88)
# S5-04 laughs, from each laugh take's envelope as placed by mix_s5.py (bursts in brackets):
# B [9.87 10.07 10.31 10.57 (10.85) 11.23 11.53 11.79 12.07]: opens on every burst, half between; a short smile in the
#   lull 10.65 to 11.2, then the big run with his eye squeezed shut (the one eye change, on the lull's end).
# v3: no squeezed eye (eyes open), the pause smile at 10.70 (QA S20: was 10.92, mouth open into the silence).
B04 = [(0, "wide"), (9.95, "half"), (10.04, "wide"), (10.17, "half"), (10.29, "wide"), (10.41, "half"),
       (10.54, "wide"), (10.62, "half"), (10.70, "smile"), (11.17, "half"), (11.21, "wide"), (11.36, "half"),
       (11.50, "wide"), (11.64, "half"), (11.76, "wide"), (11.90, "half"), (12.04, "wide"),
       (12.17, "half")]
# him: two soft "ha" 10.02 and 10.18, settling to the closed smile; he laughs along (half, held) under B's big run.
# v3: no silent "laughs along" half (QA S21): the smile from 10.40 holds to the end.
HIM04 = [(0, "smile"), (9.98, "wide"), (10.08, "half"), (10.16, "wide"), (10.27, "half"), (10.33, "smile"),  # v4: his laugh ends 10.30
         ]   # v5: the held v4 half from 11.21 dropped: his own second laugh drives it (env_chart)
# A: the end of "la de" (to 10.06) into his laugh 10.10 / 10.32 / 10.54, then the smile.
A04 = [(0, "half"), (9.92, "wide"), (10.02, "half"), (10.08, "wide"), (10.20, "half"), (10.30, "wide"),
       (10.42, "half"), (10.54, "wide"), (10.64, "half"), (10.70, "smile")]   # v5: held half dropped (env_chart)   # v4: his pulse 10.56-10.66   # v4: as his
A02 = [(0, "closed"), (4.97, "mid"), (5.07, "slight"), (5.15, "closed"), (5.20, "slight"), (5.27, "mid"),
       (5.44, "slight"), (5.52, "mid"), (5.65, "slight")]
# The uncle: wiping loop w1 w2 w1 w3, 8 frames each (a slow wipe); the set-down lands on the glass sound (contact
# 1.45 on S5-01, 11.15 on S5-04): low 6 frames, then down held to the shot's end (the glass stays on the counter).
WIPE = ["w1", "w2", "w1", "w3"]


def uncle_chart(f_lo, f_hi, phase, f_land=None):
    out = {}
    for f in range(f_lo, f_hi + 1):
        if f_land is not None and f >= f_land:
            out[f] = "down"
        elif f_land is not None and f >= f_land - 6:
            out[f] = "low"
        else:
            out[f] = WIPE[((f + phase) // 8) % 4]
    return out


def env_chart(who, f_lo, f_hi, wide=-7.0, half=-18.0, lead=1 / 24):
    """{24 fps frame: wide|half|smile} from one speaker's own laugh stem: 40 ms RMS at the frame centre + one frame
    (the mouth leads the voice), dB vs that speaker's loudest 40 ms; held on twos."""
    x = load_mono(PROJ / "audio/S5/stems/laughs" / f"{who}.wav")
    n = int(0.04 * 16000)
    def rms(tt):
        seg = x[max(0, int((tt - T0) * 16000) - n // 2):max(0, int((tt - T0) * 16000) + n // 2)]
        return float(np.sqrt(np.mean(seg ** 2))) + 1e-9 if len(seg) else 1e-9
    pk = 20 * np.log10(max(rms(T0 + i / 100) for i in range(int((T1 - T0) * 100))))
    out = {}
    for fr in range(f_lo, f_hi + 1):
        d = 20 * np.log10(rms(fr / 24 + 1 / 48 + lead)) - pk
        out[fr] = "wide" if d > wide else "half" if d > half else "smile"
    return hold2(out, None)


def make_charts():
    f = lambda t: f24(t)
    CHART["him02"] = bp_chart(HIM02, f(CUTS[0] - SOFT), f(CUTS[1] + SOFT))
    # A's murmur on S5-02 (from 4.96 to the cut): scripts/lipflap.py on the voice stem, 3 states, on twos
    # v4: from A's OWN take envelope (reply-2 as placed: "ku" 5.00-5.08 | "ch kh" dip 5.10-5.28 | "khaas" 5.30-5.44 |
    # "s n" dip 5.46-5.52 | "nahi" 5.54-) instead of lipflap on the mixed stem (it held "mid" 5.03-5.40)
    CHART["a02"] = bp_chart(A02, f(4.85), f(CUTS[1] + SOFT))
    lo, hi = f(CUTS[2] - SOFT), f(T1) + 1
    CHART["b04"] = bp_chart(B04, lo, hi)
    CHART["him04"] = bp_chart(HIM04, lo, hi)
    CHART["a04"] = bp_chart(A04, lo, hi)
    # v5 (ANIM-BRIEF-S5-LAUGH3): from 10.9 his and A's mouths follow their OWN second laugh (mix_s5.py v5 writes each
    # speaker's laughs alone to audio/S5/stems/laughs/), open-close on every pulse, closed smile in the dips
    for face, who in (("him04", "BETA"), ("a04", "FRIEND_A")):
        CHART[face].update(env_chart(who, f(10.9), hi))
    CHART["unc01"] = uncle_chart(f(T0) - 1, f(CUTS[0] + SOFT) + 1, 3, f_land=f(1.45))
    CHART["unc02"] = uncle_chart(f(CUTS[0] - SOFT) - 1, f(CUTS[1] + SOFT) + 1, 5)
    CHART["unc04"] = uncle_chart(lo - 1, hi, 2, f_land=f(11.15))
    (HERE / "work").mkdir(exist_ok=True)
    (HERE / "work" / f"charts-{TAG}.json").write_text(json.dumps({k: {str(fr): s for fr, s in sorted(v.items())}
                                                                  for k, v in CHART.items()}, indent=0))


def mouth_state(face, t, default):
    return CHART.get(face, {}).get(f24(t), default)


ON_PLATE = {"S5-01": ["unc01"], "S5-02": ["him02", "a02", "unc02"], "S5-04": ["him04", "a04", "b04", "unc04"]}


Q45 = HERE / "qa45"
Q45_BOX = {"b01": (530, 990), "him01": (176, 812)}           # S5-01 plate px (qa45/fit45.py)
TURN = ((2.00, "him01-t1"), (2.125, "him01-t2"))              # v6 N7: his head turn before the S5-01 > S5-02 cut


def paint_faces(name, t, arr):
    """mouths, laughs, lids and the uncle's hands on the PLATE (before layers and the camera crop)."""
    if NO_FACES:
        return arr
    arr = arr.copy()
    f = f24(t)
    if name == "S5-01":
        lay(arr, patch(Q45 / "states" / "b01-empty.png"), Q45_BOX["b01"])        # v6 B10: B's hand empty
        st = None
        for tt, s_ in TURN:
            if f >= f24(tt + 1e-6):
                st = s_
        if st:
            lay(arr, patch(Q45 / "states" / f"{st}.png"), Q45_BOX["him01"])
    for face in ON_PLATE.get(name, []):
        st = mouth_state(face, t, "wide" if face in F3_FACES else PLATE_STATE[face])   # v3: F3 faces always pasted
        if st == PLATE_STATE[face]:
            continue
        _, x, y, _s = F2BOX[face]
        lay(arr, patch((F3 if face in F3_FACES else F2) / "states" / f"{face}-{st}.png"), (x, y))
    if name in ("S5-03a", "S5-03b") and f in BLINK:
        pl, st = BLINK[f]
        lay(arr, patch(FACES / "lids" / f"{pl}-him-{st}.png"), LID_BOX)
    return arr


# ================================================================ motion design layers (plate space, scene clock)
PW, PH = 941, 1672


def _ss(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def drop_times(seed, t_from, t_to, mean, first=0.0):
    rng = np.random.default_rng(seed)
    ts, t = [], t_from + first + rng.uniform(0, mean)
    while t < t_to:
        ts.append(t)
        t += rng.uniform(0.55, 1.6) * mean
    return ts


# per plate: drips = (x %, top %, land %, px per metre, seed, mean interval s, puddle (rx px) or 0)
DRIPS = {
    "S5-01": [(9.0, 42.8, 73.5, 240, 31, 1.7, 0), (72.5, 41.6, 55.4, 240, 32, 1.4, 0), (97.3, 41.0, 55.5, 240, 33, 2.0, 0)],
    "S5-02": [(17.0, 24.6, 37.5, 350, 41, 1.5, 0), (74.0, 23.2, 34.0, 350, 42, 1.8, 0)],
    "S5-03": [(9.6, 12.0, 58.9, 300, 51, 1.6, 26), (16.5, 15.0, 52.0, 300, 52, 2.1, 20), (70.0, 23.6, 52.0, 300, 53, 1.7, 0)],
    "S5-04": [(46.0, 27.6, 43.0, 380, 61, 1.6, 0), (62.0, 26.8, 46.5, 380, 62, 1.9, 0), (86.0, 25.9, 38.3, 380, 63, 1.5, 0)],
}
RIPPLES01 = [(21.3, 87.4, 70, 71, 1.3), (66.0, 86.8, 60, 72, 1.6)]   # S5-01 road puddles: x %, y %, rx px, seed, mean
STEAM = {"S5-01": dict(src=(77.3, 51.0), n=8, rise=6.0, life=2.8, spread=1.0, r0=0.8, r1=2.6, alpha=0.14, seed=81),
         "S5-02": dict(src=(44.8, 34.5), n=10, rise=9.0, life=2.8, spread=1.6, r0=1.2, r1=4.0, alpha=0.15, seed=82),
         "S5-03": dict(src=(30.5, 82.0), n=7, rise=6.0, life=2.4, spread=0.9, r0=0.8, r1=2.6, alpha=0.11, seed=83),
         "S5-04": dict(src=(35.4, 38.5), n=10, rise=10.0, life=2.8, spread=1.8, r0=1.3, r1=4.6, alpha=0.15, seed=84)}
PEOPLE = {   # kept out of the leaf light and the shimmer (plate %)
    "S5-01": [[(15, 48), (80, 48), (80, 80), (15, 80)], [(79, 44), (93, 44), (93, 57), (79, 57)]],
    "S5-02": [[(0, 36), (49, 36), (49, 100), (0, 100)], [(46, 39), (100, 39), (100, 100), (46, 100)],
              [(82, 31), (100, 31), (100, 62), (82, 62)], [(51, 27), (69, 27), (69, 43), (51, 43)]],
    "S5-03": [[(17, 26), (76, 26), (92, 100), (5, 100)], [(73, 10), (100, 10), (100, 100), (70, 100)]],
    "S5-04": [[(0, 44), (100, 44), (100, 100), (0, 100)], [(51, 30), (76, 30), (76, 50), (51, 50)]],
}
WET = {"S5-01": [[(0, 83), (100, 83), (100, 100), (0, 100)]],
       "S5-03": [[(0, 46), (24, 46), (17, 100), (0, 100)]]}
PETALS = [(4.0, 14.0, -0.3, 6.5, 0.9, 91), (8.5, 6.0, 0.6, 7.0, 0.8, 92), (12.0, 20.0, 1.4, 6.0, 0.85, 93)]
BIRDS01 = [(104, 18.0, 0.2, -16.0, 0.75, 3.4), (110, 20.5, 0.2, -15.0, 0.65, 3.0)]


def _mask(key, polys, blur=8):
    k = ("m5", key)
    if k not in L3._cache:
        L3._cache[k] = L3._soft_mask((PW, PH), polys=polys, blur=blur)
    return L3._cache[k]


def _blend_light(arr, a, col):
    return arr + (np.asarray(col, np.float32) - arr) * a[..., None]


def drips(arr, t, base):
    h, w = arr.shape[:2]
    img = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(img)
    ripple = Image.new("L", (w, h), 0)
    dr = ImageDraw.Draw(ripple)
    for i, (xp, yt, yl, ppm, seed, mean, pud) in enumerate(DRIPS.get(base, [])):
        x = xp * w / 100
        y0, y1 = yt * h / 100, yl * h / 100
        g = 9.8 * ppm
        tf = math.sqrt(2 * (y1 - y0) / g)
        for ts in drop_times(seed, T0 - 3, T1 + 1, mean * 0.7):
            hang = 0.45
            u = t - ts
            if -hang <= u < 0:            # the bead swells at the edge
                r = 0.9 + 1.9 * (u + hang) / hang
                d.ellipse([x - r, y0 - r * 0.6, x + r, y0 + r * 1.5], fill=int(170 + 85 * (u + hang) / hang))
            elif 0 <= u < tf:            # the fall (gravity), a short streak along the motion
                y = y0 + 0.5 * g * u * u
                v = g * u
                ln = max(9.0, min(40.0, v / 24 * 0.7))
                d.line([(x, y - ln), (x, y)], fill=245, width=4)
                d.ellipse([x - 2.6, y - 2.6, x + 2.6, y + 2.6], fill=255)
            elif tf <= u < tf + 0.14 and not pud:   # a small splash where it lands (a crown, then gone)
                k = 1 - (u - tf) / 0.14
                r = 4 + 5 * (1 - k)
                d.ellipse([x - r, y1 - 2.4, x + r, y1 + 2.4], fill=int(235 * k))
                for sx in (-1, 1):
                    d.ellipse([x + sx * r - 1.5, y1 - 5 * (1 - k) - 1.5, x + sx * r + 1.5, y1 - 5 * (1 - k) + 1.5],
                              fill=int(230 * k))
            if pud and tf <= u < tf + 1.0:
                k = (u - tf) / 1.0
                r = 3 + pud * k ** 0.6
                dr.ellipse([x - r, y1 - 0.28 * r, x + r, y1 + 0.28 * r], outline=int(230 * (1 - k) ** 1.3), width=3)
    if base == "S5-01":
        for xp, yp, rx, seed, mean in RIPPLES01:
            x, y = xp * w / 100, yp * h / 100
            for ts in drop_times(seed, T0 - 2, T1 + 1, mean):
                k = (t - ts) / 1.1
                if 0 <= k < 1:
                    rng = np.random.default_rng(seed * 1000 + int((ts + 10) * 100))
                    ox = rng.uniform(-0.6, 0.6) * rx
                    r = 2 + rx * 0.5 * k ** 0.6
                    dr.ellipse([x + ox - r, y - 0.22 * r, x + ox + r, y + 0.22 * r], outline=int(220 * (1 - k) ** 1.3),
                               width=3)
    a = np.asarray(img.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    b = np.asarray(ripple.filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255
    arr = _blend_light(arr, a * 0.95, (250, 250, 244))
    arr = _blend_light(arr, b * 0.8, (255, 240, 210))
    return arr


def petals(arr, t):
    h, w = arr.shape[:2]
    img = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(img)
    for x0, y0, t0, period, size, seed in PETALS:
        u = (t - t0) % period
        y = y0 + (72 - y0) * u / period
        x = x0 + 0.8 * math.sin(2 * math.pi * (u / 2.3) + seed)
        if y > 71:
            continue
        X, Y = x * w / 100, y * h / 100
        s = size * w / 100 * (0.7 + 0.3 * abs(math.sin(2 * math.pi * u / 1.1 + seed)))   # it turns as it falls
        d.ellipse([X - s, Y - s * 0.55, X + s, Y + s * 0.55], fill=230)
    a = np.asarray(img.filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    return _blend_light(arr, a * 0.85, (246, 170, 196))


def layers(name, t, arr):
    if NO_LAYERS:
        return arr
    base = "S5-03" if name.startswith("S5-03") else name
    size = (arr.shape[1], arr.shape[0])
    # leaf light: the warm sunlit patches shimmer (two leaf layers crossing), never on people
    m = L3._sun_mask(base, arr, PEOPLE[base])
    # the sun breaks through after the rain: the sunlit patches warm up over the first seconds (one scene clock,
    # so every cut continues the same light), with a slow cloud shadow passing over them once (S5-03 to S5-04)
    sun = 0.07 * ease_io((t + 0.35) / 3.2) - 0.035 * math.exp(-((t - 8.6) / 1.4) ** 2)
    arr = arr * (1 + sun * m)[..., None] + (np.array([10, 5, -4], np.float32) * sun / 0.07 * m[..., None])
    f = L3.drift_field(11, t, size, scale=2.2, vel=(1.1, 0.4), blur=1.6)
    g = L3.drift_field(12, t, size, scale=3.6, vel=(-0.7, 0.2), blur=1.6)
    arr = arr * (1 + 0.09 * (0.6 * f + 0.4 * g) * m)[..., None]
    # wet shimmer: the bright reflections on the wet road / path breathe slowly
    if base in WET:
        wm = _mask("wet" + base, WET[base], 6) * np.clip((L3.lum(arr) - 120) / 60, 0, 1)
        sh = L3.drift_field(13, t, size, scale=1.4, vel=(0.5, 0.0), blur=1.2)
        arr = arr * (1 + 0.10 * sh * wm)[..., None]
    # clouds drift in the sky (the sky's own pixels only, soft bright wisps sliding left to right)
    sky = L3._sky(base, arr, 40)
    if sky.max() > 0.05:
        cl = L3.drift_field(14, t, size, scale=1.2, vel=(1.6, 0.0), blur=2.0)
        arr = arr + (np.array([255, 246, 238], np.float32) - arr) * (np.clip(cl, 0, 1) * 0.16 * sky)[..., None]
    sp = STEAM[base]
    arr = L3.steam(arr, t, sp["src"], seed=sp["seed"], n=sp["n"], rise=sp["rise"] * 1.15, life=sp["life"],
                   spread=sp["spread"], r0=sp["r0"], r1=sp["r1"] * 1.1, alpha=sp["alpha"] * 1.25, sway=2.2)
    arr = drips(arr, t, base)
    if base == "S5-01":
        arr = petals(arr, t)
        arr = L3.birds(arr, t, base, BIRDS01, L3._sky(base, arr, 32))
    return arr


# ================================================================ rendering
def plate_name(s, t):
    if s["plate"] == "S5-03":
        return "S5-03a" if f24(t) < SW else "S5-03b"
    return s["plate"]


def render_shot(s, t):
    name = plate_name(s, t)
    arr, ox, oy, bw, bh = base_plate(name)
    arr = paint_faces(name, t, arr)
    arr = layers(name, t, arr)
    im = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))
    x, y, w, h = box_at(s, t)
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)), np.float32)


_s4 = {}
# Scene 4's title ended inside this dissolve (its exit 7.00 to 7.55 on the S4 clock; the dissolve centre is S4 7.25).
# v2 re-renders Scene 4's dissolve frames with S4 v4's own code and ONLY the title exit moved: 6.92 to 7.22 (cosine,
# blur 0 > 6, as v4's), so the title is gone before the dissolve's midpoint. S4's own file keeps its title (it ends at
# S4 6.90 = this file's start, where v4's title is still full and its exit has not begun: the exit just starts earlier).
S4_TITLE_OUT = (6.85, 0.37)   # v6: build_s4_v5's own exit (gone at 7.22, as v2-v5's 6.92 + 0.30)
_S4MOD = []


def s4_mod():
    if not _S4MOD:
        argv = sys.argv[:]
        sys.argv = [sys.argv[0], "--fps", str(RFPS)]
        sys.path.insert(0, str(PROJ / "anim" / "S4"))
        import build_s4_v5 as S4
        sys.argv = argv
        S4.T_OUT, S4.D_OUT = S4_TITLE_OUT
        _S4MOD.append(S4)
    return _S4MOD[0]


def s4_frame(t):
    """Scene 4's own out-handle frame, rendered by Scene 4's v4 code with the earlier title exit."""
    idx = int(round((t + S4_FILE_AT) * RFPS))
    if idx not in _s4:
        S4 = s4_mod()
        _s4[idx] = S4.frame(S4.T0 + idx / RFPS).astype(np.float32)
    return _s4[idx]


def frame(t):
    out = np.zeros((H, W, 3), np.float32)
    tot = 0.0
    if t < DX / 2:
        k = 1 - ease_io((t + DX / 2) / DX)
        if k > 1e-4:
            out += s4_frame(t) * k
            tot += k
    for i, s in enumerate(SHOTS):
        if not (s["start"] <= t < s["end"] or (i == len(SHOTS) - 1 and t >= s["start"])):
            continue
        k = 1.0
        if i == 0:
            k = ease_io((t + DX / 2) / DX)
        else:
            k = ease_io((t - s["start"]) / SOFT)
        if i < len(SHOTS) - 1 and t > s["end"] - SOFT:
            k = min(k, 1 - ease_io((t - (s["end"] - SOFT)) / SOFT))
        if k <= 1e-4:
            continue
        out += render_shot(s, t) * k
        tot += k
    return np.clip(out / max(tot, 1e-6) + 0.5, 0, 255).astype(np.uint8)


def nframes():
    return int(math.floor((T1 - T0) * RFPS + 1e-6))


def encode(out):
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(RFPS),
           "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = nframes()
    for i in range(n):
        enc.stdin.write(frame(T0 + i / RFPS).tobytes())
        if i % 48 == 0:
            print("frame", i, "/", n, flush=True)
    enc.stdin.close()
    enc.wait()
    print("frames", n, "->", out)


def write_json():
    j = dict(scene="Thoda Waqt S5 v6", fps=RFPS, file=[T0, T1], clock="audio/S5/timing.json (t 0 = Scene 4 > S5-01 "
             "dissolve centre; 12.0 = S5-04 > Scene 6 dissolve centre)", audio=str(AUDIO.relative_to(PROJ)),
             joins=[dict(t=0.0, kind="dissolve", length=DX, from_="Scene 4 out-handle (S4-v4)"),
                    *[dict(t=c, kind="soft cut", length=round(SOFT, 3)) for c in CUTS],
                    dict(t=12.0, kind="dissolve (Scene 6)", length=DX)],
             shots=[dict(n=s["n"], plate=s["plate"], visible=[round(s["start"], 3), round(s["end"], 3)],
                         camera=s["cam"], move=s["kind"], note=s["note"]) for s in SHOTS],
             smile_swap=dict(t=SMILE_SWAP, blink_24fps_frames={str(k): v for k, v in BLINK.items()}),
             last_frame=dict(plate="S5-04", box_at_12_0=[round(v, 3) for v in box_at(SHOTS[-1], 12.0)],
                             his_head_pct=[20, 52]))
    (HERE / f"timing-s5-{TAG}.json").write_text(json.dumps(j, indent=1))


def main():
    make_charts()
    write_json()
    if "--still" in sys.argv:
        i = sys.argv.index("--still")
        for v in sys.argv[i + 1:]:
            if v.startswith("--"):
                break
            Image.fromarray(frame(float(v))).save(HERE / "work" / f"still_{float(v):.2f}.png")
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1, d = float(sys.argv[i + 1]), float(sys.argv[i + 2]), Path(sys.argv[i + 3])
        d.mkdir(parents=True, exist_ok=True)
        for n in range(int(math.ceil((t0 - T0) * RFPS)), int((t1 - T0) * RFPS)):
            Image.fromarray(frame(T0 + n / RFPS)).save(d / f"f{n:04d}_{T0 + n / RFPS:.3f}.png")
        return
    encode(OUT)


if __name__ == "__main__":
    main()
