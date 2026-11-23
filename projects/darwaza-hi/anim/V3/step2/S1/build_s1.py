"""Darwaza v3 step 2, Scene 1 (builder2): the approved S1 step 2 (anim/S1/build_step2.py, STEP2-NOTES.md) re-timed to
the v3b clock, S1-04/05/06 gone, plus SLOW 1 (her wave slowing and hanging as the taxi drives off).

Shots, joins, cameras: step 1 (build_v3.py) via seglib. The S1 step 2 drawings, mattes and face patches are reused
unchanged from anim/S1 (r/, m/, lipsync/, walk/fit.json; the S1 board frames are the same files they were made on).
New here: the mouth chart on the v3b voice (../states.json), the schedules below (reel frames, 30 fps), her wave
drawings (edits/wv1..3, hang: Codex edits of the 07b crop) and the lane without the taxi (edits/07c-nocar) so the taxi
can pull away. NOTES.md has the why.
Run: ../../../H/py build_s1.py [--strip T0 T1] [--frames t,..] [--jobs N]
"""
import importlib.util, json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
sys.path.insert(0, str(STEP2))
import seglib as G  # noqa: E402

PROJ = STEP2.parents[2]
S1D = PROJ / "anim/S1"
sys.path.insert(0, str(S1D))
# the old build_step2 imports the old slideshow (which reads konte v2 shots that v3 no longer has): give it a stand-in
# with only what it touches at import time (its own frame schedules are not used here)
import types  # noqa: E402
_ss = types.ModuleType("build_slideshow")
_ss.PROJ, _ss.FPS, _ss.W, _ss.H = PROJ, G.FPS, G.W, G.H
_ss.B = dict(G.B, chair=G.B["chair_s1"], clink1=0.0, clink2=0.0)
_ss.cos_ease, _ss.soft = G.V.cos_ease, G.V.soft
_ss.render_shot = lambda s, t: None
sys.modules["build_slideshow"] = _ss
_spec =importlib.util.spec_from_file_location("s1_step2_old", S1D / "build_step2.py")
O = importlib.util.module_from_spec(_spec)          # the approved S1 step 2: its loaded drawings and helpers
_spec.loader.exec_module(O)
L = O.L
FPS = G.FPS
B = G.B
PS = (941, 1672)
f = lambda t: round(t * FPS)                         # reel seconds -> reel frame

ST = json.load(open(STEP2 / "states.json"))["lines"]


def mouth(lid, n):
    l = ST[lid]
    i = n - l["first"]
    return l["states"][i] if 0 <= i < len(l["states"]) else 0


def talk(D, face, lid, n, patches=None):
    return O.paste(D, (patches or O.MOUTH)[face], mouth(lid, n))


comp = O.comp

# ---------------- S1-02: pats on the pat sounds, the time skip to b, the lift ----------------
PAT = {}
for t in (B["pat1"], B["pat2"]):                     # contact on the pat sound (10.997, 12.282)
    K = f(t)
    PAT.update({K - 7: "p02a-lift1", K - 6: "p02a-lift1", K - 5: "p02a-lift2", K - 4: "p02a-lift2",
                K - 3: "p02a-lift2", K - 2: "p02a-lift2", K - 1: "p02a-lift1"})
LIFTF = f(B["lift"])                                 # 403: b lands one frame before the lift sound, as approved
X02 = (LIFTF - 13, 7)                                # 390: 7-frame time skip a -> low1 (she is already kneeling)
LIFT = {LIFTF - 6 + i: ("p02b-low1" if i < 3 else "p02b-low2") for i in range(5)}


def p02a(n):
    D = O.K02A
    if n in PAT:
        D = comp(D, *O.P02[PAT[n]])
    return talk(D, "m02a", "S1b", n)


def p02b(n):
    D = O.K02B
    if n < LIFTF - 1:
        D = comp(D, *O.P02[LIFT.get(n, "p02b-low1")])
    return talk(D, "b02b", "S1c", n)


