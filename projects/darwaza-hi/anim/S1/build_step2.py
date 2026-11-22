"""Darwaza Scene 1, video step 2 v1: lip sync, hand moves, the walk, eyes open, on the APPROVED step 1 cut.

Same shots, joins, timing, camera pushes and audio as build_slideshow.py (S1-slideshow-v1.mp4, S1-TIMING.md): the
camera, join and dissolve code is imported from it unchanged. What changes is only what is drawn inside each shot
(plates 941x1672 composed per frame BEFORE the camera). Codex edits are registered on their key plate and pasted
through tight difference mattes (s1prep.py, prep7.py); everything outside a matte is the key's own pixels.
Frame numbers below are reel frames (30 fps). Schedules are in the SCHED_* tables. STEP2-NOTES.md has the why.
Run: ../H/py build_step2.py [--strip T0 T1] [--no-joined]
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_slideshow as SS          # noqa: E402  (camera, joins, plates, encoder)
import s1lib as L                     # noqa: E402

PROJ = SS.PROJ
FPS = SS.FPS
PS = (941, 1672)


def rgb(p):
    return L.rgb(HERE / p)


def msk(p):
    return L.mask(HERE / p)[..., None]


def comp(base, layer, a):
    return layer * a + base * (1 - a)


# ---------------- lip sync ----------------
ST = json.load(open(HERE / "lipsync/states.json"))["lines"]
LAUGH = {"S1-l2": (11.69, 12.45), "S1-l6": (32.71, 33.58)}      # a laugh: open-open-open-slight-slight pulses
LAUGHP = [2, 2, 2, 1, 1]


def mouth_state(lid, n):
    L_ = ST[lid]
    if lid in LAUGH and LAUGH[lid][0] <= n / FPS < LAUGH[lid][1]:
        return LAUGHP[(n - round(LAUGH[lid][0] * FPS)) % len(LAUGHP)]
    i = n - L_["first"]
    return L_["states"][i] if 0 <= i < len(L_["states"]) else 0


def load_patches(face, names="mouth"):
    meta = json.load(open(HERE / f"lipsync/{face}/box.json"))
    x, y, s = meta["box"]
    out = []
    for i in range(4):
        a = np.asarray(Image.open(HERE / f"lipsync/{face}/{names}{i}.png").convert("RGBA"), np.float32)
        out.append((a[..., :3], a[..., 3:] / 255))
    return (x, y, s, out)


MOUTH = {f: load_patches(f) for f in ("m02a", "b02b", "m04", "b06")}
FACE7 = {f: load_patches(f, "face") for f in ("m07a", "m07b")}


def paste(D, P, state):
    x, y, s, pats = P
    c, a = pats[state]
    D = D.copy()
    D[y:y + s, x:x + s] = c * a + D[y:y + s, x:x + s] * (1 - a)
    return D


def talk(D, face, lid, n, patches=MOUTH):
    return paste(D, patches[face], mouth_state(lid, n))


# ---------------- S1-02: pats, the time skip, the lift ----------------
K02A, K02B = L.frame("S1-02a"), L.frame("S1-02b")
P02 = {k: (rgb(f"r/{k}.png"), msk(f"m/{k}.png")) for k in ("p02a-lift1", "p02a-lift2", "p02b-low1", "p02b-low2")}
PAT = {}
for t in (SS.B["pat1"], SS.B["pat2"]):            # contact on the pat sound
    K = round(t * FPS)
    PAT.update({K - 7: "p02a-lift1", K - 6: "p02a-lift1", K - 5: "p02a-lift2", K - 4: "p02a-lift2",
                K - 3: "p02a-lift2", K - 2: "p02a-lift2", K - 1: "p02a-lift1"})
X02 = (339, 7)                                    # dissolve a -> low1 (time skip: she is already kneeling)
LIFT = {346: "p02b-low1", 347: "p02b-low1", 348: "p02b-low1", 349: "p02b-low2", 350: "p02b-low2"}


def p02a(n):
    D = K02A
    if n in PAT:
        D = comp(D, *P02[PAT[n]])
    return talk(D, "m02a", "S1-l1b", n)


def p02b(n):
    D = K02B
    if n < 351:
        D = comp(D, *P02[LIFT.get(n, "p02b-low1")])
    return talk(D, "b02b", "S1-l2", n)


def plate02(n):
    k = SS.cos_ease((n - X02[0]) / X02[1])
    if k <= 0:
        return p02a(n)
    if k >= 1:
        return p02b(n)
    return p02a(n) * (1 - k) + p02b(n) * k


# ---------------- S1-03: the sweater onto the chair, his hand leaves, her small smile ----------------
K03A, K03B = L.frame("S1-03a"), L.frame("S1-03b")
P03 = {k: (rgb(f"r/{k}.png"), msk(f"m/{k}.png")) for k in ("p03a-pre", "p03-i1h", "p03-i2h")}
yy, xx = np.mgrid[0:PS[1], 0:PS[0]]
FACE03 = np.clip((1 - (((xx - 541) / 40) ** 2 + ((yy - 706) / 52) ** 2)) / 0.35, 0, 1).astype(np.float32)[..., None]
I1 = comp(comp(K03A, *P03["p03-i1h"]), rgb("r/p03-i1f.png"), FACE03)
I2 = comp(comp(K03B, *P03["p03-i2h"]), rgb("r/p03-i2f.png"), FACE03)
_y = lambda A: ((A[..., 0] > 170) & (A[..., 1] > 120) & (A[..., 2] < 110) & (A[..., 0] - A[..., 2] > 110))
_sw = np.zeros(PS[::-1], np.uint8)
_sw[1080:, 320:780] = (_y(I1) | _y(I2))[1080:, 320:780]
SWEATER = cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(_sw, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)),
                                      np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 3)[..., None]
_sk = lambda A: ((A[..., 0] > 150) & (A[..., 0] - A[..., 2] > 40) & (A[..., 1] < 175) & ~_y(A)).astype(np.uint8)
_hand = cv2.dilate(_sk(I1) & (P03["p03-i1h"][1][..., 0] > 0.3).astype(np.uint8), np.ones((25, 25), np.uint8))
SWEATER = SWEATER * (1 - cv2.GaussianBlur(_hand.astype(np.float32), (0, 0), 4)[..., None])
DRAPE = round(SS.B["chair"] * FPS)                 # 533: the sweater lands on the chair


def plate03(n):
    if n < DRAPE:
        return comp(K03A, *P03["p03a-pre"])
    if n < 622:
        return K03A
    if n <= 624:
        return I1
    if n <= 628:                                   # he turns away in one step; only the sweater settles (4 frames)
        k = SS.cos_ease((n - 624) / 5)
        return comp(I2, I1 * (1 - k) + I2 * k, SWEATER)
    if n <= 629:
        return I2
    return K03B


# ---------------- S1-04: collar fix + her line ----------------
K04 = L.frame("S1-04")
P04 = {k: (rgb(f"r/{k}.png"), msk(f"m/{k}.png")) for k in ("p04-e1", "p04-em", "p04-e2")}
CLINK = round(SS.B["clink1"] * FPS)                # 676


def plate04(n):
    if n < CLINK:
        D = comp(K04, *P04["p04-e1"])
    elif n < 719:
        D = K04
    elif n < 723:
        D = comp(K04, *P04["p04-em"])
    else:
        D = comp(K04, *P04["p04-e2"])
    return talk(D, "m04", "S1-l4", n)


# ---------------- S1-05: hands to her feet, her hand onto his head ----------------
K05 = L.frame("S1-05")
P05 = {k: (rgb(f"r/{k}.png"), msk(f"m/{k}.png")) for k in ("p05-high", "p05-mid", "p05-back")}
BLESS = round(SS.B["clink2"] * FPS)                # 839


def plate05(n):
    D = K05
    if n < 822:
        D = comp(D, *P05["p05-back"])
    if n < BLESS - 4:
        D = comp(D, *P05["p05-high"])
    elif n < BLESS:
        D = comp(D, *P05["p05-mid"])
    return D


# ---------------- S1-06: her hand slips off his head + his line ----------------
K06A, K06B = L.frame("S1-06a"), L.frame("S1-06b")
P06 = {k: (rgb(f"r/{k}.png"), msk(f"m/{k}.png")) for k in ("p06-g1", "p06-g2b")}


def plate06(n):
    if n < 890:
        D = K06A
    elif n < 894:
        D = comp(K06B, *P06["p06-g1"])
    elif n < 898:
        D = comp(K06B, *P06["p06-g2b"])
    else:
        D = K06B
    return talk(D, "b06", "S1-l5", n)


# ---------------- S1-07: the walk, the wave over the shoulder, her laugh with open eyes ----------------
K07C = L.frame("S1-07c")
FIT = json.load(open(HERE / "walk/fit.json"))
HIS = {k: (rgb(f"r/7-{k}.png"), L.mask(HERE / f"m/7-{k}.png")) for k in ("07a", "W1", "W2", "W3", "07b", "R1", "R2", "R3")}
HER = {k: (rgb(f"r/7-M{k}.png"), msk(f"m/7-M{k}.png")) for k in ("a", "ab", "b", "bc")}
TIPS = (215, 905, 300, 1015)                       # his hair tips over her saree (her braid ends at y 905)


def _tips(C):
    x0, y0, x1, y1 = TIPS
    m = np.zeros(PS[::-1], np.float32)
    c = C[y0:y1, x0:x1]
    m[y0:y1, x0:x1] = (c.max(2) < 62) & (c.max(2) - c.min(2) < 30)      # near-black hair, not the maroon border
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    return cv2.dilate(m, np.ones((3, 3), np.uint8))


for _k in ("07a", "W1", "W2", "W3"):               # left of x 292 above her feet everything is hers, except his hair tips
    C, a = HIS[_k]
    a = a.copy()
    band = np.zeros(PS[::-1], np.uint8)            # her saree column: his only where he differs from 07c (her saree, no son)
    band[870:1130, 195:300] = (np.abs(C - K07C).max(2)[870:1130, 195:300] > 40)
    band[870:1130, 300:330] = 1
    band = cv2.dilate(cv2.morphologyEx(band, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), np.ones((3, 3), np.uint8))
    cb = C[870:1130, 195:330]
    pink = ((cb[..., 0] - cb[..., 1] > 50) & (cb[..., 2] > cb[..., 1] - 5)).astype(np.uint8)   # saree pink and border
    band[870:1130, 195:330] &= 1 - cv2.dilate(pink, np.ones((5, 5), np.uint8))
    a[870:1130, 195:300] = a[870:1130, 195:300] * band[870:1130, 195:300]
    a[870:1130, 300:330] = a[870:1130, 300:330] * band[870:1130, 300:330]
    a = np.maximum(a, cv2.GaussianBlur(_tips(C), (0, 0), 0.7))
    core = cv2.morphologyEx((a > 0.3).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    nc, lab, st, _ = cv2.connectedComponentsWithStats(core)                  # only what is joined to him
    core = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    a = a * np.maximum(cv2.dilate(core, np.ones((7, 7), np.uint8)), _tips(C))
    HIS[_k] = (C, a)
_his_a = cv2.GaussianBlur(cv2.dilate((HIS["07a"][1] > 0.3).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32), (0, 0), 1.2)
for _k in ("a", "ab"):                             # where his 07a head was, 07c (no son) shows her saree
    HER[_k] = (HER[_k][0], HER[_k][1] * (1 - _his_a[..., None]))
W0, W1_ = 975, 1027                                # the walk: 32.49 to 34.25
CYCLE = ["W1", "W2", "W3", "W2"]
A0, B0 = np.array([367.0, 990.0]), np.array([592.0, 972.0])   # path end corrected on the R1 head (QA 34.23)
SAB = 1.05
FADE7 = (1098, 12)                                 # he has gone to the car: his layer fades 36.60 to 37.00


def his_state(n):
    if n < W1_:
        d = "07a" if n < 979 else CYCLE[((n - 979) // 6) % 4]
        u = SS.soft((n - W0) / (W1_ - W0)) if n >= W0 else 0.0
        return d, u
    if n < 1030:
        return "R1", None
    if n < 1033:
        return "R2", None
    if n < 1066:
        return ("R3" if ((n - 1033) // 5) % 2 else "07b"), None
    return "07b", None


def her_state(n):
    if n < W1_:
        return "a"
    if n < 1031:
        return "ab"
    if n < 1098:
        return "b"
    if n < 1104:
        return "bc"
    return "c"


def plate07(n):
    D = K07C
    hs = her_state(n)
    if hs != "c":
        D = comp(D, *HER[hs])
        if hs in ("a", "ab", "b"):
            D = talk(D, "m07a" if hs != "b" else "m07b", "S1-l6", n, FACE7)
    d, u = his_state(n)
    C, a = HIS[d]
    if u is not None:                              # walk drawings: fit to the 07a figure, then along the path
        F = np.array(FIT[d] + [[0, 0, 1]])
        s = 1 + (SAB - 1) * u
        c = A0 + (B0 - A0) * u
        P = np.array([[s, 0, c[0] - s * A0[0]], [0, s, c[1] - s * A0[1]], [0, 0, 1]])
        M = (P @ F)[:2]
        C = cv2.warpAffine(C, M, PS, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        a = cv2.warpAffine(a, M, PS, flags=cv2.INTER_LINEAR)
    k = 1 - SS.cos_ease((n - FADE7[0]) / FADE7[1])
    if k <= 0:
        return D
    return comp(D, C, (a * k)[..., None])


# ---------------- S1-08: the door shuts ----------------
K08A, K08B = L.frame("S1-08a"), L.frame("S1-08b")
G8 = np.asarray(Image.open(HERE / "m/8-gap.png").convert("L"), np.float32) / 255
WEDGE = np.asarray(Image.open(HERE / "m/8-wedge.png").convert("L"), np.float32) / 255
SHUT = round(SS.B["door_shut"] * FPS)              # 1188
GX0, GX1 = 620, 663                                # the lit gap between the door edge and the frame


def plate08(n):
    k = min(1.0, max(0.0, (n - (SHUT - 10)) / 10)) ** 1.6       # the door swings shut, faster at the end
    edge = GX0 + (GX1 - GX0) * k
    colw = np.clip((xx[0] - edge) / 1.5, 0, 1).astype(np.float32)   # right of the moving edge: still open
    a = np.maximum(G8 * colw[None, :], WEDGE * (1 - k))[..., None]
    return K08B * (1 - a) + K08A * a


PLATES = {"S1-02": plate02, "S1-03": plate03, "S1-04": plate04, "S1-05": plate05, "S1-06": plate06,
          "S1-07": plate07, "S1-08": plate08}


def render_arr(arr, box):
    im = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))
    pw, ph = im.size
    bw, bh = (pw, pw * 16 / 9) if pw / ph <= 9 / 16 else (ph * 9 / 16, ph)
    ox, oy = (pw - bw) / 2, (ph - bh) / 2
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((SS.W, SS.H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      dtype=np.float32)


_slide_shot = SS.render_shot                     # the step 1 drawing of a shot (H-04, S1-01 stay as approved)


def render_shot(s, t):
    if s["id"] in PLATES:
        return render_arr(PLATES[s["id"]](round(t * FPS)), SS.cam_box(s, t))
    return _slide_shot(s, t)


SS.render_shot = render_shot                      # the slideshow's frame() (joins, dissolves) now draws step 2


def main():
    frame = SS.frame
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        a, b = round(float(sys.argv[i + 1]) * FPS), round(float(sys.argv[i + 2]) * FPS)
        d = HERE / "_strip2"
        d.mkdir(exist_ok=True)
        for n in range(a, b):
            Image.fromarray(frame(n)).save(d / f"f{n:04d}.png")
        return
    AUDIO = PROJ / "audio/S1/S1-mix.wav"
    enc1 = SS.encoder(HERE / "S1-step2-v1.mp4", [AUDIO], "[1:a]anull[aout]")
    joined = "--no-joined" not in sys.argv
    if joined:
        HMIX = PROJ / "audio/H/H-mix.wav"
        enc2 = SS.encoder(HERE / "HS1-step2-joined-v1.mp4", [HMIX, AUDIO],
                          f"[1:a]atrim=0:{SS.T0},asetpts=PTS-STARTPTS[h];[2:a]asetpts=PTS-STARTPTS[s];"
                          f"[h][s]concat=n=2:v=0:a=1[aout]")
        import importlib.util                     # the Hook's own build_step2.py (same file name as this one)
        sys.path.insert(0, str(PROJ / "anim/H"))
        spec = importlib.util.spec_from_file_location("hook_step2", PROJ / "anim/H/build_step2.py")
        hook = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(hook)
        for n in range(SS.N0):
            enc2.stdin.write(hook.frame(n).tobytes())
    for n in range(SS.N0, SS.N_END):
        fb = frame(n).tobytes()
        enc1.stdin.write(fb)
        if joined:
            enc2.stdin.write(fb)
    for e in [enc1] + ([enc2] if joined else []):
        e.stdin.close()
        e.wait()
    print("scene frames", SS.N_END - SS.N0)


if __name__ == "__main__":
    main()
