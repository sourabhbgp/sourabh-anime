"""builder3: the end of Darwaza, video step 2 (make it alive). Segments seg-E1, seg-E2, seg-E3 on the reel clock with
2 s handles (seglib, step 1's shots, cuts, joins and cameras imported unchanged from build_v3.py).

E1  S3-07/E1-01 as step 1 (the joiner cuts F into E1 at 89.61 on the same locked plate). E1-02: the phone shivers
    on each ring (0.75 s of buzz from each ring onset) and creeps on rings 2 and 3 (a sprite of E1-02a's phone,
    no dissolve). E1-03: the a to b face change inside a blink; lip sync (e13) on her try at his name; SLOW 3 =
    real in-betweens h1 h2 h3 to E1-03c's hand, played slowly, and back down the same drawings. E1-04 as step 1.
E2  The three dissolves and the locked picture as step 1; small life only: dust drifting in the light (output space,
    never on the floor), the dusk stripes of E2-03 fading a little as the clock stops; E2-01's hand fall shortened
    from a 9-frame to a 4-frame change (a tiny figure; less ghost).
E3  E3-01: the palm slides down the sleeve over three in-betweens (s1 s2 s3) on E3-01a, plate locked. E3-02: her
    face is E3-02b's, lip-synced (e32); her hands: E3-02a's grip, p1 (lifting), b, p2 (coming down), c (the pat),
    on the pat sounds. E3-03: step 1's zoom (same camera code), E3-03a2's face throughout the a layer with the laugh
    lip-synced (e33a); the b and c layers wait for the redrawn E3-03b/b2/c/c2.
Run: ../../../H/py build_e.py E1|E2|E3 [--strip T0 T1] [--frames t1,t2] [--jobs N]"""
import math, sys
from functools import lru_cache
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import seglib as S  # noqa: E402
import epatch  # noqa: E402,F401  (polish R2 #4: E1-04 to 1.04, E2 follows)
import elib as E  # noqa: E402
from grade import grade  # noqa: E402

V = S.V
FPS, FR, W, H = V.FPS, V.FR, V.W, V.H
B = V.B
S.PREFIX.update({"E1": ("S3-07", "E1-"), "E2": ("E2-", "E3-01"), "E3": ("E3-",)})
SH = {s["id"]: s for s in V.SHOTS}
# Polish R1 #1: on her while 'Kitne duble ho gaye ho, beta.' plays: E3-01 (her hand on the sweater) from the line's
# first word 103.96 (hard), not 106.01; the push runs from there. seg-E2 ends on it, seg-E3 starts on it (same frames).
KITNE = 103.96
SH["E3-01"]["t"] = SH["E3-01"]["a"] = KITNE
SH["E2-03"]["b"] = KITNE
SH["E3-01"]["note"] = "Hard on 'Kitne' 103.96 (polish R1); " + SH["E3-01"]["note"]
# Polish R2 #1 (replaces R1 #2): never dissolve face to face. E3-02 holds her face after the last pat, then the camera
# moves down onto her hands on the sweater (112.70 to 113.12, eased; chin out of frame from about 112.95), and only
# then a 10-frame dissolve through the cut (113.14 to 113.48) into E3-03.
SH["E3-03"]["join"] = ("soft", 10)
SH["E3-03"]["a"] = SH["E3-03"]["t"] - 10 * FR / 2
SH["E3-02"]["b"] = SH["E3-03"]["t"] + 10 * FR / 2
HANDS_BOX = [17.5, 35.0, 65.0, 65.0]       # both hands on the knit shoulders, her chin (about 33%) above it
DOWN = (112.70, 113.12)
# E2-01: the tiny hand falls in 4 frames instead of 9 (same moment, centred on step 1's change)
SH["E2-01"]["fades"] = [(0, 1, 99.21 + 2.5 * FR, 4)]
WK = E.WORK


def layer(name):
    return E.img(WK / f"r-{name}.png"), E.mask(WK / f"m-{name}.png")


def put(base, name):
    if name is None:
        return base
    R, m = layer(name)
    return E.comp(base, R, m)


# ---------------- E1-02: the phone ----------------
RINGS = B["rings"]


