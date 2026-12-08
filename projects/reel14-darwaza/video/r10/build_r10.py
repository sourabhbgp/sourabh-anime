#!/usr/bin/env python3
"""Reel 14 Darwaza r10 (BUILD-R10-BRIEF.md, 2026-12-08) = r9 (hook to scene 7's hold, imported unchanged from
build_r9.py) + scenes 8, 9, 10: the whole reel, hook to the last picture. Audio sound/r10/reel-r10.wav (mix_r10.py
--s2 6.733333 --s3 18.333333 --s4 46.6 --s5 60.8 --s6 81.466667 --s7 88.666667 --s8 96.6 --s9 112.1 --s10 132.2
--end 185.6): 5568 frames, 185.6 s.

Clock (reel frames): r9 to 2897 (scene 7 local 0-237 unchanged) | S7 > S8 time dissolve 2898-2918 (S7-H3-cu, its push
running on, > S8-01a, the trunk, no face: later that evening; r9's 1.0 s to black becomes this dissolve) | scene 8 local
0 = 2898 (sound/s8/scene8-r10.json = voice/s8/s8.json's frame clock, 465 frames) | S8 > S9 place dissolve 3363-3392
(S8-04 hold > S9-01, the corridor) | scene 9 local 0 = 3363 (voice/s9/s9.json, 603 frames) | S9 > S10 match dissolve
3966-3986 (S9-05 > S10-01, his back at the gate) | scene 10 local 0 = 3966 (voice/s10/s10.json, 1602 frames: S10-17
held 4.0 s, then 1.0 s to black).
Camera: one constant push per shot, 6e-4/frame, cap +0.10 over a shot (r8), anchored on the shot's eyes or action;
a held shot keeps its push through a dissolve out (no stop). Cuts: whole-drawing swaps are hard (in-betweens as the
plans list them; the S9 walk = 4 whole drawings on a loop, 7 frames each); mouths are mouth-only patches (tight mask,
gain matched, R8.lgain); S9-02b gives ONLY its mouth over 02a (his call); S9-04 a > c > d and S10-10a > b are
features-only changes on a locked head: 6-frame features dissolves (plan), registered (ECC in CHECK.md).
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r10/build_r10.py <name> [--frames a,b,c]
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
_argv = sys.argv; sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("build_r9", PRJ / "video/r9/build_r9.py")
R9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R9)
sys.argv = _argv
R8 = R9.R8
R8.SRCS.insert(0, HERE / "src")
load, view, dw, st, CACHE = R8.load, R8.view, R8.dw, R8.st, R8.CACHE
FPS, W, H = R8.FPS, R8.W, R8.H
AUDIO = PRJ / "sound/r10/reel-r10.wav"
CUR = R8.CUR

F_S8 = R9.F_S7 + R9.S7_PIC                       # 2898
D78, D89, D910 = 21, 30, 21
COLD = np.array([214, 222, 233], np.float32)          # the office window light (S9-01 sky, measured by eye)
S8_N, S9_N, S10_N = 465, 603, 1602
F_S9 = F_S8 + S8_N                               # 3363
F_S10 = F_S9 + S9_N                              # 3966
NF = F_S10 + S10_N                               # 5568


def lipstates(wav, cap=True):
    raw = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(wav), "30"],
                                    capture_output=True, check=True, text=True).stdout)["states"]
    return R9.S3.cap_open(raw) if cap else raw


SND = PRJ / "sound"
LIP8M = lipstates(SND / "s8/stems/r10/voice-mummy.wav", False)
LIP8B = lipstates(SND / "s8/stems/r10/voice-boy.wav")
LIP9M = lipstates(SND / "s9/stems/r10/voice-mummy.wav")
LIP9B = lipstates(SND / "s9/stems/r10/voice-beta.wav")
LIP10M = lipstates(SND / "s10/stems/r10/voice-mummy.wav", False)
LIP10B = lipstates(SND / "s10/stems/r10/voice-beta.wav", False)


# ---------------- mouths: mouth-only patches ----------------
def mmask(a, b, box=None, thr=20.0, grow=6, blur=2.5):
    """the mouth only: the strongest change between b and a (the opened mouth), the connected blob of strong change
    around it inside a window (+-260 x +-170 hd px, or box), tight and feathered. Codex mouth edits move other pixels
    a little (mean 3-8): none of that is pasted."""
    k = f"mm-{a}-{b}-{box}"
    if k not in CACHE:
        A, B = load(a), load(b)
        hh, ww = A.shape[:2]
        dd = np.abs(A - B).mean(2)
        keep = np.zeros(dd.shape, bool)
        if box:
            keep[int(box[1] * hh):int(box[3] * hh), int(box[0] * ww):int(box[2] * ww)] = True
        big = nd.gaussian_filter(dd, 10) * (keep if box else 1)
        cy, cx = np.unravel_index(np.argmax(big), big.shape)
        win = np.zeros(dd.shape, bool); win[max(0, cy - 170):cy + 170, max(0, cx - 260):cx + 260] = True
        m = (nd.gaussian_filter(dd, 2) > thr) & win & (keep if box else True)
        m = nd.binary_closing(m, iterations=4)
        lab, n = nd.label(m)
        if lab[cy, cx]:
            m = lab == lab[cy, cx]
        elif n:
            sizes = nd.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sizes)))
        m = nd.binary_fill_holes(m)
        m = nd.binary_dilation(m, iterations=grow)
        CACHE[k] = nd.gaussian_filter(m.astype(np.float32), blur)[..., None]
        ys, xs = np.where(m)
        print(f"  mouth {b} > {a}: x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()} ({int(m.sum())} px)", flush=True)
    return CACHE[k]


def mouth(base, states, k, a_id=None, o_id=None, box=None):
    """closed = base; state >= 2 -> the open mouth (a_id), state 1 -> the round/half mouth (o_id, if any)"""
    s = st(states, k)
    pick = a_id if s >= 2 else (o_id if s == 1 else None)
    if pick is None:
        return load(base)
    return R8.patch(base, pick, mmask(base, pick, box))


def shot(name, plate, k, a, b, anc):
    return view(plate, 1.0 + R8.zrate(b - a + 1) * (k - a), anc, name)


def run(shots, k, platef):
    for nm, a, b, anc in shots:
        if a <= k <= b:
            return shot(nm, platef(nm, k), k, a, b, anc)
    raise KeyError(k)


# ---------------- scene 8 (local k = reel - F_S8) ----------------
SH8 = [("s8-1", 0, 59, (0.50, 0.50)), ("s8-2", 60, 119, (0.55, 0.24)), ("s8-3", 120, 203, (0.50, 0.62)),
       ("s8-4", 204, 233, (0.50, 0.24)), ("s8-5", 234, 284, (0.45, 0.42)), ("s8-4b", 285, 344, (0.50, 0.24)),
       ("s8-6", 345, 416, (0.45, 0.42)), ("s8-7", 417, S8_N + D89 - 1, (0.50, 0.24))]


def plate8(nm, k):
    if nm == "s8-1":
        return load("S8-01a" if k < 30 else "S8-01i" if k < 36 else "S8-01b")
    if nm == "s8-2":
        return load("S8-02")
    if nm == "s8-3":
        return load("S8-03a" if k < 146 else "S8-03i" if k < 152 else "S8-03b")
    if nm in ("s8-4", "s8-4b"):
        return mouth("S8-04", LIP8M, k, "S8-04-a", "S8-04-o")
    if nm == "s8-5":
        return load("S8-05a" if k < 246 else "S8-05i" if k < 252 else "S8-05b")
    if nm == "s8-6":
        if k < 351:
            return load("S8-06i")
        if k >= 399:
            return load("S8-06b")
        return mouth("S8-06a", LIP8B, k, "S8-06a-o")
    if nm == "s8-7":
        return load("S8-04")
    raise KeyError(nm)


def scene8(k):
    return run(SH8, k, plate8)


# ---------------- scene 9 (local k = reel - F_S9) ----------------
WALK9 = ["S9-01a", "S9-01b", "S9-01c", "S9-01d"]
SH9 = [("s9-1", 0, 118, (0.50, 0.30)), ("s9-2", 119, 200, (0.52, 0.30)), ("s9-3", 201, 353, (0.50, 0.30)),
       ("s9-4", 354, 557, (0.40, 0.32)), ("s9-5", 558, S9_N + D910 - 1, (0.42, 0.40))]
WALKMOUTH = {"S9-01a": (734, 801, 21, 9), "S9-01b": (733, 780, 21, 9),   # hd px: centre under the closed smile line,
             "S9-01c": (733, 800, 21, 9), "S9-01d": (733, 790, 21, 9)}   # measured on the 941 px drawings x 1.53


def walkmouth(p, nm, k):
    """his line on the walk (f61-112): a small open mouth painted in code on the walk drawing (no drawn open mouths)"""
    if nm not in WALKMOUTH or st(LIP9B, k) < 2:
        return p
    cx, cy, rx, ry = WALKMOUTH[nm]
    hh, ww = p.shape[:2]
    yy, xx = np.ogrid[:hh, :ww]
    e = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    a = np.clip((1.0 - e) * 3.0, 0, 1)[..., None]
    a = nd.gaussian_filter(a[..., 0], 0.8)[..., None]
    dark = np.array([70, 28, 26], np.float32)
    return p * (1 - a * 0.92) + dark * a * 0.92


def plate9(nm, k):
    if nm == "s9-1":
        w = WALK9[(k // 7) % 4]
        return walkmouth(load(w), w, k)
    if nm == "s9-2":
        if st(LIP9M, k) >= 2:
            return load("S9-02a")
        return R8.patch("S9-02a", "S9-02b", mmask("S9-02a", "S9-02b", (0.38, 0.25, 0.68, 0.42)))
    if nm == "s9-3":
        return load("S9-03a" if k < 261 else "S9-03b" if k < 329 else "S9-03c")
    if nm == "s9-4":
        if k < 394:
            return mouth("S9-04a", LIP9B, k, "S9-04b") if k >= 372 else load("S9-04a")
        if k < 400:
            u = dw(k, 394, 6)
            return load("S9-04a") * (1 - u) + load("S9-04c") * u
        if k < 534:
            return load("S9-04c")
        if k < 540:
            u = dw(k, 534, 6)
            return load("S9-04c") * (1 - u) + load("S9-04d") * u
        return load("S9-04d")
    if nm == "s9-5":
        return load("S9-05")
    raise KeyError(nm)


def scene9(k):
    return run(SH9, k, plate9)


# ---------------- scene 10 (local k = reel - F_S10) ----------------
SH10 = [("s10-1", 0, 89, (0.62, 0.40)), ("s10-2", 90, 143, (0.50, 0.40)), ("s10-3", 144, 203, (0.50, 0.25)),
        ("s10-4", 204, 292, (0.45, 0.25)), ("s10-5", 293, 340, (0.50, 0.40)), ("s10-6", 341, 397, (0.55, 0.45)),
        ("s10-7", 398, 442, (0.45, 0.30)), ("s10-8", 443, 529, (0.50, 0.35)), ("s10-9", 530, 633, (0.45, 0.35)),
        ("s10-10", 634, 789, (0.50, 0.32)), ("s10-11", 790, 930, (0.50, 0.42)), ("s10-12", 931, 1078, (0.45, 0.35)),
        ("s10-13", 1079, 1126, (0.50, 0.40)), ("s10-14", 1127, 1228, (0.45, 0.50)), ("s10-15", 1229, 1379, (0.50, 0.33)),
        ("s10-16", 1380, 1451, (0.45, 0.35)), ("s10-17", 1452, S10_N - 1, (0.45, 0.50))]
SW10 = dict(b02=108, i09=538, b09=544, b10=710, b11=800, b12=1018, b13=1086, c13=1097, b14=1140, b16=1395, b05=317,
            b06=350, c06=385)


MBOX = {"S10-04": (0.150, 0.278, 0.268, 0.336), "S10-11b": (0.262, 0.287, 0.363, 0.346),
        "S10-15": (0.394, 0.368, 0.502, 0.416)}             # where the auto mask ran into the neck, saree or hair


def m10(base, states, k):
    return mouth(base, states, k, base + "-a", None if base == "S10-11b" else base + "-o", MBOX.get(base))   # 11b-o: no mouth change drawn


def plate10(nm, k):
    s = SW10
    if nm == "s10-1":
        return load("S10-01")
    if nm == "s10-2":
        return load("S10-02a" if k < s["b02"] else "S10-02b")
    if nm == "s10-3":
        return load("S10-03")
    if nm == "s10-4":
        return m10("S10-04", LIP10M, k)
    if nm == "s10-5":
        return load("S10-05a" if k < s["b05"] else "S10-05b")
    if nm == "s10-6":
        return load("S10-06a" if k < s["b06"] else "S10-06b" if k < s["c06"] else "S10-06c")
    if nm == "s10-7":
        return load("S10-07")
    if nm == "s10-8":
        return m10("S10-08", LIP10B, k)
    if nm == "s10-9":
        if k < s["i09"]:
            return load("S10-09a")
        if k < s["b09"]:
            return load("S10-09i")
        return m10("S10-09b", LIP10M, k)
    if nm == "s10-10":
        if k < s["b10"]:
            return m10("S10-10a", LIP10B, k)
        if k < s["b10"] + 6:                                   # the tear: a 6-frame features dissolve, locked head
            u = dw(k, s["b10"], 6)
            return load("S10-10a") * (1 - u) + load("S10-10b") * u
        return m10("S10-10b", LIP10B, k)
    if nm == "s10-11":
        return load("S10-11a") if k < s["b11"] else m10("S10-11b", LIP10M, k)
    if nm == "s10-12":
        return m10("S10-12a" if k < s["b12"] else "S10-12b", LIP10M, k)
    if nm == "s10-13":
        return load("S10-13a" if k < s["b13"] else "S10-13b" if k < s["c13"] else "S10-13c")
    if nm == "s10-14":
        return load("S10-14a" if k < s["b14"] else "S10-14b")
    if nm == "s10-15":
        return m10("S10-15", LIP10M, k)
    if nm == "s10-16":
        return load("S10-16a" if k < s["b16"] else "S10-16b")
    if nm == "s10-17":
        return load("S10-17")
    raise KeyError(nm)


def scene10(k):
    out = run(SH10, k, plate10)
    if k >= S10_N - 30:
        out = out * (1 - (k - (S10_N - 30) + 1) / 30)          # 1.0 s to black, black on the last frame
    return out


# ---------------- the reel ----------------
def s7_hold(k):
    """scene 7's close-up (S7-H3-cu) with its push running on past r9's end (no fade)"""
    return view(R9.plate7c(k), 1.0 + R8.zrate(R9.S7_PIC + 30 - R9.S7C0) * (k - R9.S7C0), (0.47, 0.45), "s7-cu")


def frame(f):
    if f < F_S8:
        return R9.frame(f)                                      # r9, unchanged
    CUR[0] = f
    if f < F_S9:
        k = f - F_S8
        if k < D78:                                             # S7 > S8: later that evening (no face over face)
            w = dw(k, 0, D78)
            return s7_hold(R9.S7_PIC + k) * (1 - w) + scene8(k) * w
        return scene8(k)
    if f < F_S10:
        k = f - F_S9
        if k < D89:                                             # S8 > S9: home > abroad, through the window's cold light
            w = dw(k, 0, D89)                                   # (a dip, not a dissolve: her face never sits on his)
            if w < 0.5:
                return scene8(S8_N + k) * (1 - 2 * w) + COLD * (2 * w)
            return COLD * (2 - 2 * w) + scene9(k) * (2 * w - 1)
        return scene9(k)
    k = f - F_S10
    if k < D910:                                                # S9 > S10: the frozen man, now home
        w = dw(k, 0, D910)
        return scene9(S9_N + k) * (1 - w) + scene10(k) * w
    return scene10(k)


def out(f):
    return Image.fromarray(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "r10-test"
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
        if f in (F_S8, F_S9, F_S10):                            # one scene at a time in memory (16 GB Mac)
            for kk in [kk for kk in CACHE if isinstance(CACHE[kk], np.ndarray) and kk[:2] in ("S5", "S4", "S3", "S2", "S6")]:
                del CACHE[kk]
    ff.stdin.close()
    ff.wait()
    json.dump({str(k): v for k, v in sorted(R8.LOG.items())}, open(HERE / f"{name}-cam.json", "w"))
    print(dst)


if __name__ == "__main__":
    main()
