"""Night grade v2 (Sourabh on s8-v1: "make it darker"): a per-frame post-grade for S5 to S8 (already-rendered pictures).
The room's darks crushed toward 0 to 4, the mids pulled down hard, the bright sources (the phone, the threshold diya,
the far window, the moonlight patch, faces lit by them) kept; the blue cast pulled back to the hook's teal-grey.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/grade_night.py in.mp4 out.mp4
"""
import subprocess
import sys

import numpy as np

W, H, FPS = 1080, 1920, 30


def grade(f):
    f = f.astype(np.float32)
    L = f[..., 0] * 0.299 + f[..., 1] * 0.587 + f[..., 2] * 0.114
    # a toe through (L in -> L out): blacks to 0..4, the room's mids pulled down, the sources kept
    XS = [0, 5, 10, 20, 35, 60, 100, 160, 255]
    YS = [2, 4, 7, 14, 27, 50, 90, 155, 255]  # v3 (Sourabh): halfway back toward s8-v1
    k = np.interp(L, XS, YS) / np.maximum(L, 1e-3)
    # the diya's warm light (and what it lights: her face, the floor pool) is a real source: kept near its level
    warm = np.clip((f[..., 0] - f[..., 2] - 8) / 30.0, 0, 1)
    k = k * (1 - warm) + np.maximum(k, 0.85) * warm
    out = f * k[..., None]
    # the blue cast back toward the hook's teal-grey (R : G : B about 0.45 : 1 : 1.2), cold pixels only
    cold = np.clip((f[..., 2] - f[..., 0] - 10) / 40.0, 0, 1)[..., None]
    out = out * (1 - cold) + out * np.array([1.0, 1.0, 0.86], np.float32) * cold
    return np.clip(out, 0, 255).astype(np.uint8)


def main(src, dst, start=0.0):
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt",
                           "yuv420p", "-r", str(FPS), dst], stdin=subprocess.PIPE)
    n = W * H * 3
    i = 0
    while True:
        b = rd.stdout.read(n)
        if len(b) < n:
            break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        wr.stdin.write((grade(f) if i / FPS >= start else f).tobytes())
        i += 1
    wr.stdin.close()
    wr.wait()
    print("wrote", dst, i, "frames")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.0)
