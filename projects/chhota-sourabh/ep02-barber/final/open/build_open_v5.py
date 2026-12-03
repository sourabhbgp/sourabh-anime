#!/usr/bin/env python3
"""Ep 02 final v5 opening (V5-BRIEF.md): the irritation as five cause > reaction beats on ONE locked plate.

a  a clear tuft falls from the blades onto his nose tip (tick): closed-lid nose scrunch with wrinkles + sniff
b  the barber's hand nudges his head on snip 2; a strand lands in his lower lashes (tick): one-eye squint + head jerk
c  under the cape his hand pushes up toward his face and cannot get out (drawn cape frames CB1-3), shoulders hunch
d  a small "pff" blow: the nose tuft flies off, everything else stays
e  snip 5 drops a new strand across his nose bridge: lips pressed, shoulders drop (exhale), eyes slide to the brush

Hair: the dense v4 hatch thinned by about half (blob keep-mask on the clumps), plus a fixed map of big LOOSE strands
(dark curved line + light rim, drawn in output space so they stay crisp): open/strandmap.json, reused for every face
after the opening (final/v5/faces5.py). Camera: slow push 1.10 > 1.40 by the blow; whole-frame nudges (never a part warp).
Reads open/reg/*.png. Writes open/frames5/, open/timing-open5.json, open/checks5.json, open/strandmap.json,
open/final-face5.png. Run from final/open:
  uv run --with opencv-python-headless --with numpy --with scipy python build_open_v5.py
"""
import json, os, shutil
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi
from scipy.cluster.vq import kmeans2

H = Path(__file__).parent
FPS, OW, OH = 30, 1080, 1920
rng = np.random.default_rng(12)

# ---------------- timeline (frames) ----------------
N = 136                              # 4.53 s: two song beats (40 frames) shorter than v4, so every later line lands as before
SNIPS = [8, 41, 68, 90, 108]         # gaps 33, 27, 22, 18 frames (1.1 s down to 0.6 s)
TUFT_T0, TUFT_LAND = 9, 20           # a: the tuft drops from the blades onto the nose tip
SCRUNCH = 23                         # closed lids + nose wrinkles on 23..34 (12 frames), sniff
POUT = 30                            # pressed-lips pout under the scrunch mouth, there when it lets go (frame 36)
NUDGE = [41, 90]                     # the barber's hand shoves his head on these snips (whole-frame nudge)
LASH_T0, LASH_LAND = 42, 52          # b: a strand lands in the lower lashes of the brown eye
WINCE = 53                           # one-eye squint held 54..65 (12 frames) + head jerk on 54
JERK = 54
CROSS = 66                           # blink opens with the eyes down on the nose tuft
CAPE = [(24, "CS1"), (36, None), (69, "CB1"), (73, "CB2"), (79, "CB3"), (84, "CB2"), (88, "CB3"), (92, "CB1"), (118, None)]   # c: the hand under the cape
BLOW = 98                            # d: mouth round on 98 (dissolve from 95), held to 108
TUFT_OFF = 100
BACK = 110                           # blink: eyes back to the front, lips pressed
BRIDGE_T0, BRIDGE_LAND = 109, 116    # e: snip 5 drops a new strand across the nose bridge
EXHALE = 118                         # shoulders drop (cape back to rest), small settle
SLIDE = 121                          # blink that opens with the eyes on the brush (open 124), held to 135
CAM0, CAM1 = (470, 930, 1.10), (470, 958, 1.54)   # ease-out push: 1.24 at the scrunch, 1.44 at the cape struggle, 1.51 on the blow
SHAKE = 25                           # a: a quick little head shake to get the tuft off (it stays)

plate = cv2.imread(str(H / "../../board/frames/S1-01a.png")).astype(np.float32)
PH, PW = plate.shape[:2]
R = lambda k: cv2.imread(str(H / f"reg/{k}.png")).astype(np.float32)
nc = R("N-clean")
lum = lambda x: x @ np.array([0.114, 0.587, 0.299], np.float32)


def tone(k):
    x = R(k)
    d = (x[1100:1140, 520:600] - nc[1100:1140, 520:600]).reshape(-1, 3).mean(0)
    return x - d


def ease(f, a, b):
    t = float(np.clip((f - a) / max(b - a, 1e-6), 0, 1))
    return t * t * (3 - 2 * t)


