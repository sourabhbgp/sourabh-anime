#!/usr/bin/env python3
"""Reel 14 Darwaza r5 (BUILD-R5-BRIEF.md, 2026-12-05): r4b with ONE calm camera and fewer end frames. Same audio as r4
(sound/r4/hook-s2-s3-r4.wav, 1480 frames, 49.33 s): the clock and every line are unchanged. No new art.
build_r4.py is imported for its plates and helpers and left untouched.

Camera rule: every shot is one slow push over everything it is on screen (dissolve tails included), the box moving
LINEARLY from its first to its last framing (constant speed, every edge at a fixed px/frame), ratio 1.03-1.04.
Kept as approved hook action (not on the rule): H4 the fall (camera follows the fall down-left, accelerating) and
H5 the thud (6-frame jolt, Sourabh's slow pull-out 1.18 > 1.00 off her forehead).
Shot changes: 0.7 s dissolves (21 frames, weights 1/22..21/22); no zoom-throughs. Hard cuts kept: the hook's action
cuts (H1 > H3 > fall > THUD > H9f), scene 2's approved r3 cuts (on the bolt, "Ungli", the bell dying, the jump),
b3 > S3-01a (the cab's sound cuts in, 709).
Slam beat: S3-03a holds through the SLAM (985) > dissolve 985-1005 > S3-03c-cu > dissolve 1049-1069 > S3-03b (her
tease from 1060, lip flap). Switch beat: S3-04c > dissolve 1223-1243 > S3-05a ("ungli nahi hataunga!") > dissolve
1273-1293 > S3-05b-cu (smile) > features dissolve 1323-1343 > S3-05c-cu, slow push > dissolve to black 1429-1449.
Writes video/r5/<name>.mp4 and <name>-cam.json (the camera box of every frame, for check_r5.py).
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r5/build_r5.py <name> [--frames a,b,c]
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
spec = importlib.util.spec_from_file_location("build_r4", PRJ / "video/r4/build_r4.py")
R4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R4)
HK, S2, S3 = R4.HK, R4.S2, R4.S3
FPS, W, H, PW, PH = R4.FPS, R4.W, R4.H, R4.PW, R4.PH
NF, F_HOOK, F_JUMP, F_S3, FR = R4.NF, R4.F_HOOK, R4.F_JUMP, R4.F_S3, R4.FR
load, zbox, st = R4.load, R4.zbox, R4.st
LIP_M, LIP_B = R4.LIP_M, R4.LIP_B
D = 21                                                   # every shot dissolve: 0.7 s

# ---------------- camera log: (tag, scale) per output frame, scale = full-height view / box width ----------------
CUR = [0]
LOG = {}


def log(tag, scale):
    LOG.setdefault(CUR[0], []).append((tag, round(float(scale), 6)))


_hk_view = HK.view
def hk_view(im, z, fx, fy, dx=0.0, dy=0.0):
    iw, ih = im.size
    cw = min(iw / z, ih * W / H)
    log("hook", min(iw, ih * W / H) / cw)
    return _hk_view(im, z, fx, fy, dx, dy)
HK.view = hk_view

_s2_view = S2.view
def s2_view(arr, z, fx, fy):
    ih, iw = arr.shape[:2]
    cw = min(iw / z, ih * W / H)
    log("s2", min(iw, ih * W / H) / cw)
    return _s2_view(arr, z, fx, fy)
S2.view = s2_view


def view(arr, box, tag):
    full = min(PW, PH * W / H)
    log(tag, full / box[2])
    return R4.view(arr, box)


# ---------------- the hook: H1 and H3 linear, H9f one linear push to the bloom ----------------
H9F0, H9F1 = HK.FM["H9fa"], F_HOOK                     # 95 .. 223 (the bloom ends the hook)
_hk_cam = HK.cam
def hk_cam(i, f):
    sid, f0, (z0, z1, fx0, fy0, fx1, fy1) = HK.SHOTS[i]
    if sid in ("H1", "H3"):
        f1 = HK.SHOTS[i + 1][1]
        u = (f - f0) / (f1 - 1 - f0)
        return 1.002 + 0.03 * u, fx0, fy0, 0.0          # 1.002: the plates are 1-3 px short of 9:16, z 1.000 clamps
    if sid == "H9F":                                    # output frame clock (r4's still hold slows the drawing clock)
        z = 1.00 + 0.04 * (CUR[0] - H9F0) / (H9F1 - 1 - H9F0)
        ph, pw = HK.h9()["fa"].shape[:2]
        return z * pw / (ph * W / H), 0.0, 0.0, 0.0
    return _hk_cam(i, f)                                # H4 fall, H5 thud: approved action moves, unchanged
HK.cam = hk_cam


def hook(f):
    g = f if f < 155 else 155 + (f - 155) * 10 / 31 if f < 186 else f - 21   # r4's +0.7 s still hold on H9f
    return np.asarray(HK.frame(g), np.float32)


# ---------------- scene 2: r4's shots, each a linear push ----------------
S2_END = 258 + D // 2                                  # the last shot is on screen into the dissolve to the shoes
S2.SHOTS = [
    ("A", 0, (1.14, 1.18, 0.50, 1.00, 0.45, 1.00)),
    ("S2", 60, (1.002, 1.042, 0.56, 0.38, 0.56, 0.36)),
    ("S3", 141, (1.002, 1.042, 0.50, 0.42, 0.50, 0.42)),
    ("S4", 180, (1.02, 1.06, 0.52, 0.40, 0.50, 0.38)),
]
def s2_cam(i, f):
    sid, f0, (z0, z1, fx0, fy0, fx1, fy1) = S2.SHOTS[i]
    f1 = S2.SHOTS[i + 1][1] if i + 1 < len(S2.SHOTS) else S2_END + 1
    u = (f - f0) / (f1 - 1 - f0)
    return z0 + (z1 - z0) * u, fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u
S2.cam = s2_cam


def scene2(g):
    return S2.opening(S2.frame(g), g)


# ---------------- linear box push ----------------
def lin(f, a, b, z0, z1, c0, c1):
    """box from zbox(z0, c0) on frame a to zbox(z1, c1) on frame b, every coordinate linear (inside the plate)"""
    u = (f - a) / (b - a)
    return zbox(z0, *c0) * (1 - u) + zbox(z1, *c1) * u


def dw(f, d0):
    """weight of the incoming picture in a D-frame dissolve starting on d0"""
    return min(1.0, max(0.0, (f - d0 + 1) / (D + 1)))


# ---------------- the jump: one camera over S2-04b > b1 > b2 > b3 ----------------
J0, J1 = F_JUMP - D // 2, F_S3 + FR["s01a"] - 1        # 471 .. 708
JF = F_S3 + 15 - D // 2                                 # 04b > b1: 21 frames centred on r4's fade (576-596)
JB2, JB3 = F_S3 + FR["b2"], F_S3 + FR["b3"]


def jump(f):
    box = lin(f, J0, J1, 1.00, 1.04, (0.47, 0.58), (0.47, 0.58))   # centred on the shoes, never drifting right
    def mix(a, b, f0, n):
        u = min(1.0, max(0.0, (f - f0 + 1) / (n + 1)))
        return load(a) * (1 - u) + load(b) * u
    if f < JF:
        p = load("S2-04b")
    elif f < JF + D:
        p = mix("S2-04b", "S2S3-b1", JF, D)
    elif f < JB2 - 3:
        p = load("S2S3-b1")
    elif f < JB3 - 2:
        p = mix("S2S3-b1", "S2S3-b2", JB2 - 3, 6)                    # the foot goes in (action, r4)
    else:
        p = mix("S2S3-b2", "S2S3-b3", JB3 - 2, 4)                    # the step (action, r4)
    return view(p, box, "jump")


# ---------------- scene 3 shots: (name, first frame on screen, last frame on screen) in REEL frames ----------------
L = lambda k: F_S3 + FR[k]
X = {  # dissolve starts (reel)
    "02f": L("s02f") - D // 2, "02b": L("s02b") - D // 2, "03a": L("s03a") - D // 2,
    "03ccu": L("cab_door"),                              # starts ON the slam: the slam lands on her open arms
    "03b": F_S3 + 478,                                   # 03b > 50 % when her tease starts (489 local)
    "04f": L("s04") - D // 2, "04c": L("wide") - D // 2,
    "05a": L("ungli") - D + 1,                           # 05a full on "ungli"
    "05bcu": L("smile"),                                 # after "hataunga!" ends
    "05ccu": L("s05c") - D // 2,                         # features
    "black": L("black") - D,                             # 1429: dissolve to black, black from 1450
}
SHOTS = [
    ("01a", L("s01a"), X["02f"] + D - 1, 1.00, 1.04, (0.50, 0.45), (0.54, 0.44)),
    ("02f", X["02f"], X["02b"] + D - 1, 1.00, 1.04, (0.50, 0.42), (0.50, 0.40)),
    ("02bc", X["02b"], X["03a"] + D - 1, 1.00, 1.035, (0.55, 0.50), (0.58, 0.52)),
    ("03a", X["03a"], X["03ccu"] + D - 1, 1.00, 1.04, (0.55, 0.40), (0.58, 0.38)),
    ("03ccu", X["03ccu"], X["03b"] + D - 1, 1.00, 1.04, (0.50, 0.42), (0.50, 0.40)),
    ("03b", X["03b"], X["04f"] + D - 1, 1.00, 1.035, (0.36, 0.45), (0.35, 0.44)),
    ("04fg", X["04f"], X["04c"] + D - 1, 1.00, 1.035, (0.55, 0.45), (0.57, 0.44)),
    ("04c", X["04c"], X["05a"] + D - 1, 1.00, 1.035, (0.50, 0.50), (0.46, 0.50)),
    ("05a", X["05a"], X["05bcu"] + D - 1, 1.00, 1.035, (0.42, 0.46), (0.43, 0.455)),
    ("05cu", X["05bcu"], X["black"] + D - 1, 1.00, 1.04, (0.50, 0.42), (0.50, 0.38)),
]


def plate(name, f):
    k = f - F_S3                                         # scene 3 local frame (lip flap, cab roll)
    if name == "01a":
        return load("S3-01a")
    if name == "02f":
        return load("S3-02f")
    if name == "02bc":
        return load("S3-02c" if k >= FR["touch"] else "S3-02b")
    if name == "03a":
        return load("S3-03a")
    if name == "03ccu":
        return load("S3-03c-cu")
    if name == "03b":
        return load("S3-03b" if st(LIP_M, k) >= 2 else "S3-03b-m-closed")
    if name == "04fg":
        if st(LIP_B, k) >= 2:
            return load("S3-04f")
        m = S3.swapmask("S3-04f", "S3-04g")
        return load("S3-04f") * (1 - m) + load("S3-04g") * m
    if name == "04c":
        return S3.wide(k)
    if name == "05a":
        return load("S3-05a")
    if name == "05cu":
        u = dw(f, X["05ccu"])
        return load("S3-05b-cu") * (1 - u) + load("S3-05c-cu") * u if u < 1 else load("S3-05c-cu")
    raise KeyError(name)


def shot(i, f):
    name, a, b, z0, z1, c0, c1 = SHOTS[i]
    return view(plate(name, f), lin(f, a, b, z0, z1, c0, c1), name)


def scene3(f):
    on = [i for i, s in enumerate(SHOTS) if s[1] <= f <= s[2]]
    if len(on) == 1:
        out = shot(on[0], f)
    else:                                                # two shots overlap only inside a dissolve
        i, j = on
        w = dw(f, SHOTS[j][1])
        out = shot(i, f) * (1 - w) + shot(j, f) * w
    if f >= X["black"]:
        out = out * (1 - dw(f, X["black"]))
    return out


def frame(f):
    CUR[0] = f
    if f < F_HOOK:
        return hook(f)
    if f < J0:
        return scene2(f - F_HOOK)
    if f < F_JUMP + D // 2 + 1:                          # scene 2 > the shoes: dissolve 471-491
        a = scene2(f - F_HOOK)
        w = dw(f, J0)
        return a * (1 - w) + jump(f) * w
    if f <= J1:
        return jump(f)
    if f >= X["black"] + D:
        return np.zeros((H, W, 3), np.float32)
    return scene3(f)


def out(f):
    return Image.fromarray(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "r5-test"
    if "--frames" in args:
        for f in [int(x) for x in args[args.index("--frames") + 1].split(",")]:
            out(f).save(HERE / "work" / f"{name}-f{f:04d}.png")
        return
    dst = HERE / f"{name}.mp4"
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF}  audio {R4.AUDIO.name}")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(R4.AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{NF / FPS:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    for f in range(NF):
        ff.stdin.write(out(f).tobytes())
        if f % 100 == 0:
            print(" ", f, flush=True)
    ff.stdin.close()
    ff.wait()
    json.dump({str(k): v for k, v in sorted(LOG.items())}, open(HERE / f"{name}-cam.json", "w"))
    print(dst)


if __name__ == "__main__":
    main()
