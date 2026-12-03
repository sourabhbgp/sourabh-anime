#!/usr/bin/env python3
"""Ep 02 final v6 opening (V6-BRIEF points 2 to 5). Frame numbers: final/v6/timeline.py.

Clean face at frame 0. Three landings we see (a clump falls from the blades each time): forehead, the brown eye's lashes
and cheek, the tuft on the nose tip (it lands inside the nose close-up). Three itch beats, each with a freeze:
a  nose twitch, frozen with his eyes up at his own forehead
b  the big "> <" scrunch + head jerk; the barber's palm presses the head back (2 frames down, 2 back), his eyes flick up
   to the hand; then his hand pushes up under the cape and stops at the collar, held
   -> insert: the nose close-up, the tuft lands and trembles with his breath
c  cross-eyed at the tuft, held; "pff": the tuft hops up, flips and lands back on the same spot
   -> insert: the barber's stern face above him, eyes on the scissor tips, one snip
d  give-up: shoulders drop, lids half down, mouth corners down, held still 1 s; then the eyes slide to the brush

One locked plate (board/frames/S1-01a.png); head locked, only eyes / nose / mouth zones change; cape states are drawn
in-place edits; hair is final/v6/hair.py (map final/v6/hairmap.json). Whole-frame nudges only, never a part warp.
Run from final/v6/open:  uv run --with opencv-python-headless --with numpy --with scipy python build_open_v6.py
FRAMES=0,40,120 renders only those frames into frames-test/.
"""
import json, os, shutil, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi

H = Path(__file__).resolve().parent
O5 = H / "../../open"
sys.path.insert(0, str(H / ".."))
import hair
import timeline as T

FPS, OW, OH = 30, 1080, 1920
N = T.N_OPEN
rng = np.random.default_rng(12)
HM = hair.load()
NOSE = np.array(HM["nose"])

plate = cv2.imread(str(H / "../../../board/frames/S1-01a.png")).astype(np.float32)
PH, PW = plate.shape[:2]


def R(k):
    p = H / f"reg/{k}.png"
    return cv2.imread(str(p if p.exists() else O5 / f"reg/{k}.png")).astype(np.float32)


nc = R("N-clean")


def tone(k):
    x = R(k)
    d = (x[1100:1140, 520:600] - nc[1100:1140, 520:600]).reshape(-1, 3).mean(0)
    return x - d


def ease(f, a, b):
    t = float(np.clip((f - a) / max(b - a, 1e-6), 0, 1))
    return t * t * (3 - 2 * t)


