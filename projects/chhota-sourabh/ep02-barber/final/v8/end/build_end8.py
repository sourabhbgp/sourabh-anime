#!/usr/bin/env python3
"""v8 copy of v6/end/build_end6.py: faces from final/v8/faces (treatment B coat), writes final/v8/end/frames, pre, timing.json. v6-end: the ending (C set-down, D looks up, E looks back at the brush, last shot 08r2) and the re-haired pre frames
(02 insert, 03W wide, 03c close, A pickup + smile) with the v6 faces from faces6.py.

Copies the v5 cameras (final/build.py CUT=v5 path for 02/03W/03c, final/v5/build_betrayal5.py for A and C) with:
- faces: betrayal-test/v2/reg6/<k>.png and final/v6/frames/<k>.png (clean skin + v6 hair), pasted over the plate with a
  feathered face ellipse (the plates' own faces carry old hatch ticks, so the whole face comes from the drawing);
- ending trimmed to C 30, D 20, E 24, last 60 = 134 frames; 08r1 dropped; the cut to E lands 50 frames after B ends
  (P+178, the second "kaahe ghabraaye").
Writes final/v6/end/frames/f0000.. (ending), final/v6/end/pre/f0000.. (02 + 03W + 03c + A), final/v6/end/timing.json.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v6/end/build_end6.py"""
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
REG6 = FIN / "v8/faces/reg"
F6 = FIN / "v8/faces/frames"
OUT = Path(__file__).parent
BLOW = os.environ.get("BLOW", "1") == "1" and (F6 / "S1-08r2-blow.png").exists()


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
for k in ["FA", "FA-happy", "FA-sad"]:
    D[k] = fit(load(REG6 / f"{k}.png"), P["S1-04Wr2"])
D["FC-down"] = fit(load(REG6 / "FC-down.png"), P["S1-07r1"])
D["FD-up"] = load(REG6 / "FD-up.png")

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
C_F = expand([("DA3", 6), ("DS1", 3), ("DA2", 3), ("DS1", 2), ("DA2", 6), ("DR", 10)])        # 30, knock 9, bounce 12-13
assert len(A_F) == 48 and len(C_F) == 30
END = [("C", 30), ("D", 20), ("E", 24), ("last", 60)]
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
# last shot = the opening's gag as a callback: cold snip at +10, "pff" mouth +26..+33, the nose tuft hops up, turns once
# and lands back on the same spot (+28..+37, lands +38; model: final/v6/open/build_open_v6.py tuft_xform), then the held
# hurt look to the end and the hard cut. Face hair without the tuft is pre-drawn; the 6 tuft hairs are rendered per frame.
sys.path.insert(0, str(FIN / "v8"))
import hair  # noqa: E402
import cv2  # noqa: E402
last_nt = cv2.imread(str(F6 / "S1-08r2-notuft.png")).astype(np.float32)
blow_nt = cv2.imread(str(F6 / "S1-08r2-blow-notuft.png")).astype(np.float32)
A08 = np.array(json.load(open(F6 / "S1-08r2-affine.json"))["A"], np.float64)
TUFT = [h for h in hair.load()["hairs"] if h.get("name") == "tuft"]
TUFT_C = np.mean([h["c"] for h in TUFT], 0)
SNIP_AT, BLOW_AT, BLOW_N, HOP, LAND = 10, 26, 8, 28, 38
TUFT_W = 1.7                     # the tuft hairs drawn thicker on this smaller face, so the hop reads at phone size
L2 = A08[:, :2]; SC = float(np.sqrt(abs(np.linalg.det(L2))))
L2inv = np.linalg.inv(L2)


def tuft_xform(i):
    """(dx, dy, da) of the tuft at last-shot frame i; dx, dy in SCREEN-scaled plate px (screen up, not head up)."""
    if i < BLOW_AT:
        return 0.0, 0.0, 0.0
    if i < HOP:
        return 0.0, -3.0, 0.12 * (1 if i % 2 else -1)              # the blow tugs it
    if i < LAND:
        v = (i - HOP + 1) / (LAND - HOP)
        return -30 * np.sin(np.pi * v), -112 * 4 * v * (1 - v), 2 * np.pi * v   # arcs up between the eyes (not over the brown eye)
    if i == LAND:
        return 0.0, 2.5, 0.05                                      # lands back, tiny squash
    return 0.0, 0.0, 0.0


def tuft_frame(base, i):
    dx, dy, da = tuft_xform(i)
    off = L2inv @ (SC * np.array([dx, dy]))                         # screen-direction offset of the same size, in plate space
    c, s = np.cos(da), np.sin(da)
    hs = []
    for h in TUFT:
        v = np.array(h["c"]) - TUFT_C
        hs.append(dict(h, c=list(TUFT_C + np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]]) + off), ang=h["ang"] + da,
                       w=h.get("w", 2.2) * TUFT_W))
    out = hair.render(base, hs, A08)
    return np.ascontiguousarray(out[..., ::-1])                    # BGR -> RGB float
