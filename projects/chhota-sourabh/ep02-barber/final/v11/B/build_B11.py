#!/usr/bin/env python3
"""Ep 02 v11 betrayal B (110 f, V11-BRIEF 2-3): wide (forearm out, stroke 1) > CLOSE ON THE BARBER (new sharp close
from the wide, draw/out/BCU.png: eyes shut, smug smile BCU-bliss, then the proud puff BCU-puff; stroke 2 heard) > close on
the boy (smile freezes; stroke 3 at the top of frame sweeps a real 7-strand CLUMP off the arm, it falls 15 frames onto
his face, he flinches) > jaw-drop close (26 f). v10 note: Ep 02 v10 betrayal B (98 f), from v9/B/build_B9.py (same plate, arm drawings, strokes, flying hair). v10 (V10-BRIEF 2-4):
- the barber enjoys his own arm: half-closed pleased eyes and a tiny smile from just after stroke 1 (BAR1), a proud puff
  of breath on the forearm after stroke 3 (BAR2); in-place edits of his face only; he never looks at the boy;
- cut structure: wide (forearm out, stroke 1) > CLOSE on the boy (stroke 1's confusion, stroke 2: the smile freezes, one
  swept hair drifts from the forearm onto his face, he flinches: S2-blink) > wide (stroke 3 + the barber's puff) >
  jaw-drop CLOSE, held 26 frames (v9: the jaw drop was a 4-frame push inside the wide);
- the swept hair stays on his face (hairmap10 group 4) in every later shot.
Hair on the boy in the closes is rendered at output resolution (camera affine composed with the face affine).
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v10/B/build_B10.py"""
import json
import sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
V6B = HERE.parents[1] / "v6/B"
V9F = HERE.parents[1] / "v9/faces"
V10F = HERE.parents[1] / "v10/faces"
V11F = HERE.parents[1] / "v11/faces"
sys.path.insert(0, str(HERE.parent))
import hair  # noqa: E402  (v10)
import timeline11 as TL  # noqa: E402

N = TL.N_B
CONTACTS = TL.CONTACTS
rng = np.random.default_rng(11)


def load(n):
    return cv2.imread(str(V6B / "reg" / f"{n}.png")).astype(np.float32)


KEY = load("key")
CLEAN = load("P-clean")
D = {n: load(n) for n in ["DE1", "DE2", "DS1", "DS2", "DS3", "DS4", "FB-stun", "FB-shock"]}
for n in ("B-s1", "B-s2"):
    D[n] = cv2.imread(str(V9F / f"{n}-clean.png")).astype(np.float32)
for n in ("S2-blink", "BAR1", "BAR2"):
    D[n] = cv2.imread(str(V10F / f"{n}-clean.png")).astype(np.float32)

ARM = (0, 360, 920, 1330)            # barber arms + brush
HEAD_BARBER = (700, 360, 1080, 720)  # his face never changes
BOY = (0, 1120, 480, 1920)           # the boy's head
BAND = (40, 925, 780, 1110)          # his outstretched forearm (stuck hair lives here)
FACE = (170, 1350, 480, 1665)        # boy's eyes, brows, mouth
KEYBRUSH = (360, 840, 540, 965)     # the key's own bristles (gone in every arm drawing)
BRUSH_X = {"DE2": 450, "DS1": 455, "DS2": 600, "DS3": 660, "DS4": 560, "key": 450}


def box(shape, b, val=True):
    z = np.zeros(shape[:2], bool)
    z[b[1]:b[3], b[0]:b[2]] = val
    return z


def matte(d, zone, exclude=(), thr=45, grow=7, feather=2.5, keep=None):
    diff = np.abs(d - KEY).sum(2) > thr
    z = box(d.shape, zone)
    for e in exclude:
        z &= ~box(d.shape, e)
    if keep is not None:
        z |= keep & box(d.shape, zone)
    m = ndi.binary_opening(diff & z, iterations=1)
    lab, n = ndi.label(m)
    if n:
        s = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(s > 150)[0])
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=6))
    m = ndi.binary_dilation(m, iterations=grow) & z
    return np.clip(ndi.gaussian_filter(m.astype(np.float32), feather) * 1.6, 0, 1)[..., None]


# arm mattes: the forearm band is excluded except a window round the brush (the drawing's own arm hair stays out)
M = {}
for n in ["DE2", "DS1", "DS2", "DS3", "DS4"]:
    bx = BRUSH_X[n]
    win = box(KEY.shape, (bx - 95, BAND[1], bx + 95, BAND[3]))
    M[n] = matte(D[n], ARM, [HEAD_BARBER, BOY, BAND], keep=(win | box(KEY.shape, KEYBRUSH)) & ~box(KEY.shape, BOY))