# ---------------- base: the plate with the clean face ----------------
x0, y0, x1, y1 = json.load(open(O5 / "crops.json"))["face"]
fm = np.zeros((PH, PW), np.float32)
cv2.ellipse(fm, ((x0 + x1) // 2, (y0 + y1) // 2 + int(0.06 * (y1 - y0))), (int(0.40 * (x1 - x0)), int(0.42 * (y1 - y0))), 0, 0, 360, 1, -1)
fm = cv2.GaussianBlur(fm, (0, 0), 0.025 * (x1 - x0))
base = plate * (1 - fm[..., None]) + nc * fm[..., None]
skin_c = np.median(nc[1000:1060, 430:520].reshape(-1, 3), 0)
skin = np.abs(nc - skin_c).sum(2) < 40

# ---------------- cape states ----------------
CAPE = [(T.SCRUNCH, "CS1"), (T.UP2, None), (T.HAND1, "CB-h1"), (T.HAND2, "CB-h2"), (T.HAND_HOLD_END, "CB-h1"), (T.ECU0, None), (T.LAND4 + 1, "CS1"), (T.BARB0, None), (T.GIVEUP + 1, "CB-drop")]
CB, CBM = {}, {}
zone = np.zeros((PH, PW), bool); zone[1040:, :] = True
face_skin = ndi.binary_dilation(skin & (fm > 0.5), iterations=4)
for k in ("CS1", "CB-h1", "CB-h2", "CB-drop"):
    x = R(k)
    d = (x[1500:1560, 380:520] - plate[1500:1560, 380:520]).reshape(-1, 3).mean(0)
    CB[k] = x - d
    fs = face_skin if k != "CB-drop" else ndi.binary_erosion(face_skin, iterations=2) & (np.arange(PH)[:, None] < 1150)   # the slump shows more neck under the chin
    dd = (np.abs(CB[k] - base).max(2) > 26) & zone & ~fs
    dd = ndi.binary_opening(dd, iterations=1)
    dd = ndi.binary_dilation(dd, iterations=9)
    dd = ndi.binary_fill_holes(dd) & zone & ~fs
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
             cross="F-crosslook", blow="F-blow2", up="F-up", giveup="F-giveup")
F = {k: tone(v) for k, v in FACES.items()}
ramp = np.clip((np.arange(PH, dtype=np.float32) - 906) / 4, 0, 1)[:, None, None]
for k in ("cross", "side", "giveup"):
    F["closed_" + k] = F[k] * (1 - ramp) + F["closed"] * ramp          # that look's brows over closed lids
USE = dict(eyes=["half", "closed", "side", "scrunch", "wince", "cross", "up", "giveup"], nose=["scrunch"], mouth=["scrunch", "pout", "wince", "blow", "giveup"])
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


def face_state(f):
    """(eyes, nose scrunch weight, mouth) for a main-shot frame"""
    if f < T.TWITCH: e = "N"
    elif f < T.UP1: e = "half"
    elif f < T.UP1_END: e = "up"
    elif f < T.UP1_END + 2: e = "closed"
    elif f < T.LAND2: e = "N"
    elif f < T.SCRUNCH: e = "half"
    elif f < T.SCRUNCH_END: e = "scrunch"
    elif f < T.UP2_END: e = "up"
    elif f < T.ECU0: e = "wince"
    elif f < T.HOP + 2: e = "cross"
    elif f < T.LAND4 - 2: e = "up"                     # his eyes follow the tuft up
    elif f < T.LAND4: e = "cross"
    elif f < T.LAND4 + 1: e = "cross"
    elif f < T.BARB0: e = "scrunch"                    # it is back: the hard frustrated scrunch (the peak, before the barber's calm face)
    elif f < T.SLIDE: e = "giveup"
    elif f < T.SLIDE + 2: e = "closed_giveup"
    elif f < T.SLIDE + 3: e = "closed_side"
    else: e = "side"
    nose = 0.0
    for a, b in ((T.TWITCH, T.UP1), (T.SCRUNCH, T.SCRUNCH_END), (T.LAND4 + 1, T.BARB0)):
        nose = max(nose, 1.0 if a <= f < b else (0.5 if f in (a - 1, b) else 0.0))
    if f < T.SCRUNCH: m = "N"
    elif f < T.SCRUNCH_END: m = "scrunch"
    elif f < T.UP2_END: m = "pout"
    elif f < T.ECU0: m = "wince"
    elif f < T.BLOW: m = "pout"
    elif f < T.BLOW + 8: m = "blow"
    elif f < T.LAND4 + 1: m = "pout"
    elif f < T.BARB0: m = "scrunch"
    else: m = "giveup"
    return e, nose, m


def face(f, img):
    e, nose, m = face_state(f)
    for z, k, w in (("eyes", e, 1.0), ("nose", "scrunch", nose), ("mouth", m, 1.0)):
        if k == "N" or w <= 0:
            continue
        mm = (MAT[z] * fm * w)[..., None]
        img = img * (1 - mm) + F[k] * mm
    return img


# ---------------- scissors (main shot) ----------------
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
MAIN_SNIPS = [T.SNIP1, T.SNIP2, T.SNIP3, T.SNIP4]


def scissors_state(f):
    for s in MAIN_SNIPS:
        t = f - s
        if -8 <= t <= -7 or -2 <= t <= -1:
            return "half"
        if -6 <= t <= -3:
            return "open"
    return "closed"


# ---------------- inserts ----------------
REG6 = json.load(open(H / "reg6.json"))
ECU = cv2.imread(str(H / "draw/INS-nose.png")).astype(np.float32)
A_ECU = np.array(REG6["INS-nose"]["A"])                      # plate -> nose close-up image
BARB_PAD = 110                                               # cape continued downward (its last 220 rows stretched) so his face sits above y 1500


def _pad(b):
    return np.vstack([b[:-220], cv2.resize(b[-220:], (b.shape[1], 220 + BARB_PAD), interpolation=cv2.INTER_CUBIC)])


_b = cv2.imread(str(H / "draw/INS-barber3.png"))            # both barber hands from picture-right, as in the main shot
BARB = _pad(_b).astype(np.float32)
BARB_LM = [(357, 1230), (570, 1232), (460, 1352)]            # amber eye, brown eye, mouth in INS-barber3.png
A_BARB = hair.affine(BARB_LM).astype(np.float64)
BARB_TIPS = np.array([397.0, 1017.0])                         # scissor tips in INS-barber.png
BARB_OPEN = BARB_OPEN_M = None
if (H / "draw/INS-barber3-open.png").exists():
    bo = cv2.imread(str(H / "draw/INS-barber3-open.png"))
    bo = _pad(bo)
    g1, g2 = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (BARB.astype(np.uint8), bo)]
    orb = cv2.ORB_create(8000)
    a, da = orb.detectAndCompute(g1, None); b, db = orb.detectAndCompute(g2, None)
    mt = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
    Mo, _ = cv2.estimateAffinePartial2D(np.float32([b[i.queryIdx].pt for i in mt]), np.float32([a[i.trainIdx].pt for i in mt]), ransacReprojThreshold=2.0)
    BARB_OPEN = cv2.warpAffine(bo, Mo, (BARB.shape[1], BARB.shape[0]), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    zb = np.zeros(BARB.shape[:2], bool); zb[860:1180, 300:941] = True
    dd = (np.abs(BARB_OPEN - BARB).max(2) > 34) & zb
    dd = ndi.binary_opening(dd, iterations=1)
    dd = ndi.binary_fill_holes(ndi.binary_dilation(dd, iterations=6)) & zb
    BARB_OPEN_M = cv2.GaussianBlur(dd.astype(np.float32), (0, 0), 1.5)[..., None]

# ---------------- hair: when each hair lands, and how it falls ----------------
BLADE = np.array([536.0, 726.0])                             # where the cut hair leaves the blades (plate space)
inv = np.linalg.inv(np.vstack([A_BARB, [0, 0, 1]]))
BLADE_BARB = (inv @ np.array([BARB_TIPS[0], BARB_TIPS[1], 1.0]))[:2]      # the insert's scissor tips, in plate space
hairs = []
for h in HM["hairs"]:
    h = dict(h); g = h["g"]; nm = h.get("name", "")
    p0 = BLADE + rng.normal(0, 7, 2)
    if g == 0:
        t0, land = -100.0, -99.0
    elif g == 1:
        t0 = T.SNIP1 + 1 + rng.uniform(0, 1.0); land = T.LAND1 + rng.uniform(-1.0, 1.2)
    elif g == 2:
        t0 = T.SNIP2 + 1 + rng.uniform(0, 1.5); land = T.LAND2 + rng.uniform(-1.2, 1.2)
    elif nm == "tuft":
        t0, land = T.SNIP3 + 1.0, float(T.LAND3); p0 = BLADE + np.array([0.0, 4.0])
    elif g == 3:
        t0 = T.SNIP3 + 1 + rng.uniform(0, 2.0); land = T.LAND3 + rng.uniform(-2.0, 4.0)
    elif g == 4:
        t0 = T.SNIP4 + 1 + rng.uniform(0, 6.0); land = t0 + rng.uniform(6, 10)
    else:
        t0 = T.SNIP5 + 1 + rng.uniform(0, 4.0); land = t0 + rng.uniform(6, 10); p0 = BLADE_BARB + rng.normal(0, 7, 2)
    h.update(t0=t0, land=land, p0=p0, spin=rng.uniform(-2.6, 2.6), sway=rng.uniform(4, 12), ph=rng.uniform(0, 1))
    hairs.append(h)
TUFT_C = np.mean([h["c"] for h in hairs if h.get("name") == "tuft"], 0)


def tuft_xform(f):
    """(dx, dy, da) of the landed nose tuft about the nose tip: breath tremble, the pff, the hop and the landing back"""
    if f < T.LAND3:
        return None
    if f < T.ECU1:                                            # the close-up: trembles with his breath
        k = 0.11 if (T.BREATH_IN <= f < T.BREATH_IN + 4 or T.BREATH_OUT <= f < T.BREATH_OUT + 4) else 0.05
        s = 1 if f % 2 else -1
        if f == T.LAND3:
            return 0.0, 2.0, 0.0
        return 0.0, -1.2 * (s > 0) - (2.0 if k > 0.1 else 0), k * s
    if f < T.BLOW:
        return 0.0, 0.0, 0.035 * (1 if (f // 2) % 2 else -1)
    if f < T.HOP:
        return 0.0, -3.0, 0.12 * (1 if f % 2 else -1)
    if f < T.LAND4:
        v = (f - T.HOP + 1) / (T.LAND4 - T.HOP)
        return 16 * np.sin(np.pi * v), -112 * 4 * v * (1 - v), 2 * np.pi * v
    if f == T.LAND4:
        return 0.0, 2.5, 0.05
    return 0.0, 0.0, 0.0


def hair_states(f):
    """list of hair dicts (plate space) to draw at reel frame f"""
    out = []
    tx = tuft_xform(f)
    for h in hairs:
        if f < h["t0"]:
            continue
        if f < h["land"]:
            u = (f - h["t0"]) / (h["land"] - h["t0"])
            (ax, ay), (bx, by) = h["p0"], h["c"]
            x = ax + (bx - ax) * u ** 0.9 + h["sway"] * np.sin(2 * np.pi * (1.3 * u + h["ph"])) * (1 - u)
            y = ay + (by - ay) * u ** 1.5
            out.append(dict(h, c=[x, y], ang=h["ang"] + (1 - u) ** 1.3 * h["spin"]))
        elif h.get("name") == "tuft" and tx is not None and any(tx):
            dx, dy, da = tx
            c, s = np.cos(da), np.sin(da)
            v = np.array(h["c"]) - TUFT_C
            out.append(dict(h, c=list(TUFT_C + np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]]) + np.array([dx, dy])), ang=h["ang"] + da))
        else:
            out.append(h)
    return out


