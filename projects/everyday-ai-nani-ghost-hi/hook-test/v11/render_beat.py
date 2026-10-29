"""The time-passing beat between S5 and S6 (Sourabh): S5's last state (his relief face, the threshold glow) dissolves,
bed region first (he turns on his side, asleep), then the room (darker, the diya glow smaller), into N5p, one camera
(S5's end framing) with a very slow push (BEAT_PUSH, which S6 continues). 3.5 s (audio v6: 65.433 to 68.933 global).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_beat.py [--frames 0.5,2.0]
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import render_s67v3 as S6  # noqa: E402  (N5P, ext_norm, the camera helpers, R5)

R5 = S6.R5
FPS, W, H_ = 30, 1080, 1920
LEN = 3.5
OUT = S6.OUT
Z0 = R5.cam(R5.END - 1 / FPS)[0]
S5_END = R5.door_plate(R5.END - 1 / FPS, 0) * (1 - R5.M_R) + R5.RM[0] * R5.M_R  # S5's last state (1440 x 2160)
BASE = R5.BIG.copy()
BASE[:2160, :1440] = S5_END
N5P = S6.N5P
yy, xx = np.mgrid[0:BASE.shape[0], 0:BASE.shape[1]].astype(np.float32)
BED = R5.gaussian_filter(((yy > 1500) & (xx > 850)).astype(np.float32), 60)[..., None]


def frame_at(t, fi):
    kb = R5.ease(t / 1.2)                 # the bed region (he turns on his side, asleep)
    kr = R5.ease((t - 1.0) / 1.7)         # then the room: darker, the diya glow smaller
    k = BED * kb + (1 - BED) * kr
    a = BASE * (1 - k) + N5P * k
    z = Z0 + S6.BEAT_PUSH * R5.ease(t / LEN)
    return R5.view(R5.grade(a), *S6.door_cam(z))


def finish(f, fi):
    rng = np.random.default_rng(6600_000 + fi)
    return np.clip(f + rng.normal(0, 3.4, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    n = round(LEN * FPS)
    if args.frames:
        d = OUT / "frames" / "beat"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "beat-v1-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(n):
        ff.stdin.write(finish(frame_at(fi / FPS, fi), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    print("wrote", dst, n, "frames")


if __name__ == "__main__":
    main()
