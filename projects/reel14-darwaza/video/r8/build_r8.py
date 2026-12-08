#!/usr/bin/env python3
"""Reel 14 Darwaza r8 (BUILD-R8-BRIEF.md, 2026-12-05) = r7 + Sourabh's r7 notes + the r7 diagnosis (video/r7/diag/REPORT.md).
Audio sound/r8/reel-r8.wav (mix_r8.py --s2 6.733333 --s3 18.333333 --s4 46.6 --end 61.8): 1854 frames, 61.8 s.
Changes from r7 (build_r7.py untouched):
  #1  young Mummy v2: scene 2 reads the remade video/s2/src copies (S2.load reads that folder directly).
  #2  ghost fade (diag #7): the walking shot starts on S2-00a-up at local 0, already there under the bloom.
  #3  foot landing (diag #1 #9): b3 > S2S3-b3r (registered to b1), then S2S3-b4 (foot planted) 8 frames later.
  #4  trolley walk (diag #1): S3-01a-w1 > w2 > w3 > S3-01a, hard whole-drawing swaps every 10 frames, 01a holds.
  #5  hand touch (diag #5 #6): 02c (hand on her slipper) 12 frames only, then 02b (hand lifted) to the cut; 02c is a
      hand/arm-region patch, gain-matched to 02b (no exposure pop).
  #6  cab and bag (diag #2 #4): S3-03a-v2 > l1 > l2 > l3 spread evenly over the shot (whole drawings, registered).
  #7  the blink (diag #3 #8): 03b lip flap swaps ONLY a tight mouth patch, gain-matched; the 04g patch gain-matched.
  #8  push: ONE rate after the hook, 6e-4/frame, CAP 1.10 (shots over 167 frames push 0.10 over their length, still
      constant inside the shot). The hook keeps r7's camera (3e-4, cap 1.04).
  #9  scene 4: shot 1 2 s (1 > 1b at 50-70, was 110-130), 1b solid 39 frames (1.3 s); everything from the gust cut
      on is 58 frames earlier (sound/s4/scene4-r8.json). The plane keeps its speed and end point (it starts further on).
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r8/build_r8.py <name> [--frames a,b,c]
r7 docstring follows:
Reel 14 Darwaza r7 (BUILD-R7-BRIEF.md, 2026-12-05) = r6 + the QA r6 fixes (reviews/qa-r6-visual.md, qa-r6-audio.md).
Audio sound/r7/reel-r7.wav (mix_r7.py --s2 6.733333 --s3 18.333333 --s4 46.6 --end 63.733333): 1912 frames, 63.73 s.
Changes from r6 (build_r6.py untouched):
  #1  scene 2: S2-00b-up unused; the walking shot (00a fades in on the EMPTY plate) hard cuts to the over-her-shoulder
      door shot 02a at local 35 (reel 237), the bolt sound on the cut (mix_s2_r7.py).
  #2  braid: the latest S3-01a, S3-03a, S4-01a (braid over her right shoulder) from board/frames (video/r7/src).
  #3  S4-02c > i1 > i2 on twos > 02a ON "Mummy!" (198).   #4 S4-03c > h1 > h2 > h3 on twos as she exhales (293-298),
      then h3 > 03a a 12-frame dissolve (299-310).   #5 03a > 03b (features only) a 12-frame dissolve (344-355).
  #8  S3 > S4 dissolve 12 frames from her held face.   #9 shot 1's jet out over the first 4 frames of 1 > 1b, 1b's jet in
      as w^3 (solid only once the lane ghost is gone).   #16 S4-01a anchor 5 % up.   #17 1b solid 1.23 s (+12 frames;
      scene 4 after the gust moves 12 frames later, as mix_s4_r7.py).
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r7/build_r7.py <name> [--frames a,b,c]
r6 docstring follows:
Reel 14 Darwaza r6 (BUILD-R6-BRIEF.md, 2026-12-05): hook + scene 2 + time jump + scene 3 + scene 4, all r5b QA fixes.
Audio sound/r6/reel-r6.wav (mix_r6.py --s2 6.733333 --s3 18.333333 --s4 46.6 --end 63.333333): 1900 frames, 63.33 s.

Clock (reel frames):  hook 0-201 (r4's +0.7 s floor-face hold removed) | scene 2 202-470 (local 0-268) | the jump
450-667 (S2-04b > b1 > b2 > b3) | scene 3 550 = local 0 (sound/s3/scene3-r6.json), 01a on the honk 668 | S3 > S4
dissolve 1398-1418 (scene 4 local 0 = 1398, director/PLAN-scene4.md) | S4-03b held to local 471, 1.0 s to black
(1870-1899).

Camera: ONE rate. Every shot is a push toward a fixed anchor point (no pan, no tilt): z = z0 + r * frames on screen,
r = 3e-4 per frame, capped so a shot never pushes more than 1.04 (r = 0.04 / frames for shots over 134 frames).
H4 fall and H5 thud stay as approved actions. Scene 2 keeps r3's centre paths (approved), only the rate changes.
Cuts: hard where her face changes size or on an action on the same plate; 0.7 s dissolves only for time/place
changes (bloom into scene 2, hug > the shoes, shoes > sneakers, scene 3 > 4, 1 > 1b); same-plate dissolves where
only a figure or features change (S2-00a > 00b, 05b-cu > 05c-cu, S4-03c > 03a face only). S4-02c > 02a and
S4-03a > 03b are hard cuts: the head moves, so the plan's dissolves would put two faces on screen.
Writes video/r6/<name>.mp4 and <name>-cam.json (per frame: [tag, scale] of every picture on screen).
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r6/build_r6.py <name> [--frames a,b,c]
"""
import importlib.util
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
ROOT = PRJ.parents[1]
spec = importlib.util.spec_from_file_location("build_r4", PRJ / "video/r4/build_r4.py")
R4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R4)
HK, S2, S3 = R4.HK, R4.S2, R4.S3
FPS, W, H, PW, PH = 30, 1080, 1920, 1440, 2559
FULLW = PH * W / H                                     # 1439.4: the plate's full-height 9:16 view width
AUDIO = PRJ / "sound/r8/reel-r8.wav"
S3J = json.load(open(PRJ / "sound/s3/scene3-r7.json"))
S4J = json.load(open(PRJ / "sound/s4/scene4-r8.json"))["times"]
FR = S3J["frames_map"]
F_S2, F_S3 = 202, 550                                  # scene 2 local 0, scene 3 local 0 (the 04b > b1 fade)
F_S4 = F_S3 + FR["out"]                                # 1398: the S3 > S4 dissolve starts, scene 4 local 0
X4 = 12                                                # r7 #17: the flight shot 1b solid 12 frames longer
S8 = 58                                                # r8 #9: shot 1 2 s shorter, 1b solid 1.3 s: 58 frames earlier from the gust
P8 = 60                                                # r8 #9: shot 1's 1 > 1b dissolve 60 frames earlier (110 > 50)
S4_END = 472 + X4 - S8                                 # S4-03b held to 426, then 1.0 s to black
NF = F_S4 + S4_END + 30                                # 1912
D34 = 12                                               # r7 #8: the S3 > S4 dissolve, 12 frames
D = 21                                                 # 0.7 s
RATE, CAP = 6e-4, 0.10                                 # r8 #8: one rate after the hook
HRATE, HCAP = 3e-4, 0.04                               # the approved hook camera (r7)

