"""Draft 9: register K4 pose plates to K4-base on the room (similarity: tx, ty, scale, rotation), robustly.
Writes video/build/k4/reg.json and the registered plates video/build/k4/K4-<pose>-reg.png (K4-base size)."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage, optimize

PROJ = Path(__file__).resolve().parents[2]
SRC = PROJ / "media/art/v3/papa-end"
OUT = PROJ / "video/build/k4"; OUT.mkdir(parents=True, exist_ok=True)

def load(n): return np.asarray(Image.open(SRC / f"K4-{n}.png").convert("RGB")).astype(np.float32)

def warp(img, p, shape):
    """p = (tx, ty, s, rot_deg): output pixel (x, y) samples img at the inverse similarity about the image centre."""
    tx, ty, s, r = p
    H, W = shape
    cy, cx = H / 2, W / 2
    a = np.deg2rad(r); c, sn = np.cos(a) / s, np.sin(a) / s
    # src = R^-1/s (dst - centre - t) + centre   (in (y, x) order for ndimage)
    M = np.array([[c, -sn], [sn, c]])       # rows: y, x
    off = np.array([cy, cx]) - M @ np.array([cy + ty, cx + tx])
    chans = [ndimage.affine_transform(img[..., k], M, offset=off, output_shape=shape, order=1, mode="nearest")
             for k in range(img.shape[2])]
    return np.stack(chans, -1)

def gray(a): return a @ np.array([0.299, 0.587, 0.114], np.float32)

def fit(base, pose, mask, p0):
    g_b = ndimage.gaussian_filter(gray(base), 1.0)
    g_p = ndimage.gaussian_filter(gray(pose), 1.0)
    def cost(p):
        w = warp(g_p[..., None], p, g_b.shape)[..., 0]
        d = np.abs(w - g_b)[mask]
        return np.mean(np.minimum(d, 30.0))          # robust: big differences (Papa) capped
    r = optimize.minimize(cost, p0, method="Powell", options={"xtol": 1e-3, "ftol": 1e-4, "maxiter": 4000})
    return r.x, r.fun

if __name__ == "__main__":
    base = load("base")
    H, W = base.shape[:2]
    res = {}
    for n in sys.argv[1:] or ["palm", "tilt", "namaste", "paperup"]:
        pose = load(n)
        # pad/crop pose to base size before the fit (sizes differ by a pixel or two)
        P = np.zeros_like(base); h, w = min(H, pose.shape[0]), min(W, pose.shape[1])
        P[:h, :w] = pose[:h, :w]
        if h < H: P[h:, :w] = pose[h - 1:h, :w]
        # stage 1 at half size, all pixels; stage 2 full size, room = small residual after stage 1
        sb, sp = base[::2, ::2], P[::2, ::2]
        m = np.ones(sb.shape[:2], bool)
        p, c = fit(sb, sp, m, [0, 0, 1, 0])
        p = np.array([p[0] * 2, p[1] * 2, p[2], p[3]])
        for it in range(2):
            reg = warp(P, p, (H, W))
            d = ndimage.gaussian_filter(np.abs(reg - base).mean(2), 3)
            room = d < 18
            room = ndimage.binary_erosion(room, iterations=4)
            p, c = fit(base, P, room, p)
        reg = warp(P, p, (H, W))
        d = np.abs(reg - base).mean(2)
        res[n] = {"tx": float(p[0]), "ty": float(p[1]), "scale": float(p[2]), "rot": float(p[3]), "cost": float(c),
                  "room_frac": float(room.mean()), "room_meandiff": float(d[room].mean())}
        Image.fromarray(np.clip(reg + .5, 0, 255).astype(np.uint8)).save(OUT / f"K4-{n}-reg.png")
        np.save(OUT / f"K4-{n}-diff.npy", d.astype(np.float16))
        print(n, json.dumps({k: round(v, 4) for k, v in res[n].items()}), flush=True)
    old = json.loads((OUT / "reg.json").read_text()) if (OUT / "reg.json").exists() else {}
    old.update(res); (OUT / "reg.json").write_text(json.dumps(old, indent=1))
