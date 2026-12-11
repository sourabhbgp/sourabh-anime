"""Shot s1-02's lean key drawing with the lips CLOSED (the Hindi never closes them there). Codex edit of the face crop,
registered and colour matched, only the mouth area pasted onto d16."""
import numpy as np
import te
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
src = Image.open(te.HI / "s1anim/hd/02/d16-hd.png").convert("RGB")
X, Y, N = 700, 1060, 320
raw = Image.open(te.VIDEO / "made/k-closed-raw.png").convert("RGB").resize((N, N), Image.LANCZOS)
A = np.asarray(src.crop((X, Y, X + N, Y + N)), np.float32); B = np.asarray(raw, np.float32)
mouth = (800, 1180, 918, 1302)                                   # HD px, the lean mouth
out_ = np.ones((N, N), bool); out_[mouth[1]-Y-10:mouth[3]-Y+10, mouth[0]-X-10:mouth[2]-X+10] = False
best = min(((np.abs(A - np.roll(B, (dy, dx), (0, 1))).mean(2)[out_].mean(), dy, dx) for dy in range(-6, 7) for dx in range(-6, 7)))
print("register", best)
B = np.roll(B, best[1:], (0, 1))
sl = (slice(mouth[1]-Y, mouth[3]-Y), slice(mouth[0]-X, mouth[2]-X))
skin = lambda z: np.median(z[sl].reshape(-1, 3), axis=0)
B = B + skin(A) - skin(B)
d = np.abs(A - B).max(2) > 26
keep = np.zeros_like(d); keep[sl] = d[sl]
keep = ndimage.binary_opening(keep, iterations=1)
lab, n = ndimage.label(ndimage.binary_dilation(keep, iterations=5))
sz = ndimage.sum(keep, lab, range(1, n + 1)); keep = lab == 1 + int(np.argmax(sz))
keep = ndimage.binary_fill_holes(ndimage.binary_dilation(keep, iterations=3))
m = ndimage.gaussian_filter(keep.astype(np.float32), 2)[..., None]
res = np.asarray(src).copy()
res[Y:Y+N, X:X+N] = np.clip(A * (1 - m) + B * m + .5, 0, 255).astype(np.uint8)
im = Image.fromarray(res); im.save(te.VIDEO / "made/k-closed-hd.png")
sh = Image.new("RGB", (2880, 960))
for i, c in enumerate((src, raw, im)):
    c = c if c.size == (N, N) else c.crop((X, Y, X + N, Y + N))
    sh.paste(c.resize((960, 960)), (960 * i, 0))
sh.save("/private/tmp/poora-te-k.png")