def plate02(n):
    k = G.V.cos_ease((n - X02[0]) / X02[1])
    if k <= 0:
        return p02a(n)
    if k >= 1:
        return p02b(n)
    return p02a(n) * (1 - k) + p02b(n) * k


# ---------------- S1-03: the sweater onto the chair, his hand leaves, her small smile ----------------
DRAPE = f(B["chair_s1"])                             # 514
OFF = f(B["hurt_hold"][1])                           # 596: the hurt hold ends, his hand lifts off


def plate03(n):
    if n < DRAPE:
        return comp(O.K03A, *O.P03["p03a-pre"])
    if n < OFF:
        return O.K03A
    if n <= OFF + 2:
        return O.I1
    if n <= OFF + 6:                                 # he turns away in one step; only the sweater settles (4 frames)
        k = G.V.cos_ease((n - OFF - 2) / 5)
        return comp(O.I2, O.I1 * (1 - k) + O.I2 * k, O.SWEATER)
    if n <= OFF + 7:
        return O.I2
    return O.K03B


# ---------------- S1-07: walk, wave over his shoulder, her laugh, SLOW 1, the taxi pulls away ----------------
K7B, K7C = L.frame("S1-07b"), L.frame("S1-07c")
CROP7 = (140, 660, 420, 1158)                        # the crop her edits are drawn on (anim/S1/prep7.py)
M07B_CROP = L.rgb(S1D / "work/m07b-crop.png")
MBC_CROP = L.rgb(S1D / "walk/Mbc.png")


def from_crop(edit, src_crop, base):
    x0, y0, x1, y1 = CROP7
    E = L.register(L.rgb(edit), src_crop, (200, 300, 760, 1672))
    E = np.asarray(Image.fromarray(np.clip(E, 0, 255).astype(np.uint8)).resize((x1 - x0, y1 - y0), Image.LANCZOS),
                   np.float32)
    F = base.copy()
    F[y0:y1, x0:x1] = E
    return F


ARMZ = (236, 640, 420, 905)                          # her raised right arm and hand (above her waist, right of her face)
FACEX = (205, 750, 312, 860)                         # her face: never taken from a wave drawing (the patch goes there)
_HB = O.HER["b"]
WAVE = {}
for k in ("wv1", "wv2", "wv3"):
    p = HERE / f"edits/{k}.png"
    F = from_crop(p, M07B_CROP, K7B)
    m = L.diffmask(F, K7B, ARMZ, thr=24, exclude=[FACEX], keep_largest=2, close=7, grow=3, feather=1.2)
    WAVE[k] = (F, m[..., None])
MBC = O.HER["bc"]
_hang = from_crop(HERE / "edits/hang.png", MBC_CROP, O.HER["bc"][0])
HANG = (_hang, np.maximum(MBC[1], L.diffmask(_hang, MBC[0], (200, 740, 320, 870), thr=16, close=7, grow=2,
                                             feather=1.2)[..., None]))

# the taxi: the lane without it (Codex) + the car cut out of 07c by the difference
NOCAR = L.register(L.rgb(HERE / "edits/07c-nocar.png"), K7C, (470, 950, 941, 1300))
CARZ = (470, 950, 941, 1300)
CARM = L.diffmask(K7C, NOCAR, CARZ, thr=20, close=11, grow=3, feather=1.0, keep_largest=1)
NOCAR = comp(K7C, NOCAR, CARM[..., None])                      # outside the car's matte every pixel stays 07c's own
CAR0 = f(25.55)                                      # pulls away after the car door (25.15)
CAR_PIVOT = (700.0, 1240.0)                          # about where the car's wheels touch the ground


def car_dx(n):
    if n <= CAR0:
        return 0.0
    s = (n - CAR0) / FPS
    return 125.0 * s * s                             # eases away, about 510 px by the end of the shot