# ---------------- plates: the latest Studio versions first (video/r6/src, upscale_art.sh) ----------------
CACHE = {}
SRCS = [HERE / "src", PRJ / "video/r7/src", PRJ / "video/r6/src", PRJ / "video/r4/src", PRJ / "video/s3/src", PRJ / "video/s2/src"]


def load(name):
    if name not in CACHE:
        p = next(d / f"{name}-hd.png" for d in SRCS if (d / f"{name}-hd.png").exists())
        im = Image.open(p).convert("RGB")
        if im.size != (PW, PH):
            im = im.resize((PW, PH), Image.LANCZOS)
        CACHE[name] = np.asarray(im, np.float32)
    return CACHE[name]


S3.load = load
S3.CACHE = CACHE


def lip(wav):
    out = subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(wav), "30"], capture_output=True,
                         check=True, text=True).stdout
    return S3.cap_open(json.loads(out)["states"])


S3D = PRJ / "sound/s3"
LIP_M = lip(S3D / S3J["files"]["stems"]["voice-mummy"])
LIP_B = lip(S3D / S3J["files"]["stems"]["voice-beta"])
LIP_4 = lip(PRJ / "sound/s4/stems/r8/voice-beta.wav")  # scene 4 local clock
S3.LIP_M, S3.LIP_B = LIP_M, LIP_B
S3.ROLL0, S3.ROLL1 = FR["cab_roll"], FR["ungli"] - 4


