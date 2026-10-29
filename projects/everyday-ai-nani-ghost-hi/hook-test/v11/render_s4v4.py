"""S4 v4 (Sourabh: ONE continuous shot): S4T (1440x4224, her garlanded photo at the top, the charpai, the bag and the
cold diya at the bottom), one slow eased tilt down from the photo to the charpai; THE MOMENT (audio mix_s4v2b: 3.40 s,
global 43.56 in full-audio-v2): on one frame the diya is lit AND the bag is gone (S4T-b's bottom band, hard swap);
then the flame breathes (its own light only) and the camera settles with a tiny push. 5.0 s = 150 frames, reel frames
1205 to 1354 (S4 40.167 to 45.167). Also writes the S3 part of s34-v3 alone (its first 120 frames) for the join.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s4v4.py [--frames 0.5,3.4]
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
LEN, MOMENT = 5.0, 3.40
TILT = (0.25, 3.25)  # the tilt eases in and lands just before the moment


def load(n):
    return np.asarray(Image.open(ART / f"{n}-hd.png").convert("RGB")).astype(np.float32)


def dusk(a):
    return np.clip(a * 1.04, 0, 255)


A, B = load("S4T"), load("S4T-b")
yy = np.arange(A.shape[0], dtype=np.float32)
BAND = (gaussian_filter(((yy > 2330) & (yy < 3830)).astype(np.float32), 20))[:, None, None]
B = A * (1 - BAND) + B * BAND
FLAME = np.clip((B - A).mean(2) - 6.0, 0, None)
FLAME = gaussian_filter(FLAME, 3)[..., None] / max(float(FLAME.max()), 1.0)  # where the flame's light lands
A, B = dusk(A), dusk(B)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def view(a, z, cx, cy):
    im = Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8))
    sc = (W / im.size[0]) * z           # the plate's full width fills the frame at z = 1
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    k = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (k, 0, cx - hw, 0, k, cy - hh), resample=Image.BICUBIC)).astype(np.float32)


TOP, BOT = 1280.0, 4224.0 - 1280.0


def frame_at(t, fi):
    u = ease((t - TILT[0]) / (TILT[1] - TILT[0]))
    cy = TOP + (BOT - TOP) * u
    if t < MOMENT:
        return view(A, 1.0, 720, cy)
    rng = np.random.default_rng(4500 + fi // 2)  # the flame breathes on twos
    fl = 1.0 + 0.07 * float(rng.normal())
    a = B + (B - A) * np.clip(FLAME * (fl - 1.0) * 6.0, -0.5, 0.5)
    v = ease((t - MOMENT) / (LEN - MOMENT))
    z = 1.0 + 0.035 * v
    return view(a, z, 720 + 140 * v, BOT + 120 * v)


def finish(f, fi):
    rng = np.random.default_rng(4600_000 + fi)
    return np.clip(f + rng.normal(0, 2.6, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def enc(dst):
    return subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    n = round(LEN * FPS)
    if args.frames:
        d = OUT / "frames" / "s4v4"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = int(np.floor(float(ts) * FPS))
            Image.fromarray(finish(frame_at((fi + 0.5) / FPS, fi), fi)).save(d / f"f{fi:03d}.png")
        return
    ff = enc(OUT / "s4-v4-picture.mp4")
    for fi in range(n):  # frame centres: the moment lands on the frame that holds 3.40
        ff.stdin.write(finish(frame_at((fi + 0.5) / FPS, fi), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(OUT / "s34-v3-picture.mp4"), "-frames:v", "120",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    ff = enc(OUT / "s3-v3-picture.mp4")
    k = 0
    while True:
        b = rd.stdout.read(W * H_ * 3)
        if len(b) < W * H_ * 3:
            break
        ff.stdin.write(b)
        k += 1
    ff.stdin.close()
    ff.wait()
    print("wrote s4-v4-picture.mp4", n, "frames; s3-v3-picture.mp4", k, "frames")


if __name__ == "__main__":
    main()