M["DE1"] = matte(D["DE1"], ARM, [HEAD_BARBER, BOY])   # whole arm moves
FM = {n: matte(D[n], FACE, grow=4) for n in ["FB-stun", "FB-shock"]}
FACE2 = (120, 1290, 530, 1700)                # s1/s2: brows and the sweat drop reach a little further
FM.update({n: matte(D[n], FACE2, grow=4) for n in ["B-s1", "B-s2", "S2-blink"]})
BARZ = (600, 380, 1080, 760)                  # barber face + the puff lines toward his forearm
FM.update({n: matte(D[n], BARZ, grow=4) for n in ["BAR1", "BAR2"]})

# stuck hair on the forearm: where key differs from the clean plate inside the band
hd = (np.abs(KEY - CLEAN).sum(2) > 40) & box(KEY.shape, BAND)
hd = ndi.binary_dilation(hd, iterations=2)
HAIRA = ndi.gaussian_filter(hd.astype(np.float32), 1.0)
XS = np.arange(KEY.shape[1])[None, :]

# ---------- timeline ----------
arm = ["DE1"] * 9 + ["DE2"] * 9 + ["key"] * 12                      # 0..29 forearm out, brush down
STROKE = ["DS1"] * 4 + ["DS2"] * 3 + ["DS3"] * 4 + ["DS4"] * 3 + ["key"] * 2   # 16 f, contact on the first frame
arm += STROKE * 2 + ["DS1"] * 4 + ["DS2"] * 3 + ["DS3"] * 10 + ["DS4"] * 5 + ["key"] * (N - 30 - 32 - 22)
assert len(arm) == N, len(arm)
assert all(arm[c] == "DS1" and arm[c - 1] != "DS1" for c in CONTACTS)
C1, C2, C3 = TL.CONTACTS
face = ["smile"] * C1 + ["s1"] * (TL.B_S2 - C1) + ["s2"] * (TL.B_CUT3 - TL.B_S2) + ["shock"] * (N - TL.B_CUT3)
for f in range(TL.B_BLINK0, TL.B_BLINK1):
    face[f] = "blink"                                                  # flinch: the swept hair lands on his face
bar = ["key"] * N
for f in range(TL.B_BAR1, N):
    bar[f] = "BAR1"
SHOT = ["wide" if f < TL.B_CUT1 else "barber" if f < TL.B_CUT2 else "close" for f in range(N)]
# the barber close: a sharp redraw of the wide's barber (BCU), his face only changes
BCU = {k: cv2.imread(str(V11F / f"{k}-clean.png")).astype(np.float32) for k in ("BCU-bliss", "BCU-puff")}


def barber_close(f):
    from PIL import Image
    k = "BCU-bliss" if f < TL.B_PUFF0 else "BCU-puff"
    u = (f - TL.B_CUT1) / (TL.B_CUT2 - TL.B_CUT1 - 1)
    im = Image.fromarray(np.clip(BCU[k][..., ::-1], 0, 255).astype(np.uint8))
    W, H = im.size
    z = 1.16 + 0.07 * u
    w = W / z; h = w * 1920 / 1080
    cx, cy = 440.0, 720.0 - 20 * u
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    return np.asarray(im.resize((1080, 1920), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)))[..., ::-1].astype(np.float32)


def cleared(f):
    """0..1 per column: how much forearm hair is gone at frame f (each stroke wipes kada -> brush)."""
    lv = np.zeros(KEY.shape[1], np.float32)
    amount = [0.5, 0.8, 1.0]
    for i, c in enumerate(CONTACTS):
        if f < c:
            break
        t = f - c
        reach = 380 + min(1.0, t / 10.0) * (BRUSH_X["DS3"] + 60 - 380)   # front of the sweep
        on = (np.arange(KEY.shape[1]) >= 370) & (np.arange(KEY.shape[1]) <= reach)
        lv[on] = np.maximum(lv[on], amount[i])
    return lv


# flying cut hair: bits leave the top of the forearm behind the brush, flick up, drift right, fall
parts = []
for si, c in enumerate(CONTACTS):
    for k in range([9, 7, 5][si]):
        birth = c + int(rng.integers(0, 10))
        bx = 400 + (birth - c) / 10.0 * (BRUSH_X["DS3"] - 380)
        x0 = bx - rng.uniform(0, 70)
        y0 = rng.uniform(940, 975)
        for h in range(int(rng.integers(1, 4))):
            parts.append(dict(b=birth, x=x0 + rng.uniform(-8, 8), y=y0 + rng.uniform(-5, 5), vx=rng.uniform(-1.5, 5),
                              vy=rng.uniform(-9, -3), ang=rng.uniform(0, np.pi), spin=rng.uniform(-0.3, 0.3),
                              L=rng.uniform(7, 13)))