def st(states, f):
    return states[f] if 0 <= f < len(states) else 0


def dw(f, d0, n=D):
    """weight of the incoming picture in an n-frame dissolve starting on d0"""
    return min(1.0, max(0.0, (f - d0 + 1) / (n + 1)))


def zrate(n):
    return min(RATE, CAP / max(n - 1, 1))


def hzrate(n):
    return min(HRATE, HCAP / max(n - 1, 1))


# ---------------- camera log ----------------
CUR = [0]
LOG = {}


def log(tag, scale):
    LOG.setdefault(CUR[0], []).append((tag, round(float(scale), 6)))


def abox(z, ax, ay):
    """the box zoomed z on the full-height view, anchored at (ax, ay): that plate point stays put on screen"""
    w = FULLW / z
    h = w * H / W
    return np.array([ax * (PW - w), ay * (PH - h), w])


def view(arr, z, anchor, tag):
    log(tag, z)
    return R4.view(arr, abox(z, *anchor))


# ---------------- the hook: approved length (202), H1/H3/H9F at the one rate ----------------
_hk_view = HK.view
def hk_view(im, z, fx, fy, dx=0.0, dy=0.0):
    iw, ih = im.size
    cw = min(iw / z, ih * W / H)
    log("hook", min(iw, ih * W / H) / cw)
    return _hk_view(im, z, fx, fy, dx, dy)
HK.view = hk_view

_hk_cam = HK.cam
def hk_cam(i, f):
    sid, f0, (z0, z1, fx0, fy0, fx1, fy1) = HK.SHOTS[i]
    if sid in ("H1", "H3"):
        return 1.002 + HRATE * (f - f0), fx0, fy0, 0.0  # 1.002: the plates are 1-3 px short of 9:16
    if sid == "H9F":
        z = 1.00 + hzrate(HK.NF - f0) * (f - f0)
        ph, pw = HK.h9()["fa"].shape[:2]
        return z * pw / (ph * W / H), 0.0, 0.0, 0.0
    return _hk_cam(i, f)                                 # H4 fall, H5 thud: approved action moves
HK.cam = hk_cam


# ---------------- scene 2: r4's shots, one rate; Mummy dissolves in (QA #2), 00a > 00b same plate (QA #3) ----------------
_s2_view = S2.view
def s2_view(arr, z, fx, fy):
    ih, iw = arr.shape[:2]
    cw = min(iw / z, ih * W / H)
    log("s2", min(iw, ih * W / H) / cw)
    return _s2_view(arr, z, fx, fy)
S2.view = s2_view

S2_END = 258 + D // 2                                    # 268: on screen through the dissolve to the shoes
A_END = 35                                               # r7 #1: the walking shot ends on 34, hard cut to 02a (reel 237)
S2.SHOTS = [
    ("A", 0, (1.14, 1.18, 0.50, 1.00, 0.50 - 0.05 * (A_END - 1) / 59, 1.00)),   # r6's drift speed
    ("S2", A_END, (1.002, 1.042, 0.56, 0.38, 0.56, 0.36)),
    ("S3", 141, (1.002, 1.042, 0.50, 0.42, 0.50, 0.42)),
    ("S4", 180, (1.02, 1.06, 0.52, 0.40, 0.50, 0.38)),
]
S2.SEQ["A"] = [("S2-00a-up", 0, 0)]                                     # r8 #2: she is there under the bloom, no ghost
S2.SEQ["S2"] = [("S2-02a", A_END, 0), ("S2-02b", 123, 0)]                 # the bolt sound on the cut


