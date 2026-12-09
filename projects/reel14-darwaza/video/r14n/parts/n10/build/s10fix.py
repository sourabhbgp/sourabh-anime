"""r14m package s10: scene 10 fixes, as plate overrides on the r14l chain (render_r14l.py), keyed to r14l frames.

The chain's own push, lamp, moth and grade layers run unchanged on top of every plate returned here.
Shots (r14l frames):
  s10-3  [2917, 2962)  M4: the bell plate redrawn with the switch RIGHT of the door (art/raw/bell.png), his head
                       locked to the approved plate's pixels; the old blink (S10-03-bl) runs on it unchanged.
  s10-11 [3443, 3584)  M5 shoes; life: her eyes open on the laugh (e11-open) with a blink in the pause after
                       "Mera Beta?", his blink on "itna", his hand to the trolley handle (2 arm-only drawings).
  s10-12 [3584, 3732)  M1-M3: ONE base head (S10-12a hd); arm = 12a / f1 / f2 / f3 (arm-only, on twos);
                       eyes: up, blink before "aise", up > half > shut > down (12b's eyes) in the pause;
                       mouths charted to her stem on that base: closed, mid (new), o, open per family.
  s10-14 [3768, 3870)  M5 shoes; the kneel eased in: sink1 (crouch) > sink2 (one knee) before the bow's b1.
  s10-17 [4093, 4243)  M5 shoes; his sobs: shoulders heave (heave17) on fours during the sobs, slower after.
"""
from pathlib import Path

import cv2
import numpy as np
import scipy.ndimage as nd
from PIL import Image

PRJ = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza")
PKG = PRJ / "video/r14m/parts/s10"
RAW = PKG / "art/raw"
WORK = PRJ / "video/r14m/parts/s10/build"
ART10 = PRJ / "art/r14/s10a/out"
PW, PH = 1440, 2559
CURL = [None]                      # the r14l frame being rendered (set by the render loop)
C = {}                             # cache
LOG = {}

# s10-3's r14l pixels are a uniform few levels darker than this chain renders today (step 0): RGB offset, measured
BELL_OFFSET = np.array([-4.47, -3.16, -3.96], np.float32)


def rgb(p, size=None):
    im = Image.open(p).convert("RGB")
    if size and im.size != size:
        im = im.resize(size, Image.LANCZOS)
    return np.asarray(im, np.float32)


def feather(m, grow=4, blur=3.0):
    m = nd.binary_dilation(m, iterations=grow) if grow > 0 else m
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), blur)


def ell_mask(shape, ells):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]
    m = np.zeros(shape, bool)
    for cx, cy, ax, ay in ells:
        m |= ((xx - cx) / ax) ** 2 + ((yy - cy) / ay) ** 2 <= 1
    return m


def diff_mask(a, b, thr, region, close=4, minpix=200, fill=True):
    d = cv2.GaussianBlur(np.abs(a - b).max(2), (0, 0), 1.5) > thr
    d &= region
    d = nd.binary_closing(d, iterations=close)
    if fill:
        d = nd.binary_fill_holes(d)
    lab, n = nd.label(d)
    if n:
        sz = nd.sum(d, lab, range(1, n + 1))
        d = np.isin(lab, 1 + np.where(sz >= minpix)[0])
    return d


def paste(base, src, a):
    return base * (1 - a[..., None]) + src * a[..., None]


def crop_back(png, box, base):
    """a Codex crop edit (any size) back into a copy of base at box"""
    x0, y0, x1, y1 = box
    out = base.copy()
    out[y0:y1, x0:x1] = rgb(png, (x1 - x0, y1 - y0))
    return out


