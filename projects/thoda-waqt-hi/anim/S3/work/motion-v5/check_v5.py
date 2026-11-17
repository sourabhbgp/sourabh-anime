"""Per-layer check: render [t0, t1) with v5 and with --v4 (24 fps strips), then
- frame-to-frame change of both (mean abs, per frame) -> spikes of v5 over v4
- |v5 - v4| max map over the range -> where the layers act (heat over the frame)
- an mp4 of the v5 strip, and frames at 0.5 s steps for crops.
Usage: python check_v5.py LABEL T0 T1 [extra builder flags]"""
import sys, subprocess, glob, json
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent
S3 = HERE.parents[1]
PY = "/Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python"
lab, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
extra = sys.argv[4:]
d5, d4 = HERE / f"s_{lab}_v5", HERE / f"s_{lab}_v4"
for d, fl in ((d5, extra), (d4, ["--v4"])):
    if not d.exists() or "--force" in extra:
        subprocess.run([PY, str(S3 / "build_slideshow_v5.py"), "--strip", str(t0), str(t1), str(d), *[f for f in fl if f != "--force"]],
                       check=True, stdout=subprocess.DEVNULL)
f5 = sorted(glob.glob(str(d5 / "*.png")))
f4 = sorted(glob.glob(str(d4 / "*.png")))
prev5 = prev4 = None
rows, mx = [], None
for a, b in zip(f5, f4):
    A = np.asarray(Image.open(a), np.float32)
    B = np.asarray(Image.open(b), np.float32)
    dd = np.abs(A - B).max(-1)
    mx = dd if mx is None else np.maximum(mx, dd)
    if prev5 is not None:
        c5 = np.abs(A - prev5).mean()
        c4 = np.abs(B - prev4).mean()
        rows.append((Path(a).stem, round(float(c5), 3), round(float(c4), 3), round(float(c5 - c4), 3)))
    prev5, prev4 = A, B
ex = [r[3] for r in rows]
print(json.dumps(dict(label=lab, frames=len(f5), extra_change_max=max(ex), extra_change_mean=round(float(np.mean(ex)), 3),
                      worst=sorted(rows, key=lambda r: -r[3])[:4])))
heat = np.clip(mx * 4, 0, 255).astype(np.uint8)
base = np.asarray(Image.open(f5[len(f5) // 2]).convert("L"), np.float32) * 0.35
Image.fromarray(np.dstack([np.clip(base + heat, 0, 255), base, base]).astype(np.uint8)).resize((540, 960)).save(HERE / f"heat_{lab}.jpg")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "24", "-start_number", Path(f5[0]).stem[1:], "-i", str(d5 / "f%05d.png"),
                "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(HERE / f"{lab}.mp4")], check=True)
