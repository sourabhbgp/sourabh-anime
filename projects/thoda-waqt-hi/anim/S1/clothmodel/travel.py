"""Cloth-model pilot: how far her hair and skirt travel (screen px on the 1080 frame), by block matching each
model frame against frame 0 inside the mask (no optical-flow library in the venv).
  python travel.py S1-01 raw/r2b-S1-01.mp4 S1-01 skirt"""
import sys
import numpy as np
A = sys.argv[1:]
sys.argv = sys.argv[:1]
import composite as C                                  # noqa: E402

SCREEN = 1.25          # plate px -> screen px (plate 941 wide on 1080, times the push)


def match(g0, g1, pts, half=12, reach=16):
    out = []
    H, W = g0.shape
    for y, x in pts:
        if y - half - reach < 0 or x - half - reach < 0 or y + half + reach >= H or x + half + reach >= W:
            continue
        p = g0[y - half:y + half + 1, x - half:x + half + 1]
        if p.std() < 6:
            continue
        best, bd = 1e18, (0, 0)
        for dy in range(-reach, reach + 1, 1):
            for dx in range(-reach, reach + 1, 1):
                q = g1[y + dy - half:y + dy + half + 1, x + dx - half:x + dx + half + 1]
                s = float(np.abs(p - q).sum())
                if s < best:
                    best, bd = s, (dy, dx)
        out.append(np.hypot(*bd))
    return np.array(out)


def run(name, clip, cropkey, part):
    plate = C.masks.build(name)[1].astype(np.float32)
    L = C.Layer(name, plate, C.HERE / clip, cropkey, part, "all", 16)
    m = L.m > 0.8
    g = [f.mean(2) for f in L.frames]
    scale = SCREEN
    yy, xx = np.mgrid[0:m.shape[0]:18, 0:m.shape[1]:18]
    pts = [(y, x) for y, x in zip(yy.ravel(), xx.ravel()) if m[y, x]]
    rows = []
    for i in range(0, len(g), 2):
        d = match(g[0], g[i], pts) * scale
        rows.append((i, round(float(np.median(d)), 1), round(float(np.percentile(d, 90)), 1), round(float(d.max()), 1)))
    print(name, part, clip, "frame: median / p90 / max screen px vs frame 0")
    print("  " + "  ".join(f"{i}:{a}/{b}/{c}" for i, a, b, c in rows))


if __name__ == "__main__":
    run(*A[:4])