boymask = box(KEY.shape, BOY) | box(KEY.shape, (0, 1640, 720, 1920))


def draw_parts(img, f):
    lay = np.zeros(img.shape[:2], np.float32)
    for p in parts:
        age = f - p["b"]
        if age < 0:
            continue
        x, y, vx, vy, a = p["x"], p["y"], p["vx"], p["vy"], p["ang"]
        for _ in range(age):
            vx *= 0.93; vy = vy * 0.93 + 1.0; x += vx + 0.8 * np.sin(a * 3); y += vy; a += p["spin"]
        if y > 1900:
            continue
        dx, dy = np.cos(a) * p["L"] / 2, np.sin(a) * p["L"] / 2
        cv2.line(lay, (int((x - dx) * 4), int((y - dy) * 4)), (int((x + dx) * 4), int((y + dy) * 4)), 1.0, 3,
                 cv2.LINE_AA, shift=2)
    lay[boymask] = 0
    lay = lay[..., None]
    return img * (1 - 0.9 * lay) + np.array([30, 24, 26], np.float32) * 0.9 * lay


LM = [(272, 1486), (400, 1435), (375, 1568)]   # amber eye, brown eye, mouth on the locked head
A = hair.affine(LM)
HM = hair.load()
SPECK = [h for h in HM["hairs"] if h["g"] == 4]
SP_LAND = A[:, :2] @ np.array(SPECK[0]["c"]) + A[:, 2]                # key px where the swept hair settles
SP_START = np.array([470.0, 1000.0])                                   # leaves the top of the forearm at stroke 2
SKIN = {}


def kept(img, state, groups):
    """the face's hairs (map space) that sit on this expression's skin (hair.draw's rule), so they can be rendered at any camera"""
    if state not in SKIN:
        SKIN[state] = hair.auto_skin(img, A)
    sk = SKIN[state]
    Hh, Ww = sk.shape
    on = lambda q: 0 <= int(q[0]) < Ww and 0 <= int(q[1]) < Hh and bool(sk[int(q[1]), int(q[0])])
    out = []
    for h in hair.select(HM, 1.0, (), groups):
        p = hair.pts(h, 5) @ A[:, :2].T + A[:, 2]
        ok = (on(p[0]) or on(p[-1])) if h.get("name", "").startswith("edge") else (on(p[2]) and (on(p[0]) or on(p[-1])))
        if ok or h["g"] == 4:
            out.append(h)
    return out


UP = 110


def wide_cam(f):
    """v9 post(): bottom band stretched (frame up UP px), slow 3.5 % push; returns (PIL image builder args)"""
    z = 1.0 + 0.035 * f / (N - 1)
    return z, 0.35, 0.6


def post_wide(img, f):
    from PIL import Image
    im = Image.fromarray(np.clip(img[..., ::-1], 0, 255).astype(np.uint8))
    pad = Image.new("RGB", (1080, 1920 + UP))
    pad.paste(im.crop((0, 0, 1080, 1700)), (0, 0))
    pad.paste(im.crop((0, 1700, 1080, 1920)).resize((1080, 220 + UP), Image.BICUBIC), (0, 1700))
    z, fx, fy = wide_cam(f)
    w, h = 1080 / z, 1920 / z
    x0, y0 = (1080 - w) * fx, UP + (1920 - h) * fy
    return np.asarray(pad.resize((1080, 1920), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)))[..., ::-1].astype(np.float32)


def close_M(f):
    """key -> output affine for the two closes on the boy (window kept inside the key plate)"""
    if f < TL.B_CUT3:
        u = (f - TL.B_CUT2) / (TL.B_CUT3 - TL.B_CUT2 - 1)
        z, cx = 1.72 + 0.08 * u, 330.0
    else:
        k = f - TL.B_CUT3
        snap = 1 - (1 - min(1.0, k / 3.0)) ** 3                      # the hit: a 3-frame snap in, then a slow push
        z, cx = 1.86 + 0.12 * snap + 0.06 * k / (N - TL.B_CUT3), 335.0
    w, h = 1080 / z, 1920 / z
    x0 = min(max(cx - w / 2, 0), 1080 - w); y0 = 1920 - h
    return np.array([[z, 0, -x0 * z], [0, z, -y0 * z]], np.float64)


def compose(M, Af):
    return np.hstack([M[:, :2] @ Af[:, :2], (M[:, :2] @ Af[:, 2] + M[:, 2])[:, None]])


