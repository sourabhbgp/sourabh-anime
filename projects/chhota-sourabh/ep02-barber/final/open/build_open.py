#!/usr/bin/env python3
"""Ep 02 final v2: the irritation opening as motion, on ONE locked plate (board/frames/S1-01a.png).

Layers, bottom to top, all in plate space: base (plate + clean neutral face) -> face features (eyes+brows, nose,
mouth: in-place edits of the one clean face, changed inside blinks or by dissolves) -> face hair (the N-full map,
revealed cell by cell when a falling strand lands) -> scissors hand (closed = plate, half, open; tight mattes).
Then the camera push, then the code-drawn falling strands in output space.
Reads open/reg/*.png (reg.py). Writes open/frames/f%04d.png, open/timing-open.json, open/checks.json.
Run: uv run --with opencv-python-headless --with numpy --with scipy python build_open.py
"""
import json, os, shutil, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi
from scipy.cluster.vq import kmeans2

H = Path(__file__).parent
FPS, OW, OH = 30, 1080, 1920
rng = np.random.default_rng(12)
# v4 (MORE-HAIR-BRIEF, HAIR=v4): the build-up ends at the denser master map (draw/N-dense.png = final/v4/draw/M-dense-c.png),
# more cells and falling locks per snip, snip 4 brings a big wave too, about 3x the hair on the cape. Writes frames4/ etc.
# v5 (V5-OPEN-BRIEF, HAIR=v5): v4 hair (same dense end map) + a readable gag: 6 snips speeding up, a featured tuft on the
# nose tip (cross-look, sniff, blow, it hops off), bigger LIGHT faces (scrunch, pout, wince, crosslook, blow). frames5/ etc.
V5 = os.environ.get("HAIR") == "v5"
V4 = os.environ.get("HAIR") in ("v4", "v5")     # the dense map and the v4 cascade, shared by v5
SUF = "5" if V5 else ("4" if V4 else "")

# ---------------- timeline (frames) ----------------
N = 176
SNIPS = [8, 42, 77, 112]            # the frame the blades close (snip sound)
R1A, R1B = 25, 42                   # two small blinks + nose twitch (first hairs: forehead, then cheek)
R2_MOUTH, R2_BLINK = 74, 81         # lips press (dissolve), one blink
R3 = 106                            # blink that opens into the slight squint (hair beside the eye) + nose twitch
PUFF = 141                          # tiny puff at the lip hair
SLIDE = 158                         # blink that opens with the eyes on the brush
CAM0, CAM1 = (470, 930, 1.10), (470, 940, 1.30)
if V5:
    SNIPS = [8, 36, 60, 80, 100, 132]   # gaps 28, 24, 20, 20, 32: the barber speeds up; snip 5 brings only the nose tuft
    SCRUNCH = 28                        # full blink + nose scrunch, held 6 frames (first hairs land ~22)
    POUT = 30                           # the pout grows out of the scrunch (8 frame dissolve, mouth + brows): bothered by 1.3 s
    TWITCH = 56                         # nose twitch at the second landing (cheek lock, 52), pout held
    WINCE = 94                          # 6 frame dissolve into the one-sided wince, hold, 6 back to the pout
    TUFT_T0, TUFT_LAND = 101, 116       # the featured lock drops slowly from the blades onto the nose tip
    CROSS = 117                         # blink that opens with the eyes on the tuft (cross-look full on 120)
    SNIFF = 126                         # nose wrinkle (sniff)
    BLOW = 140                          # mouth round on 140 (dissolve from 134), held to 147, back by 153
    TUFT_OFF = 142                      # the tuft hops off, flips, lands on the cape ~165
    CLUMP_LAND = 150                    # featured clump on the picture-right cheek (snip 6)
    BACK = 150                          # blink: eyes back to the front pout
    SLIDE = 161                         # blink that opens with the eyes on the brush (open 165), hold to 175

plate = cv2.imread(str(H / "../../board/frames/S1-01a.png")).astype(np.float32)
PH, PW = plate.shape[:2]
R = lambda k: cv2.imread(str(H / f"reg/{k}.png")).astype(np.float32)
nc = R("N-clean")
lum = lambda x: x @ np.array([0.114, 0.587, 0.299], np.float32)


