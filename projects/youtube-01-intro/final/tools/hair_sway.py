"""Breeze in his hair for the face reveal S1-02j (hair-wind skill method, adapted from lab/hair-wind-test/wind_v5.py):
our own pixels only. 1) Hair mask from the graded frame: dark neutral pixels joined to the big hair mass, grown into
thin strands. 2) Plate behind the hair: hair pixels near the hair edge refilled from their non-hair neighbours (wall or
skin, multi-scale normalised blur). 3) Roots pinned: weight = how close a hair pixel is to the hair edge (tips and loose
fringe move, the mass stays); eyes and brows locked (weight 0, feathered). 4) One slow wave travels from the upwind
side; the gust eases in and out through a damped spring; the hair leans downwind only. 5) Held drawings: one drawing
per 3 video frames (breeze), tip step checked <= 7 px. Starts and ends on the untouched frame (loop-safe).
Everything outside the moving hair is pixel-identical to the base.
Usage: hair_sway.py <base.png> <outdir> [--peak 14] [--dur 4.0] [--from right] [--eyes x,y,r x,y,r]"""
import argparse, pathlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd

ap = argparse.ArgumentParser(); ap.add_argument("base"); ap.add_argument("outdir")
ap.add_argument("--peak", type=float, default=14.0)   # tip travel at full gust, px (skill: breeze 8, steady 16)
ap.add_argument("--dur", type=float, default=4.0); ap.add_argument("--fps", type=float, default=10.0)  # drawings per s
ap.add_argument("--from", dest="frm", default="right"); ap.add_argument("--eyes", nargs="*", default=[])
ap.add_argument("--depth", type=float, default=40.0); ap.add_argument("--lockc", nargs="*", default=[]); ap.add_argument("--lockx", type=float, default=0)  # px from the hair edge that still move
a = ap.parse_args()
out = pathlib.Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
im = np.asarray(Image.open(a.base).convert("RGB")).astype(np.float32); H, W, _ = im.shape
L = im @ np.array([0.3, 0.59, 0.11], np.float32)

# 1) hair mask
dark = (L < 56) & ((im[..., 2] - im[..., 0]) < 16) & ((im[..., 0] - im[..., 2]) < 30)
core = nd.binary_opening(dark, iterations=5); lab, n = nd.label(core)
sz = nd.sum(core, lab, range(1, n + 1)); core = np.isin(lab, 1 + np.nonzero(sz > 20000)[0])
hair = nd.binary_closing(dark & nd.binary_dilation(core, iterations=14), iterations=2)
loc = L < nd.median_filter(L, 11) - 14                          # thin dark strands over the wall
near = nd.binary_dilation(hair, iterations=40)
for _ in range(30): hair |= nd.binary_dilation(hair) & loc & near & ((im[..., 2] - im[..., 0]) < 16)
hair |= nd.binary_dilation(hair, iterations=1) & (L < 110)       # anti-aliased outline pixels move too
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
lock = np.zeros((H, W), np.float32)
for e in a.eyes:
    ex, ey, er = map(float, e.split(","))
    lock = np.maximum(lock, (np.hypot((xx - ex) / 1.25, (yy - ey) * 1.0) < er).astype(np.float32))
for e in getattr(a, "lockc", []) or []:  # round locks (the ear: its outline is dark and must not move)
    ex, ey, er = map(float, e.split(","))
    lock = np.maximum(lock, (np.hypot(xx - ex, yy - ey) < er).astype(np.float32))
if a.lockx: lock[:, int(a.lockx):] = 1  # hair over a wall as dark as the hair cannot be cut out cleanly: stays still
lock = np.clip(nd.gaussian_filter(lock, 12) * 1.5, 0, 1)

# 2) roots pinned: depth inside the hair from its edge
depth = nd.distance_transform_edt(hair).astype(np.float32)
# only the outer tips over the wall move: depth measured from the wall (grey, not hair); hair lying on skin stays pinned
sat = im.max(-1) - im.min(-1)
wall = ~hair & (sat < 18)
dwall = nd.distance_transform_edt(~wall).astype(np.float32)
skin_near = nd.binary_dilation(~hair & (sat > 30), iterations=25)
w = (1 - np.clip(dwall / a.depth, 0, 1)) ** 1.3 * hair * (1 - lock) * (1 - nd.gaussian_filter(skin_near.astype(np.float32), 6))
_, (iy, ix) = nd.distance_transform_edt(~hair, return_indices=True)
w_ext = nd.gaussian_filter(w[iy, ix], 6.0) * (1 - lock)          # tips sweep into the background
w_ext *= np.clip(1 - nd.distance_transform_edt(~hair) / 30.0, 0, 1)