def s2_cam(i, f):
    sid, f0, (z0, z1, fx0, fy0, fx1, fy1) = S2.SHOTS[i]
    last = S2.SHOTS[i + 1][1] - 1 if i + 1 < len(S2.SHOTS) else S2_END
    u = (f - f0) / (last - f0)
    return z0 + zrate(last - f0 + 1) * (f - f0), fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u
S2.cam = s2_cam


def scene2(g):
    return S2.opening(S2.frame(g), g)


# ---------------- the jump: one camera over S2-04b > b1 | b2 | b3 (hard cuts on the actions, QA #4 #5) ----------------
J0, J1 = F_S2 + 258 - D // 2, F_S3 + FR["s01a"] - 1   # 450 .. 667 (b3 cut on the honk, QA #6)
JF = F_S3 + 15 - D // 2                                 # 04b > b1: 555-575, the time jump
JB2, JB3 = F_S3 + FR["b2"], F_S3 + FR["b3"]             # 610 (foot in), 635 (the step)
JB4 = JB3 + 8                                           # r8 #3: the foot lands (S2S3-b4) 8 frames after b3r


def jump(f):
    if f < JF:
        p = load("S2-04b")
    elif f < JF + D:
        u = dw(f, JF)
        p = load("S2-04b") * (1 - u) + load("S2S3-b1") * u
    elif f < JB2:
        p = load("S2S3-b1")
    elif f < JB3:
        p = load("S2S3-b2")
    elif f < JB4:
        p = load("S2S3-b3r")                                # r8 #3: registered to b1
    else:
        p = load("S2S3-b4")                                 # the foot planted, held to the honk cut
    return view(p, 1.0 + zrate(J1 - J0 + 1) * (f - J0), (0.47, 0.58), "jump")


# ---------------- scene 3 (local frames): name, first, last on screen, anchor ----------------
SH3 = [
    ("01a", FR["s01a"], FR["s02f"] - 1, (0.54, 0.44)),
    ("02f", FR["s02f"], FR["s02b"] - 1, (0.50, 0.40)),
    ("02bc", FR["s02b"], FR["s03a"] - 1, (0.58, 0.52)),
    ("03a", FR["s03a"], FR["cab_door"] - 1, (0.58, 0.38)),      # hard cut ON the slam (QA #11)
    ("03ccu", FR["cab_door"], FR["L3"] - 1, (0.50, 0.40)),      # hard cut on the first syllable of "Aaoge" (#12)
    ("03b", FR["L3"], FR["L4"] - 1, (0.35, 0.44)),              # hard cut on his first laugh (#14)
    ("04fg", FR["L4"], FR["wide"] - 1, (0.57, 0.44)),
    ("04c", FR["wide"], FR["ungli"] - 1, (0.46, 0.50)),
    ("05a", FR["ungli"], FR["smile"] - 1, (0.43, 0.455)),       # hard cut after "hataunga!" (#17)
    ("05cu", FR["smile"], FR["out"] + D34 - 1, (0.50, 0.38)),     # on screen through the S3 > S4 dissolve
]
X05C = FR["s05c"] - D // 2                                     # 05b-cu > 05c-cu features dissolve 732-752
CU = ("S3-03c-cu", "S3-05b-cu", "S3-05c-cu")
CU_GAMMA = np.array([1.13, 1.09, 1.02], np.float32)            # QA #20: warmer, ~8-10 % brighter mids toward 03b


def cu(name):
    k = "grade-" + name
    if k not in CACHE:
        CACHE[k] = (255.0 * (load(name) / 255.0) ** (1.0 / CU_GAMMA)).astype(np.float32)
    return CACHE[k]


