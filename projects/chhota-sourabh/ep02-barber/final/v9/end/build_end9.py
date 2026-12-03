#!/usr/bin/env python3
"""Ep 02 v9 pre + end shots (V9-BRIEF.md), from v6/end/build_end6.py:
- 02 brush insert with a few cut hairs on the bristles and the counter (it reads as a hair duster);
- 03W wide: brush > barber ("please?") > brush (S1-03Wr1 / S1-03Wr2, hard pose swaps), 30 frames instead of 48;
- 03c close 27; A pickup with the bigger smile FA-big (eyes open, cheeks up);
- C 21, D 12, E 14 (trimmed by 27 frames); last shot = the topper: the barber cuts on, a fresh clump (hairmap9 group 3)
  falls 9 frames onto his nose, his brimming eyes cross at it (L-cross), deadpan hold, hard cut to frame 0.
Every face: final/v9/faces/<k>.png (v9 clump hair). Frame numbers: final/v9/timeline9.py.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v9/end/build_end9.py"""
import json
import os
import shutil
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parents[3]          # ep02-barber
FIN = ROOT / "final"
sys.path.insert(0, str(FIN / "v5"))
from wood import wood_pad  # noqa: E402

FPS, OW, OH = 30, 1080, 1920
SHIFT = 250.0
BOARD = ROOT / "board/frames"
REG1 = ROOT / "betrayal-test/reg"
REG6 = ROOT / "betrayal-test/v2/reg6"
F9 = FIN / "v9/faces"
sys.path.insert(0, str(FIN / "v9"))
import timeline9 as TL  # noqa: E402
OUT = Path(__file__).parent


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def fit(a, ref):
    """Pad or crop a drawing by a row or column to the plate size (Codex outputs are 1671 to 1672 tall)."""
    H, W = ref.shape[:2]
    out = np.empty_like(ref)
    out[:] = ref
    h, w = min(H, a.shape[0]), min(W, a.shape[1])
    out[:h, :w] = a[:h, :w]
    return out


def ellipse_mask(shape, box, feather=0.05):
    H, W = shape[:2]
    x0, y0, x1, y1 = box
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse([x0, y0, x1, y1], fill=255)
    a = np.asarray(m, np.float32) / 255
    return ndi.gaussian_filter(a, feather * (x1 - x0))[..., None]


def matte(d, p, zone, exclude=(), thr=45, grow=7, feather=2.5):
    diff = np.abs(d - p).sum(2) > thr
    z = np.zeros(diff.shape, bool)
    x0, y0, x1, y1 = zone
    z[y0:y1, x0:x1] = True
    for (a, b, c, e) in exclude:
        z[b:e, a:c] = False
    m = diff & z
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m)
    if n:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sizes > 150)[0])
    m = ndi.binary_closing(m, iterations=6)
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_dilation(m, iterations=grow) & z
    a = ndi.gaussian_filter(m.astype(np.float32), feather)
    return np.clip(a * 1.6, 0, 1)[..., None]


def comp(base, layer, a):
    return base * (1 - a) + layer * a


def ease(t):
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def cam(img, cx, cy, z):
    H, W = img.shape[:2]
    w = W / z; h = w * OH / OW
    if h > H:
        h = H; w = h * OW / OH
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return im.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))


def camp(img, cx, cy, z):
    """build_betrayal5 camera: bottom-padded plate, window moved up by SHIFT output px (brush above y 1500)."""
    H, W = img.shape[:2]
    pad = 300
    big = wood_pad(img, pad, (0, 330, H - 46))
    w = W / z; h = w * OH / OW
    cy2 = cy + SHIFT * w / OW
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy2 - h / 2, 0), H + pad - h)
    im = Image.fromarray(np.clip(big, 0, 255).astype(np.uint8))
    return im.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))


def cam0(img, x0, y0, z):
    W, H = img.size
    w = W / z; h = w * OH / OW
    return img.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))


def padbottom(img, extra, band=60):
    arr = np.asarray(img, np.float32)
    return Image.fromarray(wood_pad(arr, extra, (0, 330, arr.shape[0] - band)).clip(0, 255).astype(np.uint8))


# ---------- plates and drawings ----------
P = {k: load(BOARD / f"{k}.png") for k in ["S1-04Wr2", "S1-07r1"]}
D = {k: fit(load(REG1 / f"{k}.png"), P["S1-04Wr2"]) for k in ["DA2", "DA3"]}
D["DC2"] = fit(load(REG1 / "DC2.png"), P["S1-07r1"])
for k in ["DR", "DS1"]:
    D[k] = fit(load(ROOT / f"betrayal-test/v2/reg5/{k}.png"), P["S1-04Wr2"])
for k in ["FA", "FA-big", "FA-sad"]:
    D[k] = fit(load(F9 / f"{k}.png"), P["S1-04Wr2"])