@lru_cache(maxsize=1)
def phone():
    A = E.frame("E1-02a")
    Bb = E.frame("E1-02b")

    def rect(P):
        g = P.mean(2)
        z = np.zeros_like(g, bool); z[780:1000, 680:940] = True
        m = ((g > 215) & z).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        i = 1 + int(np.argmax(st[1:, 4]))
        return cv2.minAreaRect(np.argwhere(lab == i)[:, ::-1].astype(np.float32))
    (ca, sa, aa), (cb, sb, ab) = rect(A), rect(Bb)
    # matte: the screen rect grown by the bezel and case (14 px a side), soft 1.5 px
    m = np.zeros(A.shape[:2], np.float32)
    box = cv2.boxPoints((ca, (sa[0] + 28, sa[1] + 28), aa))
    cv2.fillConvexPoly(m, box.astype(np.int32), 1.0)
    m = cv2.GaussianBlur(m, (0, 0), 1.5)
    hole = (cv2.dilate((m > 0.02).astype(np.uint8), np.ones((9, 9), np.uint8)) * 255)
    under = cv2.inpaint(A.astype(np.uint8), hole, 9, cv2.INPAINT_TELEA).astype(np.float32)
    # creep: a's phone to b's spot (centre and angle; scale held to 1.03, b's phone is drawn ~11% larger)
    da = ab - aa
    if da > 45: da -= 90
    if da < -45: da += 90
    return dict(A=A, m=m, under=under, c=np.array(ca), d=np.array(cb) - np.array(ca), rot=da, scale=1.03)


def creep(t):
    k2 = V.cos_ease((t - RINGS[1]) / 0.6) * 0.35
    k3 = V.cos_ease((t - RINGS[2]) / 0.38) * 0.65
    return k2 + k3


def buzz(t, n):
    """Small alternating shiver while a ring sounds (0.75 s from each onset), soft attack and release."""
    for r in RINGS:
        if r - 1e-6 <= t < r + 0.75:
            u = (t - r) / 0.75
            env = min(1.0, u / 0.08) * min(1.0, (1 - u) / 0.12)
            sgn = 1 if n % 2 == 0 else -1
            j = (n * 7919) % 5 / 4.0 - 0.5     # a little irregular
            return env * np.array([2.0 * sgn + 0.6 * j, 0.7 * sgn]), env * 0.7 * sgn
    return np.zeros(2), 0.0


