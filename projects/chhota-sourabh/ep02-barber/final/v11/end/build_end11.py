#!/usr/bin/env python3
"""Ep 02 v11 pre + end shots (V11-BRIEF.md), from v10/end/build_end10.py. v11 changes:
- 03W wide CUT; 03c close 60: stare, two squirms (BUL effort face + a side-to-side wriggle), nose twitch, puppy-eye "please?"
  (C-up2), back to the brush; the close's eyes matched (S03: same size, amber picture-left, brown picture-right);
- C 12 and D 9 (trimmed); last shot: the lock lands sooner, the build, the SNEEZE (L-sneeze, frame kick): every hair on his face
  bursts off toward the barber's forearm (code strands, halo in the air), two strays stay;
- arm: insert on the sharp redraw of the plate's forearm (draw/out/ARM.png), covered in the same strands (last ones arrive 0..2);
- bar: the barber close from B (BCU), smug (BCU-bliss) -> stunned/annoyed (BCU-stun), eyes down at his arm;
- wide2: his hand goes back for the brush (DA1 reach -> DA2 grip, the same spot), hair on his hanging forearm, the boy nearly
  clean with a small relieved sniff (FA-sniff); hard cut to frame 0.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v11/end/build_end11.py
v10 note follows.
Ep 02 v10 pre + end shots (V10-BRIEF.md), from v9/end/build_end9.py. v10 changes:
- 02 insert 16 frames on the redrawn plate (shop wall behind the brush, as the wide; draw/out/INS.png); one cut hair
  drops from above onto the counter (frames 2..12);
- 03W wide 18 frames, brush look only; 03c close 42: stare, nose twitch (C-twitch), "please?" look up (C-up), back;
- A starts on the grip (DA2): the flat-hand reach drawing DR is gone; C ends on the brush on the counter (no DR);
- E is cut; last shot: the clump falls 15 frames, his eyes follow it (L-up), it lands on his nose tip, true cross-eye
  (L-cross2), one twitch (L-twitch), the sneeze builds (L-pre1, L-pre2), hard cut to frame 0 on the inhale.
Every face: final/v10/faces/<k>.png (v10 fine-strand hair). Frame numbers: final/v10/timeline10.py.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v10/end/build_end10.py
v9 note follows. Ep 02 v9 pre + end shots (V9-BRIEF.md), from v6/end/build_end6.py:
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
F9 = FIN / "v11/faces"
F10 = FIN / "v10/faces"
sys.path.insert(0, str(FIN / "v11"))
import timeline11 as TL  # noqa: E402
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
D["DA1"] = fit(load(REG1 / "DA1.png"), P["S1-04Wr2"])
for k in ["DS1"]:
    D[k] = fit(load(ROOT / f"betrayal-test/v2/reg5/{k}.png"), P["S1-04Wr2"])
for k in ["FA", "FA-big", "FA-sad"]:
    D[k] = fit(load(F9 / f"{k}.png"), P["S1-04Wr2"])
D["FC-down"] = fit(load(F9 / "FC-down.png"), P["S1-07r1"])
D["FD-up"] = load(F9 / "FD-up.png")

FACE_A = (150, 560, 470, 935)
ARM_A = (200, 880, 800, 1640)
ELL_A = ellipse_mask(P["S1-04Wr2"].shape, (168, 600, 452, 930), 0.06)      # whole face + fringe (FA crop 120..500, 560..940)
plateA = comp(P["S1-04Wr2"], D["FA"], ELL_A)
A_draw = {k: (D[k], matte(D[k], P["S1-04Wr2"], ARM_A, [FACE_A])) for k in ["DA1", "DA2", "DA3", "DS1"]}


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


A_F = expand([("DA2", 8), ("DA3", 44)])                                                        # 52, grip at 1 (no DR reach)
C_F = expand([("DA3", 2), ("DS1", 3), ("DA2", 3), ("DS1", 2), ("DA2", 2)])                     # v11: 12, knock 5, bounce 10
assert len(A_F) == TL.N_A and len(C_F) == TL.N_C
END = [("C", TL.N_C), ("D", TL.N_D), ("last", TL.N_LAST), ("arm", TL.N_ARM), ("bar", TL.N_BAR), ("wide2", TL.N_WIDE2)]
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
import hair  # noqa: E402  (v11)
import cv2  # noqa: E402
import faces11 as FC  # noqa: E402
LF = {k: cv2.imread(str(F9 / f"{k}.png")).astype(np.float32) for k in ("S1-08r2", "L-up", "L-cross2", "L-twitch", "L-pre1", "L-pre2")}
SNEEZE = cv2.imread(str(F9 / "L-sneeze-clean.png")).astype(np.float32)
PRE2C = cv2.imread(str(F10 / "L-pre2-clean.png")).astype(np.float32)


def last_face(i):
    if i < TL.L_UP0: return "S1-08r2"
    if i < TL.L_CROSS: return "L-up"
    if i < TL.L_TW0: return "L-cross2"
    if i < TL.L_TW1: return "L-twitch"
    if i < TL.L_PRE1: return "L-cross2"
    if i < TL.L_PRE2: return "L-pre1"
    return "L-pre2"


A08 = np.array(json.load(open(F9 / "affines.json"))["A"], np.float64)
SC08 = float(np.sqrt(abs(np.linalg.det(A08[:, :2]))))
NOSEC = [h for h in hair.load()["hairs"] if h["g"] == 3]
NC0 = np.mean([h["c"] for h in NOSEC], 0)
_Ai = np.linalg.inv(A08[:, :2])
NC = _Ai @ (np.array([466.0, 1030.0]) - A08[:, 2])
LIE = 0.45
START = np.array([600.0, 640.0])
I2 = np.array([[1.0, 0, 0], [0, 1.0, 0]])


def lock_hairs(i):
    """the topper lock (map space) at frame i of the last shot"""
    u = min(1.0, (i - TL.L_FALL0) / (TL.L_LAND - TL.L_FALL0))
    pos = START + (NC - START) * np.array([u ** 0.9, u ** 1.25]) + np.array([26 * np.sin(1.5 * np.pi * u) * (1 - u), 0])
    da = 2.0 * np.cos(np.pi * u * 1.2) * (1 - u) ** 1.1
    sq = 1.0 if i != TL.L_LAND else 0.9
    cs, sn = np.cos(da), np.sin(da)
    hs = []
    for h in NOSEC:
        v0 = np.array(h["c"]) - NC0
        v = np.array([np.cos(LIE) * v0[0] - np.sin(LIE) * v0[1], np.sin(LIE) * v0[0] + np.cos(LIE) * v0[1]]) * np.array([0.85, 0.85 * sq])
        hs.append(dict(h, c=list(pos + np.array([cs * v[0] - sn * v[1], sn * v[0] + cs * v[1]])), ang=h["ang"] + LIE + da, L=h["L"] * 0.85))
    return hs


def with_halo(base, hs, M, wmin, op=0.85):
    bc, sc_, rc = hair.BODY_C.copy(), hair.SHEEN_C.copy(), hair.SHADOW_C.copy()
    hair.BODY_C[:] = hair.SHEEN_C[:] = hair.SHADOW_C[:] = (225, 232, 240)
    base = hair.render(base, hs, M, wmin=wmin * 2.2, wmul=2.6, opacity=[op] * len(hs))
    hair.BODY_C[:], hair.SHEEN_C[:], hair.SHADOW_C[:] = bc, sc_, rc
    return hair.render(base, hs, M, wmin=wmin)


def topper(base, i):
    if i < TL.L_FALL0:
        return np.ascontiguousarray(base[..., ::-1])
    hs = lock_hairs(i)
    if i < TL.L_LAND:
        halo = min(1.0, (TL.L_LAND - i) / 3.0)
        out = with_halo(base, hs, A08, 1.8, 0.85 * halo)
    else:
        out = hair.render(base, hs, A08, wmin=1.8)
    return np.ascontiguousarray(out[..., ::-1])


# ---- the sneeze burst: every hair on his face (the L-pre2 set + the topper lock) flies off toward the barber's forearm ----
def to_img(h):
    """map-space hair -> image-space hair of the S1-08r2 plate (942 px), for rendering with I2"""
    c = A08[:, :2] @ np.array(h["c"]) + A08[:, 2]
    d = A08[:, :2] @ np.array([np.cos(h["ang"]), np.sin(h["ang"])])
    return dict(h, c=[float(c[0]), float(c[1])], ang=float(np.arctan2(d[1], d[0])), L=h["L"] * SC08, w=h.get("w", 2.2) * SC08)


FACEH = [to_img(h) for h in FC.kept_hairs("L-pre2", PRE2C, (1, 2, 4))] + [to_img(h) for h in lock_hairs(TL.L_LAND + 1)]
rng = np.random.default_rng(21)
FACEH.sort(key=lambda h: h["c"][0])
STAY = {0, 7}                                               # two strays stay on his face ("only a few strands")
ARM0, ARM1 = np.array([700.0, 800.0]), np.array([930.0, 1010.0])   # the barber's forearm in the S1-08r2 plate (wrist -> edge)
BURST = []
for j, h in enumerate(FACEH):
    if j in STAY:
        continue
    t = rng.uniform(0.05, 1.0)
    tgt = ARM0 + (ARM1 - ARM0) * t + np.array([-0.67, 0.74]) * rng.uniform(-28, 28)
    BURST.append(dict(h=h, tgt=tgt, delay=int(rng.integers(0, 2)), spin=rng.uniform(-2.2, 2.2), lift=rng.uniform(40, 140), t=t,
                      land=0.74 + rng.normal(0, 0.4)))


def burst_pos(b, k, dur=6):
    """image-space hair of burst item b at sneeze frame k (0 = the sneeze)"""
    u = np.clip((k - b["delay"]) / dur, 0, 1)
    e = 1 - (1 - u) ** 2.2
    p0 = np.array(b["h"]["c"])
    p = p0 + (b["tgt"] - p0) * e - np.array([0, b["lift"] * np.sin(np.pi * e)])
    g = 1.0 + 0.9 * np.sin(np.pi * min(e * 1.15, 1.0))                     # big while in the air (nearer the lens)
    ang = b["h"]["ang"] + b["spin"] * np.sin(np.pi * e) + (b["land"] - b["h"]["ang"]) * e
    return dict(b["h"], c=list(p), ang=ang, L=b["h"]["L"] * g, w=b["h"]["w"] * (0.9 + 0.6 * (g - 1))), u


def sneeze_frame(k):
    img = SNEEZE.copy()
    img = hair.render(img, [FACEH[j] for j in STAY], I2, wmin=1.8)
    fly, landed = [], []
    for b in BURST:
        hb, u = burst_pos(b, k)
        (landed if u >= 1 else fly).append(hb)
    img = hair.render(img, landed, I2, wmin=1.8)
    if fly:
        img = with_halo(img, fly, I2, 2.6, 0.9)
    return np.ascontiguousarray(img[..., ::-1])


# ---- forearm insert: the sharp redraw of the plate's forearm crop (draw/out/ARM.png), the burst hairs land on it ----
ARMI = cv2.imread(str(FIN / "v11/draw/out/ARM.png")).astype(np.float32)
AX0, AY0 = 560.0, 560.0
AS = ARMI.shape[1] / 382.0
A0i, A1i = np.array([640.0, 820.0]), np.array([941.0, 1150.0])     # its forearm (kada -> lower right edge) in ARM px
arng = np.random.default_rng(33)
ARMH = []
_sk = np.median(ARMI[930:980, 760:820].reshape(-1, 3), 0)           # forearm skin
_skin = cv2.erode((np.abs(ARMI - _sk).sum(2) < 60).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
_d = (A1i - A0i) / np.linalg.norm(A1i - A0i); _n = np.array([-_d[1], _d[0]])
while len(ARMH) < 46:                                                 # cut clippings lying along the arm (as the hairy arm in B)
    t = arng.uniform(0.0, 1.0)
    p = A0i + (A1i - A0i) * t + _n * arng.uniform(-75, 75)
    if not (0 <= int(p[1]) < _skin.shape[0] and 0 <= int(p[0]) < _skin.shape[1] and _skin[int(p[1]), int(p[0])]):
        continue
    ARMH.append(dict(c=list(p), ang=float(0.83 + arng.normal(0, 0.45)), L=float(arng.uniform(30, 56)), bend=float(arng.uniform(-0.2, 0.2)),
                     w=float(arng.uniform(4.2, 5.6)), tip=1))
LATE = set(range(0, len(ARMH), 5))                                  # every 5th strand still arriving on frames 0..2


def arm_frame(i):
    img = ARMI.copy()
    stay = [h for j, h in enumerate(ARMH) if j not in LATE or i >= TL.ARM_LAST]
    img = hair.render(img, stay, I2, wmin=2.2)
    if i < TL.ARM_LAST:
        u = (i + 1) / (TL.ARM_LAST + 1)
        fl = [dict(h, c=list(np.array(h["c"]) + np.array([-260, 220]) * (1 - u)), ang=h["ang"] + 1.2 * (1 - u)) for j, h in enumerate(ARMH) if j in LATE]
        img = with_halo(img, fl, I2, 2.4, 0.7)
    t = ease(i / (TL.N_ARM - 1))
    return cam(img[..., ::-1], lerp(560, 600, t), lerp(860, 900, t), lerp(1.0, 1.10, t))


# ---- barber close (as in B): smug, then stunned ----
BCUI = {k: cv2.imread(str(F9 / f"{k}-clean.png")).astype(np.float32)[..., ::-1] for k in ("BCU-bliss", "BCU-stun")}


_b = BCUI["BCU-stun"][..., ::-1]                                       # BGR
_bs = np.median(_b[1300:1360, 40:120].reshape(-1, 3), 0)                  # his arm's skin at the bottom left
_bsk = cv2.erode((np.abs(_b - _bs).sum(2) < 55).astype(np.uint8), np.ones((13, 13), np.uint8)) > 0
_bsk[:1230] = False
brng = np.random.default_rng(55)
BARH = []
_ys, _xs = np.nonzero(_bsk)
for j in brng.choice(len(_xs), size=min(115, len(_xs)), replace=False):   # the same clippings on his arm, in his own close
    BARH.append(dict(c=[float(_xs[j]), float(_ys[j])], ang=float(-0.25 + brng.normal(0, 0.45)), L=float(brng.uniform(32, 56)),
                     bend=float(brng.uniform(-0.2, 0.2)), w=float(brng.uniform(4.8, 6.2)), tip=1))
BCUH = {k: hair.render(np.ascontiguousarray(v[..., ::-1]), BARH, I2, wmin=2.0)[..., ::-1] for k, v in BCUI.items()}


def bar_frame(i):
    """framed low: his face AND his hair-covered forearm at the bottom, so the drop reads as 'my arm!'"""
    k = "BCU-bliss" if i < TL.BAR_STUN else "BCU-stun"
    u = i / (TL.N_BAR - 1)
    z = 1.20 + 0.05 * u
    jolt = [-10, -5, -2, 0][i - TL.BAR_STUN] if 0 <= i - TL.BAR_STUN < 4 else 0        # a tiny head-back jolt on the drop
    return cam(BCUH[k], 450, 975 + jolt, z)


# ---- wide: his hand goes back for the brush (DA1 reach -> DA2 grip), the boy's small relieved sniff, nearly clean face ----
SNIFF = cv2.imread(str(F9 / "FA-sniff-clean.png")).astype(np.float32)
A_FA = np.array(json.load(open(F9 / "affines.json"))["A_FA"], np.float64)
SNIFFH = hair.draw(SNIFF, A_FA, groups=(2,), skip={"bridge", "lip"})                 # one stray lock left (edge_l)
SNIFFH = SNIFFH[..., ::-1]
hrng = np.random.default_rng(44)
HANG = []                                                             # hair on his hanging (kada) forearm in this wide
for n in range(16):
    t = hrng.uniform(0, 1)
    p = np.array([792.0, 1150.0]) + np.array([40.0, 160.0]) * t + np.array([hrng.uniform(-16, 16), 0])
    HANG.append(dict(c=list(p), ang=float(hrng.uniform(-1.4, 1.4)), L=float(hrng.uniform(14, 22)), bend=0.1, w=2.6, tip=1))


def wide2_frame(i):
    img = comp(P["S1-04Wr2"], SNIFFH, ELL_A)
    g2 = comp(img, *A_draw["DA2"])
    if i < TL.W2_GRIP:                                   # DA1's lowest rows (its brush base sits a little low) come from the DA2 frame,
        img = comp(img, *A_draw["DA1"])                  # or the padded band below smears red streaks
        img[1612:] = g2[1612:]
    else:
        img = g2
    t = ease(i / (TL.N_WIDE2 - 1))                      # as C: padded camera, brush above y 1500
    return camp(img, lerp(340, 335, t), lerp(1150, 1135, t), lerp(1.12, 1.16, t))


for fr in range(TOTAL):
    if fr < st["D"]:
        i = fr - st["C"]
        img = comp(comp(P["S1-04Wr2"], D["FA-sad"], ELL_A), *A_draw[C_F[i]])
        t = ease(i / (TL.N_C - 1))
        out = camp(img, lerp(340, 330, t), lerp(1150, 1130, t), lerp(1.12, 1.19, t))
    elif fr < st["last"]:
        i = fr - st["D"]
        t = ease(i / (TL.N_D - 1))
        out = cam(D["FD-up"], 400, 900, lerp(1.0, 1.05, t))
    elif fr < st["arm"]:
        i = fr - st["last"]
        if i < TL.L_SNEEZE:
            img = topper(LF[last_face(i)], i)
        else:
            img = sneeze_frame(i - TL.L_SNEEZE)
        t = ease(i / (TL.L_SNEEZE - 1)) if i < TL.L_SNEEZE else 1.0
        a = ease(min(max((i - 4) / 14, 0.0), 1.0))
        zc = 1.58 + 0.10 * min(max((i - TL.L_LAND) / (TL.L_SNEEZE - TL.L_LAND), 0.0), 1.0)
        tip = -14 * ease(min(max((i - TL.L_PRE1) / (TL.L_SNEEZE - TL.L_PRE1), 0.0), 1.0))
        cx, cy, z = lerp(lerp(480, 470, t), 478, a), lerp(lerp(800, 860, t), 1000, a) + tip, lerp(lerp(1.0, 1.06, t), zc, a)
        k = i - TL.L_SNEEZE
        if k >= 0:                       # AACHOO: the head jerks forward, the whole frame kicks (punch in + shake), then a slow pull back
            kick = [0.10, 0.07, 0.045, 0.03, 0.02, 0.012, 0.006, 0.0, 0.0, 0.0][min(k, 9)]
            shake = [(0, 26), (-9, -12), (7, 8), (-4, -5), (3, 3), (-1, -1), (0, 0), (0, 0), (0, 0), (0, 0)][min(k, 9)]
            w_ = ease(min(max(k - 1, 0) / 4, 1))                                     # then widen: his face + the barber's forearm
            z = lerp(zc * (1 + kick), 1.24, w_)
            cx, cy = lerp(478, 600, w_) + shake[0], lerp(986, 905, w_) + shake[1]
        out = cam(img, cx, cy, z)
    elif fr < st["bar"]:
        out = arm_frame(fr - st["arm"])
    elif fr < st["wide2"]:
        out = bar_frame(fr - st["bar"])
    else:
        out = wide2_frame(fr - st["wide2"])
    out.save(fdir / f"f{fr:04d}.png")

# ---------- pre: 02 insert, 03c (the wide 03W is cut), A ----------
pdir = OUT / "pre"
if pdir.exists():
    shutil.rmtree(pdir)
pdir.mkdir()
k = 0
ins = cv2.imread(str(FIN / "v10/draw/out/INS.png")).astype(np.float32)
_r = np.random.default_rng(5)
_ih = []
for c in [(292, 800), (372, 772), (334, 862), (408, 836), (262, 880), (430, 902), (318, 760)]:          # on the bristles
    _ih.append(dict(c=list(c), ang=float(_r.uniform(-1.2, 1.2)), L=float(_r.uniform(26, 38)), bend=float(_r.uniform(-0.15, 0.15)), w=3.0))
for c in [(470, 1186), (548, 1214), (612, 1258), (200, 1318), (520, 1300), (660, 1200)]:            # on the counter round the base
    _ih.append(dict(c=list(c), ang=float(_r.uniform(-0.5, 0.5)), L=float(_r.uniform(24, 36)), bend=float(_r.uniform(-0.15, 0.15)), w=3.0))
I2 = np.array([[1.0, 0, 0], [0, 1.0, 0]])
ins = hair.render(ins, _ih, I2)
DROP = [dict(c=[0, 0], ang=0.0, L=L, bend=0.14, w=w, tip=1, o=o) for L, w, o in ((62, 4.6, 0), (54, 4.0, 5), (46, 3.6, -5))]


def drop(i):
    """one cut hair drops from above the frame onto the counter right of the brush (it moves: everything moves)"""
    u = min(1.0, max(0.0, (i - TL.INS_DROP0) / (TL.INS_LAND - TL.INS_DROP0)))
    if i < TL.INS_DROP0:
        return []
    x = 560 + 40 * u + 18 * np.sin(2.4 * np.pi * u) * (1 - u)
    y = 430 + (1236 - 430) * u ** 1.5
    a = 0.1 + 1.6 * (1 - u) * np.cos(3 * u) if u < 1 else 0.12
    return [dict(h, c=[x - np.sin(a) * h["o"], y + np.cos(a) * h["o"]], ang=a + 0.04 * h["o"] / 5) for h in DROP]   # a small lock


for i in range(TL.N_INS):                                             # 02: as build.py (no face in the insert)
    t = ease(i / (TL.N_INS - 1))
    img = Image.fromarray(np.clip(hair.render(ins, drop(i), I2)[..., ::-1], 0, 255).astype(np.uint8))
    W, H = img.size
    cx, cy, z = lerp(400, 400, t), lerp(1000, 990, t), lerp(1.06, 1.16, t)
    w = W / z; h = w * OH / OW
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    img.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).save(pdir / f"f{k:04d}.png"); k += 1
CFILE = {"S03": "S03", "BUL": "BUL", "C-twitch": "C-twitch2", "C-up2": "C-up2"}
CLOSES = {n: padbottom(Image.open(F9 / f"{fn}.png").convert("RGB"), 120, 80) for n, fn in CFILE.items()}
CSEQ = expand(TL.CLOSE_SEQ)
assert len(CSEQ) == TL.N_CLOSE
P0, P1 = (17, 100, 1.04), (34, 160, 1.11)
for i in range(TL.N_CLOSE):
    t = ease(i / (TL.N_CLOSE - 1))
    x0c, y0c, zc = [lerp(P0[j], P1[j], t) for j in range(3)]
    for a, b in TL.SQUIRM:                       # v11: the squirm: a quick side-to-side wriggle (2-frame shimmy) with the effort face
        if a <= i < b:
            x0c += [-7, 7][((i - a) // 1) % 2]; y0c += [0, 3, 0, -2, 0, 2][(i - a) % 6]
    cam0(CLOSES[CSEQ[i]], x0c, y0c, zc).save(pdir / f"f{k:04d}.png"); k += 1
for i in range(TL.N_A):
    img = comp(plateA, *A_draw[A_F[i]])
    if i >= TL.A_HAPPY:                                         # joy arrives as the brush comes up (head locked, face swap)
        img = comp(img, D["FA-big"], ELL_A)
    t = ease(i / (TL.N_A - 1))
    camp(img, lerp(470, 330, t), lerp(1080, 900, t), lerp(1.12, 1.45, t)).save(pdir / f"f{k:04d}.png"); k += 1


json.dump(dict(fps=FPS, frames=TOTAL, shots={s: st[s] for s, _ in END}, pre=dict(frames=k)), open(OUT / "timing.json", "w"), indent=1)
print("ending", TOTAL, "frames; pre", k, "frames")
