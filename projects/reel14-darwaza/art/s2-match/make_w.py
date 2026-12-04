"""r3 match cut: build the -w (80 px left outpaint) frames. Usage: make_w.py <outpaint.png> <dy> <out_dir> <frame.png>...
The outpaint was drawn on a canvas [80 px grey | frame cols 0..860]; it is shifted by dy rows to register, colour-matched
per row (smoothed) to the first frame, and crossfaded into each frame over frame cols 0..K (door frame / wall / floor)."""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
K, P = 24, 80
L = lambda p: np.asarray(Image.open(p).convert('RGB'), np.float32)
op = L(sys.argv[1]); dy = int(sys.argv[2]); outdir = sys.argv[3]; frames = sys.argv[4:]
op = np.roll(op, dy, 0)
if dy > 0: op[:dy] = op[dy:dy + 1]
f0 = L(frames[0])
g = (f0[:, 0:40].mean(1) + 1) / (op[:, P:P + 40].mean(1) + 1)
op = np.clip(op * gaussian_filter1d(g, 40, axis=0)[:, None, :], 0, 255)
w = np.clip((np.arange(K) + 0.5) / K, 0, 1); w = (w * w * (3 - 2 * w))[None, :, None]
for fp in frames:
    f = L(fp)
    out = np.concatenate([op[:, :P], f], 1)
    out[:, P:P + K] = op[:, P:P + K] * (1 - w) + f[:, :K] * w
    name = fp.split('/')[-1][:-4] + '-w.png'
    Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(f'{outdir}/{name}')
    print(name, out.shape)