def plate_E102(n):
    t = n / FPS
    P = phone()
    k = creep(t)
    off, rj = buzz(t, n)
    c = P["c"]
    ang = P["rot"] * k + rj
    sc = 1 + (P["scale"] - 1) * k
    M = cv2.getRotationMatrix2D((float(c[0]), float(c[1])), -ang, sc)
    M[:, 2] += P["d"] * k + off
    spr = cv2.warpAffine(P["A"], M, (941, 1672), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    mm = cv2.warpAffine(P["m"], M, (941, 1672), flags=cv2.INTER_LINEAR)
    return E.comp(P["under"], spr, mm)


# ---------------- E1-03: the face, the try, SLOW 3 ----------------
BLINK = (92.963, 93.03)
# h1 h2 h3 up, h3 held as the peak of the reach (E1-03c's own reach pulls the wrist ~300 px back: a jump), down again
HAND13 = [(0, None), (94.01, "e13-h1"), (94.18, "e13-h2"), (94.38, "e13-h3"),
          (95.01, "e13-h2"), (95.24, "e13-h1"), (95.45, None)]


def plate_E103(n):
    t = n / FPS
    if t < BLINK[0]:     # one mouth style for the whole shot: the sheet's parted lips from the cut (QA step 2 #2)
        st = E.state("E1try", n)
        return E.paste_mouth(E.frame("E1-03a"), "e13", 1 if not st else st)
    P = E.frame("E1-03b")
    if t < BLINK[1]:
        P = put(P, "e13-blink")
    P = put(P, E.sched(t, HAND13))
    return E.paste_mouth(P, "e13", E.state("E1try", n))


# ---------------- E3-01: the palm down the sleeve ----------------
HAND31 = [(0, None), (106.55, "e31-s1"), (106.66, "e31-s2"), (106.77, "e31-s3")]


def plate_E301(n):
    return put(E.frame("E3-01a"), E.sched(n / FPS, HAND31))


# ---------------- E3-02: the line and SLOW 4 ----------------
HAND32 = [(0, "E3-02a"), (111.13, "e32-p1"), (111.27, None), (111.42, "e32-p2"), (111.52, "E3-02c"),
          (111.85, "e32-p2"), (111.95, None), (112.12, "e32-p2"), (112.22, "E3-02c")]


# QA step 2 #1: the hands and knit shoulders sat under the caption band (y > 1500). The frame (941x1872) has 200 px
# outpainted at the bottom; step 1 showed its centre 1672 rows. Now its bottom 1672 rows (the picture 6% higher) and
# the push ends 2% lower in the frame ([2, 4, 96, 96], bottom edge at the drawing's bottom).
SH["E3-02"]["cam"] = ("e302", SH["E3-02"]["cam"][1], [2.0, 4.0, 96.0, 96.0])
_cam_box = V.cam_box


def cam_box(s, t):
    """E3-02: step 1's push (soft ease over the shot, ending at [2, 4, 96, 96]) until 112.70, then down to the hands."""
    if s["cam"][0] != "e302":
        return _cam_box(s, t)
    u = (t - s["a"]) / (s["b"] - s["a"])
    p = V.lerp(s["cam"][1], s["cam"][2], V.soft(u))
    if t <= DOWN[0]:
        return p
    p0 = V.lerp(s["cam"][1], s["cam"][2], V.soft((DOWN[0] - s["a"]) / (s["b"] - s["a"])))
    return V.lerp(p0, HANDS_BOX, V.cos_ease((t - DOWN[0]) / (DOWN[1] - DOWN[0])))


V.cam_box = cam_box
SH["E3-02"]["note"] += " Step 2: framed 6 to 8% higher (bottom rows of the outpainted frame)."


@lru_cache(maxsize=1)
def e302_bottom():
    im = E.Image.open(E.FR / "E3-02b.png").convert("RGB")
    return np.asarray(im, np.float32)[1772:1872]


def plate_E302(n):
    P = put(E.frame("E3-02b"), E.sched(n / FPS, HAND32))
    P = E.paste_mouth(P, "e32", E.state("E2", n))
    return np.concatenate([P[100:], e302_bottom()], 0)       # rows 200..1872 of the drawing


# ---------------- E2: small life (output space) ----------------
def dust(img, t, seed, n_motes, region, warm, amp):
    """Soft motes drifting up and sideways, brighter where the picture is bright (they catch the light)."""
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = region
    px = rng.uniform(x0, x1, n_motes); py = rng.uniform(y0, y1, n_motes)
    vx = rng.uniform(-6, 6, n_motes); vy = rng.uniform(-14, -4, n_motes)
    ph = rng.uniform(0, 6.28, n_motes); r = rng.uniform(1.2, 2.6, n_motes); a = rng.uniform(0.35, 1.0, n_motes)
    xs = x0 + (px - x0 + vx * t + 10 * np.sin(0.6 * t + ph)) % (x1 - x0)
    ys = y0 + (py - y0 + vy * t) % (y1 - y0)
    lum = cv2.GaussianBlur(img, (0, 0), 12).mean(2) / 255
    lay = np.zeros(img.shape[:2], np.float32)
    for x, y, rr, aa, p in zip(xs, ys, r, a, ph):
        xi, yi = int(x), int(y)
        if not (4 <= xi < W - 4 and 4 <= yi < H - 4):
            continue
        tw = 0.75 + 0.25 * math.sin(2.1 * t + p)              # a slow glint as it turns
        cv2.circle(lay, (xi, yi), max(1, int(round(rr))), aa * tw * (0.35 + 0.65 * lum[yi, xi]), -1, cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 0.7) * amp
    return img + lay[..., None] * np.array(warm, np.float32) * 0.9


E2DUST = {  # shot: (seed, motes, region in output px, colour, strength)
    "E2-02": (12, 22, (150, 250, 1080, 1150), (250, 248, 238), 0.3),
    "E2-03": (13, 40, (100, 350, 1080, 1450), (255, 214, 160), 0.55),
}


@lru_cache(maxsize=1)
def warm_mask():
    """E2-03's sun stripes (warm, bright) in output px, through step 1's still camera."""
    s = SH["E2-03"]
    img = V.render_plate(s["plates"][0], V.cam_box(s, s["t"] + 1))
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    m = np.clip((r - b - 40) / 50, 0, 1) * np.clip((img.mean(2) - 90) / 60, 0, 1)
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 6)