import scipy.ndimage as nd
WALK = ("S3-01a-w1", "S3-01a-w2", "S3-01a-w3", "S3-01a")           # r8 #4: 10 frames each, then 01a holds
WALK_N = 10
TOUCH_N = 12                                                       # r8 #5: the hand rests 12 frames
CAB = ("S3-03a-v2", "S3-03a-v2-l1", "S3-03a-v2-l2", "S3-03a-v2-l3")  # r8 #6: spread evenly over the shot
MOUTH3B = (0.326, 0.483, 0.4375, 0.5276)                           # r8 #7: her mouth in S3-03b (plate 470-630 x 1235-1350)
GAINS = {}


def regionmask(a, b, box):
    """r8: every real change between two registered redraws inside box (the arm, the hand, its shadow), feathered"""
    k = f"rm-{a}-{b}"
    if k not in CACHE:
        A, B = load(a), load(b)
        hh, ww = A.shape[:2]
        d = nd.gaussian_filter(np.abs(A - B * lgain_global(a, b)).mean(2), 3)
        m = d > 14
        keep = np.zeros_like(m)
        keep[int(box[1] * hh):int(box[3] * hh), int(box[0] * ww):int(box[2] * ww)] = True
        m = nd.binary_closing(m & keep, iterations=6)
        m = nd.binary_fill_holes(m)
        lab, n = nd.label(m)
        if n:
            sizes = nd.sum(m, lab, range(1, n + 1))
            m = np.isin(lab, 1 + np.where(sizes > 600)[0])
        m = nd.binary_dilation(m, iterations=16)
        CACHE[k] = nd.gaussian_filter(m.astype(np.float32), 8)[..., None]
    return CACHE[k]


def lgain_global(a, b):
    A, B = load(a), load(b)
    same = np.abs(A - B).mean(2) < 12
    return (A[same].mean(0) / B[same].mean(0)).astype(np.float32)


def lgain(a, b, m):
    """r8: per-channel gain that matches patch b to plate a around and inside the patch (unchanged pixels only)"""
    k = f"g-{a}-{b}-{id(m)}"
    if k not in GAINS:
        A, B = load(a), load(b)
        inside = m[..., 0] > 0.02
        ring = nd.binary_dilation(inside, iterations=40)
        same = np.abs(A - B).mean(2) < 10
        sel = ring & same
        GAINS[k] = (A[sel].mean(0) / B[sel].mean(0)).astype(np.float32)
        print(f"  gain {b} > {a}: {np.round(GAINS[k], 4)} over {int(sel.sum())} px", flush=True)
    return GAINS[k]


def patch(a, b, m):
    return load(a) * (1 - m) + load(b) * lgain(a, b, m) * m


