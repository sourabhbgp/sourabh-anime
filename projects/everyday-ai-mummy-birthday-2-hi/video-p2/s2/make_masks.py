# Masks and light layers cut from the S2 art (no warps: only light drawn over the still). Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s2/make_masks.py
# Writes into video/assets/img/p2/ (panel size, used as img.panel layers with object-fit cover):
#   p2s2-reflect-phoneglow.png  cool white spill on the desk round the face-down phone (about 40 px soft, far side and long
#                               edges strongest, the phone's own top face left dark)
#   p2s2-reflect-scr.png        the monitor glass (RGBA alpha mask) for the reflection exposure lift
import numpy as np
from pathlib import Path
from PIL import Image, ImageFilter
from collections import deque

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "media/art"; OUT = ROOT / "video/assets/img/p2"

def flood(dark, seed):
    h, w = dark.shape; m = np.zeros_like(dark); q = deque([seed]); m[seed] = True
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            Y, X = y + dy, x + dx
            if 0 <= Y < h and 0 <= X < w and dark[Y, X] and not m[Y, X]:
                m[Y, X] = True; q.append((Y, X))
    return m

def hull_mask(m):
    ys, xs = np.nonzero(m); pts = sorted(set(zip(xs.tolist(), ys.tolist())))
    cross = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    out = Image.new("L", (m.shape[1], m.shape[0]), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(out).polygon(lo[:-1] + up[:-1], fill=255)
    return out

im = Image.open(ART / "p2s2-reflect-hd.png").convert("RGB"); W, H = im.size
L = np.asarray(im.convert("L")).astype(int)

# ---- the phone: dark pixels (< 48) connected to its centre, inside its box; opened to drop thin desk shadows
X0, Y0, X1, Y1 = 560, 1940, 1200, 2240
box = np.zeros_like(L, bool); box[Y0:Y1, X0:X1] = True
ph = flood((L < 48) & box, (2120, 880))
pm = Image.fromarray((ph * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9))
pm = hull_mask(np.asarray(pm) > 127)    # the convex outline: its shiny highlight must not light up as if it were desk
# review r2 fault 6: cool white #E8F0FF that spills ONLY onto the desk (nothing on the phone's own top face), about
# 40 px soft falloff, stronger on the far side (up the desk, smaller y) and along the long edges, weak at the short ends
pmA = np.asarray(pm).astype(float) / 255
ys_, xs_ = np.nonzero(pmA > .5); cy0, x0p, x1p = ys_.mean(), xs_.min(), xs_.max()
far = Image.fromarray((np.roll(pmA, -14, axis=0) * 255).astype(np.uint8))           # the phone shifted 14 px up the desk
src = np.maximum(pmA, np.asarray(far).astype(float) / 255)
spill = np.asarray(Image.fromarray((src * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(22))).astype(float)
body = np.asarray(pm.filter(ImageFilter.MaxFilter(5))).astype(float) / 255            # the phone itself stays dark
yy, xx = np.mgrid[0:H, 0:W]
sig = lambda v: 1 / (1 + np.exp(-v / 18.0))                                          # soft 40 px ramps, no hard seams
wy = 0.5 + 0.5 * sig(cy0 - yy)                                                        # far side brighter
wx = 0.4 + 0.6 * sig(xx - x0p - 30) * sig(x1p - 30 - xx)                             # long edges, not the ends
rim = np.clip(spill * wy * wx * (1 - body) * 1.15, 0, 255)
glow = np.zeros((H, W, 4), np.uint8); glow[..., 0] = 232; glow[..., 1] = 240; glow[..., 2] = 255; glow[..., 3] = rim.astype(np.uint8)
Image.fromarray(glow, "RGBA").save(OUT / "p2s2-reflect-phoneglow.png")
ys, xs = np.nonzero(ph); print("phone box", xs.min(), ys.min(), xs.max(), ys.max(), "px", len(xs))

# ---- the monitor glass: dark pixels (< 45) connected to the glass centre, inside the monitor box
mb = np.zeros_like(L, bool); mb[440:1520, 0:1270] = True
gl = flood((L < 45) & mb, (700, 300))
gm = Image.fromarray((gl * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
# fill holes (the drawn reflection has brighter lines inside the glass): close hard, then keep the hull of each row
g = np.asarray(gm.filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.MinFilter(41))) > 127
for y in range(H):
    xs_ = np.nonzero(g[y])[0]
    if len(xs_): g[y, xs_.min():xs_.max() + 1] = True
a = Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(4))
m = Image.new("RGBA", (W, H), (255, 255, 255, 0)); m.putalpha(a); m.save(OUT / "p2s2-reflect-scr.png")
ys, xs = np.nonzero(g); print("glass box", xs.min(), ys.min(), xs.max(), ys.max())