D["FC-down"] = fit(load(F9 / "FC-down.png"), P["S1-07r1"])
D["FD-up"] = load(F9 / "FD-up.png")

FACE_A = (150, 560, 470, 935)
ARM_A = (200, 880, 800, 1640)
ELL_A = ellipse_mask(P["S1-04Wr2"].shape, (168, 600, 452, 930), 0.06)      # whole face + fringe (FA crop 120..500, 560..940)
plateA = comp(P["S1-04Wr2"], D["FA"], ELL_A)
A_draw = {k: (D[k], matte(D[k], P["S1-04Wr2"], ARM_A, [FACE_A])) for k in ["DR", "DA2", "DA3", "DS1"]}

FACE_C = (90, 640, 370, 945)
ARM_C = (60, 860, 720, 1560)
ELL_E = ellipse_mask(P["S1-07r1"].shape, (104, 660, 360, 930), 0.06)
plateE = comp(P["S1-07r1"], D["FC-down"], ELL_E)
DC2_a = matte(D["DC2"], P["S1-07r1"], ARM_C, [FACE_C])

# ---------- timelines (frames relative to each block's first frame) ----------
def expand(seq):
    out = []
    for k, n in seq:
        out += [k] * n
    return out


A_F = expand([("DR", 10), ("DA2", 6), ("DA3", 32)])                                          # 48, grab at 10
C_F = expand([("DA3", 6), ("DS1", 3), ("DA2", 3), ("DS1", 2), ("DA2", 3), ("DR", 4)])         # 21, knock 9, bounce 12-13
assert len(A_F) == TL.N_A and len(C_F) == TL.N_C
END = [("C", TL.N_C), ("D", TL.N_D), ("E", TL.N_E), ("last", TL.N_LAST)]
st = {}
f = 0
for s, n in END:
    st[s] = f; f += n
TOTAL = f

# ---------- ending ----------
fdir = OUT / "frames"
if fdir.exists():
    shutil.rmtree(fdir)
fdir.mkdir()
# last shot = the topper: the barber cuts on (soft snip at L_SNIP), a fresh clump (hairmap9 group 3, "nose") leaves the
# blades and falls 9 frames onto his nose tip (lands L_LAND, dry tick), his brimming eyes cross at it (L-cross from
# L_CROSS), deadpan hold to the hard cut. The clump is rendered per frame through the S1-08r2 affine.
import hair  # noqa: E402  (v9)
import cv2  # noqa: E402
last_b = cv2.imread(str(F9 / "S1-08r2.png")).astype(np.float32)
last_x = cv2.imread(str(F9 / "L-cross.png")).astype(np.float32)
A08 = np.array(json.load(open(F9 / "S1-08r2-affine.json"))["A"], np.float64)
NOSEC = [h for h in hair.load()["hairs"] if h["g"] == 3]
NC0 = np.mean([h["c"] for h in NOSEC], 0)
_Ai = np.linalg.inv(A08[:, :2])
NC = _Ai @ (np.array([466.0, 1030.0]) - A08[:, 2])     # land ON the nose tip as drawn in S1-08r2 (image px 466, 1030)
LIE = 0.45                                             # turn the lock to lie across the nose, away from the brown eye
START = np.array([600.0, 640.0])            # plate space: just under the blades, above his fringe on the picture-right side


def topper(base, i):
    if i < TL.L_FALL0:
        return np.ascontiguousarray(base[..., ::-1])
    u = min(1.0, (i - TL.L_FALL0) / (TL.L_LAND - TL.L_FALL0))
    pos = START + (NC - START) * np.array([u ** 0.9, u ** 1.6]) + np.array([14 * np.sin(np.pi * u) * (1 - u), 0])
    da = 2.2 * (1 - u) ** 1.2
    sq = 1.0 if i != TL.L_LAND else 0.9                                     # tiny squash on landing
    cs, sn = np.cos(da), np.sin(da)
    hs = []
    for h in NOSEC:
        v0 = np.array(h["c"]) - NC0
        v = np.array([np.cos(LIE) * v0[0] - np.sin(LIE) * v0[1], np.sin(LIE) * v0[0] + np.cos(LIE) * v0[1]]) * np.array([0.85, 0.85 * sq])
        hs.append(dict(h, c=list(pos + np.array([cs * v[0] - sn * v[1], sn * v[0] + cs * v[1]])), ang=h["ang"] + LIE + da, L=h["L"] * 0.85))
    out = hair.render(base, hs, A08, wmin=1.6)
    return np.ascontiguousarray(out[..., ::-1])