# ---------------- base ----------------
x0, y0, x1, y1 = json.load(open(H / "crops.json"))["face"]
fm = np.zeros((PH, PW), np.float32)
cv2.ellipse(fm, ((x0 + x1) // 2, (y0 + y1) // 2 + int(0.06 * (y1 - y0))), (int(0.40 * (x1 - x0)), int(0.42 * (y1 - y0))), 0, 0, 360, 1, -1)
fm = cv2.GaussianBlur(fm, (0, 0), 0.025 * (x1 - x0))
base = plate * (1 - fm[..., None]) + nc * fm[..., None]
skin_c = np.median(nc[1000:1060, 430:520].reshape(-1, 3), 0)
skin = np.abs(nc - skin_c).sum(2) < 40
skin_core = ndi.binary_erosion(skin, iterations=2)

# ---------------- cape drawings (c) ----------------
CB, CBM = {}, {}
zone = np.zeros((PH, PW), bool); zone[1040:, :] = True      # the hunched shoulders rise beside the jaw
face_skin = ndi.binary_dilation(skin & (fm > 0.5), iterations=4)
for k in ("CB1", "CB2", "CB3", "CS1"):       # CS1 = the itch shrug of beat a (both shoulders up, no lump)
    x = R(k)
    d = (x[1500:1560, 380:520] - plate[1500:1560, 380:520]).reshape(-1, 3).mean(0)     # cape white, tone matched
    CB[k] = x - d
    dd = (np.abs(CB[k] - base).max(2) > 26) & zone & ~face_skin
    dd = ndi.binary_opening(dd, iterations=1)
    dd = ndi.binary_dilation(dd, iterations=9)
    dd = ndi.binary_fill_holes(dd) & zone & ~face_skin
    CBM[k] = cv2.GaussianBlur(dd.astype(np.float32), (0, 0), 2.0)


def cape_state(f):
    k = None
    for f0, kk in CAPE:
        if f >= f0:
            k = kk
    return k


# ---------------- face features ----------------
ZONES = dict(eyes=[(280, 822, 660, 912), (280, 912, 446, 1002), (498, 912, 660, 1002), (446, 912, 498, 948)], nose=[(432, 940, 512, 1050)],
             mouth=[(420, 1046, 530, 1116)])
FACES = dict(half="F-half", closed="F-blink2", side="F-side", scrunch="F-scrunch3", pout="F-pout", wince="F-wince",
             cross="F-crosslook", blow="F-blow2")
F = {k: tone(v) for k, v in FACES.items()}
ramp = np.clip((np.arange(PH, dtype=np.float32) - 906) / 4, 0, 1)[:, None, None]
for k in ("pout", "cross", "side"):
    F["closed_" + k] = F[k] * (1 - ramp) + F["closed"] * ramp
USE = dict(eyes=["half", "closed", "side", "scrunch", "pout", "wince", "cross"], nose=["scrunch"], mouth=["scrunch", "pout", "wince", "blow"])
MAT = {}
for z, rects in ZONES.items():
    zr = np.zeros((PH, PW), bool)
    for a, b, c, d in rects:
        zr[b:d, a:c] = True
    u = np.zeros((PH, PW), bool)
    for k in USE[z]:
        dd = np.abs(F[k] - nc).max(2) > 40
        u |= ndi.binary_opening(dd & zr, iterations=1)
    u = ndi.binary_dilation(u, iterations=5) & zr
    MAT[z] = cv2.GaussianBlur(u.astype(np.float32), (0, 0), 1.5)


def face_weights(f):
    if f < SCRUNCH:
        eyes = "N"
    elif f < CROSS:
        eyes = "pout"
    elif f < BACK:
        eyes = "cross"
    elif f < SLIDE:
        eyes = "pout"
    else:
        eyes = "side"
    t = f - SCRUNCH                      # a: half, 12 closed scrunch frames, then open under the lowered brows
    if -1 <= t <= 13:
        eyes = "half" if t == -1 else ("scrunch" if t <= 11 else ("closed_pout" if t == 12 else "pout"))
    t = f - WINCE                        # b: into and out of the one-eye squint inside a blink
    if 0 <= t <= 13:
        eyes = "closed_pout" if t in (0, 13) else "wince"
    cl = lambda k: "closed" if k == "N" else "closed_" + k
    for f0, a, b in [(CROSS, "pout", "cross"), (BACK, "cross", "pout"), (SLIDE, "pout", "side")]:
        t = f - f0
        if 0 <= t <= 3:
            eyes = [cl(a), cl(a), cl(b), b][t]
            break
    nose = 0.0
    for f0, n in ((SCRUNCH, 12), (WINCE + 1, 5)):
        t = f - f0
        nose = max(nose, 0.5 if t == -1 else (1.0 if 0 <= t < n else {n: 0.6, n + 1: 0.25}.get(t, 0.0)))
    ms = 1.0 if SCRUNCH <= f <= SCRUNCH + 11 else (0.5 if f in (SCRUNCH - 1, SCRUNCH + 12) else 0.0)   # the crooked scrunch mouth
    p = ease(f, POUT, POUT + 8)
    w = ease(f, WINCE - 1, WINCE + 2) * (1 - ease(f, WINCE + 11, WINCE + 15))
    b = ease(f, BLOW - 3, BLOW) * (1 - ease(f, BLOW + 10, BLOW + 14))
    mouth = {"N": (1 - p) * (1 - ms), "scrunch": ms, "pout": p * (1 - w) * (1 - b) * (1 - ms), "wince": p * w, "blow": p * b}
    return {eyes: 1.0}, {"N": 1 - nose, "scrunch": nose}, mouth


def face(f, img):
    for z, w in zip(("eyes", "nose", "mouth"), face_weights(f)):
        if w.get("N", 0) >= 0.999:
            continue
        mix = sum(wt * (nc if k == "N" else F[k]) for k, wt in w.items() if wt > 0)
        m = (MAT[z] * fm)[..., None]
        img = img * (1 - m) + mix * m
    return img


# ---------------- patch hair: the dense map, thinned by about half ----------------
nf = tone("N-dense")
hair = ((lum(nc) - lum(nf)) > 22) & skin_core & (fm > 0.9)
hair[1040:1075, 420:530] = False
# hatch only as tufts on the cheeks, chin and forehead: around the nose and eyes it read as freckles or dirt at phone
# size, and that skin now carries the loose strands (bridge, lash, lip)
hair[905:1075, 400:548] = False
hair[880:1010, 295:645] = False
lab, nl = ndi.label(ndi.binary_dilation(hair, iterations=5))
krng = np.random.default_rng(3)
noise = cv2.GaussianBlur(krng.normal(size=(PH, PW)).astype(np.float32), (0, 0), 11.0)
dense_px = int(hair.sum())
for i in range(1, nl + 1):
    comp = hair & (lab == i)
    n = comp.sum()
    if n < 6:
        hair[lab == i] = False
    elif n >= 150:                              # a hatched clump: keep the blobs above its own median (about half)
        hair[comp & (noise < np.quantile(noise[comp], 0.75))] = False
l2, n2 = ndi.label(hair)                                # crumbs left by the thinning read as dirt: drop them
if n2:
    sz = ndi.sum(hair, l2, range(1, n2 + 1))
    hair &= ~np.isin(l2, 1 + np.where(sz < 14)[0])
lab, nl = ndi.label(ndi.binary_dilation(hair, iterations=3))
lab = lab * hair
HAIR_A = cv2.GaussianBlur(ndi.binary_dilation(hair, iterations=1).astype(np.float32), (0, 0), 0.9)
STRAND_C = np.array([26.0, 22.0, 24.0], np.float32)      # near black, as the clippings on the cape
RIM_C = np.array([214.0, 238.0, 255.0], np.float32)     # light skin highlight (BGR): the strand sits ON the skin

cells = []
for i in range(1, nl + 1):
    ys, xs = np.nonzero(lab == i)
    if len(xs) < 4:
        continue
    k = max(1, int(round(len(xs) / 220)))
    pts = np.stack([xs, ys], 1).astype(np.float64)
    lb = kmeans2(pts, k, minit="++", seed=5)[1] if k > 1 else np.zeros(len(xs), int)
    for j in range(k):
        p = pts[lb == j]
        if len(p) < 4:
            continue
        c = p.mean(0)
        ev, evec = np.linalg.eigh(np.cov((p - c).T))
        cells.append(dict(ys=ys[lb == j], xs=xs[lb == j], c=c, ang=float(np.arctan2(evec[1, -1], evec[0, -1])), px=len(p), cpx=len(xs)))


KEEP_REGIONS = ("cheek_l", "chin", "forehead_r")     # hatch only where the later faces keep their thinned clump; the rest is clippings


def region(c):
    x, y = c["c"]
    if c["cpx"] < 60:
        return "stray"
    if y < 880:
        return "forehead_r" if x > 470 else "forehead_l"
    if y < 1005 and 280 <= x <= 660 and not (420 < x < 530 and y > 975):
        return "eyes"
    if 420 < x < 560 and 975 <= y < 1065:
        return "nose"
    if x < 420 and y < 1110:
        return "cheek_l"
    if x > 540 and y < 1110:
        return "cheek_r"
    if y >= 1100:
        return "chin"
    return "between"


cells = [c for c in cells if region(c) in KEEP_REGIONS]
hair[:] = False
for c in cells:
    hair[c["ys"], c["xs"]] = True
HAIR_A = cv2.GaussianBlur(ndi.binary_dilation(hair, iterations=1).astype(np.float32), (0, 0), 0.9)
# step 0 = already on his face at frame 0; steps 1..5 = the snip that brings it (nose bunches only after the blow)
STEPS = dict(forehead_r=[0, 1, 3], forehead_l=[2, 4], eyes=[2], nose=[5], cheek_l=[0, 0, 1, 3], cheek_r=[2, 3, 4],
             chin=[0, 3], between=[1, 2, 4], stray=[0, 1, 2, 3, 4])
srng = np.random.default_rng(31)
groups = {}
for c in cells:
    groups.setdefault(region(c), []).append(c)
for g, cs in groups.items():
    steps = STEPS[g]
    if g == "stray":
        for c in cs:
            c["step"] = int(srng.choice(steps))
        continue
    cen = np.mean([c["c"] for c in cs], 0)
    cs.sort(key=lambda c: np.hypot(*(c["c"] - cen)))
    for i, c in enumerate(cs):
        c["step"] = steps[min(len(steps) - 1, int(i * len(steps) / len(cs)))]


def hair_pts(c, ang, L, bend, n=11):
    u = np.linspace(-0.5, 0.5, n)
    lx, ly = u * L, bend * L * (0.25 - u * u) * 4
    ca, sa = np.cos(ang), np.sin(ang)
    return np.stack([c[0] + lx * ca - ly * sa, c[1] + lx * sa + ly * ca], 1)


strands = []
T_PIX = np.full((PH, PW), 1e9, np.float32)
for c in cells:
    st = c["step"]
    if st == 0:
        T_PIX[c["ys"], c["xs"]] = -100
        continue
    tx, ty = c["c"]
    sx = float(np.clip(tx + rng.uniform(-70, 70), 458, 622)); sy = 722 + rng.uniform(0, 6)
    dist = np.hypot(tx - sx, ty - sy)
    t0 = SNIPS[st - 1] + rng.uniform(1, 5); T = 5 + dist / 36 + rng.uniform(0, 2)     # down within ~14 frames: cause first, the reaction stays clear
    c["land"] = t0 + T
    T_PIX[c["ys"], c["xs"]] = t0 + T - 1
    b0 = rng.uniform(-0.3, 0.3)
    nh = 2 if c["px"] < 120 else 3
    hairs = [dict(off=rng.uniform(-5, 5, 2), da=rng.uniform(-0.26, 0.26), L=rng.uniform(16, 30), bend=b0 + rng.uniform(-0.12, 0.12), core=(i == 0)) for i in range(nh)]
    strands.append(dict(kind="cell", t0=t0, T=T, p0=(sx, sy), p1=(tx, ty), ang1=c["ang"], spin=rng.uniform(-2.6, 2.6),
                        sway=rng.uniform(5, 13), ph=rng.uniform(0, 1), hairs=hairs, step=st))
crng = np.random.default_rng(44)
CAPE_P = []
while len(CAPE_P) < 22:
    px, py = crng.uniform(190, 760), crng.uniform(1290, 1560)
    if all(np.hypot(px - a, py - b) > 38 for a, b in CAPE_P):
        CAPE_P.append((float(px), float(py)))
ci = 0
for si, s in enumerate(SNIPS):
    for _ in range([5, 5, 4, 4, 4][si]):
        tx, ty = CAPE_P[ci]; ci += 1
        sx = float(np.clip(tx + rng.uniform(-60, 60), 458, 622)); sy = 722 + rng.uniform(0, 6)
        t0 = s + rng.uniform(1, 7); T = 8 + np.hypot(tx - sx, ty - sy) / 26 + rng.uniform(0, 3)
        strands.append(dict(kind="cape", t0=t0, T=T, p0=(sx, sy), p1=(tx, ty), ang1=rng.uniform(-0.9, 0.9), spin=rng.uniform(-3, 3),
                            sway=rng.uniform(6, 14), ph=rng.uniform(0, 1), step=si + 1,
                            hairs=[dict(off=np.zeros(2), da=0.0, L=rng.uniform(18, 26), bend=rng.uniform(-0.3, 0.3)),
                                   dict(off=rng.uniform(-3, 3, 2), da=rng.uniform(-0.5, 0.5), L=rng.uniform(14, 20), bend=rng.uniform(-0.3, 0.3))]))

# ---- the LOOSE clipping map (plate space). lands None = on his face from frame 0. This map (minus the nose-tip tuft) is the
# map of every face after the opening (final/v5/faces5.py reads open/strandmap.json).
NOSE = (476.0, 1006.0)
# name: (centre, angle, length, bend, lands). Each one is a bold tapered clipping, like the cut hair lying on the cape.
MAP = {
    "cheek_l_a":   ((322.0, 1040.0), 0.55, 40.0, 0.22, None),
    "cheek_l_b":   ((346.0, 1066.0), 0.10, 34.0, -0.20, None),
    "cheek_out_l": ((296.0, 1068.0), 0.35, 50.0, 0.20, None),       # sticks out past the picture-left cheek outline
    "forehead_a":  ((548.0, 852.0), -0.35, 44.0, -0.20, None),
    "chin_a":      ((446.0, 1138.0), 0.50, 36.0, 0.22, None),
    "forehead_b":  ((582.0, 858.0), 0.30, 32.0, 0.22, 20),
    "cheek_l_c":   ((368.0, 1094.0), -0.55, 40.0, -0.22, 21),
    "lash":        ((596.0, 1006.0), 1.15, 48.0, 0.22, LASH_LAND),  # caught in the lower lashes of the brown eye
    "cheek_r_a":   ((604.0, 1052.0), 0.30, 38.0, 0.22, 54),
    "chin_b":      ((474.0, 1148.0), -0.25, 30.0, -0.22, 56),
    "cheek_out_r": ((652.0, 1084.0), -0.62, 52.0, -0.20, 79),       # sticks out past the picture-right cheek / jaw outline
    "cheek_r_b":   ((622.0, 1074.0), -0.20, 34.0, 0.20, 80),
    "nose_side":   ((516.0, 1016.0), 0.90, 30.0, 0.22, 82),
    "jaw_r":       ((586.0, 1128.0), -0.30, 38.0, 0.20, 99),
    "bridge":      ((474.0, 962.0), 0.42, 58.0, 0.16, BRIDGE_LAND), # across the nose bridge (snip 5, after the blow)
    "lip":         ((502.0, 1068.0), 0.95, 30.0, 0.20, 120),        # across the picture-right corner of the upper lip
    "forehead_d":  ((432.0, 856.0), -0.40, 34.0, 0.20, None),
    "cheek_r_c":   ((572.0, 1036.0), -0.70, 32.0, -0.20, 22),
    "forehead_c":  ((498.0, 854.0), 1.20, 30.0, 0.20, 55),
    "cheek_l_d":   ((392.0, 1034.0), 0.90, 30.0, 0.22, 57),
    "under_eye_l": ((350.0, 1012.0), 0.20, 30.0, -0.20, 83),
    "cheek_l_e":   ((334.0, 1106.0), -0.30, 34.0, 0.20, 81),
    "cheek_r_d":   ((634.0, 1042.0), 0.80, 30.0, 0.22, 101),
    "jaw_l":       ((374.0, 1128.0), 0.35, 36.0, -0.20, 100),
    "chin_c":      ((502.0, 1132.0), 0.60, 28.0, 0.20, 119),
    "nose_l":      ((444.0, 1000.0), -0.50, 26.0, 0.22, 118),
}
MAP = {k: (c, ang, L, bend * 0.5, land) for k, (c, ang, L, bend, land) in MAP.items()}   # gentle curve, as the bits on the cape (strong curves read as curls)
for name, (p1, ang, L, bend, land) in MAP.items():
    hairs = [dict(off=np.zeros(2), da=0.0, L=L, bend=bend, core=True)]
    if land is None:
        strands.append(dict(kind="loose", name=name, t0=-100.0, T=1.0, p0=p1, p1=p1, ang1=ang, spin=0.0, sway=0.0, ph=0.0, hairs=hairs, step=0, bold=True))
        continue
    snip = max(s for s in SNIPS if s < land - 5)
    t0 = snip + 1
    strands.append(dict(kind="loose", name=name, t0=float(t0), T=float(land - t0), p0=(float(np.clip(p1[0] + 30, 470, 610)), 726.0), p1=p1,
                        ang1=ang, spin=2.6, sway=11.0, ph=0.4, hairs=hairs, step=SNIPS.index(snip) + 1, bold=True))
trng = np.random.default_rng(7)
strands.append(dict(kind="tuft", t0=float(TUFT_T0), T=float(TUFT_LAND - TUFT_T0), p0=(536.0, 726.0), p1=NOSE, ang1=-0.42, spin=3.4, sway=14.0,
                    ph=0.15, step=1, bold=True,
                    hairs=[dict(off=np.array([trng.uniform(-6, 6), (i - 2) * 5.0]), da=(i - 2) * 0.16 + trng.uniform(-0.05, 0.05),
                                L=trng.uniform(50, 66), bend=0.16 + trng.uniform(-0.05, 0.05), core=True) for i in range(5)]))
_, (iy, ix) = ndi.distance_transform_edt(~hair, return_indices=True)
T_SOFT = T_PIX[iy, ix]


def strand_state(s, f):
    t = f - s["t0"]
    if t < 0:
        return None
    u = min(t / s["T"], 1.0)
    (ax, ay), (bx, by) = s["p0"], s["p1"]
    x = ax + (bx - ax) * u ** 0.9 + s["sway"] * np.sin(2 * np.pi * (1.3 * u + s["ph"])) * (1 - u)
    y = ay + (by - ay) * u ** 1.5
    ang = s["ang1"] + (1 - u) ** 1.3 * s["spin"]
    op = min(1.0, (t + 1) / 2)
    if s["kind"] == "tuft":
        if u >= 1.0 and f < TUFT_OFF:                 # on the nose: jiggles on the sniff, trembles as he winds up the blow
            j = (SCRUNCH <= f <= SCRUNCH + 10) or (BLOW - 3 <= f < TUFT_OFF)
            x, y = NOSE[0], NOSE[1] - (3.0 if j and (f % 2 == 0) else 0)
            ang = s["ang1"] + (0.07 if j and (f % 2) else 0)
        elif f >= TUFT_OFF:                           # blown up off the nose, flips, sails out to picture-right
            v = min((f - TUFT_OFF) / 20, 1.0)
            p0, p1, p2 = np.array(NOSE), np.array([560.0, 800.0]), np.array([760.0, 1250.0])
            e = 1 - (1 - v) ** 1.25
            x, y = (1 - e) ** 2 * p0 + 2 * e * (1 - e) * p1 + e * e * p2
            ang = s["ang1"] + 2 * np.pi * 0.85 * (1 - (1 - v) ** 2) + 0.4 * v
            op = float(np.clip((1.0 - v) * 4, 0, 1))
        return (x, y), ang, op
    if s["kind"] == "cell" and t > s["T"] - 1:
        op = max(0.0, 1 - (t - (s["T"] - 1)) / 3)
    if s["kind"] == "cape" and u >= 1.0:             # the cloth moves under them (shrug, struggle): they settle into the drawn bits
        op = max(0.0, 1 - (t - s["T"]) / 3)
    return (x, y), ang, op


def crescent(p, wmax):
    """a tapered clipping: polygon around centre line p (n, 2), widest in the middle, pointed ends"""
    d = np.gradient(p, axis=0); nrm = np.stack([-d[:, 1], d[:, 0]], 1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
    u = np.linspace(-1, 1, len(p)); hw = (wmax / 2) * np.clip(1 - u * u, 0, 1) ** 0.75
    return np.concatenate([p + nrm * hw[:, None], (p - nrm * hw[:, None])[::-1]])


W_BOLD = 4.4       # widest point of a clipping, plate px (about 7 px on the 1080 frame at the end of the push)


def draw_strands(img, f, M):
    dark = np.zeros((OH, OW), np.float32); rim = np.zeros((OH, OW), np.float32)
    sc = float(np.hypot(M[0, 0], M[1, 0]))
    for s in strands:
        st = strand_state(s, f)
        if st is None or st[2] <= 0:
            continue
        (x, y), ang, op = st
        m = np.zeros((OH, OW), np.uint8); r = np.zeros((OH, OW), np.uint8)
        for h in s["hairs"]:
            p = hair_pts((x + h["off"][0], y + h["off"][1]), ang + h["da"], h["L"], h["bend"])
            if s.get("bold"):                        # light rim on the lower-right side: a hair lying ON the skin
                q = crescent(p, W_BOLD) @ M[:, :2].T + M[:, 2]
                cv2.fillPoly(m, [(q * 16).astype(np.int32)], 255, cv2.LINE_AA, shift=4)
                cv2.fillPoly(r, [((q + np.array([1.2, 1.7]) * sc) * 16).astype(np.int32)], 255, cv2.LINE_AA, shift=4)
                continue
            q = (p @ M[:, :2].T + M[:, 2]) * 16
            cv2.polylines(m, [q.astype(np.int32)], False, 255, 2, cv2.LINE_AA, shift=4)
            if h.get("core") or s["kind"] == "cape":
                cv2.polylines(m, [q[1:-1].astype(np.int32)], False, 255, 3, cv2.LINE_AA, shift=4)
        dark = np.maximum(dark, m.astype(np.float32) / 255 * op)
        rim = np.maximum(rim, r.astype(np.float32) / 255 * op)
    if dark.max() <= 0:
        return img
    rim = cv2.GaussianBlur(rim, (0, 0), 0.9)[..., None] * 0.8
    img = img * (1 - rim) + RIM_C * rim
    dark = cv2.GaussianBlur(dark, (0, 0), 0.6)[..., None] * 0.97
    return img * (1 - dark) + STRAND_C * dark


# ---------------- scissors ----------------
SZ = np.zeros((PH, PW), np.uint8)
cv2.fillPoly(SZ, [np.array([(425, 690), (690, 625), (745, 520), (941, 470), (941, 860), (760, 860), (690, 800), (425, 775)], np.int32)], 1)
SC, SCM = {}, {}
for k in ("half", "open"):
    x = R(f"SC-{k}")
    d = x[560:600, 880:930].reshape(-1, 3).mean(0) - plate[560:600, 880:930].reshape(-1, 3).mean(0)
    SC[k] = x - d
    dd = (np.abs(SC[k] - plate).max(2) > 34) & (SZ > 0)
    dd = ndi.binary_opening(dd, iterations=1)
    dd = ndi.binary_fill_holes(ndi.binary_dilation(dd, iterations=4)) & (SZ > 0)
    SCM[k] = cv2.GaussianBlur(dd.astype(np.float32), (0, 0), 1.2)


def scissors_state(f):
    for s in SNIPS:
        t = f - s
        if -8 <= t <= -7 or -2 <= t <= -1:
            return "half"
        if -6 <= t <= -3:
            return "open"
    return "closed"


# ---------------- camera: push + whole-frame nudges ----------------
def cam_M(f):
    t = 1 - (1 - f / (N - 1)) ** 2.0
    cx, cy, z = (CAM0[i] + (CAM1[i] - CAM0[i]) * t for i in range(3))
    # nudges, in plate px about the head centre: (dx, dy, degrees)
    dx = dy = rot = 0.0
    prof = [0.55, 1.0, 0.86, 0.62, 0.4, 0.22, 0.09]
    for f0 in NUDGE:                                  # the barber's hand shoves the head down and to picture-left
        t = f - f0
        if 0 <= t < len(prof):
            dx += -9 * prof[t]; dy += 8 * prof[t]; rot += -1.1 * prof[t]
    jp = [1.0, 0.8, 0.45, 0.18, 0.05]
    t = f - JERK                                      # his own small head jerk away from the lash strand
    if 0 <= t < len(jp):
        dx += -7 * jp[t]; dy += -8 * jp[t]; rot += 0.9 * jp[t]
    sh = [1.0, 1.0, -1.0, -1.0, 0.7, 0.7, -0.5, -0.5, 0.25, 0.25]
    t = f - SHAKE                                     # his quick head shake at the tuft (two frames a side, dying out)
    if 0 <= t < len(sh):
        dx += 8 * sh[t]; rot += 0.8 * sh[t]
    sp = [0.5, 1.0, 0.8, 0.5, 0.25, 0.1]
    t = f - EXHALE                                    # the exhale: everything sinks a touch
    if 0 <= t < len(sp):
        dy += 5 * sp[t]
    w = PW / z; h = w * OH / OW
    s = OW / w
    hc = np.array([470.0, 900.0])
    th = np.deg2rad(rot); c, sn = np.cos(th), np.sin(th)
    Rm = np.array([[c, -sn], [sn, c]])
    A = s * Rm
    tvec = s * (hc + np.array([dx, dy]) - Rm @ hc) - s * np.array([cx - w / 2, cy - h / 2])
    return np.hstack([A, tvec[:, None]])


if __name__ == "__main__":
    out = H / ("frames5-test" if os.environ.get("FRAMES") else "frames5")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    ONLY = [int(x) for x in os.environ["FRAMES"].split(",")] if os.environ.get("FRAMES") else None
    for f in (ONLY or range(N)):
        img = base.copy()
        ck = cape_state(f)
        if ck:
            m = CBM[ck][..., None]
            img = img * (1 - m) + CB[ck] * m
        img = face(f, img)
        a = (HAIR_A * np.clip((f - T_SOFT) / 3, 0, 1))[..., None]
        img = img * (1 - a) + nf * a
        ss = scissors_state(f)
        if ss != "closed":
            m = SCM[ss][..., None]
            img = img * (1 - m) + SC[ss] * m
        M = cam_M(f)
        o = cv2.warpAffine(np.clip(img, 0, 255).astype(np.uint8), M, (OW, OH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        o = draw_strands(o.astype(np.float32), f, M)
        cv2.imwrite(str(out / f"f{f:04d}.png"), np.clip(o, 0, 255).astype(np.uint8))
    a = HAIR_A[..., None]
    cv2.imwrite(str(H / "final-face5.png"), np.clip(base * (1 - a) + nf * a, 0, 255).astype(np.uint8))
    T = dict(fps=FPS, frames=N, snips=SNIPS, ticks=[TUFT_LAND, LASH_LAND, BRIDGE_LAND], tuft_lands=TUFT_LAND, sniff=SCRUNCH + 1,
             cape_rustle=[f0 for f0, k in CAPE if k and k != "CS1"], blow=BLOW, tuft_off=TUFT_OFF, exhale=EXHALE - 1, nudges=NUDGE,
             reactions=dict(scrunch=SCRUNCH, head_shake=SHAKE, pout=POUT, squint=WINCE + 1, head_jerk=JERK, eyes_on_tuft=CROSS + 3, cape_struggle=69, shrug=24,
                            blow=BLOW, lips_pressed=BACK + 3, shoulders_drop=EXHALE, eyes_slide=SLIDE + 3))
    json.dump(T, open(H / "timing-open5.json", "w"), indent=1)
    json.dump(dict(note="loose strands, opening-plate space (S1-01a 941 px wide): centre, angle (rad), length, bend. Landmarks for the face transform.",
                   landmarks=dict(eye_amber=[365, 952], eye_brown=[585, 952], mouth=[475, 1085]),
                   width=W_BOLD, strands={k: dict(c=list(v[0]), ang=v[1], L=v[2], bend=v[3]) for k, v in MAP.items()}),
              open(H / "strandmap.json", "w"), indent=1)
    kept = int(hair.sum())
    json.dump(dict(dense_hatch_px=dense_px, kept_hatch_px=kept, kept_ratio=round(kept / dense_px, 3), loose_strands=len(MAP),
                   cells_by_step={s: sum(1 for c in cells if c["step"] == s) for s in range(6)}), open(H / "checks5.json", "w"), indent=1)
    print("frames", N, "=", round(N / FPS, 2), "s; hatch kept", kept, "of", dense_px)