# 3) plate: hair near the edge refilled from its neighbours
band = hair & (depth < a.depth + 10)
known = (~nd.binary_dilation(hair, iterations=2)).astype(np.float32); plate = im.copy(); done = ~band
for sg in (4, 10, 25, 60):
    den = nd.gaussian_filter(known, sg)
    f = np.stack([nd.gaussian_filter(im[..., c] * known, sg) for c in range(3)], -1) / np.maximum(den, 1e-6)[..., None]
    ok = (den > 0.15) & ~done; plate[ok] = f[ok]; done |= ok
# unmix the anti-aliased edge: alpha from how much darker than the plate a pixel is, colour = clean hair colour
Lp = plate @ np.array([0.3, 0.59, 0.11], np.float32); HL = 28.0
alpha = np.clip((Lp - L) / np.maximum(Lp - HL, 20), 0, 1) * nd.binary_dilation(hair, iterations=2)
alpha = np.where(hair & (depth > 2), 1.0, alpha).astype(np.float32)
fg = (im - (1 - alpha[..., None]) * plate) / np.maximum(alpha, 0.05)[..., None]
fg = np.where(alpha[..., None] > 0.05, np.clip(fg, 0, 255), im)

# 4) wind and gust
ang = {"right": 0.0, "left": 180.0}.get(a.frm, None); ang = float(a.frm) if ang is None else ang
r = np.radians(ang); frm = np.array([np.cos(r), -np.sin(r)])
wind = -frm + np.array([0, -0.29]) * abs(frm[0]); wind /= np.linalg.norm(wind)
def smoother(x): x = np.clip(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10)
D = a.dur
def gust(t): return smoother((t - 0.12 * D) / (0.3 * D)) * (1 - smoother((t - 0.58 * D) / (0.32 * D)))
ts = np.linspace(-0.5, D + 0.5, 4001); y = 0.0; v = 0.0; R = []
w0, zeta = 2 * np.pi * 0.8, 0.6
for i, t in enumerate(ts):
    if i: dt = ts[1] - ts[0]; acc = w0 * w0 * (gust(t) - y) - 2 * zeta * w0 * v; v += acc * dt; y += v * dt
    R.append(y)
R = np.array(R)
def amp(t): return float(np.interp(t, ts, R)) if 0.05 < t < D - 0.05 else 0.0
upwind = xx.max() if frm[0] > 0 else 0.0
phase = np.abs(upwind - xx) / 100.0 * 0.8                         # wave travels across the head
T = 2.4

def frame(t):
    g = amp(t)
    wave = 0.7 + 0.3 * np.sin(2 * np.pi * t / T - phase)          # >= 0.4: leans downwind only, never back
    m = a.peak * g * wave * w_ext
    dx, dy = wind[0] * m, wind[1] * m
    sx, sy = xx - dx, yy - dy                                      # backward warp
    coords = [sy, sx]
    hw = np.stack([nd.map_coordinates(fg[..., c], coords, order=1, mode="nearest") for c in range(3)], -1)
    aw = nd.map_coordinates(alpha, coords, order=1, mode="nearest")[..., None]
    o = plate * (1 - aw) + hw * aw
    k = np.clip(nd.maximum_filter(m, 9) / 0.8, 0, 1)[..., None]   # no displacement: the exact original pixel
    o = im * (1 - k) + o * k
    return o, m

n = int(round(D * a.fps)) + 1; prev = None; steps = []; changed = []
for i in range(n):
    t = i / a.fps
    o, m = frame(t)
    if i in (0, n - 1): o = im.copy(); m = m * 0
    Image.fromarray(np.clip(o, 0, 255).round().astype(np.uint8)).save(out / f"{i + 1:03d}.png")
    if prev is not None: steps.append(float(np.abs(m - prev).max()))
    prev = m; changed.append(int((np.abs(o - im).max(-1) > 12).sum()))
print("drawings", n, "at", a.fps, "per s (hold each", round(30 / a.fps), "video frames at 30 fps)")
print("max tip step px", round(max(steps), 2), "| peak tip px", round(float(max(np.abs(frame(t)[1]).max() for t in np.linspace(0, D, 41))), 1))
print("changed px per drawing: max", max(changed), "median", int(np.median(changed)))
