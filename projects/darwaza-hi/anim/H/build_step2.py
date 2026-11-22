"""Darwaza Hook (H), video step 2 v1: lip sync, in-betweens, glasses, on the APPROVED step 1 v2 cut.

Same shots, joins, timing, camera pushes and audio as build_slideshow.py (H-slideshow-v2.mp4, H-TIMING.md). What
changes is only what is drawn inside each shot (all plates 941x1672, composed per frame BEFORE the camera push):
  H-01  turn = real in-betweens (turn/e02..e07, Codex in-place edits from the turn guide), no crossfade:
        f0-8 H-01a, f9-11 e02 (eyes lead), f12-13 e03, f14-15 e04, f16 e05, f17 e06, f18-19 e07, f20 on H-01b.
        All pasted through ONE fixed feathered mask (work/M1.png); the room and table outside it are H-01b's.
        Lip sync from f20: lipsync/mouth0..3 (closed smile, slight, aa, o) on H-01b by lipsync/states.json.
  H-02  run + slip, GIF approach: run/c02..c13 (in-place edits of H-02a from run/guide12 + run/guide16 cell 15),
        each figure (+ its reflection) matted against the empty hall (run/r/empty.png, work/m2-*.png), on twos,
        ones into the slip: contacts L 3.02 (f91), R 3.27 (f98), the left foot slides out at the slip 3.50 (f105).
  H-03  plate = the hall floor without glasses (fall/r/empty-a.png); her body swaps to empty-b's (flat) on the thud
        (f122, 4.07) inside work/M3body.png; the glasses are sprites (work/gA.png bouncing, work/gB.png flat),
        hit 3.64, two bounces, skid to the H-03b spot, stop at 4.07; reflection mirrored about the floor line.
  H-04  unchanged (locked, still).
Run: ./py build_step2.py [--strip T0 T1]     (./py = uv env with numpy, pillow, opencv, scipy)
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
FR_DIR = PROJ / "board/frames"
AUDIO = PROJ / "audio/H/H-mix.wav"
OUT = HERE / "H-step2-v1.mp4"
W, H, FPS = 1080, 1920, 30
FR = 1 / FPS
PS = (941, 1672)
END = json.load(open(PROJ / "audio/H/timing.json"))["total"]
XD = 0.4


def f(n):
    return n / FPS


FULL = [0.0, 0.0, 100.0, 100.0]


def toward(s, cx, cy):
    w = 100.0 / s
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


def img(p):
    return np.asarray(Image.open(p).convert("RGB").resize(PS, Image.LANCZOS), np.float32)


def alpha(p):
    return np.asarray(Image.open(p).convert("L").resize(PS, Image.LANCZOS), np.float32)[..., None] / 255


def rgba(p):
    a = np.asarray(Image.open(p).convert("RGBA").resize(PS, Image.LANCZOS), np.float32)
    return a[..., :3], a[..., 3:] / 255


# ---------------- H-01: turn in-betweens + lip sync ----------------
H01B = img(HERE / "turn/r/H-01b.png")
M1 = alpha(HERE / "work/M1.png")
TURN = {"a": img(FR_DIR / "H-01a.png"), **{f"e0{k}": img(HERE / f"turn/r/e0{k}.png") for k in range(2, 8)}}
T_SCHED = {**{n: "a" for n in range(0, 9)}, 9: "e02", 10: "e02", 11: "e02", 12: "e03", 13: "e03", 14: "e04",
           15: "e04", 16: "e05", 17: "e06", 18: "e07", 19: "e07"}
box = json.load(open(HERE / "lipsync/box.json"))
MX, MY, MS = box["box"]
MOUTHS = []
for i in range(4):
    m = np.asarray(Image.open(HERE / f"lipsync/mouth{i}.png").convert("RGBA"), np.float32)
    MOUTHS.append((m[..., :3], m[..., 3:] / 255))
STATES = json.load(open(HERE / "lipsync/states.json"))["states"]


def mouth_state(n):
    return STATES[n] if n < len(STATES) else 0


def plate_h01(n):
    d = T_SCHED.get(n, "b")
    if d == "b":
        D = H01B.copy()
        c, a = MOUTHS[mouth_state(n)]
        D[MY:MY + MS, MX:MX + MS] = c * a + D[MY:MY + MS, MX:MX + MS] * (1 - a)
    else:
        D = TURN[d]
    return D * M1 + H01B * (1 - M1)


# ---------------- H-02: run and slip ----------------
E2 = img(HERE / "run/r/empty.png")
RUN_NAMES = ["H-02a", "c02", "c03", "c04", "c05", "c06", "c07", "c08", "c11", "c12", "c13", "H-02b"]
RUN = {}
for nm in RUN_NAMES:
    D = img(FR_DIR / "H-02a.png") if nm == "H-02a" else img(HERE / f"run/r/{nm}.png")
    RUN[nm] = (D, alpha(HERE / f"work/m2-{nm}.png"))
R_SCHED = {83: "H-02a", 84: "H-02a", 85: "c02", 86: "c02", 87: "c03", 88: "c03", 89: "c04", 90: "c04",
           91: "c05", 92: "c05", 93: "c06", 94: "c06", 95: "c07", 96: "c07", 97: "c08", 98: "H-02a", 99: "H-02a",
           100: "c02", 101: "c11", 102: "c12", 103: "c12", 104: "c13", 105: "H-02b", 106: "H-02b", 107: "H-02b"}


def plate_h02(n):
    D, a = RUN[R_SCHED.get(n, "H-02a" if n < 83 else "H-02b")]
    return D * a + E2 * (1 - a)


# ---------------- H-03: glasses bounce and skid, body settles on the thud ----------------
EA, EB = img(HERE / "fall/r/empty-a.png"), img(HERE / "fall/r/empty-b.png")
MB = alpha(HERE / "work/M3body.png")
GL = json.load(open(HERE / "work/glasses.json"))
SPR = {k: rgba(HERE / f"work/g{k}.png") for k in ("A", "B")}
SA, SB = np.array(GL["A"]["centre"]), np.array(GL["B"]["centre"])
HIT, STOP, THUD = 109, 122, 122
BOUNCE = {108: 40, 109: 0, 110: 22, 111: 30, 112: 24, 113: 10, 114: 0, 115: 6, 116: 0}
ROT_A = {108: 4.0, 109: 0.0, 110: -3.0, 111: -4.0, 112: -3.0, 113: -1.0}


def glasses_state(n):
    x = min(1.0, max(0.0, (n - HIT) / (STOP - HIT)))
    u = 1 - (1 - x) ** 2.2
    p = SA + (SB - SA) * u
    if n < HIT:
        p = SA + np.array([14.0, 0.0])
    tag = "A" if n <= 113 else "B"
    rot = ROT_A.get(n, 0.0) if tag == "A" else 3.0 * max(0.0, 1 - (n - 114) / (STOP - 114))
    return tag, p, BOUNCE.get(n, 0), rot


def layer(tag, p, h, rot):
    c, a = SPR[tag]
    cen = SA if tag == "A" else SB
    M = cv2.getRotationMatrix2D((float(cen[0]), float(cen[1])), rot, 1.0)
    M[0, 2] += p[0] - cen[0]
    M[1, 2] += p[1] - cen[1] - h
    cw = cv2.warpAffine(np.dstack([c * a, a]), M, PS, flags=cv2.INTER_LINEAR)
    floor = GL[tag]["contact"] + (p[1] - cen[1])     # the floor line under the glasses at rest
    return cw[..., :3], cw[..., 3:], floor


def plate_h03(n):
    base = EB * MB + EA * (1 - MB) if n >= THUD else EA
    tag, p, h, rot = glasses_state(n)
    pc, pa, fl = layer(tag, p, h, rot)
    # reflection: mirror about the floor line, soft, faint, warm
    ys = np.arange(PS[1])
    src = np.clip((2 * fl - ys).astype(int), 0, PS[1] - 1)
    rc, ra = pc[src], pa[src]
    rc = cv2.GaussianBlur(rc, (0, 0), sigmaX=2.0, sigmaY=5.0)
    ra = cv2.GaussianBlur(ra, (0, 0), sigmaX=2.0, sigmaY=5.0)[..., None] * 0.32
    ra[: int(fl)] = 0
    rcol = rc / np.maximum(cv2.GaussianBlur(pa[src], (0, 0), sigmaX=2.0, sigmaY=5.0)[..., None], 1e-3)
    out = base * (1 - ra) + np.clip(rcol, 0, 255) * ra
    return pc + out * (1 - pa)


H04 = img(FR_DIR / "H-04.png")

SHOTS = [
    dict(id="H-01", plate=plate_h01, cam=(FULL, [3.0, 2.0, 94.0, 94.0]), out=("dissolve", f(83))),
    dict(id="H-02", plate=plate_h02, cam=(FULL, toward(1.04, 55, 55)), out=("hard", f(108))),
    dict(id="H-03", plate=plate_h03, cam=(FULL, toward(1.04, 48, 64)), out=("dissolve", f(122))),
    dict(id="H-04", plate=lambda n: H04, cam=None, out=None),
]
t = 0.0
for s in SHOTS:
    s["a"] = t
    o = s["out"]
    if o is None:
        s["b"] = END
    elif o[0] == "hard":
        s["b"] = o[1]; t = o[1]
    else:
        s["b"] = o[1] + XD; t = o[1]


def cos_ease(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def soft(x):
    x = min(1.0, max(0.0, x))
    return 0.5 * x + 0.5 * cos_ease(x)


def lerp(a, b, u):
    return [a[i] + (b[i] - a[i]) * u for i in range(4)]


def render_plate(arr, box):
    im = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))
    pw, ph = im.size
    if pw / ph > 9 / 16:
        bh, bw = ph, ph * 9 / 16
    else:
        bw, bh = pw, pw * 16 / 9
    ox, oy = (pw - bw) / 2, (ph - bh) / 2
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      dtype=np.float32)


def frame(n):
    t = f(n)
    out = None
    for i, s in enumerate(SHOTS):
        if not (s["a"] <= t < s["b"]):
            continue
        k = 1.0
        prev = SHOTS[i - 1]["out"] if i else None
        if prev and prev[0] == "dissolve":
            k = cos_ease((t - prev[1]) / XD)
        if s["out"] and s["out"][0] == "dissolve":
            k = min(k, 1 - cos_ease((t - s["out"][1]) / XD))
        if k <= 1e-4:
            continue
        box = FULL if s["cam"] is None else lerp(*s["cam"], soft((t - s["a"]) / (s["b"] - s["a"])))
        a = render_plate(s["plate"](n), box) * k
        out = a if out is None else out + a
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def main():
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        n0, n1 = round(float(sys.argv[i + 1]) * FPS), round(float(sys.argv[i + 2]) * FPS)
        d = HERE / "_strip2"
        d.mkdir(exist_ok=True)
        for n in range(n0, n1):
            Image.fromarray(frame(n)).save(d / f"f{n:04d}.png")
        return
    nframes = round(END * FPS)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-shortest",
         "-movflags", "+faststart", str(OUT)], stdin=subprocess.PIPE)
    for n in range(nframes):
        enc.stdin.write(frame(n).tobytes())
    enc.stdin.close()
    enc.wait()
    print("frames", nframes, "->", OUT)


if __name__ == "__main__":
    main()