def tone(k):
    """a drawing with its skin tone pulled onto the clean face's (edits drift a few levels)"""
    x = R(k)
    d = (x[1100:1140, 520:600] - nc[1100:1140, 520:600]).reshape(-1, 3).mean(0)
    return x - d


# ---------------- base ----------------
x0, y0, x1, y1 = json.load(open(H / "crops.json"))["face"]
fm = np.zeros((PH, PW), np.float32)
cv2.ellipse(fm, ((x0 + x1) // 2, (y0 + y1) // 2 + int(0.06 * (y1 - y0))), (int(0.40 * (x1 - x0)), int(0.42 * (y1 - y0))), 0, 0, 360, 1, -1)
fm = cv2.GaussianBlur(fm, (0, 0), 0.025 * (x1 - x0))
base = plate * (1 - fm[..., None]) + nc * fm[..., None]

# ---------------- face features ----------------
ZONES = dict(eyes=[(280, 822, 660, 912), (280, 912, 436, 1002), (506, 912, 660, 1002)], nose=[(440, 950, 506, 1046)], mouth=[(428, 1058, 522, 1112)])
FACES = dict(half="F-half", closed="F-blink2", squint="F-squint", puff="F-puff", side="F-side")
if V5:
    FACES = dict(half="F-half", closed="F-blink2", side="F-side", scrunch="F-scrunch", pout="F-pout", wince="F-wince",
                 cross="F-crosslook", blow="F-blow2")
F = {k: tone(v) for k, v in FACES.items()}
# closed eyes under the lowered brows of the squint / side faces: brows from that face above row 908 (clean skin
# on that row in all three drawings), the closed lids below. So brows never bounce up inside a blink.
ramp = np.clip((np.arange(PH, dtype=np.float32) - 906) / 4, 0, 1)[:, None, None]
if V5:
    for k in ("pout", "cross", "side"):
        F["closed_" + k] = F[k] * (1 - ramp) + F["closed"] * ramp
    USE = dict(eyes=["half", "closed", "side", "scrunch", "pout", "wince", "cross"], nose=["scrunch"], mouth=["pout", "wince", "blow"])
    # the scrunch wrinkles sit on the bridge; the cross-look irises reach the inner eye corners
    ZONES = dict(eyes=[(280, 822, 660, 912), (280, 912, 446, 1002), (498, 912, 660, 1002)], nose=[(446, 945, 498, 1048)],
                 mouth=[(428, 1058, 522, 1112)])
else:
    F["closed_sq"] = F["squint"] * (1 - ramp) + F["closed"] * ramp
    F["closed_side"] = F["side"] * (1 - ramp) + F["closed"] * ramp
    USE = dict(eyes=["half", "closed", "squint", "side"], nose=["closed"], mouth=["squint", "puff"])
MAT = {}
for z, rects in ZONES.items():
    zr = np.zeros((PH, PW), bool)
    for a, b, c, d in rects:
        zr[b:d, a:c] = True
    u = np.zeros((PH, PW), bool)
    for k in USE[z]:
        dd = np.abs(F[k] - nc).max(2) > 40
        u |= ndi.binary_opening(dd & zr, iterations=1)      # drops 1 px line jitter
    u = ndi.binary_dilation(u, iterations=5) & zr
    MAT[z] = cv2.GaussianBlur(u.astype(np.float32), (0, 0), 1.5)


def blink(w, f, f0, a, b):
    """eyes: state a -> closed -> state b, around f0 (closed on f0+1, f0+2)"""
    t = f - f0
    if t < 0 or t > 4:
        return False
    w.clear()
    cl = {"N": "closed", "squint": "closed_sq", "side": "closed_side"}
    if a == "N" and b == "N":
        w[["half", "closed", "closed", "half", "N"][t]] = 1.0
    elif a == "N":                       # half, closed, closed under the new brows, then the new eyes
        w[["half", "closed", cl[b], cl[b], b][t]] = 1.0
    else:
        w[[cl[a], cl[a], cl[b], b, b][t]] = 1.0
    return True


def face_weights(f):
    eyes = {"N": 1.0} if f < R3 else ({"squint": 1.0} if f < SLIDE else {"side": 1.0})
    for f0, a, b in [(R1A, "N", "N"), (R1B, "N", "N"), (R2_BLINK, "N", "N"), (R3, "N", "squint"), (SLIDE, "squint", "side")]:
        if blink(eyes, f, f0, a, b):
            break
    nose = 0.0
    for f0 in (R1A, R1B, R3):          # nose twitch rides the closed frames, eased out
        t = f - f0
        nose = max(nose, {0: 0.5, 1: 1, 2: 1, 3: 1, 4: 0.6, 5: 0.25}.get(t, 0))
    press = float(np.clip((f - R2_MOUTH) / 8, 0, 1))                       # 8 frame dissolve to pressed lips
    puff = float(np.clip((f - PUFF) / 4, 0, 1) * np.clip((PUFF + 16 - f) / 6, 0, 1))
    mouth = {"N": (1 - press), "squint": press * (1 - puff), "puff": press * puff}
    return eyes, {"N": 1 - nose, "closed": nose}, mouth


def ease(f, a, b):
    """0 before a, 1 after b, smooth in between (dissolves)"""
    t = float(np.clip((f - a) / max(b - a, 1e-6), 0, 1))
    return t * t * (3 - 2 * t)


def face_weights_v5(f):
    # eyes: base state, dissolves between open states, blinks for the gaze changes
    if f < SCRUNCH:
        eyes = {"N": 1.0}
    elif f < WINCE:
        eyes = {"pout": 1.0}
    elif f < CROSS:      # into and out of the wince inside a blink (a dissolve ghosted a double eye)
        t = f - WINCE
        eyes = {"closed_pout" if t in (0, 1, 11) else ("wince" if 2 <= t <= 10 else "pout"): 1.0}
    elif f < BACK:
        eyes = {"cross": 1.0}
    elif f < SLIDE:
        eyes = {"pout": 1.0}
    else:
        eyes = {"side": 1.0}
    t = f - SCRUNCH
    if -1 <= t <= 7:                     # one full blink, the closed lids held 6 frames with the scrunch
        eyes = {["half", "scrunch", "scrunch", "scrunch", "scrunch", "scrunch", "scrunch", "closed_pout", "pout"][t + 1]: 1.0}
    cl = lambda k: "closed" if k == "N" else "closed_" + k
    for f0, a, b in [(CROSS, "pout", "cross"), (BACK, "cross", "pout"), (SLIDE, "pout", "side")]:
        t = f - f0
        if 0 <= t <= 4:
            eyes = {[cl(a), cl(a), cl(b), b, b][t]: 1.0} if t < 3 else {b: 1.0}
            break
    nose = 0.0
    for f0, n in ((SCRUNCH, 6), (TWITCH, 4), (SNIFF, 5)):
        t = f - f0
        nose = max(nose, 0.5 if t == -1 else (1.0 if 0 <= t < n else {n: 0.6, n + 1: 0.25}.get(t, 0.0)))
    p = ease(f, POUT, POUT + 8)
    w = ease(f, WINCE, WINCE + 6) * (1 - ease(f, WINCE + 10, WINCE + 16))
    b = ease(f, BLOW - 6, BLOW) * (1 - ease(f, BLOW + 7, BLOW + 13))
    mouth = {"N": 1 - p, "pout": p * (1 - w) * (1 - b), "wince": p * w, "blow": p * b}
    return eyes, {"N": 1 - nose, "scrunch": nose}, mouth


def face(f):
    out = base.copy()
    for z, w in zip(("eyes", "nose", "mouth"), (face_weights_v5 if V5 else face_weights)(f)):
        if w.get("N", 0) >= 0.999:
            continue
        mix = sum(wt * (nc if k == "N" else F[k]) for k, wt in w.items() if wt > 0)
        m = (MAT[z] * fm)[..., None]
        out = out * (1 - m) + mix * m
    return out


# ---------------- hair map: clusters -> landing cells ----------------
nf = tone("N-dense" if V4 else "N-full")
skin_c = np.median(nc[1000:1060, 430:520].reshape(-1, 3), 0)
skin_core = ndi.binary_erosion(np.abs(nc - skin_c).sum(2) < 40, iterations=2)
if V4:   # skin only (eye pieces would sit over the moving irises in the glances), never on the upper lip
    hair = ((lum(nc) - lum(nf)) > 22) & skin_core & (fm > 0.9)
    hair[1040:1075, 420:530] = False
else:
    hair = ((lum(nc) - lum(nf)) > 22) & skin_core & (fm > 0.9)
lab, nl = ndi.label(ndi.binary_dilation(hair, iterations=5))
for i in range(1, nl + 1):
    if (hair & (lab == i)).sum() < 6:
        hair[lab == i] = False
lab = lab * hair
HAIR_A = cv2.GaussianBlur(ndi.binary_dilation(hair, iterations=2).astype(np.float32), (0, 0), 1.0)
HAIR_C = np.median(nf[hair], 0)
STRAND_C = np.array([34.0, 30.0, 36.0], np.float32)      # near black, the colour of his cut hair (BGR)

cells = []                                    # dict(pix (ys, xs), c, ang, px, cluster centre)
for i in range(1, nl + 1):
    ys, xs = np.nonzero(lab == i)
    if len(xs) == 0:
        continue
    k = max(1, int(round(len(xs) / 260)))
    pts = np.stack([xs, ys], 1).astype(np.float64)
    if k > 1:
        _, lb = kmeans2(pts, k, minit="++", seed=5)
    else:
        lb = np.zeros(len(xs), int)
    for j in range(k):
        p = pts[lb == j]
        if len(p) < 4:
            continue
        c = p.mean(0)
        ev, evec = np.linalg.eigh(np.cov((p - c).T))
        ang = float(np.arctan2(evec[1, -1], evec[0, -1]))
        cells.append(dict(ys=ys[lb == j], xs=xs[lb == j], c=c, ang=ang, px=len(p), cc=(xs.mean(), ys.mean()), cpx=len(xs)))


def step_of(c):
    """which snip brings this cell (0 = already there at frame 0). Few > more > beside the eye."""
    x, y = c["c"]; cx, cy = c["cc"]
    if c["cpx"] < 150:                                    # single stray strands
        if cy > 1010 and (cx > 600 or cx < 360) and cy > 1015 and not (360 <= cx <= 370):
            return 0                                      # two lone strands low on the cheeks from the start
        if 440 < cx < 480 and cy < 1000:
            return 3                                      # the two on the nose bridge, between the eyes
        return 1 if cx < 400 else 2
    if cy < 850:                                          # forehead cluster under the fringe
        return 1 if x > 585 else (2 if x < 548 else 3)
    if cx < 420 and cy < 1090:                            # big cheek clump: outer half first
        return 1 if x < 340 else 2
    if cy > 1100:                                         # chin
        return 2
    return 3                                              # the bunch beside the nose, under the eye


def region_v4(c):
    x, y = c["c"]
    if c["cpx"] < 150:
        return "stray"
    if y < 880:
        return "forehead_r" if x > 470 else "forehead_l"
    if y < 1005 and 280 <= x <= 660 and not (420 < x < 530 and y > 975):
        return "eyes"
    if 420 < x < 560 and 975 <= y < 1065:
        return "nose_r" if x >= 476 else "nose_l"
    if x < 420 and y < 1110:
        return "cheek_l"
    if x > 540 and y < 1110:
        return "cheek_r"
    if y >= 1100:
        return "chin"
    return "between"


V4_STEPS = dict(forehead_r=[1, 2, 3, 4], forehead_l=[2, 4], eyes=[3], nose_r=[2, 3], nose_l=[4], cheek_l=[1, 2, 4],
                cheek_r=[2, 4], chin=[2, 4], between=[1, 2, 3, 4], stray=[1, 2, 3, 4])


def assign_steps_v4(cells):
    """each clump grows over the snips: inside a region, cells nearest its centre come first (few > more > pile)"""
    srng = np.random.default_rng(31)
    groups = {}
    for c in cells:
        groups.setdefault(region_v4(c), []).append(c)
    for g, cs in groups.items():
        steps = V4_STEPS[g]
        if g == "stray":
            low = [c for c in cs if c["c"][1] > 1015 and (c["c"][0] > 600 or c["c"][0] < 360)][:2]
            for c in cs:
                c["step"] = 0 if any(c is l for l in low) else int(srng.choice(steps))
            continue
        cen = np.mean([c["c"] for c in cs], 0)
        cs.sort(key=lambda c: np.hypot(*(c["c"] - cen)))
        for i, c in enumerate(cs):
            c["step"] = steps[min(len(steps) - 1, int(i * len(steps) / len(cs)))]
    return groups


V5_STEPS = dict(forehead_r=[1, 2, 3, 6], forehead_l=[2, 4, 6], eyes=[4], nose_r=[6], nose_l=[6], cheek_l=[1, 2, 3, 6],
                cheek_r=[2, 3, 4, 6], chin=[3, 6], between=[1, 2, 4, 6], stray=[1, 2, 3, 4, 6])   # snip 5 = the nose tuft only


def assign_steps_v5(cells):
    srng = np.random.default_rng(31)
    groups = {}
    for c in cells:
        groups.setdefault(region_v4(c), []).append(c)
    for g, cs in groups.items():
        steps = V5_STEPS[g]
        if g == "stray":
            low = [c for c in cs if c["c"][1] > 1015 and (c["c"][0] > 600 or c["c"][0] < 360)][:2]
            for c in cs:
                c["step"] = 0 if any(c is l for l in low) else int(srng.choice(steps))
            continue
        cen = np.mean([c["c"] for c in cs], 0)
        cs.sort(key=lambda c: np.hypot(*(c["c"] - cen)))
        for i, c in enumerate(cs):
            c["step"] = steps[min(len(steps) - 1, int(i * len(steps) / len(cs)))]
    # featured landings (bold locks, one tick each): the first forehead lock, the first cheek lock of snip 2, the lock
    # under the brown eye (snip 4, the wince), the picture-right cheek clump (snip 6)
    def pick(st, x, y):
        cs = [c for c in cells if c["step"] == st and c["cpx"] >= 150]
        return min(cs, key=lambda c: np.hypot(c["c"][0] - x, c["c"][1] - y)) if cs else None
    FEAT = {}
    for name, st, (x, y), land in (("first", 1, (560, 840), 22), ("cheek_l", 2, (330, 1030), 52),
                                   ("eye", 4, (540, 990), 93), ("clump", 6, (600, 1050), CLUMP_LAND)):
        c = pick(st, x, y)
        if c is not None:
            c["feat"] = name; c["feat_land"] = land; FEAT[name] = c
    return groups, FEAT


def hair_pts(c, ang, L, bend, n=9):
    u = np.linspace(-0.5, 0.5, n)
    lx, ly = u * L, bend * L * (0.25 - u * u) * 4
    ca, sa = np.cos(ang), np.sin(ang)
    return np.stack([c[0] + lx * ca - ly * sa, c[1] + lx * sa + ly * ca], 1)


strands = []                                  # falling bits
T_PIX = np.full((PH, PW), 1e9, np.float32)    # the frame each hair pixel starts to show
if V5:
    GROUPS, FEAT = assign_steps_v5(cells)
elif V4:
    GROUPS = assign_steps_v4(cells)
for c in cells:
    st = c["step"] if V4 else step_of(c)
    c["step"] = st
    if st == 0:
        T_PIX[c["ys"], c["xs"]] = -100
        continue
    tx, ty = c["c"]
    sx = float(np.clip(tx + rng.uniform(-70, 70), 458, 622)); sy = 722 + rng.uniform(0, 6)
    dist = np.hypot(tx - sx, ty - sy)
    t0 = SNIPS[st - 1] + rng.uniform(1, 10 if V4 else 6)      # v4: a cascade, the locks keep coming after each snip
    T = 9 + dist / 21 + rng.uniform(0, 3)
    if V5:   # faster snips need quicker falls; featured locks land on their frame, the rest after them
        t0 = SNIPS[st - 1] + rng.uniform(3, 12); T = 7 + dist / 28 + rng.uniform(0, 2)
        if "feat" in c:
            t0 = SNIPS[st - 1] + 1; T = c["feat_land"] - t0
        elif st == 1 and t0 + T < 23:
            t0 = 23 - T + rng.uniform(0, 3)
    land = t0 + T
    c["land"] = land
    T_PIX[c["ys"], c["xs"]] = land - 1
    nh = 2 if c["px"] < 120 else (3 if c["px"] < 260 else 5)       # a small tuft, so it reads on a phone
    nh = min(nh, 4)
    if "feat" in c:
        nh = 5
    b0 = rng.uniform(-0.3, 0.3)          # one small lock: hairs lying mostly one way (the drawn clippings' look), never crossed
    hairs = [dict(off=rng.uniform(-5, 5, 2), da=rng.uniform(-0.26, 0.26), L=rng.uniform(16, 32), bend=b0 + rng.uniform(-0.12, 0.12), core=(i == 0)) for i in range(nh)]
    strands.append(dict(kind="cell", t0=t0, T=T, p0=(sx, sy), p1=(tx, ty), ang1=c["ang"], spin=rng.uniform(-2.6, 2.6),
                        sway=rng.uniform(5, 13), ph=rng.uniform(0, 1), hairs=hairs, step=st, bold="feat" in c))
# strands that miss the face and stay on the cape (2 or 3 per snip)
CAPE = [(330, 1335), (612, 1300), (455, 1392), (268, 1420), (560, 1452), (690, 1380), (392, 1298), (520, 1340), (640, 1440), (300, 1330), (478, 1470)]
if V4:   # about 3x the hair on the cape shoulders: 34 locks spread over the cape, 8 or 9 per snip
    crng = np.random.default_rng(44)
    CAPE = []
    while len(CAPE) < 34:
        px, py = crng.uniform(190, 760), crng.uniform(1290, 1560)
        if all(np.hypot(px - a, py - b) > 38 for a, b in CAPE):
            CAPE.append((float(px), float(py)))
ci = 0
for si, s in enumerate(SNIPS):
    for _ in range(([6, 6, 6, 6, 2, 8] if V5 else ([8, 9, 8, 9] if V4 else [3, 3, 3, 2]))[si]):
        tx, ty = CAPE[ci]; ci += 1
        sx = float(np.clip(tx + rng.uniform(-60, 60), 458, 622)); sy = 722 + rng.uniform(0, 6)
        t0 = s + rng.uniform(1, 7); T = 9 + np.hypot(tx - sx, ty - sy) / 21 + rng.uniform(0, 3)
        strands.append(dict(kind="cape", t0=t0, T=T, p0=(sx, sy), p1=(tx, ty), ang1=rng.uniform(-0.9, 0.9), spin=rng.uniform(-3, 3),
                            sway=rng.uniform(6, 14), ph=rng.uniform(0, 1), step=si + 1,
                            hairs=[dict(off=np.zeros(2), da=0.0, L=rng.uniform(18, 26), bend=rng.uniform(-0.3, 0.3)),
                                   dict(off=rng.uniform(-3, 3, 2), da=rng.uniform(-0.5, 0.5), L=rng.uniform(14, 20), bend=rng.uniform(-0.3, 0.3))]))
# the one that lands on his upper lip (snip 4), then is blown off by the puff and settles on the cape
LIP = (486.0, 1063.0)
lip_t0 = SNIPS[3] + 2; lip_T = 21.0
LIP_OFF = PUFF + 5
if not V5:
    strands.append(dict(kind="lip", t0=lip_t0, T=lip_T, p0=(520.0, 724.0), p1=LIP, ang1=0.62, spin=2.2, sway=9.0, ph=0.3, step=4, thin=True,
                        hairs=[dict(off=np.zeros(2), da=0.0, L=40.0, bend=0.10)]))
else:
    # THE GAG: one bold lock (5 hairs) drops slowly from the blades onto the tip of his nose, sits there through the
    # cross-look and the sniff, then the blow sends it up, it flips and falls onto the cape
    NOSE = (476.0, 1008.0)      # across the nose tip, above the nostrils (the nose bunches only land after the gag)
    trng = np.random.default_rng(7)
    strands.append(dict(kind="tuft", t0=TUFT_T0, T=TUFT_LAND - TUFT_T0, p0=(536.0, 726.0), p1=NOSE, ang1=-0.42, spin=3.4, sway=16.0,
                        ph=0.15, step=5, bold=True,
                        hairs=[dict(off=np.array([trng.uniform(-6, 6), (i - 2) * 4.2]), da=(i - 2) * 0.13 + trng.uniform(-0.05, 0.05),
                                    L=trng.uniform(58, 70), bend=0.10 + trng.uniform(-0.05, 0.05), core=(i in (1, 2, 3))) for i in range(5)]))
# every pixel of the soft hair alpha takes the time of its nearest hair pixel
_, (iy, ix) = ndi.distance_transform_edt(~hair, return_indices=True)
T_SOFT = T_PIX[iy, ix]


def strand_state(s, f):
    """centre, angle, opacity of a bit at frame f (None = not visible)"""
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
        if u >= 1.0 and f < TUFT_OFF:                 # on the nose: a small jiggle on the sniff
            j = SNIFF - 1 <= f <= SNIFF + 4
            x, y = NOSE[0], NOSE[1] - (2.5 if j and (f - SNIFF) % 2 == 0 else 0)
            ang = s["ang1"] + (0.06 if j and (f - SNIFF) % 2 else 0)
        elif f >= TUFT_OFF:                           # blown up off the nose, flips, falls onto the cape
            v = min((f - TUFT_OFF) / 23, 1.0)
            p0, p1, p2 = np.array(NOSE), np.array([530.0, 760.0]), np.array([600.0, 1356.0])   # up past the brows first
            e = 1 - (1 - v) ** 1.25
            x, y = (1 - e) ** 2 * p0 + 2 * e * (1 - e) * p1 + e * e * p2
            ang = s["ang1"] + 2 * np.pi * 0.85 * (1 - (1 - v) ** 2) + 0.4 * v
        return (x, y), ang, op
    if s["kind"] == "cell" and t > s["T"] - 1:      # the drawn cell fades in under it over 3 frames
        op = max(0.0, 1 - (t - (s["T"] - 1)) / 3)
    if s["kind"] == "lip" and f >= LIP_OFF:          # blown off the lip: up and out, then down onto the cape
        v = min((f - LIP_OFF) / 24, 1.0)
        p0, p1, p2 = np.array(LIP), np.array([548.0, 1010.0]), np.array([584.0, 1338.0])
        e = v ** 0.8
        x, y = (1 - e) ** 2 * p0 + 2 * e * (1 - e) * p1 + e * e * p2
        ang = s["ang1"] + 5.0 * np.sin(np.pi * 0.5 * v) + 0.9 * v
    return (x, y), ang, op


def draw_strands(img, f, M):
    """falling bits, drawn in output space so they stay crisp under the push"""
    sc = M[0, 0]
    lay = np.zeros((OH, OW), np.float32)
    for s in strands:
        st = strand_state(s, f)
        if st is None or st[2] <= 0:
            continue
        (x, y), ang, op = st
        m = np.zeros((OH, OW), np.uint8)
        for h in s["hairs"]:
            p = hair_pts((x + h["off"][0], y + h["off"][1]), ang + h["da"], h["L"], h["bend"])
            q = (p * sc + M[:, 2]) * 16
            bd = 1 if s.get("bold") else 0                  # featured locks: a weight heavier, easy to follow
            cv2.polylines(m, [q.astype(np.int32)], False, 255, 2 + bd, cv2.LINE_AA, shift=4)
            if h.get("core") or s["kind"] == "cape":
                cv2.polylines(m, [q[1:-1].astype(np.int32)], False, 255, 3 + bd, cv2.LINE_AA, shift=4)   # thicker middle, fine ends
        lay = np.maximum(lay, m.astype(np.float32) / 255 * op)
    if lay.max() <= 0:
        return img
    lay = cv2.GaussianBlur(lay, (0, 0), 0.6)[..., None] * 0.94
    return img * (1 - lay) + STRAND_C * lay


# ---------------- scissors ----------------
SZ = np.zeros((PH, PW), np.uint8)
cv2.fillPoly(SZ, [np.array([(425, 690), (690, 625), (745, 520), (941, 470), (941, 860), (760, 860), (690, 800), (425, 775)], np.int32)], 1)
SC, SCM = {}, {}
for k in ("half", "open"):
    x = R(f"SC-{k}")
    d = x[560:600, 880:930].reshape(-1, 3).mean(0) - plate[560:600, 880:930].reshape(-1, 3).mean(0)   # skin of the hand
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


# ---------------- render ----------------
def cam_M(f):
    a = f / (N - 1)
    cx, cy, z = (CAM0[i] + (CAM1[i] - CAM0[i]) * a for i in range(3))
    w = PW / z; h = w * OH / OW
    if h > PH:
        h = PH; w = h * OW / OH
    bx = min(max(cx - w / 2, 0), PW - w); by = min(max(cy - h / 2, 0), PH - h)
    s = OW / w
    return np.array([[s, 0, -bx * s], [0, s, -by * s]], np.float64)


if __name__ == "__main__":
    out = H / ("frames" + SUF)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    still = MAT["eyes"] + MAT["nose"] + MAT["mouth"] + HAIR_A + SCM["open"] + SCM["half"]
    outside = still < 1e-4
    worst = 0.0
    for f in range(N):
        img = face(f)
        a = (HAIR_A * np.clip((f - T_SOFT) / 3, 0, 1))[..., None]
        if f == N - 1:
            final_alpha_diff = float(np.abs(a[..., 0] - HAIR_A).max())
        img = img * (1 - a) + nf * a
        ss = scissors_state(f)
        if ss != "closed":
            m = SCM[ss][..., None]
            img = img * (1 - m) + SC[ss] * m
        worst = max(worst, float(np.abs(img - base)[outside].max()))
        M = cam_M(f)
        o = cv2.warpAffine(np.clip(img, 0, 255).astype(np.uint8), M, (OW, OH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        o = draw_strands(o.astype(np.float32), f, M)
        cv2.imwrite(str(out / f"f{f:04d}.png"), np.clip(o, 0, 255).astype(np.uint8))
    # the final face hair = the full N-full map
    a = HAIR_A[..., None]; full = (base * (1 - a) + nf * a)
    lands = sorted((round(float(s["t0"] + s["T"]), 1), s["kind"], s["step"]) for s in strands)
    steps = {st: int(sum(c["px"] for c in cells if c["step"] <= st)) for st in range(0, 7 if V5 else 5)}
    ticks = []
    for st in range(1, len(SNIPS) + 1):                     # a soft tick for the first, a middle and the last landing of a snip
        ls = [l[0] for l in lands if l[2] == st and l[1] != "cape"]
        ticks += sorted(set([ls[0], ls[len(ls) // 2], ls[-1]])) if ls else []
    if V4:   # the lip hair landing keeps its tick (it causes the puff); no tick on top of the puff
        ticks = sorted(set([t for t in ticks if not (PUFF - 3 <= t <= PUFF + 6)] + [lip_t0 + lip_T]))
    T = dict(fps=FPS, frames=N, snips=SNIPS, ticks=[int(round(t)) for t in ticks], puff=PUFF + 1,
             reactions=dict(blink_twitch=[R1A, R1B], lips_press=R2_MOUTH, blink=R2_BLINK, squint=R3, puff=PUFF, eyes_slide=SLIDE),
             lip_lands=int(round(lip_t0 + lip_T)), lip_blown_off=LIP_OFF, hair_px_after_step=steps, hair_px_total=int(hair.sum()),
             landings=lands)
    if V5:   # the cue contract (V5-PLAN.md): exactly these keys
        feat = sorted(int(round(c["land"])) for c in cells if "feat" in c)
        T = dict(fps=FPS, frames=N, snips=SNIPS, ticks=sorted(feat + [TUFT_LAND]), tuft_lands=TUFT_LAND, sniff=SNIFF, blow=BLOW,
                 tuft_off=TUFT_OFF,
                 reactions=dict(scrunch=SCRUNCH, pout=POUT, nose_twitch=TWITCH, wince=WINCE, crosslook=CROSS + 3, sniff=SNIFF, blow=BLOW,
                                clump_blink=BACK, eyes_slide=SLIDE))
    json.dump(T, open(H / f"timing-open{SUF}.json", "w"), indent=1)
    chk = dict(max_diff_outside_mattes=round(worst, 3), note="per channel, 0-255, plate space, before the camera")
    if V5:
        chk.update(final_hair_alpha_max_diff_vs_dense=round(final_alpha_diff, 5), final_hair_px=int(hair.sum()),
                   v4_hair_px=json.load(open(H / "timing-open4.json"))["hair_px_total"],
                   last_face_landing=max(l[0] for l in lands if l[1] == "cell"), hair_px_after_snip=steps,
                   featured={c["feat"]: round(float(c["land"]), 1) for c in cells if "feat" in c})
    json.dump(chk, open(H / f"checks{SUF}.json", "w"), indent=1)
    cv2.imwrite(str(H / f"final-face{SUF}.png"), np.clip(full, 0, 255).astype(np.uint8))
    print("frames", N, "=", round(N / FPS, 2), "s; max diff outside mattes", round(worst, 3))
    print("hair px after step", steps, "of", int(hair.sum()))
    print("cells", len(cells), "by step", {s: sum(1 for c in cells if c["step"] == s) for s in range(5)})
    print("landings", lands)
