#!/usr/bin/env python3
"""Reel 14 Darwaza r9 (BUILD-R9-BRIEF.md, 2026-12-05) = r8 (hook to scene 4, imported unchanged from build_r8.py) +
scenes 5, 6, 7. Audio sound/r9/reel-r9.wav (mix_r9.py --s2 6.733333 --s3 18.333333 --s4 46.6 --s5 60.8 --s6 81.466667
--s7 88.666667 --end 97.6): 2928 frames, 97.6 s.

Clock (reel frames): r8 to 1823 (scene 4 local 0-425 unchanged) | S4 > S5 time dissolve 1824-1853 (S4-03b > S5-01, the
same chair framing, 48 > 55, morning > evening; r8's 1.0 s to black becomes this dissolve) | scene 5 local 0 = 1824
(sound/s5/scene5-r9.json, the s5.json frame clock) | S5 > S6 time dissolve 2420-2443 (S5-06 > the hook's first
frame) | scene 6 local 0 = 2444 (the hook echo 0-86 = the reel hook's own frames 0-62 and 95-118, then hook v7c's
frames 147-275 as built) | scene 7 local 0 = 2660 (HARD cut back to the floor into silence, director/PLAN-scene7.md
r3) | S7-H3-cu held to local 237, then 1.0 s to black (2898-2927).

Camera: one constant push per shot, 6e-4/frame, capped at +0.10 over a shot (r8). Two shots continue a camera
across a dissolve instead: S5 shot 1 keeps scene 4 shot 3's push (same anchor, 4.15e-4/frame, from 1.088 to 1.115:
the two faces stay locked through the 48 > 55 dissolve), and the hook echo's H1 starts its push 24 frames early
(under the S5 > S6 dissolve) so it never stops. Scene 7 shot 1 = the hook's H9F camera (crop pinned top-left on the
-w plate, the door) at 6e-4/frame from 1.00. v7c's frames are used as built (their own approved camera).
Cuts: whole-drawing swaps are hard (02a > 02b on the lift, 02b > 02c on the knock, 03i/03c on the arm, 04c, S7-H0 >
Hi > H1); mouths are mouth-only patches (tight mask, gain matched); S7 H1 > H2 a 10-frame face dissolve and H2-cu >
H3-cu a 12-frame eye dissolve (registered: only those features differ). Dissolves only for time (S4 > S5, S5-05 >
S5-06 the next evening, S5 > S6). S5 > 6's incoming is the hook's first frame; scene 6 > 7 is a hard cut (plan r3:
back to the same place minutes later, into silence).
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r9/build_r9.py <name> [--frames a,b,c]
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
import scipy.ndimage as nd

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
ROOT = PRJ.parents[1]
spec = importlib.util.spec_from_file_location("build_r8", PRJ / "video/r8/build_r8.py")
R8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R8)
R8.SRCS.insert(0, HERE / "src")
HK, S3, load, view, dw, st, patch = R8.HK, R8.S3, R8.load, R8.view, R8.dw, R8.st, R8.patch
FPS, W, H, CACHE = R8.FPS, R8.W, R8.H, R8.CACHE
AUDIO = PRJ / "sound/r9/reel-r9.wav"
J5 = json.load(open(PRJ / "sound/s5/scene5-r9.json"))
J7 = json.load(open(PRJ / "sound/s7/scene7-r9.json"))
F_S5 = R8.F_S4 + R8.S4_END                       # 1824: the S4 > S5 dissolve starts, scene 5 local 0
D45, D56, D66 = 30, 24, 24                       # S4 > S5, S5-05 > S5-06 (the next evening), S5 > S6
S5_PIC = 596                                     # scene 5 picture (s5.json "end")
F_S6 = F_S5 + S5_PIC + D66                       # 2444
S6_N = 216
F_S7 = F_S6 + S6_N                               # 2660
S7_PIC = 238
NF = F_S7 + S7_PIC + 30                          # 2928
LIP_5B = R8.lip(PRJ / "sound/s5/stems/r9/voice-beta.wav")
LIP_5M = R8.lip(PRJ / "sound/s5/stems/r9/voice-mummy.wav")
_raw7 = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"),
                                   str(PRJ / "sound/s7/stems/r9/voice-mummy.wav"), "30"],
                                  capture_output=True, check=True, text=True).stdout)["states"]
LIP_7 = S3.cap_open(_raw7)                       # two mouths (H1 / H1-m)
RAW_7 = _raw7                                    # three mouths on the close-up (closed / half / aa)
log, CUR = R8.log, R8.CUR


# ---------------- scene 5 (local k = reel - F_S5) ----------------
S4_RATE = R8.zrate(R8.SH4[3][2] - R8.SH4[3][1] + 1)         # 4.15e-4: scene 4 shot 3's push, continued in S5 shot 1
S4_A, S4_ANC = R8.SH4[3][1], R8.SH4[3][3]
SH5 = [  # name, first, last on screen (local), anchor
    ("s5-1", 0, 65, S4_ANC),
    ("s5-2", 66, 173, (0.55, 0.30)),
    ("s5-3", 174, 306, (0.38, 0.34)),
    ("s5-4", 307, 463, S4_ANC),
    ("s5-5", 464, 506 + D56 - 1, (0.585, 0.34)),
    ("s5-6", 506, S5_PIC + D66 - 1, (0.55, 0.45)),
]
LIFT, KNOCK = J5["times"]["pickup"] * FPS, J5["times"]["knock"] * FPS     # 80, 153
SW_2B, SW_2C = round(LIFT) + 1, round(KNOCK) - 1                        # 81 (on the lift), 152 (on the first knock)
SPEAK_END = 288                                    # his last syllable (b1 6.1 + 3.49 s speech = 287.7)
ARM_I, ARM_C = 288, 292                            # 03i (phone half down), 03c (thumb on the screen, call ended)
ANS_C = 450                                        # 04c: the phone comes down, eyes on it
SCREEN_OFF = 490                                   # the keypad screen light goes off over 6 frames
MOUTH_5B = (0.28, 0.36, 0.44, 0.43)
MOUTH_5M = (0.33, 0.40, 0.51, 0.48)


def screenmask():
    if "scr5" not in CACHE:
        a = load("S5-05")
        x0, x1, y0, y1 = 740, 955, 760, 1000                        # the keypad phone's screen (plate px)
        box = np.zeros(a.shape[:2], bool); box[y0:y1, x0:x1] = True
        lum = a.mean(2)
        red = (a[..., 0] > 150) & (a[..., 1] < 100)
        m = box & ((lum < 75) | red)
        m = nd.binary_opening(m, iterations=2)
        lab, n = nd.label(m)
        m = lab == 1 + int(np.argmax(nd.sum(m, lab, range(1, n + 1))))
        m = nd.binary_fill_holes(nd.binary_closing(m, iterations=4))
        CACHE["scr5"] = nd.gaussian_filter(m.astype(np.float32), 1.5)[..., None]
    return CACHE["scr5"]


def plate5(name, k):
    if name == "s5-1":
        return load("S5-01")
    if name == "s5-2":
        return load("S5-02a" if k < SW_2B else "S5-02b" if k < SW_2C else "S5-02c")
    if name == "s5-3":
        if k >= ARM_C:
            return load("S5-03c")
        if k >= ARM_I:
            return load("S5-03i")
        if st(LIP_5B, k) >= 2:
            return load("S5-03a")
        return patch("S5-03a", "S5-03b", S3.swapmask("S5-03a", "S5-03b", MOUTH_5B))
    if name == "s5-4":
        if k >= ANS_C:
            return load("S5-04c")
        if st(LIP_5M, k) >= 2:
            return load("S5-04a")
        return patch("S5-04a", "S5-04b", S3.swapmask("S5-04a", "S5-04b", MOUTH_5M))
    if name == "s5-5":
        u = min(1.0, max(0.0, (k - SCREEN_OFF + 1) / 6))
        p = load("S5-05")
        if u <= 0:
            return p
        m = screenmask() * u
        off = np.array([16, 16, 19], np.float32) + 0.12 * p        # a dead LCD: near black, a trace of the glass
        return p * (1 - m) + off * m
    if name == "s5-6":
        return load("S5-06")
    raise KeyError(name)


def shot5(i, k):
    name, a, b, anc = SH5[i]
    if name == "s5-1":
        z = 1.0 + S4_RATE * (k + R8.S4_END - S4_A)                 # scene 4 shot 3's camera, continued
    else:
        z = 1.0 + R8.zrate(b - a + 1) * (k - a)
    return view(plate5(name, k), z, anc, name)


def scene5(k):
    if 506 <= k < 506 + D56:                                       # S5-05 > S5-06: the next evening
        w = dw(k, 506, D56)
        return shot5(4, k) * (1 - w) + shot5(5, k) * w
    if k >= 506:
        return shot5(5, k)
    return shot5(next(i for i, s in enumerate(SH5) if s[1] <= k <= s[2]), k)


# ---------------- scene 6: the hook echo (the reel hook's own frames) + v7c's outside as built ----------------
H1OFF = [0]
_cam8 = HK.cam
def cam9(i, f):
    sid, f0 = HK.SHOTS[i][0], HK.SHOTS[i][1]
    if sid == "H1" and H1OFF[0]:
        return 1.002 + R8.HRATE * (f - f0 + H1OFF[0]), HK.SHOTS[i][2][2], HK.SHOTS[i][2][3], 0.0
    return _cam8(i, f)
HK.cam = cam9
V7C = HERE / "work/v7c"


def v7c(j):
    if not (V7C / "f275.png").exists():
        V7C.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(PRJ / "video/hook/hook-v7c.mp4"), "-vf",
                        r"select=between(n\,147\,275)", "-vsync", "0", "-start_number", "147", str(V7C / "f%03d.png")],
                       check=True)
    log("v7c-as-built", 0.0)
    return np.asarray(Image.open(V7C / f"f{147 + j:03d}.png").convert("RGB"), np.float32)


def hookf(g, off=0):
    H1OFF[0] = off
    try:
        return np.asarray(HK.frame(g), np.float32)
    finally:
        H1OFF[0] = 0


def scene6(j):
    if j < 63:
        return hookf(j, D66)                                       # H1 .. H5 (the thud), the push continued
    if j < 87:
        return hookf(95 + j - 63)                                  # HARD CUT to S1-H9fa-w, the hook's H9F camera
    return v7c(j - 87)                                             # H6 > H7 > H8 (v7c 147-275)


# ---------------- scene 7 (local k = reel - F_S7) ----------------
STRIP = 113                                                        # the -w plate's outpainted left strip (hd px)
MOUTH_7 = (0.29, 0.57, 0.46, 0.65)
MOUTH_7C = (0.42, 0.45, 0.60, 0.55)


def wplate(key, arr):
    """an S7-H frame (on S1-H9fa) put on the hook's -w plate: the same strip, the same scale (aligned at 113 px)"""
    k = "w-" + key
    if k not in CACHE:
        base = np.asarray(HK.h9()["fa"], np.float32).copy()                     # 2358 x 1440
        im = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).resize((1440 - STRIP, base.shape[0]), Image.LANCZOS)
        base[:, STRIP:] = np.asarray(im, np.float32)
        CACHE[k] = base
    return CACHE[k]


