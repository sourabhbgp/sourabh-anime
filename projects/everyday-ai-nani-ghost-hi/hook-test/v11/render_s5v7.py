"""S5 v7 = S5 v6 (render_s5v6.py, unchanged) + Beta's expression states (ART-MAP 2026-10-29, face-only edits on the
N5g-ext canvas) cut on the sound cues while he is in frame before the reveal:
  steps 1, 3, 5   N5g-dart (eyes darting to the door); steps 2, 4, 6 back on N5g's own face (the darting)
  music cut       N5g-hold (lips pressed, breath held) through the silence
  the creak       N5g-flinch (eyes wider, brows up) to the reveal
Only his face region changes (the state minus N5g-ext, inside his face box). Writes out/s5-v7-picture.mp4 and the
599-frame join copy out/s5-v7-picture-trim.mp4 (as s5-v6).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s5v7.py [--frames 47.5,55.0]
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_s5v6 as R  # noqa: E402

G, S, FPS, W, H_ = R.G, R.S, R.FPS, R.W, R.H_


def _big_of(n):
    im = Image.open(R.ART / f"{n}-hd.png").convert("RGB")
    sc = 2160 / 2057
    im = im.resize((round(im.size[0] * sc), round(im.size[1] * sc)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)[:, 36:].copy()
    E = 5
    a[:E] = a[E]; a[:, -E:] = a[:, -E - 1:-E]; a[-E:] = a[-E - 1]
    return a[:2160, :1440]


_ext = _big_of("N5g-ext")
FACEBOX = R.gaussian_filter(((R.yy > 1600) & (R.yy < 1960) & (R.xx > 1150)).astype(np.float32), 8)[..., None]
STATE = {}
for n in ("N5g-dart", "N5g-hold", "N5g-flinch"):
    s = _big_of(n)
    m = R.gaussian_filter((np.abs(s - _ext).max(2) > 10).astype(np.float32), 4)[..., None] * FACEBOX
    STATE[n] = (s, np.clip(m * 1.3, 0, 1))
ST = S["steps"]
SCHED = [(G(ST[k]), G(ST[k + 1]) if k + 1 < len(ST) else G(S["cut"]), "N5g-dart" if k % 2 == 0 else None)
         for k in range(len(ST))]
SCHED += [(G(S["cut"]), G(S["creak"]), "N5g-hold"), (G(S["creak"]), R.LEAN[0], "N5g-flinch")]


def state_at(t):
    for t0, t1, n in SCHED:
        if t0 <= t < t1:
            return n
    return None


def frame_at(t, fi):
    n = state_at(t)
    if n is None:
        return R.frame_at(t, fi)
    a = R.door_plate(t, fi)
    s, m = STATE[n]
    a = a * (1 - m) + s * m
    if R.BIG_G is None:
        R.BIG_G = R.grade(R.BIG)
    z, cx, cy = R.cam(t)
    return R.view(R.pad(R.grade(a)), z, cx, cy)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    f0, f1 = round(R.START * FPS), round(R.END * FPS)
    if args.frames:
        d = R.OUT / "frames" / "s5v7"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(R.finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = R.OUT / "s5-v7-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    n = 0
    for fi in range(f0, f1):
        if n >= 599:  # the join copy: S5 is 599 frames in the reel (s5-v6-picture-trim)
            break
        ff.stdin.write(R.finish(frame_at(fi / FPS, fi), fi).tobytes())
        n += 1
    ff.stdin.close()
    ff.wait()
    print("wrote", dst, n, "frames")


if __name__ == "__main__":
    main()
