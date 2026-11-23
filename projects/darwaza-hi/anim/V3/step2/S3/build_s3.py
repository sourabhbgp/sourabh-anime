"""Darwaza v3 step 2: Scene 3a, Scene 3b and the floor (S3-A1 to S3-07, which carries E1-01 on the same plate),
reel 62.59 to 91.01 plus handles. Same shots, cuts, cameras and pushes as step 1 (build_v3.py); only the drawing inside
each shot changes, composed on the 941x1672 plate before the camera:
  S3-A1  the roti turns: a to b inside the hand matte only (work/MA1), 4 frames into 64.19.
  S3-A2  SLOW 2 (65.89 to 69.29): real in-betweens played slowly through one figure mask (work/MA2, room S3-A2a):
         a, ab (in by 66.50), b (peak, in by 67.05, held), bc1 (67.75), bc2 (68.15), c (68.50), each eased in over 6
         frames (slow motion), the bell's tail and the box set down outside under it.
  S3-A3  the foot pushes the box in on the scrape 69.69 to 70.59: a, m1 (69.95), m2 (70.35, the box where it stops),
         the door half shut (70.75), b on the latch 70.89; whole edited frames (registered within 0.7 px), so the door's light on the wall leaves with it.
  S3-03  a to b (hope wakes) 76.40, 10 frames, figure mask (work/M03); lip sync on b for 'Kahin... khud toh nahi aa
         raha?' (lips/s303b, 4 mouths, head locked); phone down and comb up: bc in by 78.86, c (the comb) by 78.96.
  S3-04  the wipe stroke (wipe into c by 79.45, work/M04wipe), c to a 79.71 (4 frames, as step 1), the plate lowers
         (mid by 79.90) and touches down on 80.01 (work/M04plate).
  S3-05  one blink (81.00 to 81.13), then the sink as the light dies: s1 (81.45), s2 (81.80), H-01a (82.11); the gold
         to blue light runs 81.30 to 82.11 over the room and, as a light ratio, over the gold in-betweens.
  S3-07  locked: the feet shift weight (84.40 to 84.60), the feet go (strip only, 85.46 to 85.66), her fingers open
         (half 86.31, open 86.61, hand only), the strip warms (86.79 to 87.59), the fingers rest (87.25), the light
         dies to night 87.81 to 88.61, E1-01 her eyes move 90.11 (8 frames).
Run: ../../../H/py build_s3.py [--strip T0 T1] [--frames t,t,...] [--seg]
"""
import json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "H"))
import seglib as L  # noqa: E402

FPS, FR = 30, 1 / 30
F = L.frame_img
R = lambda n: L.img(HERE / "r" / f"{n}.png")  # "../r2/x" reaches r2/
M = lambda n: L.alpha(HERE / "work" / f"{n}.png")
FLAP = json.load(open(HERE.parent / "flap-v3b.json"))["states"]


