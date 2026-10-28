"""No glow on the hero's eye (QA v3 #6, Sourabh's no-glow rule): inside the gold iris of S1-02g, our own pixels only.
1) Ring: pixels in the ring band (r0..r1 from the iris centre) get the ring's own colour averaged around the circle at
   that radius (the radial profile), so the drawn ring stays and the yellow rays across it go.
2) Inside the ring: any gold/yellow pixel (the rays and the soft halo over the reflection) goes neutral grey at its own
   luma, like the rest of the frozen reflection.
3) Bloom: very bright soft pixels in a given box are refilled from the grey around them (normalised blur).
4) One small crisp glint is drawn back (white ellipse) at gx,gy.
Usage: eye_deglow.py <in> <out> cx cy r0 r1 bloom=x0,y0,x1,y1 glint=x,y,rx,ry"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
src, out = sys.argv[1], sys.argv[2]; cx, cy, r0, r1 = map(float, sys.argv[3:7])
kw = dict(x.split("=") for x in sys.argv[7:])
im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(float)
hsv = np.asarray(im.convert("HSV")).astype(float) / 255
H, W, _ = a.shape; yy, xx = np.mgrid[:H, :W]; rr = np.hypot(xx - cx, yy - cy)
L = (a @ [0.3, 0.59, 0.11])
gold = (hsv[..., 0] > 0.085) & (hsv[..., 0] < 0.2) & (hsv[..., 1] > 0.12)   # skin is hue ~0.06: never touched
# 1) ring: radial median profile of the gold pixels
ring = (rr >= r0) & (rr <= r1)
prof = {}
for ri in range(int(r0), int(r1) + 1):
    sel = ring & gold & (np.abs(rr - ri) < 1.0)
    if sel.sum() > 20: prof[ri] = np.median(a[sel], 0)
keys = np.array(sorted(prof)); vals = np.array([prof[k] for k in keys])
pc = np.stack([np.interp(rr, keys, vals[:, c]) for c in range(3)], -1)
lid_dark = L < 50                                              # eyelid lines and lashes stay
ringm = ring & gold & ~lid_dark
a = np.where(ringm[..., None], pc, a)
# 2) inside the ring: the yellow rays are refilled from the grey reflection around them (not just desaturated:
#    desaturated rays stay as light streaks)
inner = nd.binary_dilation((rr < r0) & gold, iterations=3) & (rr < r0)
known = ((rr < r0) & ~inner).astype(float); fill = np.zeros_like(a); done = ~inner
for sg in (3, 8, 20, 50):
    den = nd.gaussian_filter(known, sg); f = np.stack([nd.gaussian_filter(a[..., c] * known, sg) for c in range(3)], -1) / np.maximum(den, 1e-6)[..., None]
    ok = (den > 0.2) & ~done; fill[ok] = f[ok]; done |= ok
fill = np.repeat((fill @ [0.3, 0.59, 0.11])[..., None], 3, -1)
a = np.where(inner[..., None], fill, a)
# 3) bloom
if "bloom" in kw:
    x0, y0, x1, y1 = map(int, kw["bloom"].split(","))
    L2 = a @ [0.3, 0.59, 0.11]; box = np.zeros((H, W), bool); box[y0:y1, x0:x1] = True
    ex, ey, erx, ery = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    bright = (((xx - ex) / erx) ** 2 + ((yy - ey) / ery) ** 2 < 1) & (rr < r0)   # the whole soft ellipse
    known = (~bright & (rr < r0)).astype(float); fill = np.zeros_like(a); done = ~bright
    for sg in (6, 15, 40, 100):
        den = nd.gaussian_filter(known, sg); f = np.stack([nd.gaussian_filter(a[..., c] * known, sg) for c in range(3)], -1) / np.maximum(den, 1e-6)[..., None]
        ok = (den > 0.15) & ~done; fill[ok] = f[ok]; done |= ok
    w = nd.gaussian_filter(bright.astype(float), 2)[..., None]
    a = a * (1 - w) + fill * w
# 4) one crisp glint
if "glint" in kw:
    gx, gy, rx, ry = map(float, kw["glint"].split(","))
    K = 4; m = Image.new("L", (W * K, H * K), 0)
    ImageDraw.Draw(m).ellipse(((gx - rx) * K, (gy - ry) * K, (gx + rx) * K, (gy + ry) * K), fill=255)
    m = np.asarray(m.resize((W, H), Image.LANCZOS)).astype(float)[..., None] / 255
    a = a * (1 - m) + np.array([250, 250, 248.0]) * m
Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8)).save(out); print(out)
