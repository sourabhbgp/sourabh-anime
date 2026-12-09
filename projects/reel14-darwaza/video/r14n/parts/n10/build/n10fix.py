"""r14n package n10: scene 10 round 2, on top of the r14l chain + r14m's s10 fixes (s10fix.py). Keyed to r14m frames.

frame(fm) renders r14m frame fm. Every frame is a chain frame (r14l = fm + 12); the re-staged frames swap the plate,
camera and layer tag inside the chain's own view call, so push, lamp, moths, grade and fade stay the chain's.
  1+2  two-shot [3431, 3572): wide (laugh) > her close "Mera Beta?" (S10-09b, charted) > his face breaking (S10-10b,
       features) > a closer shot of her on "itna sa hai" (the same two-shot plate, camera 1.5x, hand pats twice).
       His hand-to-trolley move (the coat pop) now falls inside the cut-ins: it happens off screen.
  3    rise out of the bow [3844, 3858) (2 drawings, his region only) and the pallu wipe in the "Ghar jaiye" two-shot
       (2 region drawings on threes, two strokes).
  4    the chair rise at "Mera Beta aa gaya!" (3 drawings).
  5    2:04 insert redrawn wider (his sleeve, watch, shoulder, scarf), the hand slides off in 3 drawings, slower.
  6    last picture: a big sob heave (2 drawings on fours) and a slow pull-back from 1.22 to 1.0.
"""
import math
from pathlib import Path

import cv2
import numpy as np
import scipy.ndimage as nd
from PIL import Image

import s10fix
from s10fix import rgb, feather, ell_mask, paste, crop_back

PRJ = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza")
PKG = PRJ / "video/r14n/parts/n10"
RAW = PKG / "art/raw"
PW, PH = 1440, 2559
RENDER_L = [None]
CURM = [None]
C = {}
LOG = {}
L_ = [None]


def have(n):
    return (RAW / f"{n}.png").exists()


def dmask(a, b, thr, region, close=4, minpix=150, fill=True, grow=0):
    d = cv2.GaussianBlur(np.abs(a - b).max(2), (0, 0), 1.5) > thr
    d &= region
    d = nd.binary_closing(d, iterations=close)
    if fill:
        d = nd.binary_fill_holes(d)
    lab, n = nd.label(d)
    if n:
        sz = nd.sum(d, lab, range(1, n + 1))
        d = np.isin(lab, 1 + np.where(sz >= minpix)[0])
    if grow:
        d = nd.binary_dilation(d, iterations=grow) & region
    return d


def box_mask(x0, y0, x1, y1):
    m = np.zeros((PH, PW), bool)
    m[y0:y1, x0:x1] = True
    return m


def full(png):
    return rgb(png, (PW, PH))


def load(n):
    return L_[0].R8.load(n)


# ------------------------------------------------------------------ the shot list of the re-staged two-shot
# her laugh 3438-3462, "Mera Beta?" 3466-3500, "Woh toh" 3517-3534, "itna sa hai" 3537-3561 (voice stem, r14m clock)
TS_A = (3431, 3462)     # wide, chain as r14m
TS_B = (3462, 3504)     # her close (S10-09b)
TS_D = (3504, 3528)     # his face (S10-10b)
TS_C = (3528, 3572)     # her, closer, same two-shot plate

# her mouth on S10-09b (C closed smile, M mid, O round, A open), charted on stems-r14m-voice.wav
CHART_B = {}
for a, b, s in [(3462, 3468, "C"), (3468, 3471, "M"), (3471, 3475, "A"), (3475, 3477, "M"), (3477, 3479, "A"),
                (3479, 3480, "M"), (3480, 3485, "A"),
                (3485, 3487, "C"), (3487, 3491, "M"), (3491, 3493, "M"), (3493, 3498, "A"), (3498, 3501, "M"),
                (3501, 3504, "C")]:
    for f in range(a, b):
        CHART_B[f] = s
EYES_B = {}                         # fond from the end of "Beta?" (after the line), with one blink
for f in range(3496, 3504):
    EYES_B[f] = "fond"
FACE_D = {}                         # his face breaking under "Mera Beta?" and "Woh toh"
for a, b, s in [(3504, 3507, None), (3507, 3511, "press"), (3511, 3521, "squeeze"), (3521, 3528, "press")]:
    for f in range(a, b):
        FACE_D[f] = s
PAT_C = set(range(3538, 3542)) | set(range(3547, 3551))     # her hand pats on "itna" and "sa"
# her mouth in the closer shot (the chain's old flap closed on loud syllables; at 1.5x it shows): re-charted
CHART_C = {}
for a, b, s in [(3528, 3530, "A"), (3530, 3534, "M"), (3534, 3537, "C"), (3537, 3540, "M"), (3540, 3543, "A"),
                (3543, 3545, "M"), (3545, 3547, "C"), (3547, 3552, "A"), (3552, 3553, "M"), (3553, 3557, "A"),
                (3557, 3560, "M"), (3560, 3572, "C")]:
    for f in range(a, b):
        CHART_C[f] = s
