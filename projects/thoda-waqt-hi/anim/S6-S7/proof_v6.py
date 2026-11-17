"""v6 vs v5 proof (worker build6): every decoded frame of S6S7-v6(.mp4|-30fps.mp4) against v5, grouped into runs of
changed frames (mean abs > THR), each run named by its place on the v3 clock; and the decoded audio compared sample
for sample. Expected changes only: the kitchen's seven redrawn drawings (shoulder2), the S6-02 > S6-03 soft cut (#4)
and the hall-call mouth (#6). Out: work/proof-v6-<fps>.json.
Run (.venv-parler): python proof_v6.py [--fps 24|30]"""
import hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
FPS = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 24
SUF = "" if FPS == 24 else f"-{FPS}fps"
A, B = HERE / f"S6S7-v5{SUF}.mp4", HERE / f"S6S7-v6{SUF}.mp4"
W, H, S = 270, 480, 4          # quarter size is enough to find the runs (x264 noise averages out)
THR = 1.0
T0, V4D = -0.35, 1.81          # file frame 0 = t'' -0.35; v3 clock = t'' + 1.81 from S6-02 on


def frames(p):
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo",
                           "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = pr.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        yield np.frombuffer(b, np.uint8).astype(np.float32)


def pcm(p):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-f", "s16le", "-"],
                          capture_output=True, check=True).stdout


d = [float(np.abs(a - b).mean()) for a, b in zip(frames(A), frames(B))]
n = len(d)
runs, cur = [], None
for i, v in enumerate(d):
    if v > THR:
        cur = cur or [i, i, 0.0]
        cur[1], cur[2] = i, max(cur[2], v)
    elif cur:
        runs.append(cur); cur = None
if cur:
    runs.append(cur)
out = []
for a, b, mx in runs:
    t3 = [round(T0 + a / FPS + V4D, 3), round(T0 + b / FPS + V4D, 3)]
    where = ("S6-02>S6-03 soft cut (#4)" if 3.7 <= t3[0] <= 4.3 else
             "hall call mouth (#6)" if 4.8 <= t3[0] <= 5.1 else
             "kitchen shoulder2 drawings" if 9.0 <= t3[0] <= 12.8 else "UNEXPECTED")
    out.append(dict(file_frames=[a, b], v3_clock=t3, max=round(mx, 2), where=where))
pa, pb = pcm(A), pcm(B)
rep = dict(fps=FPS, frames=[n, len(d)], threshold=THR, unchanged_median=round(float(np.median(d)), 3), runs=out,
           unexpected=sum(r["where"] == "UNEXPECTED" for r in out),
           audio_identical=pa == pb, audio_md5=[hashlib.md5(pa).hexdigest(), hashlib.md5(pb).hexdigest()])
(HERE / "work" / f"proof-v6-{FPS}.json").write_text(json.dumps(rep, indent=1))
print(json.dumps(rep, indent=1))
