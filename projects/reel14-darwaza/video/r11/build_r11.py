#!/usr/bin/env python3
"""Reel 14 Darwaza r11 (BUILD-R11-BRIEF.md, 2026-12-08) = r10 (build_r10.py, imported unchanged) with tier A's safe cuts
(video/r10/CUT-PLAN.md), the edit list in edl11.py. Audio sound/r11/reel-r11.wav (mix_r11.py).

Every r11 frame is an r10 frame (edl11.pic_map) with these on top:
- camera: a cut INSIDE a constant push continues the push (z of the frame the shot would have reached without the cut):
  the shoes/time-jump camera after A4 (-30 frames) and A5 (-51), the S9 walk after A16 (-28), the hook echo's H1c after
  A11 (-15). Head and tail trims need nothing (the push stays one constant rate).
- A1: the hook's soften and bloom run 21 frames earlier (transition(render(f), f + 21)); the floor face and its camera
  are r10's to the bloom; r10's last 21 hook frames go.
- A2: scene 2 opens out of the same bloom (S2.opening at r11 time) on its 15-frames-later picture.
- A8 / A13: a short warm dip (6 frames out on the outgoing shot's push running on, 6 in), never her face on her face.
- A8: her chair shot (scene 4 shot 3) keeps its 7.07 s; her exhale, hand and tear move with his two phone lines
  (edl11.A8_*): line A at +0.4 s, the hand off the phone after it, the tear on "kha liya!".
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r11/build_r11.py <name> [--frames a,b,c]
"""
import importlib.util
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
sys.path.insert(0, str(HERE))
import edl11 as E  # noqa: E402

_argv = sys.argv; sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("build_r10", PRJ / "video/r10/build_r10.py")
R10 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R10)
sys.argv = _argv
R9, R8 = R10.R9, R10.R8
HK, S2 = R8.HK, R8.S2
FPS, W, H, CACHE = R8.FPS, R8.W, R8.H, R8.CACHE
AUDIO = PRJ / "sound/r11/reel-r11.wav"
NF = E.NF11

# ---------------- camera shifts inside a push (r10 frame ranges -> frames to take off the push) ----------------
ZSH = {}
RATE_J = R8.zrate(R8.J1 - R8.J0 + 1)
RATE_9 = R8.zrate(R10.SH9[0][2] - R10.SH9[0][1] + 1)
_view = R8.view


def view_sh(arr, z, anchor, tag):
    return _view(arr, z - ZSH.get(tag, 0.0), anchor, tag)


R8.view = view_sh
R9.view = view_sh
R10.view = view_sh


def zshift(g):
    ZSH.clear()
    if 535 <= g <= R8.J1:
        ZSH["jump"] = RATE_J * (30 if g < 603 else 51)
    if 3421 <= g <= R10.F_S9 + R10.SH9[0][2]:
        ZSH["s9-1"] = RATE_9 * 28


# ---------------- A8: her chair shot re-timed to the moved lines ----------------
R8.HAND0, R8.FACE0, R8.TEAR0 = E.A8_HAND0, E.A8_FACE0, E.A8_TEAR0

# ---------------- the hook (A1) and scene 2's bloom (A2) ----------------
A1 = 21


def hook_a1(f):
    """r11 hook frames 144-180: r10's picture and camera, the transition 21 frames on (soften from 144, bloom from 155)"""
    R8.CUR[0] = f
    im = HK.render(f)
    old = HK.cam
    HK.cam = lambda i, ff: old(i, ff - A1)
    try:
        return np.asarray(HK.transition(im, f + A1), np.float32)
    finally:
        HK.cam = old


def scene2_a2(g):
    """r10 scene 2 local k >= 15 shown 15 frames early: the bloom out of white at r11 time"""
    k = g - R8.F_S2
    return S2.opening(S2.frame(k), k - 15)


# ---------------- the warm dips ----------------
WARM = {}


def warm(key, a, b):
    if key not in WARM:
        m = (a.reshape(-1, 3).mean(0) + b.reshape(-1, 3).mean(0)) / 2
        WARM[key] = np.clip(m * np.array([1.06, 0.98, 0.85], np.float32), 0, 255).astype(np.float32)
        print(f"  warm dip {key}: {np.round(WARM[key], 1)}", flush=True)
    return WARM[key]