# ------------------------------------------------------------------ s10-12 (M1-M3)
S12 = (3584, 3732)
EYE_ELL = [(550, 860, 150, 175), (790, 740, 150, 178)]      # left eye + brow, right eye + brow (hd px)
MOUTH_ELL = [(805, 1125, 235, 205)]
F12 = dict(f1=3662, f2=3664, f3=3666, swap=3671)           # arm on twos; the face box swaps under the shut eyes
# eyes: up (12a) by default; blink before "aise"; the gaze drop in the pause after "kijiye"
EYES12 = {3611: "half", 3612: "shut", 3613: "shut", 3614: "half", 3668: "half", 3669: "shut", 3670: "shut"}
EYES12_DOWN_FROM = 3671
# her mouth, charted on stems-r14k-voice.wav (r14l clock): C closed, M mid, O round, A open
CHART12 = {}
for a, b, s in [(3584, 3589, "C"), (3589, 3590, "M"), (3590, 3591, "A"), (3591, 3594, "O"), (3594, 3595, "M"),
                (3595, 3598, "A"), (3598, 3599, "M"), (3599, 3600, "C"),                     # Aur aap
                (3600, 3613, "M"), (3613, 3614, "C"),                                         # ghanti
                (3614, 3615, "M"), (3615, 3617, "A"), (3617, 3623, "M"), (3623, 3624, "C"),   # aise, m
                (3624, 3631, "M"), (3631, 3632, "C"),                                         # mat, b
                (3632, 3641, "M"), (3641, 3644, "A"), (3644, 3663, "M"),                      # bajaya kijiye
                (3663, 3679, "C"),                                                            # pause, m of Mujhe
                (3679, 3683, "O"), (3683, 3698, "M"),                                         # Mujhe laga
                (3698, 3702, "O"), (3702, 3709, "A"), (3709, 3714, "M"), (3714, 3717, "A"),   # woh aa gaya
                (3717, 3723, "M"), (3723, 3732, "C")]:
    for f in range(a, b):
        CHART12[f] = s
# consonant dips measured on the stem (per-frame RMS, 6 dB or more under the neighbours) close the lips;
# the open vowel peaks of "mat" and "laga" open them
for f, st in {3603: "C", 3604: "C", 3622: "C", 3625: "A", 3626: "A", 3640: "C", 3648: "C", 3649: "C", 3650: "C",
              3654: "C", 3655: "C", 3656: "C", 3684: "C", 3685: "C", 3693: "C", 3695: "A", 3696: "A",
              3711: "C", 3712: "C"}.items():
    CHART12[f] = st


def art941(n):
    return rgb(ART10 / f"{n}.png")


def up_mask(m941):
    return cv2.resize(m941.astype(np.uint8), (PW, PH), interpolation=cv2.INTER_NEAREST) > 0