def post_E2(sid, img, t):
    if sid == "E2-03":     # the light goes: the stripes fade 12% from 103.0 to 106.0 (the clock stops 103.51)
        k = 0.12 * V.cos_ease((t - 103.0) / 3.0)
        img = img * (1 - k * warm_mask()[..., None])
    if sid not in E2DUST:
        return img
    sd, nm, reg, col, amp = E2DUST[sid]
    return dust(img, t, sd, nm, reg, col, amp)


# ---------------- E2 (polish R1 #1): her body never fades ----------------
# The three time dissolves blend only the room's light. Her figure is always one whole drawing, relit by the blended
# light: lying (E1-04, night) until the middle of the 97.61 dissolve, then sitting (E2-01a/b), standing (E2-02) from
# the middle of the 99.81 dissolve, and still standing as the day goes to dusk (E2-03, the neglected empty hall
# around her) from 102.01. Mattes: e2_mattes.py (work/e2-*.png, output px, E1-04's end framing).
E2T = [(97.61, 1.0), (99.81, 1.0), (102.01, 1.0)]
CUT2 = 3010 / 30          # 100.333: the noon cut (frame 3010)
E104 = V.E104_END


@lru_cache(maxsize=8)
def e2_plate(name):
    return V.render_plate(name, E104)


@lru_cache(maxsize=6)
def e2_matte(name):
    return E.mask(WK / f"e2-{name}.png")


@lru_cache(maxsize=1)
def e2_room_w():
    u = np.max([e2_matte(n) for n in ("E1-04", "E2-01a", "E2-01b", "E2-02")], axis=0)
    return 1 - np.clip(cv2.dilate(u, np.ones((25, 25), np.uint8)), 0, 1)


def room_low(X):
    """The room's light at low frequency, her figures left out (normalized blur)."""
    w = e2_room_w()
    G = lambda a: cv2.GaussianBlur(a, (0, 0), 28)
    return G(X * w[..., None]) / (G(w)[..., None] + 1e-4)


def relit(P, room):
    r = np.clip((room_low(room) + 4) / (room_low(P) + 4), 0.25, 3.0)
    return P * r


def e2_A(t):
    k = V.cos_ease((t - (99.21 + 0.5 * FR)) / (4 * FR))
    return e2_plate("E2-01a") * (1 - k) + e2_plate("E2-01b") * k, ("E2-01a" if k < 0.5 else "E2-01b")


@lru_cache(maxsize=1)
def e2_D_base():
    return e2_plate("S0-hall-gone-low")


def e2_D(t):     # the dusk stripes fade 12% from 103.0 (the clock stops 103.51)
    k = 0.12 * V.cos_ease((t - 103.0) / 3.0)
    return e2_D_base() * (1 - k * warm_mask()[..., None])


def e2_frame(t, n):
    """The whole picture from E1-04 (night) to the cut to E3-01 at 103.96, output px, float."""
    s4 = SH["E1-04"]
    N = V.render_plate("E1-04", V.cam_box(s4, min(max(t, s4["a"]), s4["b"])))
    if t < E2T[0][0]:
        return N
    t1, t2, t3 = (x[0] for x in E2T)
    if t < t2:                       # night to grey morning, then her hand falls
        A, an = e2_A(t)
        k = V.cos_ease((t - t1) / E2T[0][1])
        room = N * (1 - k) + A * k
        cur, cn = (N, "E1-04") if t < t1 + 0.5 else (A, an)
        M = np.maximum(e2_matte("E1-04"), e2_matte(an))
        wB = wD = 0.0
    elif t < t3:                     # grey morning to noon: a clean hard time cut of the whole picture (polish R2 #2)
        if t < CUT2 - 1e-6:
            room, _ = e2_A(t)
            wB = 0.0
        else:
            room = e2_plate("E2-02")
            wB = 1.0
        cur, M, wD = None, None, 0.0
    else:                            # noon to dusk: she stays, the light and the room change around her
        Bp = e2_plate("E2-02")
        k = V.cos_ease((t - t3) / E2T[2][1])
        room = Bp * (1 - k) + e2_D(t) * k
        cur, cn = Bp, "E2-02"
        M = e2_matte("E2-02")
        wB, wD = 1 - k, k
    out = room if cur is None else E.comp(room, relit(cur, room), M)
    for sid, w in (("E2-02", wB), ("E2-03", wD)):
        if w > 1e-3:
            sd, nm, reg, col, amp = E2DUST[sid]
            out = dust(out, t, sd, nm, reg, col, amp * w)
    return out


