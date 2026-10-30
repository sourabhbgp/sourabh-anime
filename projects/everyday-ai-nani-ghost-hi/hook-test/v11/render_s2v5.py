"""S2 v5 = S2 v4 (render_s2v4.py, unchanged) with the lips CLOSED on the m/b of "number" and the b of "baje"
(qa-full-v2 #1): 2 closed frames at the line's own envelope dip inside each word (S2 starts at reel frame 598).
Writes out/s2-v5-picture.mp4.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s2v5.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_s2v4 as R2  # noqa: E402

FPS, W, H_ = R2.FPS, R2.W, R2.H_
REEL0 = 598                   # S2's first frame in the reel
F0 = round(R2.CUT * FPS)
T0, ST = R2.LIP["Y8"]
_w = int(R2.SR / FPS)
_E = np.array([np.sqrt((R2.B1_CLIP[i * _w:(i + 1) * _w] ** 2).mean()) if i * _w < len(R2.B1_CLIP) else 0.0
               for i in range(len(ST))])


def idx(reel):
    return int(np.floor(((F0 + reel - REEL0) / FPS - T0) * FPS + 1e-6))


ST = ST.copy()
CLOSED = []
for a, b in ((638, 648), (683, 689)):  # "number" (m, b) dip at 642; "baje" (b) dip at 685 (envelope, full-v2 frames)
    i0, i1 = idx(a), idx(b)
    k = i0 + int(np.argmin(_E[i0:i1]))
    ST[k:k + 2] = 0
    CLOSED.append((k, k + 1, REEL0 + (round((T0 + k / FPS) * FPS) - F0)))
R2.LIP["Y8"] = (T0, ST)


def main():
    dst = R2.OUT / "s2-v5-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    n_end = round(R2.END * FPS)
    for fi in range(F0, n_end):
        ff.stdin.write(R2.finish(R2.frame_at(fi / FPS), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    print("wrote", dst, n_end - F0, "frames; closed (lip idx, reel frame of the first):", CLOSED)


if __name__ == "__main__":
    main()