BOX11F = (250, 550, 650, 950)
CAP3571 = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14n/parts/n10/art/in/face11.png")


def mouth_c(p, fm):
    if not (have("m11-mid") and have("m11-open")):
        return p
    if "mc" not in C:
        base = p.copy()
        base[BOX11F[1]:BOX11F[3], BOX11F[0]:BOX11F[2]] = rgb(CAP3571)
        reg = ell_mask((PH, PW), [(450, 830, 80, 55)])
        st = {"C": base}
        u = np.zeros((PH, PW), bool)
        for k, n in (("M", "m11-mid"), ("A", "m11-open")):
            st[k] = crop_back(RAW / f"{n}.png", BOX11F, base)
            u |= dmask(st[k], base, 20, reg, minpix=30)
        u |= dmask(load("S10-11b-a"), load("S10-11b"), 14, reg, minpix=30)     # the chain's open mouth, to cover
        C["mc"] = (st, feather(nd.binary_dilation(u, iterations=3), 2, 2.0))
    st, m = C["mc"]
    s = CHART_C.get(fm, "C")
    LOG[fm] = f"C mouth {s}" + (" pat" if fm in PAT_C else "")
    return paste(p, st[s], m)

BOX09 = (250, 350, 1150, 1250)
BOX10 = (300, 300, 1300, 1300)
BOX11 = (250, 900, 850, 1500)


def parts_b():
    if "B" in C:
        return C["B"]
    base = load("S10-09b")
    P = {"base": base}
    mouth_r = np.zeros((PH, PW), bool)
    for st, n in (("A", "S10-09b-a"), ("O", "S10-09b-o")):
        a = load(n)
        d = cv2.GaussianBlur(np.abs(a - base).max(2), (0, 0), 1.5) > 14
        mouth_r |= d
    ys, xs = np.where(nd.binary_opening(mouth_r, iterations=2))
    mb = (xs.min(), ys.min(), xs.max(), ys.max())
    LOG["B mouth box"] = mb
    reg = box_mask(mb[0] - 40, mb[1] - 40, mb[2] + 40, mb[3] + 50)
    P["mouth"] = {}
    for st, n in (("A", "S10-09b-a"), ("O", "S10-09b-o")):
        a = load(n)
        P["mouth"][st] = (a, feather(dmask(a, base, 12, reg, minpix=30), 3, 2.5))
    if have("m09b-mid"):
        m = crop_back(RAW / "m09b-mid.png", BOX09, base)
        P["mouth"]["M"] = (m, feather(dmask(m, base, 20, reg, minpix=30), 3, 2.5))
    else:
        P["mouth"]["M"] = P["mouth"]["O"]
    eye_r = box_mask(BOX09[0] + 60, BOX09[1] + 150, BOX09[2] - 120, mb[1] - 70)
    for e in ("fond", "blink"):
        if have(f"e09b-{e}"):
            x = crop_back(RAW / f"e09b-{e}.png", BOX09, base)
            P[e] = (x, feather(dmask(x, base, 22, eye_r, minpix=80), 3, 2.5))
    C["B"] = P
    return P


def plate_b(fm):
    P = parts_b()
    p = P["base"]
    st = CHART_B.get(fm, "C")
    if st != "C":
        p = paste(p, *P["mouth"][st])
    e = "blink" if fm in (3500, 3501) else EYES_B.get(fm)
    if e and e in P:
        p = paste(p, *P[e])
    LOG[fm] = f"B her close S10-09b mouth {st} eyes {e or 'base'}"
    return p


def parts_d():
    if "D" in C:
        return C["D"]
    base = load("S10-10b")
    P = {"base": base}
    reg = ell_mask((PH, PW), [(805, 930, 330, 170), (800, 1265, 170, 105), (600, 1110, 110, 190),
                              (1060, 1110, 110, 230)])
    for e in ("press", "squeeze"):
        if have(f"f10b-{e}"):
            x = crop_back(RAW / f"f10b-{e}.png", BOX10, base)
            P[e] = (x, feather(dmask(x, base, 22, reg, minpix=60), 3, 2.5))
    C["D"] = P
    return P


def plate_d(fm):
    P = parts_d()
    p = P["base"]
    s = FACE_D.get(fm)
    if s and s in P:
        p = paste(p, *P[s])
    LOG[fm] = f"D his close S10-10b face {s or 'base'}"
    return p