def plate3(name, k):
    if name == "01a":
        i = min((k - FR["s01a"]) // WALK_N, len(WALK) - 1)
        return load(WALK[i])
    if name == "02f":
        return load("S3-02f")
    if name == "02bc":
        if FR["touch"] <= k < FR["touch"] + TOUCH_N:
            return patch("S3-02b", "S3-02c", regionmask("S3-02b", "S3-02c", (0.40, 0.0, 1.0, 0.68)))
        return load("S3-02b")
    if name == "03a":
        a, b = FR["s03a"], FR["cab_door"]
        return load(CAB[min(int((k - a) * len(CAB) / (b - a)), len(CAB) - 1)])
    if name == "03ccu":
        return cu("S3-03c-cu")
    if name == "03b":                                              # r8 #7: only the mouth, gain-matched
        if st(LIP_M, k) >= 2:
            return load("S3-03b")
        return patch("S3-03b", "S3-03b-m-closed", S3.swapmask("S3-03b", "S3-03b-m-closed", MOUTH3B))
    if name == "04fg":
        if st(LIP_B, k) >= 2:
            return load("S3-04f")
        return patch("S3-04f", "S3-04g", S3.swapmask("S3-04f", "S3-04g"))     # r8 #7: the 04g patch gain-matched
    if name == "04c":
        return S3.wide(k)
    if name == "05a":
        return load("S3-05a")
    if name == "05cu":
        u = dw(k, X05C)
        return cu("S3-05b-cu") * (1 - u) + cu("S3-05c-cu") * u if u < 1 else cu("S3-05c-cu")
    raise KeyError(name)


def scene3(f):
    k = f - F_S3
    name, a, b, anc = next(s for s in SH3 if s[1] <= k <= s[2])
    return view(plate3(name, k), 1.0 + zrate(b - a + 1) * (k - a), anc, name)


# ---------------- scene 4 (local frames k = reel - F_S4) ----------------
def sprite(name, width):
    key = f"spr-{name}-{width}"
    if key not in CACHE:
        im = Image.open(HERE / "src" / f"{name}.png").convert("RGBA")
        im = im.resize((width, round(im.size[1] * width / im.size[0])), Image.LANCZOS)
        CACHE[key] = im
    return CACHE[key]


def paste_sprite(base, spr, x, y, reveal_x=None, feather=60.0, alpha=1.0):
    """alpha-composite a sprite on a plate at a sub-pixel position; reveal_x: only right of that plate x (the trail)"""
    ix, iy = math.floor(x), math.floor(y)
    sx, sy = x - ix, y - iy
    s = spr.transform(spr.size, Image.AFFINE, (1, 0, -sx, 0, 1, -sy), resample=Image.BICUBIC)
    a = np.asarray(s, np.float32)
    al = a[..., 3:4] / 255.0 * alpha
    if reveal_x is not None:
        xs = ix + np.arange(a.shape[1], dtype=np.float32)
        al = al * np.clip((xs - reveal_x) / feather, 0, 1)[None, :, None]
    out = base.copy()
    y0, y1, x0, x1 = max(iy, 0), min(iy + a.shape[0], PH), max(ix, 0), min(ix + a.shape[1], PW)
    if y1 <= y0 or x1 <= x0:
        return out
    sa = al[y0 - iy:y1 - iy, x0 - ix:x1 - ix]
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - sa) + a[y0 - iy:y1 - iy, x0 - ix:x1 - ix, :3] * sa
    return out


# shot 1: the jet over the dusk lane, left to right ~35 % of the width, the trail drawn out behind it
P1W, P1_NOSE, P1_MIDY = 530, 0.992, 0.72          # sprite width (plate px), nose x and body y (fractions of the sprite)
P1_X0, P1_X1, P1_Y0, P1_SLOPE = 0.47 * PW, 0.82 * PW, 0.24 * PH, 0.176
# shot 1b: the jet above the clouds, ~37 % of the width, slides 8 % left to right
J1W, J1_NOSE, J1_MIDY = 824, 0.992, 0.60
J1_X0, J1_X1, J1_Y = 0.59 * PW, 0.67 * PW, 0.42 * PH


def plate4_1(k, ja=1.0):
    spr = sprite("S4-01-plane", P1W)
    nx = P1_X0 + (P1_X1 - P1_X0) * (k + P8) / 130                  # r8: same speed and end point, starts further on
    ny = P1_Y0 + (nx - P1_X0) * P1_SLOPE
    return paste_sprite(load("S4-01a"), spr, nx - P1_NOSE * spr.size[0], ny - P1_MIDY * spr.size[1],
                        reveal_x=P1_X0 - 90, alpha=ja)


def plate4_1b(k, ja=1.0):
    spr = sprite("S4-01b-jet", J1W)
    nx = J1_X0 + (J1_X1 - J1_X0) * (k + P8 - 110) / 45
    return paste_sprite(load("S4-01b-sky"), spr, nx - J1_NOSE * spr.size[0], J1_Y - J1_MIDY * spr.size[1], alpha=ja)


# shot 2: lip flap, breath puffs (plate px, so they push with the camera), snow (screen, two depths)
MOUTH = {"S4-02c": (562, 868), "S4-02a": (560, 930), "S4-02b": (560, 930)}
KL, KG = round(S4J["L"] * FPS), round(S4J["gaya_end"] * FPS)   # 198, 245: "Mummy!" .. "gaya!"
PUFFS = (176 + X4 - S8, 206 + X4 - S8, 236 + X4 - S8)
PUFF_N = 26