def plate7w(k):
    if k < 18:
        return wplate("H0", load("S7-H0"))
    if k < 24:
        return wplate("Hi", load("S7-Hi"))
    h1 = wplate("H1", load("S7-H1"))
    if k < 75:
        if st(LIP_7, k) >= 2:
            return wplate("H1m", patch("S7-H1", "S7-H1-m", S3.swapmask("S7-H1", "S7-H1-m", MOUTH_7)))
        return h1
    h2 = wplate("H2", load("S7-H2"))
    if k < 85:
        u = dw(k, 75, 10)
        return h1 * (1 - u) + h2 * u
    return h2


def view7w(p, z):
    ph, pw = p.shape[:2]
    ch = ph / z
    cw = ch * W / H
    log("s7-1", z)
    im = Image.fromarray(np.clip(p + 0.5, 0, 255).astype(np.uint8))
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(0, 0, cw, ch)), np.float32)


def plate7c(k):
    if k < 193:
        s = st(RAW_7, k)
        if s >= 2:
            return patch("S7-H2-cu", "S7-H2-cu-a", S3.swapmask("S7-H2-cu", "S7-H2-cu-a", MOUTH_7C))
        if s == 1:
            return patch("S7-H2-cu", "S7-H2-cu-o", S3.swapmask("S7-H2-cu", "S7-H2-cu-o", MOUTH_7C))
        return load("S7-H2-cu")
    if k < 205:
        u = dw(k, 193, 12)
        return load("S7-H2-cu") * (1 - u) + load("S7-H3-cu") * u
    return load("S7-H3-cu")