def pat_c(p):
    if not have("arm11-pat"):
        return p
    if "pat" not in C:
        base = C.get("plate11_ref")
        x = crop_back(RAW / "arm11-pat.png", BOX11, base)
        reg = ell_mask((PH, PW), [(560, 1235, 200, 110)])
        C["pat"] = (x, feather(dmask(x, base, 26, reg, close=5, minpix=300), 3, 2.0))
    x, m = C["pat"]
    return paste(p, x, m)


# ------------------------------------------------------------------ 3: rise out of the bow, the pallu wipe
RISE14 = {f: "bow14-r1" for f in range(3844, 3849)}
RISE14.update({f: "bow14-r2" for f in range(3849, 3858)})
BOX14 = (300, 1000, 1300, 2000)
WIPE = {}
for s0 in (3906, 3958):             # after "Ghar jaiye, Beta." and on "raah dekh"
    for d, w in enumerate(["wipe15-w2"] * 3 + ["wipe15-w3"] * 12 + ["wipe15-w2"] * 3):
        WIPE[s0 + d] = w
BOX15 = (450, 700, 1250, 1500)


def rise14(p, name):
    if not have(name):
        return p
    k = "r14-" + name
    if k not in C:
        base = C["plate14_ref"]
        x = crop_back(RAW / f"{name}.png", BOX14, base)
        yy, xx = np.mgrid[0:PH, 0:PW]
        him = box_mask(430, 1080, 1300, 1990)
        him &= ~((yy < 1800) & (xx < 535))          # her saree
        him &= ~((yy < 1380) & (xx < 720))          # her reaching hand (his lifted head comes up under it)
        him |= box_mask(430, 1530, 570, 1820)       # his old bowed head lay against her saree hem: the drawing's saree
        C[k] = (x, feather(dmask(x, base, 24, him, close=8, minpix=1500), 6, 3.0))
    return paste(p, *C[k])


def wipe15(p, name):
    if not have(name):
        return p
    k = "w15-" + name
    if k not in C:
        base = load("S10-15")
        x = crop_back(RAW / f"{name}.png", BOX15, base)
        reg = ell_mask((PH, PW), [(790, 1120, 190, 250)]) & ~ell_mask((PH, PW), [(600, 860, 150, 170)])
        C[k] = (x, feather(dmask(x, base, 22, reg, close=6, minpix=400), 4, 2.5))
    return paste(p, *C[k])


# ------------------------------------------------------------------ 4: the chair rise
CHAIR = {}
for a, b, n in [(3000, 3005, "chair-r1"), (3005, 3010, "chair-r2"), (3010, 3039, "chair-r3")]:
    for f in range(a, b):
        CHAIR[f] = n
CHAIR_M = {}                        # R3's mouth on "aa gaya!" (3007-3036): open on the vowels, mid on the g, y
for a, b, s in [(3010, 3020, "A"), (3020, 3022, "M"), (3022, 3027, "A"), (3027, 3029, "M"), (3029, 3034, "A"),
                (3034, 3039, "M")]:
    for f in range(a, b):
        CHAIR_M[f] = s


def chair(fm, p):
    n = CHAIR.get(fm)
    if not n or not have(n):
        return p
    k = "ch-" + n
    if "chair-mask" not in C:                 # one region for all three drawings: her, seated and risen
        base = load("S10-04")
        yy, xx = np.mgrid[0:PH, 0:PW]
        reg = box_mask(0, 110, 1440, 2559) & ~((xx > 840) & (yy > 1580))       # the side table and photo stay
        u = np.zeros((PH, PW), bool)
        for nn in ("chair-r1", "chair-r2", "chair-r3"):
            if have(nn):
                u |= dmask(full(RAW / f"{nn}.png"), base, 26, reg, close=10, minpix=4000)
        u = nd.binary_fill_holes(nd.binary_closing(u, iterations=12)) & reg
        C["chair-mask"] = feather(u, 6, 3.0)
    if k not in C:
        C[k] = full(RAW / f"{n}.png")
    x, m = C[k], C["chair-mask"]
    if n == "chair-r3" and CHAIR_M.get(fm) == "M" and have("chair-r3m"):
        if "r3m" not in C:
            C["r3m"] = crop_back(RAW / "chair-r3m.png", (100, 80, 700, 680), C[k])
        x = C["r3m"]
    LOG[fm] = f"chair {n} {CHAIR_M.get(fm, '')}"
    return paste(p, x, m)


# ------------------------------------------------------------------ 5: the insert, hand off the bell
INS = {}
for a, b, n in [(3720, 3729, "ins13-new"), (3729, 3733, "ins13-s1"), (3733, 3737, "ins13-s1b"),
                (3737, 3741, "ins13-s2"), (3741, 3744, "ins13-s2b"), (3744, 3756, "ins13-clean")]:
    for f in range(a, b):
        INS[f] = n


