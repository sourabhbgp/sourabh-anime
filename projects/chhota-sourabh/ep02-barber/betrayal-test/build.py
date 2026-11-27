#!/usr/bin/env python3
"""Betrayal test (ep 02): composite locked plates + per-drawing tight mattes, hair particles, push-ins -> frames.
Run with .venv-parler python. Plates/drawings are in reg/ (registered by reg.py). Writes frames/ and checks.json."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

HERE = Path(__file__).parent
B = HERE / "../board/frames"
FPS, OW, OH = 30, 1080, 1920
rng = np.random.default_rng(7)


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def matte(d, p, zone, exclude=(), thr=45, grow=7, feather=2.5):
    """Tight matte: where drawing d differs from plate p, inside zone (x0,y0,x1,y1), minus exclude boxes."""
    diff = np.abs(d - p).sum(2) > thr
    z = np.zeros(diff.shape, bool)
    x0, y0, x1, y1 = zone
    z[y0:y1, x0:x1] = True
    for (a, b, c, e) in exclude:
        z[b:e, a:c] = False
    m = diff & z
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m)  # drop specks: keep components over 150 px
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


# ---------- plates, drawings, mattes ----------
R = HERE / "reg"
P = {k: load(B / f"{k}.png") for k in ["S1-04Wr2", "S1-05r1", "S1-07r1", "S1-06r1"]}
P["P2"] = load(R / "P2-clean.png")
D = {k: load(R / f"{k}.png") for k in ["DA1", "DA2", "DA3", "FA", "FA-happy", "DB0", "DB1", "DB2", "DB3", "FB",
                                        "FB-happy", "FB-stun", "DC1", "DC2", "FC", "FC-down", "FD", "FD-up"]}

# Shot A plate = Wr2 with the hairy face; brush/arm zone excludes the boy's head
FACE_A = (150, 560, 470, 935)
ARM_A = (200, 880, 800, 1640)
plateA = comp(P["S1-04Wr2"], D["FA"], matte(D["FA"], P["S1-04Wr2"], FACE_A, grow=4))
faceA_happy = matte(D["FA-happy"], P["S1-04Wr2"], FACE_A, grow=4)
A_draw = {k: (D[k], matte(D[k], P["S1-04Wr2"], ARM_A, [FACE_A])) for k in ["DA1", "DA2", "DA3"]}

# Shot B plate = P2 clean (no air hair, clean arm) + the ORIGINAL arm hairs faded per stroke + face
FACE_B = (110, 700, 410, 1015)
ARM_B = (360, 540, 945, 1060)
ARMHAIR = (520, 690, 900, 860)  # his left forearm box
faceB = {k: matte(D[k], P["S1-05r1"], FACE_B, grow=4) for k in ["FB", "FB-happy", "FB-stun"]}
hairdiff = (np.abs(P["S1-05r1"] - P["P2"]).sum(2) > 40)
hz = np.zeros(hairdiff.shape, bool); hz[ARMHAIR[1]:ARMHAIR[3], ARMHAIR[0]:ARMHAIR[2]] = True
armhair_a = ndi.gaussian_filter((ndi.binary_dilation(hairdiff & hz, iterations=2)).astype(np.float32), 1.0)[..., None]
B_draw = {k: (D[k], matte(D[k], P["P2"], ARM_B, [FACE_B])) for k in ["DB0", "DB1", "DB2", "DB3"]}
B_draw["P2"] = (P["P2"], np.zeros_like(armhair_a))

# Shot C plate = 07r1 + face
FACE_C = (90, 640, 370, 945)
ARM_C = (60, 860, 720, 1560)
faceC = {k: matte(D[k], P["S1-07r1"], FACE_C, grow=4) for k in ["FC", "FC-down"]}
C_draw = {k: (D[k], matte(D[k], P["S1-07r1"], ARM_C, [FACE_C])) for k in ["DC1", "DC2"]}

# ---------- timeline ----------
# shot: (name, frames)
A_SEQ = [("DA1", 10), ("DA2", 6), ("DA3", 4), ("Wr2", 28)]                       # 48 f, grab contact at f10
STROKE = [("DB0", 4), ("DB1", 2), ("P2", 2), ("DB2", 2), ("DB3", 6)]             # 16 f per stroke
B_SEQ = [("P2", 10)] + STROKE * 3 + [("DB3", 4), ("P2", 10)]                     # 72 f
C_SEQ = [("DC1", 8), ("07", 14), ("DC2", 14)]                                    # 36 f, set-down at f8
D_LEN, E_LEN = 27, 36
SHOTS = [("A", 48), ("B", 72), ("C", 36), ("D", D_LEN), ("E", E_LEN)]
starts = np.cumsum([0] + [n for _, n in SHOTS])
T = {s: int(st) for (s, _), st in zip(SHOTS, starts)}
TOTAL = int(starts[-1])


def expand(seq):
    out = []
    for k, n in seq:
        out += [k] * n
    return out


A_F, B_F, C_F = expand(A_SEQ), expand(B_SEQ), expand(C_SEQ)
stroke_contacts = [T["B"] + 10 + i * 16 for i in range(3)]  # DB0 frames = bristles land at the elbow

# ---------- hair particles (shot B, plate coords) ----------
FLOOR_Y = 1445


def path_x(k):  # brush x along the forearm for each stroke drawing
    return {"DB0": 820, "DB1": 760, "P2": 700, "DB2": 640, "DB3": 520}[k]


parts = []
for si in range(3):
    t0 = 10 + si * 16
    n_clumps = [9, 7, 5][si]
    for c in range(n_clumps):
        birth = t0 + 4 + int(rng.integers(0, 11))
        x = path_x(B_F[birth]) - rng.uniform(10, 40)
        y = rng.uniform(772, 800)
        vx = rng.uniform(-8, -3)
        vy = rng.uniform(-3, 1.5)
        for h in range(rng.integers(2, 5)):  # a clump = 2-4 bits close together
            parts.append(dict(b=birth, x=x + rng.uniform(-10, 10), y=y + rng.uniform(-6, 6), vx=vx + rng.uniform(-1.5, 1.5),
                              vy=vy + rng.uniform(-1.5, 1.5), ang=rng.uniform(0, np.pi), spin=rng.uniform(-0.35, 0.35),
                              L=rng.uniform(10, 18), drag=rng.uniform(0.9, 0.95)))


def draw_hair(img, f):
    """f = frame index inside shot B. Bits fly left/down with drag + gravity + flutter, rest on the floor."""
    im = Image.fromarray(img.astype(np.uint8))
    dr = ImageDraw.Draw(im)
    for p in parts:
        age = f - p["b"]
        if age < 0:
            continue
        x, y, vx, vy, ang = p["x"], p["y"], p["vx"], p["vy"], p["ang"]
        for i in range(age):
            vx *= p["drag"]; vy = vy * 0.97 + 1.1
            vy = min(vy, 9.0)
            x += vx + np.sin(i * 0.5 + p["ang"] * 3) * 1.2
            y += vy
            ang += p["spin"] * (0.2 if y >= FLOOR_Y else 1)
            if y >= FLOOR_Y:
                y = FLOOR_Y + (p["ang"] * 7) % 12
                vx = vy = 0
        L = p["L"]
        dx, dy = np.cos(ang) * L / 2, np.sin(ang) * L / 2
        mx, my = x - dy * 0.25, y + dx * 0.25  # slight curve via a mid point
        dr.line([(x - dx, y - dy), (mx, my), (x + dx, y + dy)], fill=(22, 18, 20), width=3, joint="curve")
    return np.asarray(im, np.float32)


# ---------- camera ----------
def ease(t):
    return t * t * (3 - 2 * t)


def cam(img, cx, cy, z):
    H, W = img.shape[:2]
    w = W / z; h = w * OH / OW
    if h > H:
        h = H; w = h * OW / OH
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return im.resize((OW, OH), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))


def lerp(a, b, t):
    return a + (b - a) * t


checks = {}
out = HERE / "frames"
out.mkdir(exist_ok=True)
for f in range(TOTAL):
    if f < T["B"]:
        i = f - T["A"]; k = A_F[i]
        img = plateA.copy()
        if k != "Wr2":
            d, a = A_draw[k]; img = comp(img, d, a)
            if k == "DA3":
                pass
        if i >= 22:  # joy arrives as the brush comes up
            img = comp(img, D["FA-happy"], faceA_happy)
        t = ease(i / 47)
        fr = cam(img, lerp(470, 330, t), lerp(1080, 900, t), lerp(1.12, 1.45, t))
    elif f < T["C"]:
        i = f - T["B"]; k = B_F[i]
        img = P["P2"].copy()
        done = sum(1 for c in stroke_contacts if f >= c + 12)  # strokes finished
        keep = [1.0, 0.55, 0.2, 0.0][done]
        img = comp(img, P["S1-05r1"], armhair_a * keep)
        d, a = B_draw[k]; img = comp(img, d, a)
        face = "FB-happy" if i < 13 else "FB-stun"
        img = comp(img, D[face], faceB[face])
        img = draw_hair(img, i)
        t = ease(i / 71)
        fr = cam(img, lerp(515, 505, t), lerp(880, 870, t), lerp(1.18, 1.26, t))
    elif f < T["D"]:
        i = f - T["C"]; k = C_F[i]
        img = comp(P["S1-07r1"], D["FC"], faceC["FC"])
        if k != "07":
            d, a = C_draw[k]; img = comp(img, d, a)
        t = ease(i / 35)
        fr = cam(img, lerp(330, 300, t), lerp(1080, 1060, t), lerp(1.3, 1.4, t))
    elif f < T["E"]:
        i = f - T["D"]
        img = D["FD-up"]
        t = ease(i / (D_LEN - 1))
        fr = cam(img, 400, 900, lerp(1.0, 1.07, t))
    else:
        i = f - T["E"]
        img = comp(P["S1-07r1"], D["FC-down"], faceC["FC-down"])
        d, a = C_draw["DC2"]; img = comp(img, d, a)
        t = ease(i / (E_LEN - 1))
        fr = cam(img, lerp(300, 250, t), lerp(1100, 1060, t), lerp(1.4, 1.62, t))
    fr.save(out / f"f{f:04d}.png")

json.dump(dict(total_frames=TOTAL, shots=T, stroke_contacts=stroke_contacts, grab=T["A"] + 10,
               setdown=T["C"] + 8, fps=FPS), open(HERE / "timing.json", "w"), indent=1)
# mask audit: pixels changed vs the shot plate outside the mattes must be 0
for nm, dct, base in [("A", A_draw, plateA), ("B", B_draw, P["P2"]), ("C", C_draw, P["S1-07r1"])]:
    for k, (d, a) in dct.items():
        res = comp(base, d, a)
        out_m = a[..., 0] < 0.001
        checks[f"{nm}:{k}"] = dict(diff_outside=float(np.abs(res - base).sum(2)[out_m].max()),
                                   matte_px=int((a[..., 0] > 0.5).sum()))
json.dump(checks, open(HERE / "checks.json", "w"), indent=1)
for nm, (d, a) in {**A_draw, **{"B" + k: v for k, v in B_draw.items()}, **C_draw}.items():
    Image.fromarray((a[..., 0] * 255).astype(np.uint8)).save(HERE / "masks" / f"{nm}.png")
print("frames", TOTAL, T)
