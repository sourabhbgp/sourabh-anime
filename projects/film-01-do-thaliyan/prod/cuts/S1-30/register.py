"""(copied from the S1-38/40 pilot; base = LOW-base-reg.png, the registered FACE-LOW base at 3344x1882)
register.py <cell.png> <out.png> <x0> <y0> <size> [ex0 ey0 ex1 ey1 ...]
Register one redrawn sheet cell to the locked base (FF-base-x2 at 3344x1882) on everything that must NOT move.
x0,y0,size = the square crop box in 1672 px base coordinates. The exclusion boxes (crop px, 0..size) are the regions
that change (features), left out of the fit. Fits uniform scale + shift on high-passed luminance (ink lines), then
matches colour on the fit zone. Writes the cell resampled into base space at 2x (size*2 square, RGB) and prints the fit.
Whole-cell similarity only: nothing is warped, rotated or skewed."""
import sys, subprocess, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
cell_p, out_p = sys.argv[1], sys.argv[2]
x0, y0, size = map(int, sys.argv[3:6])
ex = list(map(float, sys.argv[6:])); ex = [ex[i:i+4] for i in range(0, len(ex), 4)]
N = size * 2
base = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'LOW-base-reg.png')).convert('RGB').crop((x0*2, y0*2, x0*2+N, y0*2+N))
up = cell_p[:-4] + '-x4.png'
if not os.path.exists(up):
    subprocess.run([os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'), '-i', cell_p, '-o', up, '-m',
                    os.path.expanduser('~/tools/realesrgan/models'), '-n', 'realesr-animevideov3', '-s', '4'], capture_output=True)
cell = Image.open(up).convert('RGB')
cw, ch = cell.size

def lum(im): a = np.asarray(im, np.float32); return a[..., 0]*.3 + a[..., 1]*.59 + a[..., 2]*.11
def hp(l, s): return l - ndi.gaussian_filter(l, s)

def warp(s, dx, dy, n, resample=Image.BICUBIC):
    """cell scaled so its width = n*s, centred on an n x n canvas then shifted by dx,dy (canvas px)."""
    k = (n * s) / cw                     # canvas px per cell px
    ox, oy = (n - cw*k)/2 + dx, (n - ch*k)/2 + dy
    return cell.transform((n, n), Image.AFFINE, (1/k, 0, -ox/k, 0, 1/k, -oy/k), resample)

def zone(n):
    inc = os.environ.get('INC') == '1'      # INC=1: the boxes are the ONLY fit zone (stable landmarks)
    m = np.zeros((n, n), bool) if inc else np.ones((n, n), bool); f = n / size
    for a, b, c, d in ex: m[int(b*f):int(d*f), int(a*f):int(c*f)] = inc
    e = int(n*0.03); m[:e] = m[-e:] = False; m[:, :e] = m[:, -e:] = False
    return m

def fit(n, cands, sig):
    B = hp(lum(base.resize((n, n), Image.LANCZOS)), sig); m = zone(n); Bm = B[m]; best = None
    for s, dx, dy in cands:
        W = warp(s, dx, dy, n, Image.BILINEAR)
        e = np.abs(hp(lum(W), sig)[m] - Bm).mean()
        if best is None or e < best[0]: best = (e, s, dx, dy)
    return best
n = 256
e, s, dx, dy = fit(n, [(s, dx, dy) for s in np.arange(0.90, 1.161, 0.01) for dx in range(-24, 25, 3) for dy in range(-24, 25, 3)], 3)
e, s, dx, dy = fit(n, [(s+a, dx+b, dy+c) for a in np.arange(-0.01, 0.0101, 0.0025) for b in range(-3, 4) for c in range(-3, 4)], 3)
f = 640 / n; dx, dy = dx*f, dy*f
e, s, dx, dy = fit(640, [(s+a, dx+b, dy+c) for a in np.arange(-0.004, 0.0041, 0.001) for b in np.arange(-3, 3.01, 1) for c in np.arange(-3, 3.01, 1)], 5)
e, s, dx, dy = fit(640, [(s+a, dx+b, dy+c) for a in np.arange(-0.001, 0.0011, 0.0005) for b in np.arange(-1, 1.01, 0.25) for c in np.arange(-1, 1.01, 0.25)], 5)
f = N / 640
W = np.asarray(warp(s, dx*f, dy*f, N), np.float32); Bf = np.asarray(base, np.float32); m = zone(N)
# colour: per channel gain and offset fitted on the zone that must not change
for c in range(3):
    g, o = np.polyfit(W[..., c][m][::7], Bf[..., c][m][::7], 1); g = min(max(g, 0.9), 1.1)
    W[..., c] = W[..., c]*g + (Bf[..., c][m].mean() - (W[..., c][m]*g).mean())
W = np.clip(W, 0, 255)
Image.fromarray(W.astype(np.uint8)).save(out_p)
res = np.abs(W - Bf).mean(2)
print('%s scale %.4f shift %.2f,%.2f (2x px %.1f,%.1f) hp-err %.2f zone-rgb-err %.2f' % (os.path.basename(cell_p), s, dx, dy, dx*f, dy*f, e, res[m].mean()))