for fr in range(TOTAL):
    if fr < st["D"]:
        i = fr - st["C"]
        img = comp(comp(P["S1-04Wr2"], D["FA-sad"], ELL_A), *A_draw[C_F[i]])
        t = ease(i / (TL.N_C - 1))
        out = camp(img, lerp(340, 330, t), lerp(1150, 1130, t), lerp(1.12, 1.19, t))
    elif fr < st["E"]:
        i = fr - st["D"]
        t = ease(i / (TL.N_D - 1))
        out = cam(D["FD-up"], 400, 900, lerp(1.0, 1.06, t))
    elif fr < st["last"]:
        i = fr - st["E"]
        img = comp(plateE, D["DC2"], DC2_a)
        t = ease(i / (TL.N_E - 1))
        out = cam(img, lerp(300, 262, t), lerp(1100, 1070, t), lerp(1.4, 1.57, t))
    else:
        i = fr - st["last"]
        img = topper(last_x if i >= TL.L_CROSS else last_b, i)
        t = ease(i / (TL.N_LAST - 1))
        # the barber cuts on, then the camera pushes in on the boy as the clump falls, so the landing and the crossed eyes
        # read at phone size; slow drift to the end (no freeze); the loop cuts from this close face to frame 0
        a = ease(min(max((i - 4) / 14, 0.0), 1.0))
        zc = 1.58 + 0.08 * min(max((i - 18) / 36, 0.0), 1.0)
        out = cam(img, lerp(lerp(480, 470, t), 478, a), lerp(lerp(800, 860, t), 1010, a), lerp(lerp(1.0, 1.06, t), zc, a))
    out.save(fdir / f"f{fr:04d}.png")

# ---------- pre: 02 insert, 03W, 03c, A ----------
pdir = OUT / "pre"
if pdir.exists():
    shutil.rmtree(pdir)
pdir.mkdir()
k = 0
ins = cv2.imread(str(BOARD / "S1-02.png")).astype(np.float32)
_r = np.random.default_rng(5)
_ih = []
for c in [(292, 800), (372, 772), (334, 862), (408, 836), (262, 880), (430, 902), (318, 760)]:          # on the bristles
    _ih.append(dict(c=list(c), ang=float(_r.uniform(-1.2, 1.2)), L=float(_r.uniform(26, 38)), bend=float(_r.uniform(-0.15, 0.15)), w=3.0))
for c in [(470, 1186), (548, 1214), (612, 1258), (200, 1318), (520, 1300), (660, 1200)]:            # on the counter round the base
    _ih.append(dict(c=list(c), ang=float(_r.uniform(-0.5, 0.5)), L=float(_r.uniform(24, 36)), bend=float(_r.uniform(-0.15, 0.15)), w=3.0))
ins = hair.render(ins, _ih, np.array([[1.0, 0, 0], [0, 1.0, 0]]))
img = Image.fromarray(np.clip(ins[..., ::-1], 0, 255).astype(np.uint8))
for i in range(TL.N_INS):                                             # 02: as build.py (no face in the insert)
    t = ease(i / (TL.N_INS - 1))
    fr = Image.fromarray(np.asarray(img))
    W, H = img.size
    cx, cy, z = lerp(400, 400, t), lerp(1000, 990, t), lerp(1.06, 1.16, t)
    w = W / z; h = w * OH / OW
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    img.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).save(pdir / f"f{k:04d}.png"); k += 1
WIDES = {n: padbottom(Image.open(F9 / f"{n}.png").convert("RGB"), 260, 60) for n in ("S1-03Wr1", "S1-03Wr2")}
WSEQ = expand(TL.WIDE_SEQ)
A0, B0 = (0, 215, 1.00), (20, 290, 1.07)
for i in range(TL.N_WIDE):
    t = ease(i / (TL.N_WIDE - 1))
    cam0(WIDES[WSEQ[i]], *[lerp(A0[j], B0[j], t) for j in range(3)]).save(pdir / f"f{k:04d}.png"); k += 1
CLOSE = padbottom(Image.open(F9 / "S1-03r1.png").convert("RGB"), 120, 80)
P0, P1 = (17, 100, 1.04), (30, 150, 1.09)
for i in range(TL.N_CLOSE):
    t = ease(i / (TL.N_CLOSE - 1))
    cam0(CLOSE, *[lerp(P0[j], P1[j], t) for j in range(3)]).save(pdir / f"f{k:04d}.png"); k += 1
for i in range(TL.N_A):
    img = comp(plateA, *A_draw[A_F[i]])
    if i >= TL.A_HAPPY:                                         # joy arrives as the brush comes up (head locked, face swap)
        img = comp(img, D["FA-big"], ELL_A)
    t = ease(i / (TL.N_A - 1))
    camp(img, lerp(470, 330, t), lerp(1080, 900, t), lerp(1.12, 1.45, t)).save(pdir / f"f{k:04d}.png"); k += 1

json.dump(dict(fps=FPS, frames=TOTAL, shots={s: st[s] for s, _ in END}, pre=dict(frames=k)), open(OUT / "timing.json", "w"), indent=1)
assert k == TL.N_INS + TL.N_WIDE + TL.N_CLOSE + TL.N_A, k
print("ending", TOTAL, "frames; pre", k, "frames")