def jaw_allow(base, x0=520, x1=1110, y0=1150, y1=1345, below=20):
    """True above the base jaw outline (per column: the darkest ink in the band under the mouth), minus `below` px"""
    g = cv2.GaussianBlur(cv2.cvtColor(np.clip(base, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32),
                         (0, 0), 1)
    jaw = np.full(PW, PH, np.int32)
    for x in range(x0, x1):
        jaw[x] = y0 + int(g[y0:y1, x].argmin())
    jaw[x0:x1] = nd.median_filter(jaw[x0:x1], 15)
    allow = np.zeros((PH, PW), bool)
    for x in range(PW):
        allow[:max(0, jaw[x] - below), x] = True
    return allow


def s12_parts(L):
    if "s12" in C:
        return C["s12"]
    R8, R12 = L.R8, L.R13.R12
    base = R8.load("S10-12a").copy()
    P = dict(base=base)
    ALLOW = jaw_allow(base)
    # arm-only drawings, exactly as the chain pastes them (key "S10-12a" mask on the raw plate)
    P["arm"] = [base] + [R12.apply_art(base, f"S10-12a-f{i}", "S10-12a", mask_base=R12._load0("S10-12a"))
                         for i in (1, 2, 3)]
    eye_r, mouth_r = ell_mask((PH, PW), EYE_ELL), ell_mask((PH, PW), MOUTH_ELL) & ALLOW
    s = PW / 941
    eye_r9 = cv2.resize(eye_r.astype(np.uint8), (941, 1672), interpolation=cv2.INTER_NEAREST) > 0
    mouth_r9 = cv2.resize(mouth_r.astype(np.uint8), (941, 1672), interpolation=cv2.INTER_NEAREST) > 0
    a12, f3, b12 = art941("S10-12a"), art941("S10-12a-f3"), art941("S10-12b-n")
    # family B = 12b-n's features box on the 12a head (the drawing's own box: eyes, brows, mouth, folds, its jaw),
    # swapped in whole under the shut eyes; its mouths are laid on it and kept above ITS jaw line
    hdB = R8.load("S10-12b")
    box = up_mask(diff_mask(b12, f3, 8, np.ones_like(eye_r9), close=8, minpix=20))
    box = nd.binary_fill_holes(nd.binary_dilation(box, iterations=6))
    P["B"] = (hdB, feather(box, 4, 4.0))
    ALLOW_B = jaw_allow(hdB)
    P["mouthB"] = {}
    for st, n in (("A", "S10-12b-a"), ("O", "S10-12b-o")):
        m = up_mask(diff_mask(art941(n), b12, 12, mouth_r9, minpix=30)) & ALLOW_B
        P["mouthB"][st] = (R8.load(n), feather(m, 3, 2.5) * ALLOW_B)
    # family A on 12a
    P["mouthA"] = {}
    for st, n in (("A", "S10-12a-a"), ("O", "S10-12a-o")):
        m = up_mask(diff_mask(art941(n), a12, 12, mouth_r9, minpix=30)) & ALLOW
        P["mouthA"][st] = (R8.load(n), feather(m, 3, 2.5) * ALLOW)
    # Codex mids and eyes (crop edits of the hd plate / the B composite at box)
    cbox = (250, 300, 1050, 1100)
    midA = crop_back(RAW / "m12a-mid.png", cbox, base)
    P["mouthA"]["M"] = (midA, feather(diff_mask(midA, base, 22, mouth_r & ell_mask((PH, PW), [(805, 1100, 190, 130)])), 3, 2.5))
    midB_src = crop_back(RAW / "m12b-mid.png", cbox, hdB)
    mm = diff_mask(midB_src, hdB, 22, ell_mask((PH, PW), [(805, 1100, 190, 130)]) & ALLOW_B)
    P["mouthB"]["M"] = (midB_src, feather(mm, 3, 2.5))
    for st in ("half", "shut"):
        e = crop_back(RAW / f"e12a-{st}.png", cbox, base)
        P["eyes_" + st] = (e, feather(diff_mask(e, base, 22, eye_r, minpix=80), 3, 2.5))
    P["allow"] = ALLOW
    C["s12"] = P
    return P


def plate12(L, fl):
    P = s12_parts(L)
    if fl < F12["f1"]:
        p = P["arm"][0]
    elif fl < F12["f2"]:
        p = P["arm"][1]
    elif fl < F12["f3"]:
        p = P["arm"][2]
    else:
        p = P["arm"][3]
    fam = "B" if fl >= F12["swap"] else "A"
    st = CHART12.get(fl, "C")
    if fam == "B":
        p = paste(p, *P["B"])
        if st != "C":
            p = paste(p, *P["mouthB"][st])
    elif st != "C":
        p = paste(p, *P["mouthA"][st])
    e = EYES12.get(fl)
    if e:
        p = paste(p, *P["eyes_" + e])
    LOG[fl] = f"s10-12 {fam} mouth {st} eyes {e or ('down' if fl >= EYES12_DOWN_FROM else 'up')}"
    return p


# ------------------------------------------------------------------ shoes (M5)
def shoe(key, p):
    k = "shoe-" + key
    if k not in C:
        z = np.load(WORK / f"shoe_{key}.npz")
        C[k] = (int(z["x0"]), int(z["y0"]), z["rgb"].astype(np.float32), z["alpha"].astype(np.float32))
    x0, y0, r, a = C[k]
    p = p.copy()
    h, w = a.shape
    p[y0:y0 + h, x0:x0 + w] = paste(p[y0:y0 + h, x0:x0 + w], r, a)
    return p


# ------------------------------------------------------------------ s10-3 (M4)
HEAD3 = [(870, 620, 300, 330)]


def plate3(L, k):
    if "bell" not in C:
        R8 = L.R8
        old = R8.load("S10-03")                               # the approved plate (door shut), as the chain loads it
        new = rgb(RAW / "bell.png", (PW, PH))
        a = feather(ell_mask((PH, PW), HEAD3), 0, 12.0)
        C["bell"] = paste(new, old, a)                        # his head: the approved pixels, locked
    R12 = L.R13.R12
    w = R12.seq_weight(k, [(166, 0, 169, 0)])
    return R12.apply_art(C["bell"], "S10-03-bl", "S10-03-blk", w, mask_base=R12._load0("S10-03"))


# ------------------------------------------------------------------ s10-11 (life + shoes)
HAND_BOX = (840, 1000, 1440, 1600)
HER_BOX, HIM_BOX = (180, 540, 580, 940), (690, 380, 1090, 780)
EYES11_OPEN_FROM = 3467                    # after the soft laugh; crescent (the drawn laugh eyes) before
BLINK11_HER = (3518, 3520)                 # the pause after "Mera Beta?": the drawn closed eyes, 2 frames
BLINK11_HIM = (3548, 3551)                 # on "itna"
HAND11 = (3524, 3527)                      # hand-1 on [3524, 3527), hand-2 from 3527


def s11_parts(L):
    if "s11" in C:
        return C["s11"]
    base = L.R8.load("S10-11b")
    P = {}
    e = crop_back(RAW / "e11-open.png", HER_BOX, base)
    P["her_open"] = (e, feather(diff_mask(e, base, 20, ell_mask((PH, PW), [(400, 790, 115, 62)]), minpix=40), 3, 2.0))
    e = crop_back(RAW / "e11-him-blink.png", HIM_BOX, base)
    P["him_blink"] = (e, feather(diff_mask(e, base, 20, ell_mask((PH, PW), [(870, 560, 95, 55)]), minpix=30), 3, 2.0))
    arm_r = ell_mask((PH, PW), [(1150, 1270, 260, 300)])
    old_hand = None
    for i in (1, 2):
        h = crop_back(RAW / f"hand11-{i}.png", HAND_BOX, base)
        m = diff_mask(h, base, 30, arm_r, close=6, minpix=400)
        P[f"hand{i}"] = (h, m)
    # the old hanging hand must go in both drawings: union of the two changes, each pasted from its own drawing
    u = P["hand1"][1] | P["hand2"][1]
    for i in (1, 2):
        P[f"hand{i}"] = (P[f"hand{i}"][0], feather(u, 4, 2.5))
    C["s11"] = P
    return P


def plate11(L, fl, p):
    if fl >= 3453:                                           # 11b frames (the arm move before is left as built)
        P = s11_parts(L)
        if fl >= EYES11_OPEN_FROM and not (BLINK11_HER[0] <= fl < BLINK11_HER[1]):
            p = paste(p, *P["her_open"])
        if BLINK11_HIM[0] <= fl < BLINK11_HIM[1]:
            p = paste(p, *P["him_blink"])
        if HAND11[0] <= fl < HAND11[1]:
            p = paste(p, *P["hand1"])
        elif fl >= HAND11[1]:
            p = paste(p, *P["hand2"])
    return shoe("s11", p)


# ------------------------------------------------------------------ s10-14 (the kneel eased in + shoes)
SINK = {3768: "sink1", 3769: "sink1", 3770: "sink1", 3771: "sink2", 3772: "sink2"}


def s14_sink(L, name):
    k = "s14-" + name
    if k not in C:
        base = L.R13.R12._load0("S10-14a")
        d = rgb(RAW / f"{name}.png", (PW, PH))
        him = ell_mask((PH, PW), [(900, 1430, 540, 660)])
        yy, xx = np.mgrid[0:PH, 0:PW]
        him &= np.where(yy < 1700, xx > 590, xx > 552)            # never her saree or feet
        m = diff_mask(d, base, 26, him, close=8, minpix=1500)
        C[k] = (d, feather(m, 8, 4.0))
    return C[k]


def plate14(L, fl, p):
    if fl in SINK:
        base = L.R13.R12._load0("S10-14a")
        p = paste(base, *s14_sink(L, SINK[fl]))
    return shoe("s14", p)


# ------------------------------------------------------------------ s10-17 (sobs + shoes)
HEAVE17 = set()
for a in (4105, 4113, 4121, 4141, 4163, 4185, 4207):
    HEAVE17.update(range(a, a + 4))


def plate17(L, fl, p):
    if fl in HEAVE17:
        if "heave" not in C:
            base = L.R8.load("S10-17")
            h = crop_back(RAW / "heave17.png", (440, 900, 1440, 1900), base)
            back = np.zeros((PH, PW), bool)
            back[1185:1645, 542:1095] = True                               # his head, scarf and back; clear of her saree and the trolley
            m = diff_mask(h, base, 16, back, close=22, minpix=800)        # one solid region: head, hair, scarf, back
            m = nd.binary_fill_holes(nd.binary_dilation(m, iterations=10)) & back
            C["heave"] = (h, feather(m, 4, 2.0))
        p = paste(p, *C["heave"])
    return shoe("s17", p)


# ------------------------------------------------------------------ install
RANGES = {"s10-3": (2917, 2962), "s10-11": (3443, 3584), "s10-12": (3584, 3732), "s10-14": (3768, 3870),
          "s10-17": (4093, 4243)}


def install(L):
    R10 = L.R10
    prev = R10.plate10

    def plate10_s10(nm, k):
        fl = CURL[0]
        if fl is None or nm not in RANGES or not (RANGES[nm][0] <= fl < RANGES[nm][1]):
            return prev(nm, k)
        if nm == "s10-3":
            return plate3(L, k)
        if nm == "s10-12":
            return plate12(L, fl)
        p = prev(nm, k)
        if nm == "s10-11":
            return plate11(L, fl, p)
        if nm == "s10-14":
            return plate14(L, fl, p)
        if nm == "s10-17":
            return plate17(L, fl, p)
        return p

    R10.plate10 = plate10_s10
