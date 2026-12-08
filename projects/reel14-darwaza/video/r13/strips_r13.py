"""Reel 14 Darwaza r13: frame-by-frame strips of every new transition, swap and lip line (BUILD-R13-BRIEF.md check),
each frame at 2x phone-preview size (360 x 640), labelled with the r13 frame. One ffmpeg pass, low memory.
Run (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r13/strips_r13.py <mp4>
Writes video/r13/check/strips/<name>.jpg.
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
OUT = HERE / "check/strips"; OUT.mkdir(parents=True, exist_ok=True)
W, H = 360, 640
S = {  # r13 frames (r13 = r12 before 1235; the flight 1235-1404; r12 + 122 after)
    "01-s3-plane-cut": (1226, 1244, 1), "02-flight-dissolve": (1250, 1282, 1), "03-airport-cut": (1310, 1322, 1),
    "04-airport-lips": (1340, 1395, 1), "05-airport-chair-cut": (1398, 1414, 1), "06-trolley-tug": (565, 592, 1),
    "07-cab-wave": (962, 1010, 2), "08-s5-exhausted": (1662, 1694, 2), "09-s5-haan-lips": (1849, 1991, 3),
    "10-s7-headrise": (2348, 2362, 1), "11-s7-blink": (2550, 2576, 1), "12-s6-boys-inbetween": (2270, 2282, 1),
    "13-s8-boys-05": (2705, 2722, 1), "14-s8-boys-06": (2855, 2866, 1), "15-s8-suno-lips": (2684, 2800, 3),
    "16-s9-standing-lips": (2955, 3020, 1), "17-s9-02-mouths": (3025, 3105, 2), "18-s9-face-f": (3100, 3125, 1),
    "18b-s9-face-b": (3185, 3205, 1), "19-s9-04-grey": (3230, 3400, 10), "20-s10-aa-gaya-lips": (3641, 3721, 2),
    "21-two-shot-arm": (4168, 4186, 1), "22-switch-moths": (4462, 4520, 3), "23-bow-wide": (4506, 4542, 2),
    "24-pallu-sob": (4608, 4762, 3), "25-eyes-end": (4762, 4981, 6), "26-s3-05cu-peak": (1063, 1234, 6),
    "27-s2-switch": (300, 330, 3),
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