# ---------------- cameras ----------------
def win_M(cx, cy, z, W=PW, ay=0.5):
    """window of width W/z (9:16) centred on (cx, cy) (cy at fraction ay of the window height) -> 1080x1920"""
    w = W / z; h = w * OH / OW
    s = OW / w
    return np.array([[s, 0, -s * (cx - w / 2)], [0, s, -s * (cy - h * ay)]])


SEG = dict(a=((0, T.ECU0), (470, 930, 1.10), (470, 952, 1.36)), c=((T.ECU1, T.BARB0), (470, 962, 1.45), (470, 966, 1.52)),
           d=((T.BARB1, N), (470, 962, 1.50), (470, 964, 1.56)))
JERK = {0: (-9, -8, 1.2), 1: (-8, -7, 1.1), 2: (-8, -7, 1.0), 3: (-8, -7, 1.0)}          # his head jerks away from the hair in his eye and stays there
PRESSP = {0: (-2, 9, 0.0), 1: (0, 14, -0.4), 2: (0, 6, -0.1)}                               # the barber's palm presses it back: down past centre, and returns


def main_M(f):
    for (a, b), c0, c1 in SEG.values():
        if a <= f < b:
            t = (f - a) / max(b - a - 1, 1)
            t = 1 - (1 - t) ** 2.0 if a == 0 else t
            cx, cy, z = (c0[i] + (c1[i] - c0[i]) * t for i in range(3))
            break
    if T.HAND1 - 2 <= f < T.ECU0:                           # the camera tilts down with his hand under the cape (keeps it above y 1500)
        cy += 45 * ease(f, T.HAND1 - 2, T.HAND2 + 2)
    dx = dy = rot = 0.0
    if f - T.SCRUNCH in JERK and f < T.PRESS:
        dx, dy, rot = JERK[f - T.SCRUNCH]
    if f - T.PRESS in PRESSP:
        dx, dy, rot = PRESSP[f - T.PRESS]
    t = f - T.TWITCH
    if 0 <= t < 4:
        dy += [-3, -4, -2, -1][t]
    if T.LAND4 + 1 <= f < T.BARB0:                         # he shakes with it (whole-frame tremble, 2 frames a side)
        dx += 3.5 * (1 if ((f - T.LAND4) // 2) % 2 else -1); rot += 0.35 * (1 if ((f - T.LAND4) // 2) % 2 else -1)
    t = f - T.GIVEUP
    if 0 <= t < 6:
        dy += [2, 5, 7, 7, 6, 6][t]
    elif t >= 6 and f < N:
        dy += 6                                             # he stays sunk
    w = PW / z; h = w * OH / OW
    s = OW / w
    hc = np.array([470.0, 900.0])
    th = np.deg2rad(rot); c, sn = np.cos(th), np.sin(th)
    Rm = np.array([[c, -sn], [sn, c]])
    tvec = s * (hc + np.array([dx, dy]) - Rm @ hc) - s * np.array([cx - w / 2, cy - h / 2])
    return np.hstack([s * Rm, tvec[:, None]])


def compose(M2, A):
    """image->output M2 after plate->image A (both 2x3)"""
    return (np.vstack([M2, [0, 0, 1]]) @ np.vstack([A, [0, 0, 1]]))[:2]


def frame(f):
    if T.ECU0 <= f < T.ECU1:                                  # the nose close-up
        t = (f - T.ECU0) / (T.ECU1 - T.ECU0 - 1)
        M2 = win_M(470, 850, 1.42 + 0.16 * t, W=ECU.shape[1], ay=0.46)
        o = cv2.warpAffine(np.clip(ECU, 0, 255).astype(np.uint8), M2, (OW, OH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        return hair.render(o, hair_states(f), compose(M2, A_ECU))
    if T.BARB0 <= f < T.BARB1:                                # the barber's face above him
        t = (f - T.BARB0) / (T.BARB1 - T.BARB0 - 1)
        img = BARB
        if BARB_OPEN is not None and T.SNIP5 - 7 <= f < T.SNIP5:
            img = BARB * (1 - BARB_OPEN_M) + BARB_OPEN * BARB_OPEN_M
        z = 1.0 + 0.05 * t
        w = BARB.shape[1] / z; h = w * OH / OW; s = OW / w
        M2 = np.array([[s, 0, -s * (BARB.shape[1] - w) * 0.55], [0, s, -s * (BARB.shape[0] - h)]])      # anchored at the bottom: the push crops the top
        o = cv2.warpAffine(np.clip(img, 0, 255).astype(np.uint8), M2, (OW, OH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        return hair.render(o, hair_states(f), compose(M2, A_BARB))
    img = base.copy()
    ck = cape_state(f)
    if ck:
        m = CBM[ck][..., None]
        img = img * (1 - m) + CB[ck] * m
    img = face(f, img)
    ss = scissors_state(f)
    if ss != "closed":
        m = SCM[ss][..., None]
        img = img * (1 - m) + SC[ss] * m
    M = main_M(f)
    o = cv2.warpAffine(np.clip(img, 0, 255).astype(np.uint8), M, (OW, OH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return hair.render(o, hair_states(f), M)


if __name__ == "__main__":
    ONLY = [int(x) for x in os.environ["FRAMES"].split(",")] if os.environ.get("FRAMES") else None
    out = H / ("frames-test" if ONLY else "frames")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    for f in (ONLY or range(N)):
        cv2.imwrite(str(out / f"f{f:04d}.png"), np.clip(frame(f), 0, 255).astype(np.uint8))
    json.dump(T.OPEN, open(H / "timing-open6.json", "w"), indent=1)
    print("frames", N, "=", round(N / FPS, 2), "s; hairs", len(hairs), "barber open drawing:", BARB_OPEN is not None)
