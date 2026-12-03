#!/usr/bin/env python3
"""Ep 02 v9 betrayal B (80 f), from v6/B/build_B.py (same plate, arm drawings, strokes, flying hair):
- the boy's face changes per stroke (V9-BRIEF 4): to stroke 1 the smile (key); stroke 1 B-s1 (smile still there, eyes
  on the brush, slight confusion); stroke 2 B-s2 (the smile freezes and slips); stroke 3 FB-shock (jaw drops) with a
  quick push-in (the hit). B-s1/B-s2 are Codex in-place feature edits of the key (eyes, brows, mouth only).
- v9 clump hair on his face; the reframe of build_v6.py (frame up 110 px) is done here, plus the camera: slow push to
  stroke 3, then a 4-frame snap push-in toward his face that keeps the forearm strokes in frame.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v9/B/build_B9.py"""
import json
import sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
V6B = HERE.parents[1] / "v6/B"
sys.path.insert(0, str(HERE.parent))
import hair  # noqa: E402
import timeline9 as TL  # noqa: E402

N = 80
CONTACTS = [26, 42, 58]
rng = np.random.default_rng(11)


def load(n):
    return cv2.imread(str(V6B / "reg" / f"{n}.png")).astype(np.float32)


KEY = load("key")
CLEAN = load("P-clean")
D = {n: load(n) for n in ["DE1", "DE2", "DS1", "DS2", "DS3", "DS4", "FB-stun", "FB-shock"]}
for n in ("B-s1", "B-s2"):
    D[n] = cv2.imread(str(HERE.parent / f"faces/{n}-clean.png")).astype(np.float32)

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
FM.update({n: matte(D[n], FACE2, grow=4) for n in ["B-s1", "B-s2"]})

# stuck hair on the forearm: where key differs from the clean plate inside the band
hd = (np.abs(KEY - CLEAN).sum(2) > 40) & box(KEY.shape, BAND)
hd = ndi.binary_dilation(hd, iterations=2)
HAIRA = ndi.gaussian_filter(hd.astype(np.float32), 1.0)
XS = np.arange(KEY.shape[1])[None, :]

# ---------- timeline ----------
arm = ["DE1"] * 9 + ["DE2"] * 9 + ["key"] * 8                       # 0..25 forearm out, brush down
STROKE = ["DS1"] * 4 + ["DS2"] * 3 + ["DS3"] * 4 + ["DS4"] * 3 + ["key"] * 2   # 16 f, contact on the first frame
arm += STROKE * 2 + ["DS1"] * 4 + ["DS2"] * 3 + ["DS3"] * 10 + ["DS4"] * 5
assert len(arm) == N, len(arm)
assert all(arm[c] == "DS1" and arm[c - 1] != "DS1" for c in CONTACTS)
C1, C2, C3 = TL.CONTACTS
face = ["smile"] * C1 + ["s1"] * (C2 - C1) + ["s2"] * (C3 - C2) + ["shock"] * (N - C3)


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

SKIN = {}

out = HERE / "frames"
out.mkdir(exist_ok=True)
outp = HERE / "frames-post"
outp.mkdir(exist_ok=True)
UP = 110


def zoom(f):
    """(z, fx, fy): v6's slow 3.5 % push to stroke 3, then a 4-frame snap push-in toward the boy (the hit), slow drift after.
    fx, fy place the window (0 = left/top); the forearm and his face both stay in frame."""
    C3 = TL.CONTACTS[2]
    if f < C3:
        return 1.0 + 0.035 * f / (N - 1), 0.35, 0.6
    u = min(1.0, (f - C3) / 4.0)
    u = 1 - (1 - u) ** 3
    z0 = 1.0 + 0.035 * C3 / (N - 1)
    z = z0 + (1.30 - z0) * u + 0.025 * (f - C3) / (N - 1 - C3)
    return z, 0.35 * (1 - u), 0.6 + (1.0 - 0.6) * u      # window moves DOWN: his face rises clear of the bottom UI


def post(img, f):
    from PIL import Image
    im = Image.fromarray(np.clip(img[..., ::-1], 0, 255).astype(np.uint8))
    pad = Image.new("RGB", (1080, 1920 + UP))
    pad.paste(im.crop((0, 0, 1080, 1700)), (0, 0))
    pad.paste(im.crop((0, 1700, 1080, 1920)).resize((1080, 220 + UP), Image.BICUBIC), (0, 1700))
    z, fx, fy = zoom(f)
    w, h = 1080 / z, 1920 / z
    x0, y0 = (1080 - w) * fx, UP + (1920 - h) * fy
    pad.resize((1080, 1920), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).save(outp / f"f{f:04d}.png")
for f in range(N):
    lv = cleared(f)[None, :, None]
    img = KEY * (1 - HAIRA[..., None] * lv) + CLEAN * (HAIRA[..., None] * lv)
    a = arm[f]
    if a != "key":
        img = img * (1 - M[a]) + D[a] * M[a]
    if face[f] != "smile":
        n = {"s1": "B-s1", "s2": "B-s2", "shock": "FB-shock"}[face[f]]
        img = img * (1 - FM[n]) + D[n] * FM[n]
    if face[f] not in SKIN:   # skin of this expression (no hair inside an open mouth)
        SKIN[face[f]] = hair.auto_skin(img, A)
    img = hair.draw(img, A, skin=SKIN[face[f]], wmul=1.3, wmin=1.6)
    img = draw_parts(img, f)
    cv2.imwrite(str(out / f"f{f:04d}.png"), np.clip(img, 0, 255).astype(np.uint8))
    post(img, f)

# proof: outside the mattes and the forearm band, frames equal the key + face hair (checked on the arm-only frames)
json.dump({"frames": N, "stroke_contacts": CONTACTS, "cuts": [], "arm": arm, "face": face,
           "join_in": "../../v5/betrayal-frames/f0047.png", "join_out": "../../v5/betrayal-frames/f0120.png",
           "framing": "option (a): one closer shot, boy's head ~40% of frame width lower left, forearm level across the middle"},
          open(HERE / "timing.json", "w"), indent=1)

# 360 px strip of every drawing change + contacts
picks = [0, 18, 25, 26, 30, 36, 41, 42, 46, 52, 57, 58, 59, 60, 62, 79]
ims = [cv2.resize(cv2.imread(str(outp / f"f{i:04d}.png")), (360, 640), interpolation=cv2.INTER_AREA) for i in picks]
for im, i in zip(ims, picks):
    cv2.putText(im, str(i), (8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
rows = [np.hstack(ims[r * 8:(r + 1) * 8]) for r in range(2)]
(HERE / "look").mkdir(exist_ok=True)
cv2.imwrite(str(HERE / "look/strip-360.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("done", N, "frames")
