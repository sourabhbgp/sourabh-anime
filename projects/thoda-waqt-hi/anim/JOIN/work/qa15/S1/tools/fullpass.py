"""One decode pass at full res; save full/fNNNN.jpg (q92) for the wanted frames."""
import subprocess, numpy as np
from PIL import Image
from pathlib import Path
D = Path(__file__).resolve().parents[1]
F = D.parents[2] / "thoda-waqt-S1-S5.mp4"
want = set([0])
want |= set(range(96, 313, 2)) | set(range(781, 875, 3))
for a, b in [(148, 157), (306, 313), (348, 356), (540, 551), (572, 592), (734, 742), (870, 880)]:
    want |= set(range(a, b + 1))
want |= {20, 70, 120, 200, 250, 290, 380, 425, 470, 495, 515, 535, 560, 600, 650, 690, 715, 760, 800, 860, 890, 899}
(D / "full").mkdir(exist_ok=True)
W, H = 1080, 1920
p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-i", str(F), "-frames:v", str(max(want) + 1),
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
for i in range(max(want) + 1):
    b = p.stdout.read(W * H * 3)
    if i in want:
        Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 3)).save(D / "full" / f"f{i:04d}.jpg", quality=92)
p.stdout.close(); p.wait(); print(len(want))