for fr in range(TOTAL):
    if fr < st["D"]:
        i = fr - st["C"]
        img = comp(comp(P["S1-04Wr2"], D["FA-sad"], ELL_A), *A_draw[C_F[i]])
        t = ease(i / 29)
        out = camp(img, lerp(340, 330, t), lerp(1150, 1130, t), lerp(1.12, 1.19, t))
    elif fr < st["E"]:
        i = fr - st["D"]
        t = ease(i / 19)
        out = cam(D["FD-up"], 400, 900, lerp(1.0, 1.06, t))
    elif fr < st["last"]:
        i = fr - st["E"]
        img = comp(plateE, D["DC2"], DC2_a)
        t = ease(i / 23)
        out = cam(img, lerp(300, 262, t), lerp(1100, 1070, t), lerp(1.4, 1.57, t))
    else:
        i = fr - st["last"]
        img = tuft_frame(blow_nt if (BLOW and BLOW_AT <= i < BLOW_AT + BLOW_N) else last_nt, i)
        t = ease(i / 59)
        # ep02-v6: the barber cuts on (cold snip at +10), then the camera pushes in on the boy for the button (pff, the tuft
        # hops and lands back), so the last beat reads at phone size and the loop cuts from a close face to the close frame 0
        a = ease(min(max((i - 13) / 13, 0.0), 1.0))
        zc = 1.55 + 0.07 * min(max((i - 26) / 33, 0.0), 1.0)
        out = cam(img, lerp(lerp(480, 470, t), 478, a), lerp(lerp(800, 860, t), 1015, a), lerp(lerp(1.0, 1.06, t), zc, a))
    out.save(fdir / f"f{fr:04d}.png")

# ---------- pre: 02 insert, 03W, 03c, A ----------
pdir = OUT / "pre"
if pdir.exists():
    shutil.rmtree(pdir)
pdir.mkdir()
k = 0
img = Image.open(BOARD / "S1-02.png").convert("RGB")
for i in range(24):                                             # 02: as build.py (no face in the insert)
    t = ease(i / 23)
    fr = Image.fromarray(np.asarray(img))
    W, H = img.size
    cx, cy, z = lerp(400, 400, t), lerp(1000, 990, t), lerp(1.06, 1.16, t)
    w = W / z; h = w * OH / OW
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    img.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).save(pdir / f"f{k:04d}.png"); k += 1
WIDE = padbottom(Image.open(F6 / "S1-03Wr1.png").convert("RGB"), 260, 60)
A0, B0 = (0, 215, 1.00), (30, 325, 1.10)
for i in range(48):
    t = ease(i / 47)
    cam0(WIDE, *[lerp(A0[j], B0[j], t) for j in range(3)]).save(pdir / f"f{k:04d}.png"); k += 1
CLOSE = padbottom(Image.open(F6 / "S1-03r1.png").convert("RGB"), 120, 80)
P0, P1 = (17, 100, 1.04), (30, 150, 1.09)
for i in range(24):
    t = ease(i / 23)
    cam0(CLOSE, *[lerp(P0[j], P1[j], t) for j in range(3)]).save(pdir / f"f{k:04d}.png"); k += 1
for i in range(48):
    img = comp(plateA, *A_draw[A_F[i]])
    if i >= 22:                                                 # joy arrives as the brush comes up (head locked, face swap)
        img = comp(img, D["FA-happy"], ELL_A)
    t = ease(i / 47)
    camp(img, lerp(470, 330, t), lerp(1080, 900, t), lerp(1.12, 1.45, t)).save(pdir / f"f{k:04d}.png"); k += 1

json.dump(dict(
    fps=FPS,
    frames=TOTAL,
    note="relative to the first ending frame (= P+128, right after v6-arm's B); 08r1 dropped",
    shots={s: st[s] for s, _ in END},
    setdown=9, bounce=14, release=18,               # as v5 (knock 9, bounce 14, release 18)
    E_cut_note="E starts 50 frames after B ends = P+178, the second 'kaahe ghabraaye'",
    snip_soft=[st["last"] + SNIP_AT],
    tuft_hop=st["last"] + HOP, tuft_back=st["last"] + LAND,
    blow=(st["last"] + BLOW_AT) if BLOW else None,
    loop="last frame hard-cuts to the opening's frame 0",
    pre=dict(frames=k, shots={"02": 0, "03W": 24, "03c": 72, "A": 96}, grab=96 + 10, smile=96 + 22,
             snip_soft=[24 + 14, 24 + 38, 72 + 12], P=96),
), open(OUT / "timing.json", "w"), indent=1)
print("ending", TOTAL, "frames; pre", k, "frames; blow", BLOW)
