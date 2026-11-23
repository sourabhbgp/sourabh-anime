"""Darwaza v3 step 2, the Hook (reel 0 to 6.45, H-07 held on as the handle under the 1.6 s dissolve into Scene 1).

Same shots, cuts, cameras and pushes as step 1 (anim/V3/build_v3.py); only what is drawn inside each shot changes
(composed on the 941x1672 plate before the camera, so the push is untouched):
  H-00  head turn = real in-betweens (Codex in-place edits r/e2..e5 from turn/guide6.png), no crossfade, through ONE
        fixed feathered mask (work/M00.png); the room outside is H-00b's. f0-7 H-00a, f8-9 e2 (eyes lead), f10-11 e3,
        f12-13 e4, f14-15 e5, f16 on H-00b. Lip sync from f16 on 'Sourabh?' (lips/h00b, 4 mouths, head locked).
  H-01  H-01b + lip sync on 'Aayi beta,' (lips/h01b).
  H-02  the run: r/c02..c08 (in-place edits of H-02a posed by the approved Hook run guide), each figure + reflection
        matted (work/m2-*) over ONE hall (H-02a, with r/empty.png only where her H-02a figure was), on twos: contacts
        H-02a 1.68 (f50), c05 1.93 (f58), H-02a 2.18 (f65), c02 on the cut.
  H-05  held (konte: one key, she is in the air).
  H-06  contact held 2 frames (f82-83), then the sink on twos: s2 f84, s3 f86, s4 f88, s5 f90, H-06b f92 (glasses on the
        floor 3.00 = f90), through ONE mask (work/M06.png), room = H-06b.
  H-07  a very slow push in (build_v3, polish r1); the feet shadows shift weight (3.55 to 3.75) and back (5.55 to
        5.80), the strip of light flickers as they move (4.95, 5.62, 6.70), one slow blink on bell 2 (4.35).
Run: ../../../H/py build_hook.py [--strip T0 T1] [--seg]
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import seglib as L  # noqa: E402

FPS = 30
FR = L.frame_img
R = lambda n: L.img(HERE / "r" / f"{n}.png")
M = lambda n: L.alpha(HERE / "work" / f"{n}.png")
FLAP = json.load(open(HERE.parent / "flap-v3b.json"))["states"]


def mouth_set(d):
    box = json.load(open(d / "box.json"))["box"]
    ms = []
    for i in range(4):
        m = np.asarray(Image.open(d / f"mouth{i}.png").convert("RGBA"), np.float32)
        ms.append((m[..., :3], m[..., 3:] / 255))
    return box, ms


def paste_mouth(D, mset, state):
    (x, y, s), ms = mset
    c, a = ms[state]
    if c.shape[0] != s:
        from cv2 import resize, INTER_AREA
        c = resize(c, (s, s), interpolation=INTER_AREA); a = resize(a, (s, s), interpolation=INTER_AREA)[..., None]
    D = D.copy()
    D[y:y + s, x:x + s] = c * a + D[y:y + s, x:x + s] * (1 - a)
    return D


def lip_state(n, o_words=()):
    """lipflap 0 closed, 1 half, 2 open, 3 wide -> mouths 0 closed, 1 slight, 2 aa, 3 o."""
    s = FLAP[n] if n < len(FLAP) else 0
    if s == 0:
        return 0
    if s == 1:
        return 1
    return 3 if any(a <= n / FPS < b for a, b in o_words) else 2


# ---------------- H-00 ----------------
A00, B00 = FR("H-00a"), FR("H-00b")
TURN = {k: R(k) for k in ("e2", "e3", "e4", "e5")}
M00 = M("M00")
LIP00 = mouth_set(HERE / "lips/h00b")
T_SCHED = {**{n: "a" for n in range(0, 8)}, 8: "e2", 9: "e2", 10: "e3", 11: "e3", 12: "e4", 13: "e4", 14: "e5", 15: "e5"}


def plate_h00(t):
    n = round(t * FPS)
    d = T_SCHED.get(n, "b")
    if d == "b":
        st = lip_state(n, o_words=[(0.58, 0.86)])
        if 16 <= n <= 20 and st == 0:
            st = 1                      # the 'S' of Sourabh: lips slightly parted (the turn ends on an opening mouth)
        D = paste_mouth(B00, LIP00, st)
    else:
        D = A00 if d == "a" else TURN[d]
    return D * M00 + B00 * (1 - M00)


# ---------------- H-01 ----------------
B01 = FR("H-01b")
LIP01 = mouth_set(HERE / "lips/h01b")


def plate_h01(t):
    n = round(t * FPS)
    return paste_mouth(B01, LIP01, lip_state(n))


# ---------------- H-02 ----------------
A02 = FR("H-02a")
MA = M("m2-H-02a")
BASE02 = A02 * (1 - MA) + R("empty") * MA
RUN = {"H-02a": (A02, MA), **{k: (R(k), M(f"m2-{k}")) for k in ("c02", "c03", "c04", "c05", "c06", "c07", "c08")}}
R_SCHED = {50: "H-02a", 51: "H-02a", 52: "c02", 53: "c02", 54: "c03", 55: "c03", 56: "c04", 57: "c05", 58: "c05",
           59: "c06", 60: "c06", 61: "c07", 62: "c07", 63: "c08", 64: "c08", 65: "H-02a", 66: "H-02a", 67: "c02"}


def plate_h02(t):
    n = round(t * FPS)
    D, a = RUN[R_SCHED.get(n, "H-02a" if n < 50 else "c02")]
    return D * a + BASE02 * (1 - a)


# ---------------- H-06 ----------------
A06, B06 = FR("H-06a"), FR("H-06b")
SINK = {k: R(k) for k in ("s2", "s3", "s4", "s5")}
M06 = M("M06")
S_SCHED = {82: "a", 83: "a", 84: "s2", 85: "s2", 86: "s3", 87: "s3", 88: "s4", 89: "s4", 90: "s5", 91: "s5"}


# Polish r2 (QA 8): on H-06b the glasses keep falling instead of hanging mid-air: cut out of H-06b (glasses_r1.py:
# the wall painted back, the sprite's alpha from the difference) and dropped 8, 20, 36 px on the last three frames.
GX0, GY0, GX1, GY1 = 480, 1150, 860, 1560
G_CROP = np.asarray(Image.open(HERE / "work/glass_crop.png"), np.float32)
G_CLEAN = np.asarray(Image.open(HERE / "work/glass_clean.png"), np.float32)
G_A = np.load(HERE / "work/glass_alpha.npy")
G_DROP = {92: 8, 93: 20, 94: 36}


def drop_glasses(P, dy):
    P = P.copy()
    sh = np.roll(G_CROP, dy, 0); a = np.roll(G_A, dy, 0)[..., None]
    sh[:dy] = G_CLEAN[:dy]; a[:dy] = 0
    P[GY0:GY1, GX0:GX1] = G_CLEAN * (1 - a) + sh * a
    return P


def plate_h06(t):
    n = round(t * FPS)
    d = S_SCHED.get(n, "a" if n < 82 else "b")
    room = drop_glasses(B06, G_DROP[n]) if n in G_DROP else B06
    D = A06 if d == "a" else room if d == "b" else SINK[d]
    return D * M06 + room * (1 - M06)


# ---------------- H-07 ----------------
B07 = FR("H-07")
EYES, ME = R("h07-eyes"), M("M07-eyes")
FEET, MF = R("h07-feet"), M("M07-feet")
F0, F1 = 3.55, 3.75                         # weight shift (a soft shadow change, same plate)
BLINK = {130: 0.5, 131: 1.0, 132: 1.0, 133: 1.0, 134: 0.5}   # bell 2 at 4.35 (f130.5): a slow blink


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# Polish r1 (the hold 5.5 to 12 s made alive): the feet shift back (5.55 to 5.80), the strip of light flickers as
# they move (two soft dips), and the very slow push in comes from build_v3 (H-07 cam 1.00 to 1.05).
F2, F3 = 5.55, 5.80
FLICK = [(4.95, 0.22), (5.62, 0.30), (6.70, 0.18)]      # (centre time, depth) of each dip in the strip's light
_lum = B07.mean(2)
_box = np.zeros_like(_lum); _box[1150:1340, 560:941] = 1
import cv2 as _cv2
STRIP = _cv2.GaussianBlur(((_lum > np.percentile(_lum[1150:1340, 560:941], 80)) * _box).astype(np.float32), (0, 0), 6)[..., None]


def flicker(t):
    return 1.0 - sum(d * np.exp(-((t - c) / 0.07) ** 2) for c, d in FLICK)


def plate_h07(t, feet=True):
    n = round(t * FPS)
    D = B07
    if feet:
        k = ease((t - F0) / (F1 - F0)) * (1 - ease((t - F2) / (F3 - F2)))
        if k > 0:
            D = D * (1 - MF * k) + FEET * (MF * k)
        f = flicker(t)
        if f < 0.999:
            D = D * (1 - STRIP * (1 - f))
    b = BLINK.get(n, 0.0)
    if b:
        D = D * (1 - ME * b) + EYES * (ME * b)
    return D


IDS = ["H-00", "H-01", "H-02", "H-05", "H-06", "H-07"]
FNS = {"H-00": plate_h00, "H-01": plate_h01, "H-02": plate_h02, "H-06": plate_h06, "H-07": plate_h07}

if __name__ == "__main__":
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        L.strip(IDS, FNS, float(sys.argv[i + 1]), float(sys.argv[i + 2]), HERE / "_strip")
    if "--seg" in sys.argv:
        print(L.render_segment("H", IDS, FNS, HERE.parent))