# ---------------- E3-03: the zoom (step 1's camera), the a layer lip-synced ----------------
def a2_plate(n):
    """E3-03a2 (941x1671) with her laugh lip-synced: closed smile before it, the drawn open smile after it."""
    t = n / FPS
    im = np.asarray(V.plate("E3-03a2")[0], np.float32)[V.PAD:-V.PAD, V.PAD:-V.PAD]
    s = E.state("E3laugh", n)
    if s is None:
        s = 0 if t < 114.81 else None
    return E.paste_mouth(im, "e33a", s)


# E3-03 layers on the redrawn b/b2/c/c2 (true 2x outpaints): the b layer is E3-03b with the push drawn in
# (q1, q2, then b2's arm); the c layer is E3-03c2 (her laughing face, lip-synced on 'Bajne do, beta. Tum khao.')
# with c's arm on the plate until the reach, r1 for 4 frames, then c2's own reach.
ARM_B = [(0, None), (117.15, "e33-q1"), (117.25, "e33-q2"), (117.35, "E3-03b2")]
ARM_C = [(0, "E3-03c"), (120.10, "e33-r1"), (120.23, None)]


def native(name):
    return np.asarray(V.plate(name)[0], np.float32)[V.PAD:-V.PAD, V.PAD:-V.PAD]


@lru_cache(maxsize=12)
def layer_native(name, h):
    R, m = layer(name)
    return (cv2.resize(R, (941, h), interpolation=cv2.INTER_LANCZOS4),
            cv2.resize(m, (941, h), interpolation=cv2.INTER_LINEAR))


def put_native(base, name):
    if name is None:
        return base
    R, m = layer_native(name, base.shape[0])
    return E.comp(base, R, m)


def b_plate(n):
    return put_native(native("E3-03b"), E.sched(n / FPS, ARM_B))


def c_plate(n):
    P = put_native(native("E3-03c2"), E.sched(n / FPS, ARM_C))
    return E.paste_mouth(P, "e33c", E.state("E3", n))


_lm = {}


CHAIR_X = (117.30, 117.567)


def chair_corner(shape):
    """Polish R2 #3: the foreground chair and sweater in E3-03b's bottom-left corner (b px x < 430, y > 1170, soft
    80 px). c redrew that chair lower and further left (b's chair top has no counterpart in c), so any crossover
    shows; this one is 8 frames as the plate push lands (the eye is on her hand), long before b's own edges enter
    the frame, so no layer edge and no long half-transparent chair."""
    h, w = shape
    m = np.zeros((h, w), np.float32)
    m[1170:, :430] = 1
    return cv2.GaussianBlur(m, (0, 0), 40)



def e3_layer_mask(key):
    """Step 1's layer mask, from this folder's mattes of the redrawn layers (work/e3-masks)."""
    if key not in _lm:
        m = np.asarray(Image.open(WK / "e3-masks" / f"{key}-raw.png"), dtype=np.float32) / 255
        m = cv2.dilate(m, np.ones((13, 13), np.uint8))
        m = cv2.GaussianBlur(m, (0, 0), 4)
        _lm[key] = dict(rect=V.e3_feather(m.shape, 0.07 if key == "E3-03b" else 0.05),
                        matte=np.clip(m, 0, 1).astype(np.float32), corner=chair_corner(m.shape))
    return _lm[key]


