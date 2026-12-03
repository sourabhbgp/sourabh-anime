#!/usr/bin/env python3
"""Ep 02 v8 opening = v7 opening (copy of v7/open/build_open_v7.py), hair look changed only: the falling hairs and the
nose tuft stay v6 vector strokes; when a hair lands it becomes its share of treatment B's coat (final/v8/hair.py coat,
each landing reveals the coat in its own cell of the face, 3-frame fade), so the build-up ends exactly at B's coat.
Frame 0 stays clean (v7: 3 tiny hairs; their cells reveal with the second snip). Writes final/v8/open/frames.
Run from final/v8/open:  uv run --with opencv-python-headless --with numpy --with scipy python build_open_v8.py
v7 notes: Ep 02 v7 opening (BASELINE-BRIEF.md): v6's opening by subtraction, no new drawings. Frame numbers: final/v7/timeline7.py.
One locked plate (board/frames/S1-01a.png), no inserts, no cape states, no head jerk. v6's registered face states
(v6/open/reg), v6's hair look (v6/hair.py + hairmap.json). Every hair fall is 9 to 12 frames in the air.
Run from final/v7/open:  uv run --with opencv-python-headless --with numpy --with scipy python build_open_v7.py
"""
import json, os, shutil, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi

H = Path(__file__).resolve().parent
O5 = H / "../../open"
V7O = H / "../../v7/open"
V6 = H / "../../v6/open"
sys.path.insert(0, str(H / "../../v7"))
sys.path.insert(0, str(H / ".."))
import hair            # final/v8/hair.py (render = v6 vector strokes; coat = treatment B)
import timeline7 as T

FPS, OW, OH = 30, 1080, 1920
N = T.N_OPEN
SNIP1, SNIP2, FACE0, CROSS0, LAND3, BLOW, HOP, LAND4, TIGHT2, BLINK, SLIDE = (T.SNIP1, T.SNIP2, T.FACE0, T.CROSS0, T.LAND3, T.BLOW, T.HOP, T.LAND4, T.TIGHT2, T.BLINK, T.SLIDE)
rng = np.random.default_rng(12)
HM = hair.load()
NOSE = np.array(HM["nose"])

plate = cv2.imread(str(H / "../../../board/frames/S1-01a.png")).astype(np.float32)
PH, PW = plate.shape[:2]


def R(k):
    p = V6 / f"reg/{k}.png"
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
    """(eyes, nose scrunch weight, mouth) for frame f. Light faces only: no "> <" scrunch, no wink, no give-up."""
    if f < FACE0: e = "N"
    elif f < CROSS0: e = "half"                         # the light face: lids half down
    elif f < HOP + 2: e = "cross"                       # sees the tuft arrive, cross-eyed at it
    elif f < LAND4 - 2: e = "up"                        # his eyes follow the tuft up
    elif f < TIGHT2 + 4: e = "cross"                    # and down again: it is back
    elif f < BLINK: e = "half"                          # tightens again
    elif f < SLIDE: e = "closed_side"
    else: e = "side"                                    # eyes slide to the brush
    nose = 0.0
    if FACE0 <= f < CROSS0:                             # one twitch, then the scrunch builds: the face tightens
        nose = 0.6 if f < FACE0 + 3 else 0.35 + 0.65 * ease(f, FACE0 + 3, T.TIGHT_END)
    if TIGHT2 <= f < T.TIGHT2_END:
        nose = 1.0 if f < T.TIGHT2_END - 1 else 0.5
    if f < FACE0 + 4: m = "N"
    elif f < BLOW: m = "pout"
    elif f < BLOW + 8: m = "blow"
    else: m = "pout"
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
MAIN_SNIPS = [T.SNIP1, T.SNIP2]


def scissors_state(f):
    for s in MAIN_SNIPS:
        t = f - s
        if -8 <= t <= -7 or -2 <= t <= -1:
            return "half"
        if -6 <= t <= -3:
            return "open"
    return "closed"


# ---------------- hair: when each hair lands, and how it falls (9 to 12 frames in the air) ----------------
BLADE = np.array([536.0, 726.0])                             # where the cut hair leaves the blades (plate space)
hairs = []
for h in HM["hairs"]:
    h = dict(h); g = h["g"]; nm = h.get("name", "")
    p0 = BLADE + rng.normal(0, 7, 2)
    if g == 0:
        t0, land = -100.0, -99.0
    elif g in (1, 2):                                        # clump 1: forehead, the brown eye's lashes and cheek
        t0 = SNIP1 + 1 + rng.uniform(0, 1.0); land = T.FALL1_END + rng.uniform(-1.0, 1.0)
    elif nm == "tuft":
        t0, land = SNIP2 + 1.0, float(LAND3); p0 = BLADE + np.array([0.0, 4.0])
    else:                                                    # the rest of the map comes down with the second snip
        t0 = SNIP2 + 1 + rng.uniform(0, 2.5); land = t0 + rng.uniform(9, 12)
    h.update(t0=t0, land=land, p0=p0, spin=rng.uniform(-2.6, 2.6), sway=rng.uniform(4, 12), ph=rng.uniform(0, 1))
    hairs.append(h)