def plate4_2(k):
    lipp = "S4-02a" if KL <= k <= KG and st(LIP_4, k) >= 2 else "S4-02b"
    if k < KL - 4:                                               # r7 #3: 02c > i1 > i2 on twos > 02a ON "Mummy!"
        p, mouth = load("S4-02c"), MOUTH["S4-02c"]
    elif k < KL:
        p, mouth = load("S4-02c-i1" if k < KL - 2 else "S4-02c-i2"), MOUTH["S4-02c"]
    else:
        p, mouth = load(lipp), MOUTH[lipp]
    for p0 in PUFFS:
        t = k - p0
        if 0 <= t < PUFF_N:
            up = 1.6 if p0 == PUFFS[0] else 0.5                      # 02c looks up: the breath rises
            p = puff(p, mouth if p0 != PUFFS[0] else MOUTH["S4-02c"], t, up)
    return p


def puff(p, mouth, t, up):
    v = t / PUFF_N
    a0 = 0.42 * min(1.0, (t + 1) / 4) * (1 - v) ** 1.4
    out = p.copy()
    for j, (lag, off) in enumerate(((0, 0), (2, -10), (4, 12))):
        tt = max(0, t - lag)
        d = 85 * (1 - math.exp(-tt / 9))
        cx, cy = mouth[0] + 12 + d + off * 0.3, mouth[1] - d * 0.35 * up + off
        r = 14 + 48 * (tt / PUFF_N) ** 0.6
        x0, x1 = int(max(cx - 3 * r, 0)), int(min(cx + 3 * r, PW))
        y0, y1 = int(max(cy - 3 * r, 0)), int(min(cy + 3 * r, PH))
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        m = (a0 * (1 - 0.25 * j) * np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r)))[..., None]
        out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + np.array([244, 247, 252], np.float32) * m
    return out


RNG = np.random.default_rng(14)
SNOW = []
for n, rr, al, vy, vx, amp, blur in ((230, (1.6, 2.6), (0.55, 0.85), (2.0, 3.4), (0.3, 0.9), (3, 8), 0.0),
                                      (50, (4.0, 7.0), (0.65, 0.92), (6.0, 9.0), (1.2, 2.4), (8, 16), 1.6)):
    SNOW.append(dict(x=RNG.uniform(0, W + 60, n), y=RNG.uniform(0, H + 60, n), r=RNG.uniform(*rr, n),
                     a=RNG.uniform(*al, n), vy=RNG.uniform(*vy, n), vx=RNG.uniform(*vx, n), amp=RNG.uniform(*amp, n),
                     per=RNG.uniform(40, 90, n), ph=RNG.uniform(0, 6.283, n), blur=blur))


def snow(img, k):
    t = k - (156 + X4 - S8)
    out = img
    for L in SNOW:
        lay = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(lay)
        xs = (L["x"] + L["vx"] * t + L["amp"] * np.sin(6.283 * t / L["per"] + L["ph"])) % (W + 60) - 30
        ys = (L["y"] + L["vy"] * t) % (H + 60) - 30
        for x, y, r, a in zip(xs, ys, L["r"], L["a"]):
            d.ellipse((x - r, y - r, x + r, y + r), fill=int(255 * a))
        if L["blur"]:
            lay = lay.filter(ImageFilter.GaussianBlur(L["blur"]))
        m = np.asarray(lay, np.float32)[..., None] / 255.0
        out = out * (1 - m) + np.array([240, 244, 250], np.float32) * m
    return out


def facemask4():
    """her face features in S4-03c/03a (registered): an ellipse clear of the phone hand, feathered"""
    if "face4" not in CACHE:
        from scipy.ndimage import gaussian_filter
        yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
        m = (((xx - 560) / 200) ** 2 + ((yy - 990) / 240) ** 2 <= 1).astype(np.float32)
        CACHE["face4"] = gaussian_filter(m, 25)[..., None]
    return CACHE["face4"]


HAND0 = round(S4J["exhale"] * FPS) + 2                          # 293: her hand leaves the phone as she exhales
FACE0 = HAND0 + 6                                                # 299: h3 > 03a, 12 frames (under "Khaana" 308)
TEAR0 = 344 - S8                                                 # 03a > 03b, 12 frames, on "kha liya!" (r7 344)


