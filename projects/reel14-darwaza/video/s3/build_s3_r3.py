#!/usr/bin/env python3
"""Reel 14 Darwaza, scene 3 r3 (BUILD-JOIN-R2-BRIEF.md, 2026-12-04): a copy of build_s3_r2.py (untouched).
r3: opens on the TIME-LAPSE (frames 0-87, director/TRANSITION-S2-S3.md option 1) on scene 2's raised hall camera
(S2-00-plate-up, empty): only the light moves (sun patches slide and fade, dusk, night >= ~40 %, morning; 4 days of
0.55/0.45/0.35/0.30 s; day 3 a monsoon day with rain-streak shadows), the young plate dissolves into S2-00-plate-up-48
inside day 2's night, settles on its cool morning; one eased push 1.00 > 1.03 toward the door that never stops; hard
cut to S3-01a on the second honk (88). S3-00 dropped. The cab: close S3-04f/04g (lip flap, face-only swap) from the
laugh, HARD CUT on "Jab tak" to the wide S3-04c (lip flap 04c/04d in the car's window) and the whole cab with its
shadow (mask = 04c vs S3-04e-plate) drives off LEFT (it faces left) behind the gate, the plate only where the car was.
Audio sound/s3/scene3-r3.wav + scene3-r3.json (mix_s3_r3.py). Joined: work/join_r2.py.
r2 docstring follows:
Reel 14 Darwaza, scene 3 r2 (BUILD-JOIN-H-S3-BRIEF.md, 2026-12-04): a copy of build_s3.py (r1, untouched).
r2: opens on the 1.0 s dissolve (frames 0-29) from scene 2's last frames (S2-04 with build_s2_r3.py's camera at its
frames 237-266) into S3-00, registered on that same camera, which keeps pushing (constant speed from S2's last frame)
until the HARD CUT to S3-01a at FR["s01a"]; the empty step (S3-03a) 0.5 s longer (in the mix); 3>4 and 4>5 are hard
cuts now (only the 05a > 05b face change stays soft). Audio sound/s3/scene3-r2.wav + scene3-r2.json (mix_s3_r2.py).
Joined: hook-plus-s2-r3.mp4 frames 0-438 + this (its frames 0-29 replace hook-plus-s2-r3's 439-468).
r1 docstring follows:
Reel 14 Darwaza, scene 3 rough r1 (BUILD-S3-BRIEF.md, 2026-12-04): 13.97 s, 419 frames at 30 fps, the method of
video/s2/build_s2.py. Plan: director/PLAN-scene3.md with the brief's new ORDER (the feet touch before he walks off).
Audio and every time: sound/s3/scene3-r1.wav + scene3-r1.json (mix_s3.py); lip flap from its voice stems
(scripts/lipflap.py, as the hook).

Timeline (frames, from scene3-r1.json): S3-01a 0 | HARD CUT on his first word 82: S3-02b, HARD CUT S3-02c 112 (the touch)
| HARD CUT on "Pahunch" 140: S3-02a | HARD CUT on "hoon" 160: S3-03a | HARD CUT on the cab door slam 181: S3-03b (lip
flap 03b / 03b-m-closed on her tease) | 4-frame dissolve on his laugh 270: S3-04a/04b (lip flap), the cab (cut out by
src/S3-04-cabmask.png) drives off right from 319 over S3-04-plate | 6-frame dissolve on "ungli" 362: S3-05a, 6-frame
face-only change to S3-05b 383, hold to 419. Every shot an eased push that never stops.

Usage: .venv-parler/bin/python projects/reel14-darwaza/video/s3/build_s3.py <name> [--frames a,b,c]
   writes video/s3/<name>.mp4 (never overwrites), or with --frames only PNG stills into work/<name>-fNNN.png
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd
import cv2

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
ROOT = PRJ.parents[1]
SRC = HERE / "src"
SND = PRJ / "sound/s3"
J = json.load(open(SND / "scene3-r3.json"))
S2SRC = PRJ / "video/s2/src"
AUDIO = SND / J["files"]["mix"]
FR = J["frames_map"]
FPS, W, H = 30, 1080, 1920
NF = J["frames"]

# id, first frame, camera (z0, z1, fx0, fy0, fx1, fy1)
SHOTS = [
    ("T", 0, (1.14, 1.14 * 1.03, 0.50, 1.00, 0.46, 1.00)),      # r3 time-lapse: scene 2's raised camera, push to the door
    ("A", FR["s01a"], (1.00, 1.04, 0.50, 0.45, 0.54, 0.44)),              # over her shoulder, toward the doorway and him
    ("B", FR["L2"], (1.00, 1.03, 0.55, 0.50, 0.58, 0.52)),       # insert: her slippers, his hand
    ("C", FR["pahunch"], (1.00, 1.04, 0.55, 0.42, 0.55, 0.40)),  # him walking off down the path
    ("D", FR["s03a"], (1.00, 1.06, 0.55, 0.40, 0.58, 0.38)),     # her back, arms open on the empty step
    ("E", FR["cab_door"], (1.00, 1.03, 0.36, 0.45, 0.35, 0.44)),  # front: her teasing face
    ("F", FR["s04"], (1.00, 1.03, 0.55, 0.45, 0.57, 0.44)),      # r3: close, him at the cab window (04f/04g)
    ("W", FR["wide"], (1.00, 1.03, 0.50, 0.50, 0.46, 0.50)),     # r3: wide from the gate, the cab drives off left
    ("G", FR["ungli"], (1.00, 1.04, 0.42, 0.46, 0.44, 0.45)),    # her in the doorway, the switch
]
SHOT_DISSOLVE = {}                                               # r2: no ghosting, every shot change a hard cut
NAMES = ["S2-00-plate-up-48", "S3-04c", "S3-04d", "S3-04e-plate", "S3-04f", "S3-04g", "S3-01a", "S3-02b", "S3-02c", "S3-02a", "S3-03a", "S3-03b", "S3-03b-m-closed", "S3-04-plate", "S3-04a",
         "S3-04b", "S3-05a", "S3-05b"]
SMILE, SMILE_N = FR["smile"], 6
ROLL0, ROLL1, ROLL_DX = FR["cab_roll"], FR["ungli"] - 4, -0.95   # r3: the cab eases off LEFT, out of frame


def lip(stem):
    out = subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(SND / J["files"]["stems"][stem]), "30"],
                         capture_output=True, check=True, text=True).stdout
    return cap_open(json.loads(out)["states"])


def cap_open(states, run=4, rest=2):
    """Two mouths only (open / closed): open on states 2-3; an open run longer than 4 frames gets a 2-frame close."""
    o, k, out = [s >= 2 for s in states], 0, []
    i = 0
    while i < len(o):
        if o[i] and k == run:
            j = 0
            while j < rest and i < len(o) and o[i]:
                out.append(False); i += 1; j += 1
            k = 0
            continue
        out.append(o[i]); k = k + 1 if o[i] else 0; i += 1
    return [3 if x else 0 for x in out]


LIP_M, LIP_B = lip("voice-mummy"), lip("voice-beta")


def st(states, f):
    return states[f] if f < len(states) else 0


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


CACHE = {}


def load(name):
    if name not in CACHE:
        p = SRC / f"{name}-hd.png"
        if not p.exists():
            p = S2SRC / f"{name}-hd.png"
        im = Image.open(p).convert("RGB")
        if im.size != (1440, 2559):
            im = im.resize((1440, 2559), Image.LANCZOS)
        CACHE[name] = np.asarray(im, np.float32)
    return CACHE[name]


def cabmask():
    if "mask" not in CACHE:
        CACHE["mask"] = np.asarray(Image.open(SRC / "S3-04-cabmask.png").convert("L").resize((1440, 2559)),
                                   np.float32)[..., None] / 255
    return CACHE["mask"]


def facemask():
    """Her head only (the redraw differs a little everywhere; the face is the change), feathered: 05a>05b touches only it."""
    if "face" not in CACHE:
        hh, ww = 2559, 1440
        box = np.zeros((hh, ww), np.float32)
        box[int(0.39 * hh):int(0.56 * hh), int(0.22 * ww):int(0.48 * ww)] = 1
        CACHE["face"] = nd.gaussian_filter(box, 20)[..., None]
    return CACHE["face"]


def view(arr, z, fx, fy):
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    iw, ih = im.size
    cw = iw / z
    ch = cw * H / W
    if ch > ih:
        ch = ih
        cw = ch * W / H
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch)), np.float32)


def shot_index(f):
    return max(i for i, s in enumerate(SHOTS) if s[1] <= f)


def s2cam(f2):
    """build_s2_r3.py shot S5 (S2-04, 210-266, z 1.00 > 1.06 at 0.55/0.58); past its last frame the push goes on at
    the speed it had there."""
    def z(g):
        u = min(1.0, max(0.0, (g - 204) / 69))
        return 1.00 + 0.06 * u * u * (3 - 2 * u)
    if f2 <= 266:
        return z(f2), 0.55, 0.58
    v = z(266) - z(265)
    return z(266) + v * (f2 - 266), 0.55, 0.58


def cam(i, f):
    sid, f0, (z0, z1, fx0, fy0, fx1, fy1) = SHOTS[i]
    f1 = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else NF
    u = ease((f - f0 + 6) / (f1 - f0 + 12))                        # already moving on the first frame, never stops
    return z0 + (z1 - z0) * u, fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u


def plate(sid, f):
    if sid == "T":
        return timelapse(f)
    if sid == "W":
        return wide(f)
    if sid == "A":
        return load("S3-01a")
    if sid == "B":
        return load("S3-02c" if f >= FR["touch"] else "S3-02b")
    if sid == "C":
        return load("S3-02a")
    if sid == "D":
        return load("S3-03a")
    if sid == "E":
        return load("S3-03b" if st(LIP_M, f) >= 2 else "S3-03b-m-closed")
    if sid == "F":                                                 # r3: close, face-only lip flap 04f (open) / 04g
        if st(LIP_B, f) >= 2:
            return load("S3-04f")
        m = swapmask("S3-04f", "S3-04g")
        return load("S3-04f") * (1 - m) + load("S3-04g") * m
    if sid == "G":
        if f < SMILE - SMILE_N // 2:
            return load("S3-05a")
        a = min(1.0, (f - (SMILE - SMILE_N // 2) + 1) / (SMILE_N + 1))
        fm = facemask() * a
        return load("S3-05a") * (1 - fm) + load("S3-05b") * fm
    raise KeyError(sid)


# ---------------- r3: the face-only swaps ----------------
def swapmask(a, b, box=(0.30, 0.15, 0.90, 0.55)):
    """Where two redraws of one frame really differ (the mouth / face), inside a box, feathered."""
    k = f"sw-{a}-{b}"
    if k not in CACHE:
        A, B = load(a), load(b)
        hh, ww = A.shape[:2]
        d = nd.gaussian_filter(np.abs(A - B).mean(2), 3)
        m = (d > 14).astype(np.float32)
        x0, y0, x1, y1 = int(box[0] * ww), int(box[1] * hh), int(box[2] * ww), int(box[3] * hh)
        keep = np.zeros_like(m); keep[y0:y1, x0:x1] = 1
        m = nd.binary_closing(m * keep > 0, iterations=6)
        m = nd.binary_fill_holes(m)
        lab, n = nd.label(m)
        if n:
            sizes = nd.sum(m, lab, range(1, n + 1))
            m = lab == (1 + int(np.argmax(sizes)))                 # the mouth/face blob only
        m = nd.binary_dilation(m, iterations=14)
        CACHE[k] = nd.gaussian_filter(m.astype(np.float32), 7)[..., None]
    return CACHE[k]


# ---------------- r3: the wide, the cab drives off left ----------------
def wide_parts():
    if "wide" not in CACHE:
        C, P = load("S3-04c"), load("S3-04e-plate")
        hh, ww = C.shape[:2]
        d = nd.gaussian_filter(np.abs(C - P).mean(2), 2)
        keep = np.zeros((hh, ww), bool); keep[1300:1830, 330:1175] = True   # the cab's box (hd px), wall excluded
        # the cab's outline, traced on 04c (hd px): the diff alone also takes wall and pole pieces
        CAB = [(105, 300), (108, 225), (128, 195), (160, 170), (200, 150), (262, 98), (300, 84), (420, 76), (525, 76),
               (585, 92), (625, 140), (655, 190), (670, 220), (680, 262), (682, 320), (670, 345), (615, 362),
               (580, 392), (520, 400), (420, 432), (330, 425), (300, 390), (200, 360), (140, 355), (110, 330)]
        poly = np.array([(x * 1.4 + 200, y * 1.4 + 1200) for x, y in CAB], np.int32)
        m = np.zeros((hh, ww), np.uint8); cv2.fillPoly(m, [poly], 1); m = m > 0
        shade = (P.mean(2) - C.mean(2) > 14) & keep                # its shadow: the road darker than on the plate
        shade[:1560] = False                                       # road only (below the sill line)
        shade = nd.binary_closing(shade, iterations=4)
        lab, n = nd.label(shade | m)
        m = lab == lab[int(np.mean(np.where(m)[0])), int(np.mean(np.where(m)[1]))]   # the cab + the shadow touching it
        m = nd.binary_fill_holes(m)
        car = nd.gaussian_filter(nd.binary_dilation(m, iterations=2).astype(np.float32), 1.5)[..., None]
        hole = nd.gaussian_filter(nd.binary_dilation(m, iterations=10).astype(np.float32), 5)[..., None]
        base = C * (1 - hole) + P * hole                           # 04c, the empty plate only where the car was
        # the gate in front (left strip): dark bars + the cream pillar, from the empty plate
        lum = P.mean(2)
        g = np.zeros((hh, ww), bool)
        strip = np.zeros((hh, ww), bool); strip[int(0.40 * hh):, :int(0.16 * ww)] = True
        g |= strip & (lum < 95)
        r, gg, b = P[..., 0], P[..., 1], P[..., 2]
        g |= strip & (r > 185) & (gg > 165) & (r - b > 25)
        g = nd.binary_closing(g, iterations=2)
        gate = nd.gaussian_filter(g.astype(np.float32), 1.0)[..., None]
        CACHE["wide"] = (base, car, gate)
    return CACHE["wide"]


def wide(f):
    base, car, gate = wide_parts()
    src = load("S3-04c")
    if st(LIP_B, f) < 2:                                           # mouth closed-ish: 04d's face inside the cab
        m = swapmask("S3-04c", "S3-04d", (0.40, 0.48, 0.62, 0.62))
        src = src * (1 - m) + load("S3-04d") * m
    u = min(1.0, max(0.0, (f - ROLL0) / (ROLL1 - ROLL0)))
    dx = int(round(ROLL_DX * 1440 * u * u))                        # eases in from rest, accelerates away
    out = base.copy()
    if dx <= -1440:
        return out
    w = 1440 + dx                                                  # dx <= 0: shift left
    cs, cm = src[:, -dx:], car[:, -dx:]
    cm = cm * (1 - gate[:, :w])                                    # behind the gate
    out[:, :w] = cs * cm + out[:, :w] * (1 - cm)
    return out


# ---------------- r3: the time-lapse ----------------
TL_N = FR["s01a"]                                                  # 88 frames
DAYS = [(J["times"]["tl_day1"], 0.55), (J["times"]["tl_day2"], 0.45), (J["times"]["tl_day3"], 0.35),
        (J["times"]["tl_day4"], 0.30)]
# phase: 0 afternoon, 0.25 dusk, 0.40 night, 0.70 morning, 1 afternoon. Knots (t, phase); settles at 3.70 (morning).
PH_T = [0.0, DAYS[0][0]] + [d[0] + d[1] for d in DAYS[:3]] + [DAYS[3][0] + 0.30, 2.60, 99]
PH_V = [0.0, 0.0, 1.0, 2.0, 3.0, 3.62, 3.70, 3.70]
# light per phase: brightness, tint rgb, sun strength, sun slide (fraction of width)
LK = np.array([  # psi,  B,    r,    g,    b,    S,    dx
    [0.00, 1.00, 1.00, 1.00, 1.00, 1.00, 0.00],
    [0.14, 0.94, 1.04, 0.97, 0.88, 0.65, 0.07],
    [0.25, 0.70, 0.82, 0.86, 1.04, 0.00, 0.11],
    [0.40, 0.42, 0.70, 0.80, 1.10, 0.00, 0.11],
    [0.55, 0.56, 0.82, 0.88, 1.05, 0.00, -0.12],
    [0.70, 0.95, 0.95, 0.98, 1.04, 0.85, -0.09],
    [0.85, 1.00, 1.00, 1.00, 1.00, 1.00, -0.04],
    [1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 0.00]])
NIGHT_FLOOR = [0.52, 0.52, 0.62, 0.64]                             # later, shorter days dip less (no strobe)
ERA = (1.30, 1.55)                                                 # phase span of the young > 48 dissolve (day 2's night)
MONSOON = (1.92, 2.95)                                             # day 3


def light(psi):
    return np.array([np.interp(psi, LK[:, 0], LK[:, k]) for k in range(1, 7)])


def sunlayer(name):
    k = f"sun-{name}"
    if k not in CACHE:
        CACHE[k] = (load(f"{name}-nosun"), np.load(HERE / "work" / f"{name}-sun.npy").astype(np.float32))
    return CACHE[k]


def shift_x(a, dx):
    out = np.zeros_like(a)
    if dx > 0:
        out[:, dx:] = a[:, :-dx]
    elif dx < 0:
        out[:, :dx] = a[:, -dx:]
    else:
        out[:] = a
    return out


def rain_shadow(t):
    """Rain running down the window glass, its shadow on the wall and floor: thin soft dark streaks moving down."""
    hh, ww = 640, 360
    r = np.random.default_rng(21)
    z = np.zeros((hh, ww), np.float32)
    for _ in range(90):
        x = r.uniform(0.08, 1.0) * ww
        v, ln, y0 = r.uniform(0.7, 1.3), r.uniform(0.05, 0.16), r.uniform(0, 1.3)
        head = ((y0 + v * t) % 1.3 - 0.15) * hh
        y_a, y_b = int(max(0, head - ln * hh)), int(min(hh, head))
        if y_b <= y_a:
            continue
        xi = int(x + 0.04 * (head / hh) * ww) % ww                 # a slight slant, as water runs
        z[y_a:y_b, xi] += np.linspace(0.2, 1.0, y_b - y_a)
        if 0 <= int(head) < hh:
            z[int(head), max(0, xi - 1):xi + 2] += 1.2            # the drop at the head
    z = nd.gaussian_filter(z, (2.5, 1.4)) * 2.2
    z = np.asarray(Image.fromarray(np.clip(z, 0, 2)).resize((1440, 2559), Image.BILINEAR), np.float32)
    return z[..., None]


def timelapse(f):
    t = f / FPS
    phi = float(np.interp(t, PH_T, PH_V))
    day = min(3, int(phi))
    psi = phi - int(phi) if phi < 3.70 else 0.70
    era = ease((phi - ERA[0]) / (ERA[1] - ERA[0]))
    mons = 0.0
    if MONSOON[0] < phi < MONSOON[1]:
        mons = np.sin(np.pi * (phi - MONSOON[0]) / (MONSOON[1] - MONSOON[0])) ** 0.5
    out = 0
    for name, wgt, ref in (("S2-00-plate-up", 1 - era, 0.0), ("S2-00-plate-up-48", era, 0.70)):
        if wgt <= 0:
            continue
        L, R = light(psi), light(ref)                              # relative to the plate's own drawn light
        B = L[0] / R[0]
        if B < 1:                                                  # how deep this day's night goes
            B = 1 - (1 - B) * (1 - NIGHT_FLOOR[day]) / (1 - LK[3, 1])
        tint = L[1:4] / R[1:4]
        S = L[4] / max(R[4], 1e-3) * (1 - mons)
        dx = int(round((L[5] - R[5]) * 1440))
        nos, sun = sunlayer(name)
        im = nos + S * shift_x(sun, dx)
        if mons > 0:                                               # overcast: greyer, a little darker, rain shadows
            grey = im.mean(2, keepdims=True)
            im = im * (1 - 0.35 * mons) + grey * 0.35 * mons
            im = im * (1 - 0.14 * mons) * (1 - 0.28 * mons * np.clip(rain_shadow(t), 0, 1))
        im = im * B * tint[None, None, :]
        out = out + wgt * im
    return out


def render_shot(i, f):
    z, fx, fy = cam(i, f)
    return view(plate(SHOTS[i][0], f), z, fx, fy)


def frame(f):
    i = shot_index(f)
    if i + 1 < len(SHOTS):
        nid, nf0 = SHOTS[i + 1][0], SHOTS[i + 1][1]
        n = SHOT_DISSOLVE.get(nid, 0)
        if n and f >= nf0 - n // 2:
            a = (f - (nf0 - n // 2) + 1) / (n + 1)
            return render_shot(i, f) * (1 - a) + render_shot(i + 1, f) * a
    if i > 0:
        sid, f0 = SHOTS[i][0], SHOTS[i][1]
        n = SHOT_DISSOLVE.get(sid, 0)
        if n and f < f0 - n // 2 + n:
            a = (f - (f0 - n // 2) + 1) / (n + 1)
            return render_shot(i - 1, f) * (1 - a) + render_shot(i, f) * a
    return render_shot(i, f)


def out(f):
    return Image.fromarray(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "scene3-test"
    if "--frames" in args:
        fr = [int(x) for x in args[args.index("--frames") + 1].split(",")]
        (HERE / "work").mkdir(exist_ok=True)
        for f in fr:
            out(f).save(HERE / "work" / f"{name}-f{f:03d}.png")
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
    ff.stdin.close()
    ff.wait()
    print(dst)


if __name__ == "__main__":
    main()
