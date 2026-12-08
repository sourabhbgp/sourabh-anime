"""Reel 14 Darwaza r12: frame-by-frame strips of every dissolve, light join and new swap (BUILD-R12-BRIEF.md check),
each frame at 2x phone-preview size (360 x 640), labelled with the r12 frame. One ffmpeg pass, low memory.
Run (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r12/strips_r12.py <mp4>
Writes video/r12/check/strips/<name>.jpg.
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
OUT = HERE / "check/strips"; OUT.mkdir(parents=True, exist_ok=True)
W, H = 360, 640
S = {  # r12 frames (r12 = r11 - 16 after the white-out)
    "01-whiteout": (146, 200, 3), "02-s2-grin": (302, 320, 1), "03-hug-squeeze-cut": (362, 400, 2),
    "04-sun-wipe": (396, 484, 4), "05-legs-enter": (480, 500, 1), "06-02f-breath": (624, 656, 2),
    "07-02bc-hand": (684, 706, 1), "08-03ccu-blink": (832, 842, 1), "09-05cu": (1063, 1236, 6),
    "10-s3-s4-cut": (1226, 1244, 1), "11-s4-hand": (1290, 1340, 2), "12-lower-flare": (1436, 1480, 1),
    "13-colleague": (1540, 1572, 1), "14-s5-arms": (1696, 1712, 1), "15-s5-answer": (1858, 1872, 1),
    "16-screen-cut": (1915, 1940, 1), "17-drain-cut": (1990, 2040, 2), "18-boys-run": (2180, 2214, 1),
    "19-s7-shadows": (2214, 2242, 1), "20-s7-s8-cut": (2450, 2462, 1), "21-s8-thumb": (2530, 2600, 2),
    "22-s8-hands": (2640, 2665, 1), "23-cold-dip": (2805, 2840, 1), "24-s9-walk": (2981, 3140, 3),
    "25-office-gate": (3386, 3400, 1), "26-s10-03-blink": (3460, 3470, 1), "27-door-open": (3596, 3646, 1),
    "28-finger": (4266, 4292, 1), "29-switch": (4340, 4362, 1), "30-bow": (4384, 4420, 1),
    "31-pallu": (4486, 4640, 5), "32-end-sobs": (4709, 4859, 5),
}
want = {}
for k, (a, b, s) in S.items():
    for f in range(a, b + 1, s):
        want.setdefault(f, []).append(k)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     stdout=subprocess.PIPE)
got = {k: [] for k in S}
f, last = 0, max(want)
while f <= last:
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    if f in want:
        im = Image.fromarray(np.frombuffer(buf, np.uint8).reshape(H, W, 3))
        ImageDraw.Draw(im).text((6, 6), str(f), fill=(255, 255, 0))
        for k in want[f]:
            got[k].append(im)
    f += 1
p.kill()
for k, ims in got.items():
    cols = min(10, len(ims)); rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * W, rows * H))
    for i, im in enumerate(ims):
        sh.paste(im, ((i % cols) * W, (i // cols) * H))
    sh.save(OUT / f"{k}.jpg", quality=82)
print("strips", len(got))