TUFT_C = np.mean([h["c"] for h in hairs if h.get("name") == "tuft"], 0)


def tuft_xform(f):
    """(dx, dy, da) of the landed nose tuft about the nose tip: a small tremble, the pff, the hop and the landing back"""
    if f < LAND3:
        return None
    if f == LAND3:
        return 0.0, 2.0, 0.0
    if f < BLOW:
        return 0.0, 0.0, 0.035 * (1 if (f // 2) % 2 else -1)
    if f < HOP:
        return 0.0, -3.0, 0.12 * (1 if f % 2 else -1)
    if f < LAND4:
        v = (f - HOP + 1) / (LAND4 - HOP)
        return 16 * np.sin(np.pi * v), -112 * 4 * v * (1 - v), 2 * np.pi * v
    if f == LAND4:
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


# ---------------- camera: one slow push on the plate, ease-out (v6 main shot's start and end framings) ----------------
C0, C1 = (470, 930, 1.10), (470, 964, 1.56)


def main_M(f):
    t = f / (N - 1)
    t = 1 - (1 - t) ** 2.0
    cx, cy, z = (C0[i] + (C1[i] - C0[i]) * t for i in range(3))
    dx = dy = rot = 0.0
    k = f - FACE0
    if 0 <= k < 4:
        dy += [-3, -4, -2, -1][k]                          # the nose twitch
    if TIGHT2 <= f < T.TIGHT2_END - 2:                     # a small shake as it lands back (whole frame, 2 frames a side)
        sgn = 1 if ((f - TIGHT2) // 2) % 2 else -1
        dx += 2.5 * sgn; rot += 0.25 * sgn
    w = PW / z; h = w * OH / OW
    s = OW / w
    hc = np.array([470.0, 900.0])
    th = np.deg2rad(rot); c, sn = np.cos(th), np.sin(th)
    Rm = np.array([[c, -sn], [sn, c]])
    tvec = s * (hc + np.array([dx, dy]) - Rm @ hc) - s * np.array([cx - w / 2, cy - h / 2])
    return np.hstack([s * Rm, tvec[:, None]])


# ---------------- v8: the coat appears where each hair lands ----------------
from scipy.spatial import cKDTree
LAND_HAIRS = [h for h in hairs if h.get("name") != "tuft"]
_tree = cKDTree(np.array([h["c"] for h in LAND_HAIRS]))
_yy, _xx = np.mgrid[0:PH, 0:PW]
_, CELL = _tree.query(np.stack([_xx.ravel(), _yy.ravel()], 1).astype(np.float32))
CELL = CELL.reshape(PH, PW)
# reveal frame per cell: the hair's landing; the 3 hairs already on the face at frame 0 reveal with the second snip's landings
REVEAL = np.array([h["land"] if h["g"] != 0 else T.SNIP2 + 12.0 for h in LAND_HAIRS], np.float32)
FADE = 3.0


def coat_mask(f):
    w = np.clip((f - REVEAL + 1) / FADE, 0, 1).astype(np.float32)
    return cv2.GaussianBlur(w[CELL], (0, 0), 4.0)


def vec_states(f):
    """vector hairs still drawn: in the air, the tuft (always), and the frame-0 hairs until their coat cell appears"""
    out = []
    for h in hair_states(f):
        if h.get("name") == "tuft" or f < h["land"] or (h["g"] == 0 and f < T.SNIP2 + 12):
            out.append(h)
    return out


def frame(f):
    img = base.copy()
    img = face(f, img)
    ss = scissors_state(f)
    if ss != "closed":
        m = SCM[ss][..., None]
        img = img * (1 - m) + SC[ss] * m
    M = main_M(f)
    o = cv2.warpAffine(np.clip(img, 0, 255).astype(np.uint8), M, (OW, OH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    m = coat_mask(f)
    if m.max() > 0:
        o = hair.coat(o, M, alpha_mask=m)
    return hair.render(o, vec_states(f), M)


if __name__ == "__main__":
    ONLY = [int(x) for x in os.environ["FRAMES"].split(",")] if os.environ.get("FRAMES") else None
    out = H / ("frames-test" if ONLY else "frames")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    for f in (ONLY or range(N)):
        cv2.imwrite(str(out / f"f{f:04d}.png"), np.clip(frame(f), 0, 255).astype(np.uint8))
    json.dump(T.OPEN, open(H / "timing-open8.json", "w"), indent=1)
    print("frames", N, "=", round(N / FPS, 2), "s; hairs", len(hairs))