def insert(fm):
    n = INS[fm]
    if not have("ins13-new"):
        return None
    if n != "ins13-new" and not have(n):
        n = "ins13-new"
    if "ins13-new" not in C:
        C["ins13-new"] = full(RAW / "ins13-new.png")
    if n not in C:                            # later drawings: only their hand, sleeve and shoulder, on the new plate
        base = C["ins13-new"]
        x = full(RAW / f"{n}.png")
        yy, xx = np.mgrid[0:PH, 0:PW]
        reg = ((xx > 400) & (yy > 1050)) | (xx > 1010)        # hand, sleeve, shoulder: the whole region swaps
        C[n] = paste(base, x, cv2.GaussianBlur(reg.astype(np.float32), (0, 0), 18.0))
    LOG[fm] = f"insert {n}"
    return C[n]


# ------------------------------------------------------------------ 6: last picture
HEAVE = {}
for s0, hold in [(4088, 4), (4096, 4), (4104, 4), (4113, 4), (4136, 6), (4166, 7), (4198, 8)]:
    seq = ["back17-mid"] * hold + ["back17-big"] * hold + ["back17-mid"] * hold
    for d, n in enumerate(seq):
        HEAVE[s0 + d] = n
PULL0, PULL1 = 4081, 4231


def heave17(p, name):
    k = "h17-" + name
    if k not in C:
        base = load("S10-17")
        if name == "back17-mid":
            x = crop_back(s10fix.RAW / "heave17.png", (440, 900, 1440, 1900), base)
        else:
            x = crop_back(RAW / f"{name}.png", (440, 900, 1440, 1900), base)
        reg = box_mask(542, 1080, 1180, 1660)
        C[k] = (x, feather(dmask(x, base, 18, reg, close=14, minpix=800), 5, 2.5))
    return paste(p, *C[k])


def pull_z(fm):
    u = (fm - PULL0) / (PULL1 - 1 - PULL0)
    e = 1 - (1 - u) ** 2                              # ease out: moving at the cut, settling at the end
    return 1.22 - 0.22 * e


# ------------------------------------------------------------------ install
def install(L):
    L_[0] = L
    R10 = L.R10
    R12 = L.R13.R12
    s10fix.HEAVE17.clear()                            # the r14m heave is replaced by this package's
    prev = R10.plate10

    def plate10_n(nm, k):
        p = prev(nm, k)
        fm = CURM[0]
        if fm is None:
            return p
        if nm == "s10-4" and fm in CHAIR:
            return chair(fm, p)
        if nm == "s10-11":
            if TS_C[0] <= fm < TS_C[1]:
                C["plate11_ref"] = load("S10-11b")
                p = mouth_c(p, fm)
                if fm in PAT_C:
                    p = pat_c(p)
            return p
        if nm == "s10-14" and fm in RISE14:
            C["plate14_ref"] = C.get("plate14_ref", p)
            return rise14(p, RISE14[fm])
        if nm == "s10-15" and fm in WIPE:
            return wipe15(p, WIPE[fm])
        if nm == "s10-17" and fm in HEAVE:
            return heave17(p, HEAVE[fm])
        return p

    R10.plate10 = plate10_n
    _view = R10.view

    def view_n(arr, z, anc, tag):
        fm = CURM[0]
        if fm is not None:
            if TS_B[0] <= fm < TS_B[1] and tag == "s10-11":
                u = (fm - TS_B[0]) / (TS_B[1] - TS_B[0])
                return R12._vsh(R12.layers("s10-9", plate_b(fm)), 1.035 + 0.03 * u, (0.45, 0.35), "s10-9")
            if TS_D[0] <= fm < TS_D[1] and tag == "s10-11":
                u = (fm - TS_D[0]) / (TS_D[1] - TS_D[0])
                return R12._vsh(R12.layers("s10-10", plate_d(fm)), 1.10 + 0.02 * u, (0.5, 0.32), "s10-10")
            if TS_C[0] <= fm < TS_C[1] and tag == "s10-11":
                u = (fm - TS_C[0]) / (TS_C[1] - TS_C[0])
                return R12._vsh(R12.layers("s10-11", arr), 1.50 + 0.05 * u, (0.31, 0.40), "s10-11")
            if tag == "s10-13" and fm in INS:
                p = insert(fm)
                if p is not None:
                    u = (fm - 3720) / 36
                    return R12._vsh(R12.layers("s10-13", p), 1.0 + 0.03 * u, (0.5, 0.4), "s10-13")
            if tag == "s10-17" and PULL0 <= fm < PULL1:
                return R12._vsh(R12.layers("s10-17", arr), pull_z(fm), (0.45, 0.5), "s10-17")
        return _view(arr, z, anc, tag)

    R10.view = view_n


def frame(fm):
    CURM[0] = fm
    try:
        return RENDER_L[0](fm + 12)
    finally:
        CURM[0] = None