def e3_frame(t, n):
    e = V.e3_setup()
    s = SH["E3-03"]
    T0, T1 = s["t"] - 3 * FR, V.BLACK_AT
    x = min(1.0, max(0.0, (t - T0) / (T1 - T0)))
    p = float(np.interp(x, e["xs"], e["F"]))
    sc = math.exp(math.log(e["s0"]) * (1 - p) + math.log(e["s1"]) * p)
    rot = -e["ra"] * (1 - p)
    ff = e["ff0"] * (1 - p) + e["ff1"] * p
    c, sn = math.cos(rot), math.sin(rot)
    R = np.array([[c, -sn], [sn, c]]) * sc
    off = ff - R @ e["face_c"]
    Cam = np.array([[R[0, 0], R[0, 1], off[0]], [R[1, 0], R[1, 1], off[1]], [0, 0, 1]])

    def warp(im, T):
        return cv2.warpAffine(np.ascontiguousarray(im), (Cam @ T)[:2], (W, H), flags=cv2.INTER_LANCZOS4,
                              borderMode=cv2.BORDER_REPLICATE).astype(np.float32)

    def raw(name):
        return np.asarray(V.plate(name)[0], np.float32)[V.PAD:-V.PAD, V.PAD:-V.PAD]

    def pick(a, b, t_sw, nf):
        k = V.cos_ease((t - t_sw) / (nf * FR))
        return [(a, 1 - k), (b, k)]

    def fit(P):            # plates are at the drawing's own size already (the layer matrices are in its px)
        return P

    I3 = np.eye(3)
    out = warp(fit(c_plate(n)), I3)
    for key, src, T, r01, lo, hi in [("E3-03b", lambda: fit(b_plate(n)), e["Tb"], (1.07, 0.98), 0.74, 0.84),
                                     ("E3-03a", lambda: a2_plate(n), e["Ta"], (1.055, 0.95), 0.68, 0.80)]:
        frac = sc * abs(T[0, 0] + 1j * T[1, 0]) * 941 / W
        g = V.cos_ease((frac - lo) / (hi - lo))
        if g <= 1e-4:
            continue
        r = V.cos_ease((frac - r01[1]) / (r01[0] - r01[1]))
        if key == "E3-03b":
            r = 1.0       # polish R2 #3: b fades as one picture (its room matches c), no matte-cut chair or sweater
        lm = e3_layer_mask(key)
        img = warp(src(), T)
        if key == "E3-03b":       # the chair corner crosses to c in 8 frames as the plate push lands
            rr = 1 - V.cos_ease((t - CHAIR_X[0]) / (CHAIR_X[1] - CHAIR_X[0]))
            lm_t = lm["rect"] * (1 - (1 - rr) * lm["corner"])
        else:
            lm_t = lm["rect"] * (r + (1 - r) * lm["matte"])
        mask = cv2.warpAffine(lm_t, (Cam @ T)[:2], (W, H), flags=cv2.INTER_LINEAR, borderValue=0)[..., None] * g
        out = out * (1 - mask) + img * mask
    return out


# ---------------- the segment ----------------
PLATES = {"E1-02": plate_E102, "E1-03": plate_E103, "E3-01": plate_E301, "E3-02": plate_E302}


def grade_k(scene, t):
    """Polish R1 #3: the grade is full everywhere in the end, ramped in on the floor plate shared with seg-F
    (0 at the F/E1 cut 89.61, full by the cut to E1-02 at 91.01), so the cut from F stays invisible."""
    if scene == "E1":
        return V.cos_ease((t - 89.61) / (91.01 - 89.61))
    return 1.0


class ESeg(S.Seg):
    def frame(self, n):
        t = n / FPS
        if self.scene == "E3" and t >= V.BLACK_AT - 1e-6:
            return np.zeros((H, W, 3), np.uint8)
        if (self.scene == "E1" and t >= E2T[0][0]) or (self.scene == "E2" and t < KITNE):
            img = e2_frame(t, n)          # both segments carry the same frames over the E1/E2 dissolve
        else:
            img = self.shots_frame(n, t)
        return np.clip(grade(img, grade_k(self.scene, t)) + 0.5, 0, 255).astype(np.uint8)

    def shots_frame(self, n, t):
        out = None
        last = len(self.shots) - 1
        for i, s in enumerate(self.shots):
            a = -1e9 if i == 0 else s["a"]
            b = 1e9 if i == last else s["b"]
            if not (a - 1e-9 <= t < b):
                continue
            k = self.k(i, t)
            if k <= 1e-4:
                continue
            if s["cam"][0] == "zoom":
                img = e3_frame(t, n)
            else:
                box = V.cam_box(s, min(max(t, s["a"]), s["b"]))
                if s["id"] in self.plates:
                    img = S.render_arr(self.plates[s["id"]](n), box)
                else:
                    img = None
                    for name, wgt in zip(s["plates"], V.weights(s, t)):
                        if wgt > 1e-4:
                            r = V.render_plate(name, box) * wgt
                            img = r if img is None else img + r
            out = img * k if out is None else out + img * k
        return out


if __name__ == "__main__":
    scene = sys.argv[1]
    S.Seg = ESeg
    S.main(scene, PLATES, HERE / scene)
