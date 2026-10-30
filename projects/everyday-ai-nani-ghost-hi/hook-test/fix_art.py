"""Small local paint fixes on copies of the hook panels (v4.1, QA minor #4 and #6). The originals stay untouched.
Run from the repo root: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/fix_art.py
Writes media/art/hook/E3-fix.png, E4-fix.png (the lamp base painted plain, it read as a smiley face) and F4-fix.png
(the drops at her nostrils painted out, they read as a runny nose), each with a diff report: the changed pixels must
all sit inside the painted areas. matte.py uses the -fix copies when they exist.
Method: harmonic (diffusion) fill from the area's own edge, so the fill matches the surrounding colour.
"""
from pathlib import Path

import numpy as np
from PIL import Image

ART = Path(__file__).resolve().parents[1] / "media/art/hook"


def harmonic_fill(a, mask, iters=1500):
    """fill mask pixels by repeated averaging of their 4 neighbours (boundary pixels fixed)"""
    a = a.astype(np.float64).copy()
    ys, xs = np.where(mask)
    y0, y1, x0, x1 = ys.min() - 2, ys.max() + 3, xs.min() - 2, xs.max() + 3
    sub = a[y0:y1, x0:x1]
    m = mask[y0:y1, x0:x1]
    sub[m] = sub[~m].mean(0)
    for _ in range(iters):
        avg = (np.roll(sub, 1, 0) + np.roll(sub, -1, 0) + np.roll(sub, 1, 1) + np.roll(sub, -1, 1)) / 4
        sub[m] = avg[m]
    a[y0:y1, x0:x1] = sub
    return a


def ellipse(shape, cx, cy, rx, ry):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]
    return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1


def fix(name, areas, grain=1.5):
    src = np.asarray(Image.open(ART / f"{name}-hd.png").convert("RGB"))
    mask = np.zeros(src.shape[:2], bool)
    for cx, cy, rx, ry in areas:
        mask |= ellipse(src.shape[:2], cx, cy, rx, ry)
    out = harmonic_fill(src, mask)
    # a touch of the panel's own texture so the patch is not plastic-flat
    rng = np.random.default_rng(1)
    out[mask] += rng.normal(0, grain, (mask.sum(), 1))
    out = np.clip(out, 0, 255).round().astype(np.uint8)
    Image.fromarray(out).save(ART / f"{name}-fix.png")
    changed = np.any(out != src, axis=2)
    outside = changed & ~mask
    print(f"{name}-fix.png: {changed.sum()} px changed, {outside.sum()} outside the painted areas, "
          f"bbox x {np.where(changed)[1].min()}-{np.where(changed)[1].max()}, "
          f"y {np.where(changed)[0].min()}-{np.where(changed)[0].max()}")


if __name__ == "__main__":
    # lamp vase body on the nightstand (same spot in E3 and E4): the two dots and the curve are the "smiley"
    fix("E3", [(327, 988, 34, 40)])
    fix("E4", [(327, 988, 34, 40)])
    # F4: the two drops hanging at her nostrils and the glint on the right drop
    fix("F4", [(657, 760, 14, 16), (823, 710, 13, 15), (817, 647, 8, 8)])
