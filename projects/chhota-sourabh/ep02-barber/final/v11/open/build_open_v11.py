#!/usr/bin/env python3
"""Ep 02 v11 opening (V11-BRIEF.md): v10 opening with the v11 separate-strand hair (hairmap11) and the side look to the brush
with NEEDY brows (F-need, faces/F-need-clean.png: inner ends up, no raised single brow; it read sly/plotting). Run from
final/v11/open: uv run --with opencv-python-headless --with numpy --with scipy python build_open_v11.py
v10 note: Ep 02 v10 opening (V10-BRIEF.md): v9 opening with the v10 fine-strand hair map (hair.py/hairmap10.json), the sneeze
drawing without its lid-crease arcs (v10/faces/OF-sneeze-clean.png) and scissors that visibly open and close on each
snip (open held 6 frames, half 2 + 2). Run from final/v10/open:
  uv run --with opencv-python-headless --with numpy --with scipy python build_open_v10.py
v9 note follows. Ep 02 v9 opening (V9-BRIEF.md): v7's one-plate opening with the v9 clump hair (hairmap9.json: clumps fall as units, no
scattered strokes over the face), and one physical itch action: cross-eyed at the hair, nose scrunch-and-wiggle, a
near-sneeze (Codex in-place edit OF-sneeze), then a try at shaking his head that the barber's palm stops (whole-plate
drawing OT-tilt, held 12 frames, then back). Frame numbers: final/v9/timeline9.py.
Run from final/v9/open:  uv run --with opencv-python-headless --with numpy --with scipy python build_open_v9.py
v7 note follows.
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
V6 = H / "../../v6/open"
sys.path.insert(0, str(H / ".."))
import hair
import timeline11 as T

FPS, OW, OH = 30, 1080, 1920
N = T.N_OPEN
SNIP1, SNIP2, BLINK, SLIDE = T.SNIP1, T.SNIP2, T.BLINK, T.SLIDE
V9 = H / '../../v9'
V10 = H / '..'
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
F["sneeze"] = cv2.imread(str(H / "../../v10/faces/OF-sneeze-clean.png")).astype(np.float32)
F["side"] = cv2.imread(str(V10 / "faces/F-need-clean.png")).astype(np.float32)          # v11: needy brows
for k in ("cross", "side", "giveup"):
    F["closed_" + k] = F[k] * (1 - ramp) + F["closed"] * ramp          # that look's brows over closed lids
USE = dict(eyes=["half", "closed", "side", "scrunch", "wince", "cross", "up", "giveup", "sneeze"], nose=["scrunch", "sneeze"], mouth=["scrunch", "pout", "wince", "blow", "giveup", "sneeze"])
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
    """(eyes, nose (key, weight), mouth) for frame f. Cross-eyed at the hair, nose wiggle, near-sneeze; tilt frames are a
    whole drawing (no feature paste)."""
    if f < T.CROSS1: e = "N"
    elif f < T.CROSS1_END: e = "cross"                   # sees the hair on his face
    elif f < T.SNEEZE0: e = "cross" if f >= T.FALL2_END - 2 else "N"   # and the one landing across his nose
    elif f < T.SNEEZE1: e = "sneeze"
    elif f < BLINK: e = "N"
    elif f < SLIDE: e = "closed_side"
    else: e = "side"
    nose = ("scrunch", 0.0)
    if T.WIG0 <= f < T.WIG1:                             # scrunch-and-wiggle: alternating 2-frame pulses, growing
        g = 0.45 + 0.55 * ease(f, T.WIG0, T.WIG1 - 4)
        nose = ("scrunch", g if ((f - T.WIG0) // 2) % 2 == 0 else 0.25 * g)
    if T.SNEEZE0 <= f < T.SNEEZE1:
        nose = ("sneeze", 1.0)
    if f < T.WIG0 + 4: m = "N"
    elif f < T.SNEEZE0: m = "pout"
    elif f < T.SNEEZE1: m = "sneeze"
    else: m = "pout"
    return e, nose, m


def face(f, img):
    e, (nk, nose), m = face_state(f)
    for z, k, w in (("eyes", e, 1.0), ("nose", nk, nose), ("mouth", m, 1.0)):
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
        if -10 <= t <= -9 or -2 <= t <= -1:      # v10: wider, longer open so each snip reads as a real cut
            return "half"
        if -8 <= t <= -3:
            return "open"
    return "closed"


# ---------------- hair: v9 clumps fall as units (one transform per clump), 10 to 11 frames in the air ----------------
BLADE = np.array([536.0, 726.0])                             # where the cut hair leaves the blades (plate space)
CL = {}
for h in HM["hairs"]:
    if h["g"] in (1, 2):
        CL.setdefault(h["k"], []).append(h)
CLUMP = {}
for k, hs in CL.items():
    g = hs[0]["g"]
    c = np.mean([h["c"] for h in hs], 0)
    t0 = (SNIP1 if g == 1 else SNIP2) + 1 + rng.uniform(0, 1.2)
    land = (T.FALL1_END if g == 1 else T.FALL2_END) + rng.uniform(-1.0, 1.0)
    CLUMP[k] = dict(c=c, t0=t0, land=land, p0=BLADE + rng.normal(0, 10, 2), spin=rng.uniform(1.2, 2.4) * (1 if rng.random() < 0.5 else -1),
                    sway=rng.uniform(6, 14), ph=rng.uniform(0, 1))


def hair_states(f):
    """hair dicts (plate space) at reel frame f: clumps in the air move and spin as one lock; landed ones sit still"""
    out = []
    for k, hs in CL.items():
        q = CLUMP[k]
        if f < q["t0"]:
            continue
        if f >= q["land"]:
            out += hs
            continue
        u = (f - q["t0"]) / (q["land"] - q["t0"])
        (ax, ay), (bx, by) = q["p0"], q["c"]
        x = ax + (bx - ax) * u ** 0.9 + q["sway"] * np.sin(2 * np.pi * (1.2 * u + q["ph"])) * (1 - u)
        y = ay + (by - ay) * u ** 1.5
        da = (1 - u) ** 1.3 * q["spin"]
        cs, sn = np.cos(da), np.sin(da)
        for h in hs:
            v = np.array(h["c"]) - q["c"]
            out.append(dict(h, c=[x + cs * v[0] - sn * v[1], y + sn * v[0] + cs * v[1]], ang=h["ang"] + da))
    return out


# ---------------- the head-shake try: OT-tilt (whole-plate drawing), matte = where it differs from the base ----------------
TILT = cv2.imread(str(V9 / "faces/OT-tilt-clean.png")).astype(np.float32)
_d = (np.abs(TILT - base).max(2) > 38)
_d[1500:] = False
_d = ndi.binary_opening(_d, iterations=2)
_lab, _n = ndi.label(_d)
if _n:
    _sz = ndi.sum(_d, _lab, range(1, _n + 1)); _d = np.isin(_lab, 1 + np.where(_sz > 400)[0])
_d = ndi.binary_fill_holes(ndi.binary_closing(_d, iterations=8))
_d = ndi.binary_dilation(_d, iterations=6)
TM = cv2.GaussianBlur(_d.astype(np.float32), (0, 0), 2.0)[..., None]
A_TILT = hair.affine([(350, 985), (535, 935), (470, 1075)])          # tilted face's amber eye, brown eye, mouth (plate px)


# ---------------- camera: one slow push on the plate, ease-out (v6 main shot's start and end framings) ----------------
C0, C1 = (470, 930, 1.10), (470, 964, 1.56)


def main_M(f):
    t = f / (N - 1)
    t = 1 - (1 - t) ** 2.0
    cx, cy, z = (C0[i] + (C1[i] - C0[i]) * t for i in range(3))
    dx = dy = rot = 0.0
    if T.SNEEZE0 <= f < T.SNEEZE1:                         # the breath before the sneeze: the frame tips up a little
        dy -= 5 * ease(f, T.SNEEZE0, T.SNEEZE1 - 2)
    k = f - T.TILT0
    if 0 <= k < 4:
        dy += [4, 2, 1, 0][k]; dx += [-3, -1, 0, 0][k]       # the palm comes down on the shake (a small jolt)
    if T.TILT0 + 4 <= f < T.TILT1:                          # wriggle under the cape against the hand: 2-frame shimmy
        sgn = 1 if ((f - T.TILT0) // 2) % 2 else -1
        dx += 1.6 * sgn
    k = f - T.BACK
    if 0 <= k < 3:
        dy += [3, 1, 0][k]                                   # pressed back down
    w = PW / z; h = w * OH / OW
    s = OW / w
    hc = np.array([470.0, 900.0])
    th = np.deg2rad(rot); c, sn = np.cos(th), np.sin(th)
    Rm = np.array([[c, -sn], [sn, c]])
    tvec = s * (hc + np.array([dx, dy]) - Rm @ hc) - s * np.array([cx - w / 2, cy - h / 2])
    return np.hstack([s * Rm, tvec[:, None]])


def frame(f):
    img = base.copy()
    tilt = T.TILT0 <= f < T.TILT1
    img = img * (1 - TM) + TILT * TM if tilt else face(f, img)
    ss = scissors_state(f)
    if ss != "closed" and not tilt:
        m = SCM[ss][..., None]
        img = img * (1 - m) + SC[ss] * m
    M = main_M(f)
    o = cv2.warpAffine(np.clip(img, 0, 255).astype(np.uint8), M, (OW, OH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if tilt:
        At = np.asarray(A_TILT, np.float64)
        M = np.hstack([M[:, :2] @ At[:, :2], (M[:, :2] @ At[:, 2] + M[:, 2])[:, None]])
    return hair.render(o, hair_states(f), M, wmin=1.6)


if __name__ == "__main__":
    ONLY = [int(x) for x in os.environ["FRAMES"].split(",")] if os.environ.get("FRAMES") else None
    out = H / ("frames-test" if ONLY else "frames")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    for f in (ONLY or range(N)):
        cv2.imwrite(str(out / f"f{f:04d}.png"), np.clip(frame(f), 0, 255).astype(np.uint8))
    print("frames", N, "=", round(N / FPS, 2), "s; clumps", len(CL))