def halo(o, hs, M, wmin):
    """a pale halo under a flying lock so it reads over black hair (as the topper in the last shot)"""
    keep = hair.BODY_C.copy(), hair.SHEEN_C.copy(), hair.SHADOW_C.copy()
    hair.BODY_C[:] = hair.SHEEN_C[:] = hair.SHADOW_C[:] = (225, 232, 240)
    o = hair.render(o, hs, M, wmin=wmin * 2.5, wmul=2.6, opacity=[0.85] * len(hs))
    hair.BODY_C[:], hair.SHEEN_C[:], hair.SHADOW_C[:] = keep
    return hair.render(o, hs, M, wmin=wmin)


def speck_key(f):
    """the swept hair in key px (before it settles): drifts down-left from the forearm, turning, onto his face"""
    u = (f - TL.B_SPECK0) / (TL.B_SPECK_LAND - TL.B_SPECK0)
    p = SP_START + (SP_LAND - SP_START) * np.array([u ** 0.8, u ** 1.4]) + np.array([20 * np.sin(np.pi * u), 0])
    s = 1.0 / np.sqrt(abs(np.linalg.det(A[:, :2]))); a = 1.6 * (1 - u)   # nearer the lens up high
    c0 = np.mean([h["c"] for h in SPECK], 0)
    out = []
    for h in SPECK:
        v = (np.array(h["c"]) - c0) / s
        v = np.array([np.cos(a) * v[0] - np.sin(a) * v[1], np.sin(a) * v[0] + np.cos(a) * v[1]])
        g = 1.0 + 1.5 * (1 - u) ** 0.7                                        # v11: a real clump, big in the air
        out.append(dict(h, c=[float(p[0] + v[0] * g), float(p[1] + v[1] * g)], ang=h["ang"] + a, L=h["L"] / s * g, w=h["w"] / s * 1.5 * g))
    return out


out = HERE / "frames-post"
out.mkdir(exist_ok=True)
for p in out.glob("f*.png"):
    p.unlink()
I2 = np.array([[1.0, 0, 0], [0, 1.0, 0]])
for f in range(N):
    lv = cleared(f)[None, :, None]
    img = KEY * (1 - HAIRA[..., None] * lv) + CLEAN * (HAIRA[..., None] * lv)
    a = arm[f]
    if a != "key":
        img = img * (1 - M[a]) + D[a] * M[a]
    if bar[f] != "key":
        img = img * (1 - FM[bar[f]]) + D[bar[f]] * FM[bar[f]]
    if face[f] != "smile":
        n = {"s1": "B-s1", "s2": "B-s2", "blink": "S2-blink", "shock": "FB-shock"}[face[f]]
        img = img * (1 - FM[n]) + D[n] * FM[n]
    groups = (1, 2, 4) if f >= TL.B_SPECK_LAND else (1, 2)
    hs = kept(img, face[f], groups)
    img = draw_parts(img, f)
    if SHOT[f] == "barber":
        o = barber_close(f)
    elif SHOT[f] == "wide":
        o = hair.render(img, hs, A, wmul=1.3, wmin=1.6)
        if TL.B_SPECK0 <= f < TL.B_SPECK_LAND:
            o = halo(o, speck_key(f), I2, 1.6)
        o = post_wide(o, f)
    else:
        Mc = close_M(f)
        o = cv2.warpAffine(np.clip(img, 0, 255).astype(np.uint8), Mc[:2], (1080, 1920), flags=cv2.INTER_LANCZOS4,
                           borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        o = hair.render(o, hs, compose(Mc, A), wmin=2.4, wmul=1.35)
        if TL.B_SPECK0 <= f < TL.B_SPECK_LAND:
            o = halo(o, speck_key(f), Mc, 3.0)
    cv2.imwrite(str(out / f"f{f:04d}.png"), np.clip(o, 0, 255).astype(np.uint8))

json.dump({"frames": N, "stroke_contacts": CONTACTS, "cuts": [TL.B_CUT1, TL.B_CUT2, TL.B_CUT3], "arm": arm, "face": face, "barber": bar,
           "shot": SHOT}, open(HERE / "timing.json", "w"), indent=1)
picks = [0, 30, 35, 38, 46, 50, 54, 57, 62, 66, 70, 74, 77, 79, 84, 109]
ims = [cv2.resize(cv2.imread(str(out / f"f{i:04d}.png")), (360, 640), interpolation=cv2.INTER_AREA) for i in picks]
for im, i in zip(ims, picks):
    cv2.putText(im, str(i), (8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
(HERE / "look").mkdir(exist_ok=True)
cv2.imwrite(str(HERE / "look/strip-360.jpg"), np.vstack([np.hstack(ims[r * 8:(r + 1) * 8]) for r in range(2)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("done", N, "frames")
