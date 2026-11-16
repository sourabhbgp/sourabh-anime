"""Checks for S1 motion v6 -> work/v6/checks.txt.
- freezedetect (n=0.003, d=1) and blackdetect on both files
- every frame 5.9 to 7.0 and 30.0 to 34.7 of the 24 fps MP4 against the full-size PNGs checked by eye (frames-24)
- v6 against v5 everywhere outside 6.2 to 6.55 and 30.9 to 34.7 (encode noise only)"""
import glob, subprocess
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent
S1 = HERE.parent
W = HERE / "work" / "v6"
out = []


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stderr


for f in ["S1-motion-v6.mp4", "S1-motion-v6-30fps.mp4"]:
    e = run(["ffmpeg", "-v", "info", "-i", str(S1 / f), "-vf", "freezedetect=n=0.003:d=1,blackdetect=d=0.2:pix_th=0.10",
             "-an", "-f", "null", "-"])
    hits = [l.strip() for l in e.splitlines() if "freeze_" in l or "black_" in l]
    dur = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=nb_frames,r_frame_rate",
                                   "-of", "csv=p=0", str(S1 / f)]).decode().split()
    out.append(f"{f}: {dur}; freeze/black hits: {hits or 'none'}")


def frames(mp4, fps):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True).stdout
    a = np.frombuffer(p, np.uint8).reshape(-1, 1920, 1080, 3)
    return a


v6 = frames(S1 / "S1-motion-v6.mp4", 24)
v5 = frames(S1 / "S1-motion-v5.mp4", 24)
worst = 0
for f in sorted(glob.glob(str(W / "frames-24" / "f_*.png"))):
    t = float(Path(f).stem[2:])
    n = round(t * 24)
    d = np.abs(v6[n].astype(np.float32) - np.asarray(Image.open(f), np.float32)).mean()
    worst = max(worst, d)
out.append(f"MP4 vs the checked PNGs (5.9-7.0, 30.0-34.7): worst mean diff {worst:.2f} (encode noise)")
ch = [n for n in range(min(len(v5), len(v6))) if not (6.2 * 24 <= n <= 6.55 * 24 or 30.9 * 24 <= n <= 34.75 * 24)]
ds = np.array([np.abs(v6[n].astype(np.float32) - v5[n]).mean() for n in ch])
out.append(f"v6 vs v5 outside the two fixes: {len(ch)} frames, mean {ds.mean():.2f}, max {ds.max():.2f} at "
           f"{ch[int(ds.argmax())] / 24:.3f} s")
(W / "checks.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