def lane(n):
    dx = car_dx(n)
    if dx <= 0:
        return K7C
    s = 1 - 0.00022 * dx                             # along the kerb (up and right, away from us), a little smaller
    cx, cy = CAR_PIVOT
    M = np.float32([[s, 0, cx - s * cx + dx], [0, s, cy - s * cy - 0.10 * dx]])
    C = cv2.warpAffine(K7C, M, PS, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = cv2.warpAffine(CARM, M, PS, flags=cv2.INTER_LINEAR)
    return comp(NOCAR, C, a[..., None])


W0, W1_ = f(20.57), f(21.90)                         # the walk 617 to 657 (he turns over his shoulder at 21.90)
CYCLE = ["W1", "W2", "W3", "W2"]
FADE7 = (f(24.75), 12)                               # he has got in: his layer fades 24.75 to 25.15 (the car door)
WAVE0 = W1_ + 6                                      # 663: his wave over the shoulder
SLOW0 = f(B["slow1"][0])                             # 772: SLOW 1


def his_state(n):
    if n < W1_:
        d = "07a" if n < W0 + 3 else CYCLE[((n - W0 - 3) // 6) % 4]
        return d, G.V.soft((n - W0) / (W1_ - W0)) if n >= W0 else 0.0
    if n < W1_ + 3:
        return "R1", None
    if n < W1_ + 6:
        return "R2", None
    if n < WAVE0 + 45:
        return ("R3" if ((n - WAVE0) // 5) % 2 else "07b"), None
    return "07b", None


# her: 07a pose, Mab (arm higher) on his turn, then the wave (07b, wv1, wv2 on 5s) through her line; SLOW 1: the holds
# grow, the hand comes lower (wv3), down to shoulder height (Mbc) and hangs there; her smile fades (hang)
HER_SEQ = [("a", W1_), ("ab", W1_ + 4)]
n = W1_ + 4
cyc = ["b", "wv1", "b", "wv2"]
i = 0
while n < SLOW0:
    HER_SEQ.append((cyc[i % 4], min(n + 5, SLOW0)))
    n += 5
    i += 1
n = SLOW0
for d, hold in (("wv1", 5), ("b", 6), ("wv2", 7), ("b", 8), ("wv3", 8)):
    n += hold
    HER_SEQ.append((d, n))
HANG0 = n + 8
HER_SEQ += [("bc", HANG0), ("hang", 10 ** 6)]


def her_state(n):
    for d, end in HER_SEQ:
        if n < end:
            return d
    return "hang"


def plate07(n):
    D = lane(n)
    hs = her_state(n)
    if hs in ("a", "ab"):
        D = comp(D, *O.HER[hs])
        D = talk(D, "m07a", "S1e", n, O.FACE7)
    elif hs in ("b", "wv1", "wv2", "wv3"):
        D = comp(D, *_HB)
        if hs != "b":
            D = comp(D, *WAVE[hs])
        D = talk(D, "m07b", "S1e", n, O.FACE7)
    elif hs == "bc":
        D = comp(D, *MBC)
    else:
        D = comp(D, *HANG)
    d, u = his_state(n)
    C, a = O.HIS[d]
    if u is not None:
        F = np.array(O.FIT[d] + [[0, 0, 1]])
        s = 1 + (O.SAB - 1) * u
        c = O.A0 + (O.B0 - O.A0) * u
        P = np.array([[s, 0, c[0] - s * O.A0[0]], [0, s, c[1] - s * O.A0[1]], [0, 0, 1]])
        M = (P @ F)[:2]
        C = cv2.warpAffine(C, M, PS, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        a = cv2.warpAffine(a, M, PS, flags=cv2.INTER_LINEAR)
    k = 1 - G.V.cos_ease((n - FADE7[0]) / FADE7[1])
    if k <= 0:
        return D
    return comp(D, C, (a * k)[..., None])


# ---------------- S1-08: the door shuts on the door sound ----------------
O.SHUT = f(B["door_shut"])                           # 838 (plate08 reads this global)

PLATES = {"S1-02": plate02, "S1-03": plate03, "S1-07": plate07, "S1-08": O.plate08}

if __name__ == "__main__":
    print("her:", HER_SEQ[-8:], "hang from", HANG0, "slow from", SLOW0)
    G.main("S1", PLATES, HERE)
