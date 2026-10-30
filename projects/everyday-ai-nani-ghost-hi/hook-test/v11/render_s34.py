"""Render scenes S3 "His day" and S4 "Her courtyard at dusk" (1080x1920, 30 fps; no dialogue), appended after S2
(SCENES.md S3, S4; art: ART-MAP "Results, S3 and S4"). Global clock (S2 ends at 36.70):
  36.70 S3a: afternoon, he hangs the jhalar at the window, earbuds in; a slow push
  37.80 S3b: the phone on the bed lights up (0.8 s), he does not see it; 38.60 back to S3a; to 39.70
  39.70 C1: her courtyard at dusk, the cold diya by the charpai leg; a slow push
  40.70 the wick catches: C2's diya and glow composited onto C1 (C2 drifted a few px overall, so only that region);
        a faint flicker in the flame
  41.90 C3: under the charpai, the bag gone, the empty rectangle in the dust; a slow push into it; to 43.40
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s34.py [--frames 37.0,41.0]
"""
import argparse
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

H = Path(__file__).resolve().parent
P = H.parents[1]
ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
T = dict(s3=36.70, lit=37.80, unlit=38.60, c1=39.70, c2=40.70, c3=41.90, end=43.40)
FLAME = (914, 1662)  # in C2 (drawing px)


def load(n):
    im = Image.open(ART / f"{n}-hd.png").convert("RGB")
    a = np.asarray(im).astype(np.float32)[:2560]
    return a


def day(a):
    return np.clip(255.0 * (a / 255.0) ** 0.96 * np.array([1.01, 1.0, 0.98], np.float32), 0, 255)


def dusk(a):
    return np.clip(a * 1.04, 0, 255)


A = {n: load(n) for n in ("S3a", "S3b", "C1", "C2", "C3")}
# the lit diya: C2 redrew the diya itself (its body does not register on C1's: correlation 0.59), so only the LIGHT is
# taken: the flame (where C2 is much brighter than C1, near the wick), moved so its base sits on C1's wick tip, and
# C2's warm glow as added light (C2 - C1, positive only, softened) on C1's own diya and dust
yy, xx = np.mgrid[0:2560, 0:1440].astype(np.float32)
FLAME_SHIFT = (70, -18)  # C2's flame base (904, 1796) -> C1's wick tip (974, 1778)
_L1 = A["C1"].mean(2)
_L2 = A["C2"].mean(2)
_near = np.clip((95 - np.sqrt((xx - 910) ** 2 + ((yy - 1700) * 0.7) ** 2)) / 25.0, 0, 1) * (yy < 1790)
_fm = np.clip((_L2 - _L1 - 70.0) / 40.0, 0, 1) * _near
_fm = gaussian_filter(_fm, 1.2)
_flame = Image.fromarray(np.dstack([A["C2"], _fm[..., None] * 255]).clip(0, 255).astype(np.uint8), "RGBA")
_flame = np.asarray(_flame.transform((1440, 2560), Image.AFFINE, (1, 0, -FLAME_SHIFT[0], 0, 1, -FLAME_SHIFT[1]))).astype(np.float32)
_glow = gaussian_filter(np.maximum(A["C2"] - A["C1"], 0), (14, 14, 0))
_glow = np.roll(np.roll(_glow, FLAME_SHIFT[1], 0), FLAME_SHIFT[0], 1)  # the glow moves with the flame
_gd = np.clip((420 - np.sqrt((xx - 984) ** 2 + ((yy - 1780) * 1.2) ** 2)) / 160.0, 0, 1)[..., None]
C2C = np.clip(A["C1"] + _glow * _gd * 0.9, 0, 255)
_fa = _flame[..., 3:4] / 255.0
C2C = C2C * (1 - _fa) + _flame[..., :3] * _fa
FLAME = (914 + FLAME_SHIFT[0], 1662 + FLAME_SHIFT[1])
FL = np.exp(-(((xx - FLAME[0]) / 60.0) ** 2 + ((yy - FLAME[1] - 40) / 90.0) ** 2))[..., None]  # flame + near glow

PL = {"S3a": Image.fromarray(day(A["S3a"]).round().astype(np.uint8)),
      "S3b": Image.fromarray(day(A["S3b"]).round().astype(np.uint8)),
      "C1": Image.fromarray(dusk(A["C1"]).round().astype(np.uint8)),
      "C3": Image.fromarray(dusk(A["C3"]).round().astype(np.uint8))}
C2P = dusk(C2C)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def view(im, z, cx, cy):
    s0 = H_ / im.size[1]
    sc = s0 * z
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    a = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (a, 0, cx - hw, 0, a, cy - hh), resample=Image.BICUBIC)).astype(np.float32)


def frame_at(t, fi):
    if t < T["c1"]:  # S3: one slow push across S3a / S3b / S3a (the same drawing, only the phone screen lit)
        u = (t - T["s3"]) / (T["c1"] - T["s3"])
        n = "S3b" if T["lit"] <= t < T["unlit"] else "S3a"
        return view(PL[n], 1.0 + 0.04 * ease(u), 720, 1280)
    if t < T["c3"]:  # S4 a: one slow push across the cold and the lit diya (C1, then C2's diya on C1)
        u = (t - T["c1"]) / (T["c3"] - T["c1"])
        z, cx, cy = 1.0 + 0.06 * ease(u), 760, 1400
        if t < T["c2"]:
            return view(PL["C1"], z, cx, cy)
        k = min(1.0, (t - T["c2"]) / (2 / FPS))  # the wick catches over 2 frames
        rng = np.random.default_rng(3300 + fi)
        flick = 1.0 + 0.07 * np.sin(fi * 1.7) + 0.04 * rng.normal()
        a = C2P * (1 + (flick - 1) * FL)
        a = PL["C1"] if k <= 0 else Image.fromarray(np.clip(np.asarray(PL["C1"]).astype(np.float32) * (1 - k) + a * k, 0, 255).round().astype(np.uint8))
        return view(a, z, cx, cy)
    u = (t - T["c3"]) / (T["end"] - T["c3"])  # S4 b: under the charpai, a slow push into the empty dust rectangle
    return view(PL["C3"], 1.0 + 0.08 * ease(u), 720, 1650)


def finish(f, fi):
    rng = np.random.default_rng(4400_000 + fi)
    return np.clip(f + rng.normal(0, 2.6, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    if args.frames:
        d = OUT / "frames" / "s34"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s34-v1-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(round(T["s3"] * FPS), round(T["end"] * FPS)):
        ff.stdin.write(finish(frame_at(fi / FPS, fi), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    print("wrote", dst)


if __name__ == "__main__":
    main()
