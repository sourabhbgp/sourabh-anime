"""v3: v2 moved +0.33 s (S2 audio v3). v2 (reviews/qa-s4-v1.md): S3 4.0 s with the phone lit 1.8 s (an incoming call, not a notification) and a 1.5 px
sway on the push; the flame now a clean layer (C2's flame only, its blue base on C1's wick tip, growing over 6 frames)
with a synthetic warm glow (no C2 rim or wick ghost); C4 starts on reel six's own bag shot (its 112 s frame,
registered to C3's cot) held 0.6 s, a 1.0 s dissolve to C3 (the bag gone), C3 held 1.5 s with a gentle push.
Global clock: S3 36.70 to 40.70 (phone lit 37.60 to 39.40), C1 40.70, wick 41.70, the bag 42.90, dissolve 43.50 to
44.50, C3 to 46.00.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s34v2.py [--frames 37.0,41.8]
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
T = dict(s3=36.70, lit=37.60, unlit=39.40, c1=40.70, c2=41.70, bag=42.90, dis=43.50, c3=44.50, end=46.00)
T = {k: v + 0.33 for k, v in T.items()}  # v3: S2 audio v3 is 0.33 s longer (S3 starts at 37.03)
R6 = Path("/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/r6/r112.png")
R6_SAVED = ART / "ref/r6-112-full.png"  # reel six's 112 s frame at full res (pulled from the final MP4), kept here
R6_XFORM = (1.17, 21.3, -16.0)  # onto C3's cot (scale about the centre, shift): the cot rail lines up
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
# the lit diya: only C2's FLAME (where C2 is far brighter than C1 inside the flame's box, above its blue base), moved so
# the base sits on C1's wick tip (C2 base (897, 1737) -> C1 tip (952, 1692), the base 8 px below the tip so it wraps
# it); the glow is synthetic warm light around the flame (C2's lit rim and wick are not taken: they were the ghosts)
yy, xx = np.mgrid[0:2560, 0:1440].astype(np.float32)
SHIFT = (55, -37)
BASE = (897 + SHIFT[0], 1737 + SHIFT[1])
_L1, _L2 = A["C1"].mean(2), A["C2"].mean(2)
_box = ((xx > 866) & (xx < 934) & (yy > 1575) & (yy < 1746)).astype(np.float32)
_fm = gaussian_filter(np.clip((_L2 - _L1 - 60.0) / 50.0, 0, 1) * _box, 1.0)
_flame = np.dstack([A["C2"], _fm * 255]).clip(0, 255).astype(np.uint8)
FLAME_IM = Image.fromarray(_flame, "RGBA").transform((1440, 2560), Image.AFFINE, (1, 0, -SHIFT[0], 0, 1, -SHIFT[1]))
FLAME = (BASE[0] - 10, BASE[1] - 70)
_r1 = ((xx - FLAME[0]) ** 2 + ((yy - FLAME[1]) * 0.8) ** 2)
GLOW = (np.exp(-_r1 / (2 * 70.0 ** 2)) * 105.0 + np.exp(-_r1 / (2 * 230.0 ** 2)) * 38.0)[..., None] \
    * np.array([1.0, 0.62, 0.28], np.float32)
FL = np.exp(-_r1 / (2 * 60.0 ** 2))[..., None]


def lit_c1(fi, grow):
    """C1 with the flame grown to `grow` (0.3 to 1 about its base) and its glow, a faint per-frame flicker"""
    rng = np.random.default_rng(3300 + fi)
    flick = 1.0 + 0.07 * np.sin(fi * 1.7) + 0.04 * rng.normal()
    s = max(grow, 1e-3)
    fl = FLAME_IM.transform((1440, 2560), Image.AFFINE,
                            (1 / (s * 0.8 + 0.2), 0, BASE[0] - BASE[0] / (s * 0.8 + 0.2), 0, 1 / s, BASE[1] - BASE[1] / s),
                            resample=Image.BICUBIC)
    fl = np.asarray(fl).astype(np.float32)
    a = A["C1"] + GLOW * grow * flick
    al = fl[..., 3:4] / 255.0
    return np.clip(a * (1 - al) + fl[..., :3] * al * (1 + (flick - 1) * FL), 0, 255)


def r6_plate():
    p = R6_SAVED if R6_SAVED.exists() else R6
    im = Image.open(p).convert("RGB")
    if not R6_SAVED.exists():
        im.save(R6_SAVED)
    im = im.resize((1440, 2560), Image.LANCZOS)
    s, tx, ty = R6_XFORM
    im = im.transform((1440, 2560), Image.AFFINE, (1 / s, 0, 720 - (720 + tx) / s, 0, 1 / s, 1280 - (1280 + ty) / s),
                      resample=Image.BICUBIC)
    return np.asarray(im).astype(np.float32)


PL = {"S3a": Image.fromarray(day(A["S3a"]).round().astype(np.uint8)),
      "S3b": Image.fromarray(day(A["S3b"]).round().astype(np.uint8)),
      "C1": Image.fromarray(dusk(A["C1"]).round().astype(np.uint8)),
      "C3": Image.fromarray(dusk(A["C3"]).round().astype(np.uint8))}
R6A = r6_plate()
C3A = dusk(A["C3"])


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
    if t < T["c1"]:  # S3: a slow push with a 1.5 px sway (the whole frame), S3b while the phone rings (1.8 s)
        u = (t - T["s3"]) / (T["c1"] - T["s3"])
        n = "S3b" if T["lit"] <= t < T["unlit"] else "S3a"
        z = 1.0 + 0.05 * ease(u)
        sx = 1.5 * np.sin(2 * np.pi * (t - T["s3"]) / 1.1) / (0.75 * z)
        return view(PL[n], z, 720 + sx, 1280)
    if t < T["bag"]:  # S4 a: one slow push across the cold and the lit diya
        u = (t - T["c1"]) / (T["bag"] - T["c1"])
        z, cx, cy = 1.0 + 0.06 * ease(u), 760, 1400
        if t < T["c2"]:
            return view(PL["C1"], z, cx, cy)
        g = min(1.0, (t - T["c2"] + 1 / FPS) / (6 / FPS))
        g = 0.3 + 0.7 * (g * g * (3 - 2 * g))
        return view(Image.fromarray(dusk(lit_c1(fi, g)).round().astype(np.uint8)), z, cx, cy)
    # S4 b: reel six's bag under the charpai, a 1.0 s dissolve to C3 (the bag gone), one gentle push across all
    u = (t - T["bag"]) / (T["end"] - T["bag"])
    z = 1.0 + 0.05 * ease(u)
    k = np.clip((t - T["dis"]) / (T["c3"] - T["dis"]), 0, 1)
    k = k * k * (3 - 2 * k)
    a = R6A * (1 - k) + C3A * k
    return view(Image.fromarray(a.round().astype(np.uint8)), z, 720, 1650)


def finish(f, fi):
    rng = np.random.default_rng(4400_000 + fi)
    return np.clip(f + rng.normal(0, 2.6, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    if args.frames:
        d = OUT / "frames" / "s34v3"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s34-v3-picture.mp4"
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
