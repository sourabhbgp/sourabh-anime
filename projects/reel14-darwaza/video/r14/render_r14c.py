#!/usr/bin/env python3
"""Reel 14 Darwaza r14c (BUILD-R14C-CONTRAST-BRIEF.md, 2026-12-08): one look for the hook, scene 2 and the S6 hook echo.

r14b frames (render_r14 = r13 build with the trolley revert; the shoe shot 396-552 is not in these ranges) with:
  1. hook 0-172 and its S6 echo 2143-2227: a levels curve on Lab L only (reviews/r14/contrast/REPORT.md step 1),
     black lifted 24-33 > 12, whites > 222 (shot 00 stays 206), gamma solved so each shot keeps its mean L.
     Above in_white the curve does not clip: a straight line to 255 (so the bloom white stays white).
     Over the bloom (158-172) the curve fades out (smoothstep) so the bloom is the approved one.
  2. scene 2 173-395: S2.opening keeps its white bloom overlay (timing) but loses the x1.22 +18 warm grade;
     chroma (Lab a, b) x CHROMA so scene 2 sits toward scene 3's saturation. L untouched.
Levels: video/r14/r14c-levels.json (written by --solve from r14b mid frames).

Usage (repo root):
  .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14c.py --solve           # gammas > r14c-levels.json
  .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14c.py <outdir> <a> <b> [--plain]
     (--plain: the r14b render, no r14c change, to prove the base matches the master)
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
MASTER = HERE / "darwaza-r14b.mp4"
LEVELS = HERE / "r14c-levels.json"
W, H = 1080, 1920
CHROMA = 0.85
BLOOM0, BLOOM1 = 158, 172           # curve fades out over the hook's bloom (r14b frames)
S2A, S2B = 173, 396                 # scene 2 up to the shoe shot (396 is the r14b splice, untouched)
# hook shots (r14b frames, hard cuts; REPORT shots 00-04) and the identical S6 echo (33-37)
HOOK = [("00", 0, 17, 206), ("01", 17, 38, 222), ("02", 38, 47, 222), ("03", 47, 95, 222), ("04", 95, 173, 222)]
ECHO = [("00", 2143, 2158), ("01", 2158, 2179), ("02", 2179, 2188), ("03", 2188, 2204), ("04", 2204, 2228)]
IN = {"00": (32, 206), "01": (33, 170), "02": (31, 195), "03": (27, 201), "04": (25, 169)}   # proposed-levels.json
OUT_BLACK = 12.0


def master_frame(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", MASTER, "-vf", f"select=eq(n\\,{f})", "-vframes", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)


def to_lab(rgb_u8_or_f):
    return cv2.cvtColor(np.asarray(rgb_u8_or_f, np.float32) / 255.0, cv2.COLOR_RGB2LAB)   # L 0-100


def from_lab(lab):
    return np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2RGB) * 255.0, 0, 255)


def curve(L, ib, iw, ob, ow, g):
    """L in 0-255 (OpenCV scale). Below ib: straight to 0; ib..iw: the levels curve; above iw: straight to 255."""
    x = np.clip((L - ib) / (iw - ib), 0, 1)
    y = ob + (ow - ob) * x ** g
    y = np.where(L < ib, ob * L / ib, y)
    return np.where(L > iw, ow + (L - iw) * (255 - ow) / (255 - iw), y)


def solve():
    out = {}
    for sid, a, b, ow in HOOK:
        mid = (a + min(b, BLOOM0)) // 2
        L = to_lab(master_frame(mid))[..., 0] * 2.55
        ib, iw = IN[sid]
        lo, hi = 0.3, 3.0
        for _ in range(50):
            g = (lo + hi) / 2
            if curve(L, ib, iw, OUT_BLACK, ow, g).mean() > L.mean():
                lo = g
            else:
                hi = g
        out[sid] = dict(in_black=ib, in_white=iw, out_black=OUT_BLACK, out_white=ow, gamma=round(g, 4),
                        mid_frame=mid, mean_L=round(float(L.mean()), 2))
        print(sid, out[sid])
    json.dump(dict(chroma_s2=CHROMA, bloom_fade=[BLOOM0, BLOOM1], shots=out), open(LEVELS, "w"), indent=1)


def smooth(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def grade(f, a):
    """a: float32 HxWx3 RGB of r14b frame f (rendered). Returns the r14c frame."""
    lv = json.load(open(LEVELS))["shots"]
    sid = next((s for s, x0, x1, _ in HOOK if x0 <= f < x1), None) or next((s for s, x0, x1 in ECHO if x0 <= f < x1), None)
    if sid:
        w = 1.0 if f < BLOOM0 or f >= 2000 else 1.0 - smooth((f - BLOOM0) / (BLOOM1 - BLOOM0))
        if w <= 0:
            return a
        p = lv[sid]
        lab = to_lab(a)
        L = lab[..., 0] * 2.55
        L2 = curve(L, p["in_black"], p["in_white"], p["out_black"], p["out_white"], p["gamma"])
        lab[..., 0] = (L + w * (L2 - L)) / 2.55
        return from_lab(lab)
    if S2A <= f < S2B:
        lab = to_lab(a)
        lab[..., 1:] *= CHROMA
        return from_lab(lab)
    return a


def setup(plain):
    sys.argv = [sys.argv[0], "/tmp", "0", "0"]
    spec = importlib.util.spec_from_file_location("render_r14", HERE / "render_r14.py")
    R14 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R14)
    R13 = R14.R13
    if not plain:
        S2 = R13.R8.S2
        _old = S2.opening

        def opening14c(a, f):
            """build_s2_r3.opening without the bright/lifted/warm grade: only the white bloom out of the door"""
            if f >= S2.OPEN_N:
                return a
            v = 1 - S2.ease((f + 1) / S2.OPEN_N)
            z, fx, fy = S2.cam(0, f)
            ih, iw = S2.load("S2-00-plate-up").shape[:2]
            cw = iw / z; ch = cw * S2.H / S2.W; sc = S2.W / cw
            x0 = min(max(fx * iw - cw / 2, 0), iw - cw); y0 = min(max(fy * ih - ch / 2, 0), ih - ch)
            cx, cy = (S2.DOOR_FOOT[0] - x0) * sc, (S2.DOOR_FOOT[1] - y0) * sc
            r = 300 + 2400 * v ** 1.3
            yy, xx = np.mgrid[0:S2.H, 0:S2.W].astype(np.float32)
            m = np.exp(-(((xx - cx) ** 2 + ((yy - cy) * 0.8) ** 2) / (r * r)))
            amt = np.maximum(0.95 * v * m, 0.88 * v ** 1.5)[..., None]
            return a * (1 - amt) + np.array([255, 247, 232], np.float32) * amt

        S2.opening = opening14c
    return R13


def main():
    args = sys.argv[1:]
    if args[0] == "--solve":
        return solve()
    outdir, a, b = Path(args[0]), int(args[1]), int(args[2])
    plain = "--plain" in args
    R13 = setup(plain)
    outdir.mkdir(parents=True, exist_ok=True)
    for f in range(a, b):
        arr = R13.frame13(f)
        if not plain:
            arr = grade(f, np.clip(arr, 0, 255).astype(np.float32))
        Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).save(outdir / f"f{f:04d}.png")
        if f % 20 == 0:
            print(" ", f, flush=True)
    print("rendered", a, b, "->", outdir, "(r14b plain)" if plain else "(r14c contrast)")


if __name__ == "__main__":
    main()