def ce(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * np.cos(np.pi * x)


def track(t, first, keys):
    """first = drawing at the start; keys = [(t_in, drawing, frames)]: each drawing fully in at t_in after an eased
    fade of `frames`. Returns [(drawing, weight)]."""
    w = {first: 1.0}
    for t_in, d, n in keys:
        k = ce((t - (t_in - n * FR)) / (n * FR)) if n else float(t >= t_in)
        if k <= 0:
            break
        w = {a: v * (1 - k) for a, v in w.items()}
        w[d] = w.get(d, 0.0) + k
    return [(d, v) for d, v in w.items() if v > 1e-4]


def mix(items, look):
    out = None
    for d, v in items:
        a = look(d) * v
        out = a if out is None else out + a
    return out


def lip_state(n):
    s = FLAP[n] if n < len(FLAP) else 0
    return 0 if s == 0 else 1 if s == 1 else 2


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
    D = D.copy()
    D[y:y + s, x:x + s] = c * a + D[y:y + s, x:x + s] * (1 - a)
    return D


# ---------------- S3-A1 ----------------
A1a, A1b, MA1 = F("S3-A1a"), F("S3-A1b"), M("MA1")


def plate_a1(t):
    k = ce((t - (64.19 - 4 * FR)) / (4 * FR))
    return A1a * (1 - MA1 * k) + A1b * (MA1 * k)


# ---------------- S3-A2 ----------------
A2 = {"a": F("S3-A2a"), "ab": R("A2-ab"), "b": F("S3-A2b"), "bc1": R("A2-bc1"), "bc2": R("A2-bc2"), "c": F("S3-A2c")}
MA2 = M("MA2")
K_A2 = [(66.50, "ab", 6), (67.05, "b", 6), (67.75, "bc1", 6), (68.15, "bc2", 6), (68.50, "c", 6)]


def plate_a2(t):
    fig = mix(track(t, "a", K_A2), A2.get)
    return fig * MA2 + A2["a"] * (1 - MA2)


# ---------------- S3-A3 ----------------
A3 = {"a": F("S3-A3a"), "m1": R("A3-m1"), "m2": R("A3-m2"), "door": R("A3-door"), "b": F("S3-A3b")}
MA3 = np.ones((1672, 941, 1), np.float32)   # whole edited frames (registered within 0.7 px): the open door's light spill on the wall comes and goes with the door
K_A3 = [(69.95, "m1", 6), (70.35, "m2", 6), (70.75, "door", 4), (70.89, "b", 3)]


# Polish r2 (QA 3, 4): drawer2's door-ajar frame to S3-A3b. The box (S3-A3b's, cut out by prep_s3_r2.py) slides the
# last few cm in from where it stands in the ajar frame during the scrape 69.69 to 70.59; the door swings shut onto
# the latch 70.89 (5 frames, the streetlight strip narrowing with it); the very slow push is build_v3 PATHS "box".
_BX = np.load(HERE / "r2/box.npz")
BOX_RGB, BOX_A, BOX_ANCHOR = _BX["rgb"], _BX["alpha"].astype(np.float32), _BX["anchor"]
BOX_START, BOX_SCALE = np.float32([121.5, -53.0]), 0.85      # measured on the ajar box (bottom centre, height and width)
AJ_NOBOX, B_NOBOX = R("../r2/ajar-nobox-r"), R("../r2/b-nobox-r")


def plate_a3(t):
    u = float(ce((t - 69.69) / 0.90))
    sc = BOX_SCALE + (1 - BOX_SCALE) * u
    dx, dy = BOX_START * (1 - u)
    ax, ay = BOX_ANCHOR
    M_ = np.float32([[sc, 0, ax + dx - sc * ax], [0, sc, ay + dy - sc * ay]])
    rgb = cv2.warpAffine(BOX_RGB, M_, L.PS, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = cv2.warpAffine(BOX_A, M_, L.PS, flags=cv2.INTER_LINEAR, borderValue=0)[..., None]
    kd = float(ce((t - (70.89 - 5 * FR)) / (5 * FR)))
    base = AJ_NOBOX * (1 - kd) + B_NOBOX * kd
    return base * (1 - a) + rgb * a


# ---------------- S3-03 ----------------
S03 = {"a": F("S3-03a"), "b": F("S3-03b"), "bc": R("S3-03-bc"), "c": F("S3-03c")}
M03 = M("M03")
LIP03 = mouth_set(HERE / "lips/s303b")
K_03 = [(76.40 + 10 * FR, "b", 10), (78.86, "bc", 4), (78.96, "c", 3)]


def plate_03(t):
    n = round(t * FPS)
    look = lambda d: paste_mouth(S03["b"], LIP03, lip_state(n)) if d == "b" and 76.45 <= t <= 78.85 else S03[d]
    fig = mix(track(t, "a", K_03), look)
    return fig * M03 + S03["b"] * (1 - M03)


# ---------------- S3-04 ----------------
S04 = {"wipe": R("S3-04-wipe"), "c": F("S3-04c"), "a": F("S3-04a"), "mid": R("S3-04-mid"), "b": F("S3-04b")}
MW, MP = M("M04wipe"), M("M04plate")


def plate_04(t):
    kw = ce((t - (79.45 - 6 * FR)) / (6 * FR))
    C = S04["c"] * (1 - MW) + (S04["wipe"] * (1 - kw) + S04["c"] * kw) * MW
    pl = mix(track(t, "a", [(79.90, "mid", 3), (80.01, "b", 3)]), S04.get)
    P = S04["b"] * (1 - MP) + pl * MP
    kc = ce((t - 79.71) / (4 * FR))                 # c to a, the insert's two drawings (as step 1)
    return C * (1 - kc) + P * kc


# ---------------- S3-05 ----------------
S05 = {"a": F("S3-05a"), "s1": R("S3-05-s1"), "s2": R("S3-05-s2"), "z": F("H-01a"), "blink": R("S3-05-blink")}
M05, ME5 = M("M05"), M("M05eyes")
_ga = cv2.GaussianBlur(S05["a"], (0, 0), 25) + 4
_gz = cv2.GaussianBlur(S05["z"], (0, 0), 25) + 4
RATIO = np.clip(_gz / _ga, 0.2, 2.0)
BLINK5 = {2430: 0.5, 2431: 1.0, 2432: 1.0, 2433: 1.0, 2434: 0.5}
K_05 = [(81.45, "s1", 6), (81.80, "s2", 6), (82.11, "z", 6)]


def plate_05(t):
    n = round(t * FPS)
    lt = ce((t - 81.30) / (82.11 - 81.30))
    gold = lambda D: D * ((1 - lt) + lt * RATIO)

    def look(d):
        if d == "z":
            return S05["z"]
        D = S05[d]
        if d == "a" and BLINK5.get(n):
            b = BLINK5[n]
            D = D * (1 - ME5 * b) + S05["blink"] * (ME5 * b)
        return gold(D)
    fig = mix(track(t, "a", K_05), look)
    room = S05["a"] * (1 - lt) + S05["z"] * lt
    return fig * M05 + room * (1 - M05)


# ---------------- S3-07 (+ E1-01) ----------------
def _reg(n):
    """the plate shifted by step 1's registration offset (build_v3.OFFSET), so the locked floor never moves"""
    dx, dy = L.B.OFFSET.get(n, (0.0, 0.0))
    return cv2.warpAffine(F(n), np.float32([[1, 0, -dx], [0, 1, -dy]]), L.PS, flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)


H7, F7, G7, J7, E1 = F("H-07"), F("S3-07f"), _reg("S3-07g"), _reg("S3-07j"), _reg("E1-01a")
FING = R("S3-07-fing")
MS, MH = M("M07strip"), M("M07hand")
HOOK = HERE.parent / "H"
FEET, MF = L.img(HOOK / "r/h07-feet.png"), L.alpha(HOOK / "work/M07-feet.png")


def plate_07(t):
    kf = ce((t - 84.40) / 0.20) * (1 - ce((t - 85.46) / (6 * FR)))
    N = H7 * (1 - MF * kf) + FEET * (MF * kf)
    ks = ce((t - (85.66 - 6 * FR)) / (6 * FR))
    N = N * (1 - MS * ks) + F7 * (MS * ks)
    kg = ce((t - 86.79) / 0.80)
    N = N * (1 - kg) + G7 * kg
    Hd = mix(track(t, "h", [(86.31, "fing", 4), (86.61, "f", 4), (87.25, "g", 4)]),
             {"h": H7, "fing": FING, "f": F7, "g": G7}.get)
    P = N * (1 - MH) + Hd * MH
    kj = ce((t - 87.81) / 0.80)
    P = P * (1 - kj) + J7 * kj
    ke = ce((t - 90.11) / (8 * FR))
    return P * (1 - ke) + E1 * ke


IDS = ["S3-A1", "S3-A2", "S3-A3", "S3-B1", "S3-03", "S3-04", "S3-05", "S3-06", "S3-07"]
FNS = {"S3-A1": plate_a1, "S3-A2": plate_a2, "S3-A3": plate_a3, "S3-03": plate_03, "S3-04": plate_04,
       "S3-05": plate_05, "S3-07": plate_07}

if __name__ == "__main__":
    a = sys.argv
    if "--strip" in a:
        i = a.index("--strip")
        L.strip(IDS, FNS, float(a[i + 1]), float(a[i + 2]), HERE / "_strip")
    if "--frames" in a:
        d = HERE / "_frames"; d.mkdir(exist_ok=True)
        for t in map(float, a[a.index("--frames") + 1].split(",")):
            Image.fromarray(L.frame_t(t, IDS, FNS)).save(d / f"t{t:07.3f}.png")
    if "--seg" in a:
        print(L.render_segment("S3", IDS, FNS, HERE.parent))