def c_out(i):
    return math.sin((i + 1) / (E.DIP_N + 1) * math.pi / 2) ** 2


def c_in(j):
    return math.cos((j + 1) / (E.DIP_N + 1) * math.pi / 2) ** 2


def s3_out(g):
    R8.CUR[0] = g
    return R8.scene3(g)                                   # S3-05c-cu on screen through 1409 (its push running on)


def s4_in(g):
    R8.CUR[0] = g
    return R8.scene4(g)


def s7_out(g):
    R8.CUR[0] = g
    return R10.s7_hold(R9.S7_PIC + g - E.DIP_A13[0])


def s8_in(g):
    R8.CUR[0] = g
    return R10.scene8(g - R10.F_S8)


def dip(key, g, out_fn, in_fn, d):
    o0, i0 = d
    if o0 <= g < o0 + E.DIP_N:
        a = out_fn(g)
        return a * (1 - c_out(g - o0)) + warm(key, out_fn(o0 + E.DIP_N - 1), in_fn(i0)) * c_out(g - o0)
    b = in_fn(g)
    return b * (1 - c_in(g - i0)) + warm(key, out_fn(o0 + E.DIP_N - 1), in_fn(i0)) * c_in(g - i0)


# ---------------- the reel ----------------
def frame11(f):
    g = E.pic_map(f)
    zshift(g)
    if 144 <= f < 181:
        return hook_a1(f)
    if R8.F_S2 + 15 <= g < R8.J0:
        R8.CUR[0] = g
        return scene2_a2(g)
    if E.DIP_A8[0] <= g < E.DIP_A8[0] + E.DIP_N or E.DIP_A8[1] <= g < E.DIP_A8[1] + E.DIP_N:
        return dip("A8", g, s3_out, s4_in, E.DIP_A8)
    if E.DIP_A13[0] <= g < E.DIP_A13[0] + E.DIP_N or E.DIP_A13[1] <= g < E.DIP_A13[1] + E.DIP_N:
        return dip("A13", g, s7_out, s8_in, E.DIP_A13)
    if g in (2459, 2460):                                    # A11: H1c on the push it would have reached
        R8.CUR[0] = g
        return R9.hookf(g - R9.F_S6, R9.D66 - 15)
    return R10.frame(g)


LOG11 = {}


def out(f):
    R8.LOG.clear()
    a = frame11(f)
    LOG11[f] = [x for v in R8.LOG.values() for x in v]
    return Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "r11-test"
    (HERE / "work").mkdir(exist_ok=True)
    if "--frames" in args:
        for f in [int(x) for x in args[args.index("--frames") + 1].split(",")]:
            out(f).save(HERE / "work" / f"{name}-f{f:04d}.png")
        return
    vonly = "--video-only" in args                            # picture first; mux.sh adds reel-r11.wav (-c:v copy)
    dst = HERE / (f"{name}-video.mp4" if vonly else f"{name}.mp4")
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF}  audio {'none' if vonly else AUDIO.name}", flush=True)
    aud = [] if vonly else ["-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-ar", "48000"]
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-"] + aud + ["-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                             "-t", f"{NF / FPS:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    marks = [E.r10_to_r11_frame(x) for x in (R10.F_S8, R10.F_S9, R10.F_S10)]
    for f in range(NF):
        ff.stdin.write(out(f).tobytes())
        if f % 100 == 0:
            print(" ", f, flush=True)
        if f in marks:                                         # one scene at a time in memory (16 GB Mac)
            for kk in [kk for kk in CACHE if isinstance(CACHE[kk], np.ndarray) and kk[:2] in ("S5", "S4", "S3", "S2", "S6")]:
                del CACHE[kk]
    ff.stdin.close()
    ff.wait()
    json.dump({str(k): v for k, v in sorted(LOG11.items())}, open(HERE / f"{name}-cam.json", "w"))
    print(dst)


if __name__ == "__main__":
    main()
