"""FULL film v6 vs the v5 film: runs of changed frames (quarter size, mean abs > 1.0; and a 30x30 block max > 8 for
small changes like a mouth) and decoded audio md5. Out: work/build6/film-diff-<fps>.json"""
import hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np
H_ = Path(__file__).resolve().parents[2]
FPS = int(sys.argv[1]); S = "" if FPS == 24 else f"-{FPS}fps"
A, B = H_ / f"thoda-waqt-FULL-v5film{S}.mp4", H_ / f"thoda-waqt-FULL{S}.mp4"
W, H = 270, 480
def fr(p):
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while (b := pr.stdout.read(W * H * 3)) and len(b) == W * H * 3:
        yield np.frombuffer(b, np.uint8).astype(np.float32)
def pcm(p): return subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-f", "s16le", "-"], capture_output=True, check=True).stdout
ch, n = [], 0
for i, (a, b) in enumerate(zip(fr(A), fr(B))):
    d = np.abs(a - b).reshape(H, W, 3).mean(2); bl = d.reshape(16, 30, 9, 30).mean((1, 3)).max()
    n += 1
    if d.mean() > 1.0 or bl > 8: ch.append((i, round(float(d.mean()), 2), round(float(bl), 1)))
runs = []
for i, m, bl in ch:
    if runs and i - runs[-1][1] <= 2: runs[-1][1] = i; runs[-1][2] = max(runs[-1][2], bl)
    else: runs.append([i, i, bl])
out = [dict(frames=[a, b], film=[f"{a / FPS // 60:.0f}:{a / FPS % 60:05.2f}", f"{b / FPS // 60:.0f}:{b / FPS % 60:05.2f}"], block_max=m) for a, b, m in runs]
rep = dict(fps=FPS, frames=n, runs=out, audio_identical=pcm(A) == pcm(B))
(H_ / "work" / "build6" / f"film-diff-{FPS}.json").write_text(json.dumps(rep, indent=1)); print(json.dumps(rep))