def plate4_3(k):
    """r7 #4: 03c > h1 > h2 > h3 on twos (0.2 s, as she exhales), then h3 > 03a a 12-frame dissolve (registered: the
    face changes, the small head/braid differences hide in it); #5: 03a > 03b a 12-frame features dissolve"""
    if k < HAND0:
        return load("S4-03c")
    if k < HAND0 + 6:
        return load(("S4-03c-h1", "S4-03c-h2", "S4-03c-h3")[(k - HAND0) // 2])
    if k < FACE0 + 12:
        u = dw(k, FACE0, 12)
        return load("S4-03c-h3") * (1 - u) + load("S4-03a") * u
    if k < TEAR0:
        return load("S4-03a")
    if k < TEAR0 + 12:
        u = dw(k, TEAR0, 12)
        return load("S4-03a") * (1 - u) + load("S4-03b") * u
    return load("S4-03b")


SH4 = [  # name, first, last on screen, anchor
    ("s4-1", 0, 130 - P8, (0.40, 0.57)),                         # r8 #9: 0-70 (1 > 1b at 50-70)
    ("s4-1b", 110 - P8, 155 + X4 - S8, (0.55, 0.42)),            # r8 #9: solid 71-109 (1.3 s)
    ("s4-2", 156 + X4 - S8, 259 + X4 - S8, (0.36, 0.33)),
    ("s4-3", 260 + X4 - S8, NF - 1 - F_S4, (0.45, 0.32)),
]


def shot4(i, k, ja=1.0):
    name, a, b, anc = SH4[i]
    p = (plate4_1, plate4_1b)[i](k, ja) if i < 2 else (plate4_2, plate4_3)[i - 2](k)
    out = view(p, 1.0 + zrate(b - a + 1) * (k - a), anc, name)
    if name == "s4-2":
        out = snow(out, k)
    return out


def scene4(f):
    k = f - F_S4
    if 110 - P8 <= k <= 130 - P8:                                # 1 > 1b: 0.7 s, sky into sky (r8: 50-70)
        w = dw(k, 110 - P8)                                      # r7 #9: ONE plane: shot 1's jet out over 4 frames,
        ja1 = max(0.0, 1 - (k - 109 + P8) / 4)                   # 1b's jet comes in late (w^3) so it is solid only
        out = shot4(0, k, ja1) * (1 - w) + shot4(1, k, w * w) * w  # when the lane ghost has gone
    else:
        out = shot4(next(i for i, s in enumerate(SH4) if s[1] <= k <= s[2]), k)
    if k >= S4_END:
        out = out * (1 - (k - S4_END + 1) / 30)                  # 1.0 s to black, black on the last frame
    return out


# ---------------- the reel ----------------
def frame(f):
    CUR[0] = f
    if f < F_S2:
        return np.asarray(HK.frame(f), np.float32)
    if f < J0:
        return scene2(f - F_S2)
    if f < J0 + D:                                               # hug > the shoes: 0.7 s (QA #22 accepted)
        w = dw(f, J0)
        return scene2(f - F_S2) * (1 - w) + jump(f) * w
    if f <= J1:
        return jump(f)
    if f < F_S4:
        return scene3(f)
    if f < F_S4 + D34:                                           # r7 #8: scene 3 > 4 in 12 frames from her held face
        w = dw(f, F_S4, D34)
        return scene3(f) * (1 - w) + scene4(f) * w
    return scene4(f)


def out(f):
    return Image.fromarray(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "r8-test"
    (HERE / "work").mkdir(exist_ok=True)
    if "--frames" in args:
        for f in [int(x) for x in args[args.index("--frames") + 1].split(",")]:
            out(f).save(HERE / "work" / f"{name}-f{f:04d}.png")
        return
    dst = HERE / f"{name}.mp4"
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF}  audio {AUDIO.name}")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{NF / FPS:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    for f in range(NF):
        ff.stdin.write(out(f).tobytes())
        if f % 100 == 0:
            print(" ", f, flush=True)
    ff.stdin.close()
    ff.wait()
    json.dump({str(k): v for k, v in sorted(LOG.items())}, open(HERE / f"{name}-cam.json", "w"))
    print(dst)


if __name__ == "__main__":
    main()