S7C0 = 92


def scene7(k):
    if k < S7C0:
        return view7w(plate7w(k), 1.0 + R8.RATE * k)
    out = view(plate7c(k), 1.0 + R8.zrate(S7_PIC + 30 - S7C0) * (k - S7C0), (0.47, 0.45), "s7-cu")
    if k >= S7_PIC:
        out = out * (1 - (k - S7_PIC + 1) / 30)                    # 1.0 s to black, black on the last frame
    return out


# ---------------- the reel ----------------
def frame(f):
    if f < F_S5:
        return R8.frame(f)                                         # r8, unchanged
    CUR[0] = f
    if f < F_S5 + D45:                                             # S4 > S5: 30 frames, same chair framing
        w = dw(f, F_S5, D45)
        return R8.shot4(3, f - R8.F_S4) * (1 - w) + scene5(f - F_S5) * w
    if f < F_S5 + S5_PIC:
        return scene5(f - F_S5)
    if f < F_S6:                                                   # S5 > S6: the hook's first frame, its push running
        j = f - F_S5 - S5_PIC
        w = dw(j, 0, D66)
        return scene5(f - F_S5) * (1 - w) + hookf(0, j) * w
    if f < F_S7:
        return scene6(f - F_S6)
    return scene7(f - F_S7)


def out(f):
    return Image.fromarray(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "r9-test"
    (HERE / "work").mkdir(exist_ok=True)
    if "--frames" in args:
        for f in [int(x) for x in args[args.index("--frames") + 1].split(",")]:
            out(f).save(HERE / "work" / f"{name}-f{f:04d}.png")
        return
    dst = HERE / f"{name}.mp4"
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF}  audio {AUDIO.name}")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{NF / FPS:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    for f in range(NF):
        ff.stdin.write(out(f).tobytes())
        if f % 100 == 0:
            print(" ", f, flush=True)
    ff.stdin.close()
    ff.wait()
    json.dump({str(k): v for k, v in sorted(R8.LOG.items())}, open(HERE / f"{name}-cam.json", "w"))
    print(dst)


if __name__ == "__main__":
    main()
