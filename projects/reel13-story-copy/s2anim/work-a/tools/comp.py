#!/usr/bin/env python3
"""Day agent compositing helpers (run with .venv-parler/bin/python: numpy, scipy, PIL).

crop   PLATE x0 y0 x1 y1 OUT [size]      square-ish crop of the plate, upscaled to `size` (default 1024) for a Codex edit
patch  PLATE EDIT OUT --zone x0 y0 x1 y1 [--crop x0 y0 x1 y1] [--thr 22] [--whole] [--grow 4] [--ell]
       aligns the Codex EDIT to the plate (integer shift search on a ring around the zone, then a colour offset),
       keeps only pixels inside the zone that really changed (or the whole zone with --whole), feathers the edge.
       Writes OUT (RGBA patch, full plate size) and OUT-check.png (plate | result, zone crop at 2x).
frame  PLATE OUT PATCH...                 plate + patches in order
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi


def load(p, mode="RGB"):
    return np.asarray(Image.open(p).convert(mode)).astype(np.float32)


def crop(plate, box, out, size=1024):
    im = Image.open(plate).convert("RGB").crop(box)
    w, h = im.size
    s = size / max(w, h)
    im.resize((round(w * s), round(h * s)), Image.LANCZOS).save(out)


def best_shift(A, B, ring, search):
    ys, xs = np.nonzero(ring)
    best = (1e9, 0, 0)
    H, W = A.shape[:2]
    for dy in range(-search, search + 1):
        for dx in range(-search, search + 1):
            yy, xx = ys + dy, xs + dx
            ok = (yy >= 0) & (yy < H) & (xx >= 0) & (xx < W)
            d = np.abs(A[ys[ok], xs[ok]] - B[yy[ok], xx[ok]]).mean()
            if d < best[0]:
                best = (d, dx, dy)
    return best


def shift(B, dx, dy):
    out = np.empty_like(B)
    H, W = B.shape[:2]
    yy = np.clip(np.arange(H) + dy, 0, H - 1)
    xx = np.clip(np.arange(W) + dx, 0, W - 1)
    return B[yy][:, xx]


def patch(plate, edit, out, zone, crop_box=None, thr=22, whole=False, grow=4, ell=False, search=14):
    A = load(plate)
    H, W = A.shape[:2]
    E = Image.open(edit).convert("RGB")
    if crop_box:
        cx0, cy0, cx1, cy1 = crop_box
        E = E.resize((cx1 - cx0, cy1 - cy0), Image.LANCZOS)
        B = A.copy()
        B[cy0:cy1, cx0:cx1] = np.asarray(E).astype(np.float32)
    else:
        if E.size != (W, H):
            E = E.resize((W, H), Image.LANCZOS)
        B = np.asarray(E).astype(np.float32)
    x0, y0, x1, y1 = zone
    z = np.zeros((H, W), bool)
    if ell:
        yy, xx = np.ogrid[:H, :W]
        z = (((xx - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2 + ((yy - (y0 + y1) / 2) / ((y1 - y0) / 2)) ** 2) <= 1
    else:
        z[y0:y1, x0:x1] = True
    # ring for alignment: around the zone, inside the crop (if any)
    big = ndi.binary_dilation(z, iterations=40)
    ring = big & ~ndi.binary_dilation(z, iterations=6)
    if crop_box:
        inner = np.zeros_like(z)
        inner[cy0 + 3:cy1 - 3, cx0 + 3:cx1 - 3] = True
        ring &= inner
    ring[::2] = False  # thin it for speed
    d, dx, dy = best_shift(A, B, ring, search)
    if crop_box:
        # shift only the crop content
        C = B[cy0:cy1, cx0:cx1]
        C = shift(C, dx, dy)
        B = A.copy()
        B[cy0:cy1, cx0:cx1] = C
    else:
        B = shift(B, dx, dy)
    ring2 = ring.copy()
    off = (A[ring2] - B[ring2]).mean(0)
    B = np.clip(B + off, 0, 255)
    if whole:
        m = z.astype(np.float32)
        m = ndi.gaussian_filter(m, 3)
        m = np.minimum(m * 1.0, 1) * z + m * (~z) * 0  # stay inside zone
        m = ndi.gaussian_filter(z.astype(np.float32), 2.5)
    else:
        diff = np.abs(A - B).max(2) > thr
        diff &= z
        diff = ndi.binary_opening(diff, iterations=1)
        diff = ndi.binary_closing(diff, iterations=3)
        diff = ndi.binary_fill_holes(diff)
        diff = ndi.binary_dilation(diff, iterations=grow)
        diff &= ndi.binary_dilation(z, iterations=2)
        m = ndi.gaussian_filter(diff.astype(np.float32), 2.0)
        m *= ndi.gaussian_filter(z.astype(np.float32), 1.5) > 0.02
    rgba = np.dstack([B, np.clip(m * 255, 0, 255)]).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(out)
    # check picture
    R = A * (1 - m[..., None]) + B * m[..., None]
    pad = 30
    bx = (max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad))
    a = Image.fromarray(A.astype(np.uint8)).crop(bx)
    r = Image.fromarray(R.astype(np.uint8)).crop(bx)
    sc = 2 if (bx[2] - bx[0]) < 400 else 1
    a, r = a.resize((a.width * sc, a.height * sc)), r.resize((r.width * sc, r.height * sc))
    c = Image.new("RGB", (a.width * 2 + 6, a.height), "red")
    c.paste(a, (0, 0)); c.paste(r, (a.width + 6, 0))
    c.save(out.replace(".png", "-check.png"))
    print(f"{out}: shift ({dx},{dy}) ring err {d:.1f} colour off {np.round(off,1).tolist()} masked px {int((m>0.5).sum())}")


def frame(plate, out, patches):
    A = load(plate)
    for p in patches:
        P = load(p, "RGBA")
        m = P[..., 3:4] / 255
        A = A * (1 - m) + P[..., :3] * m
    Image.fromarray(np.clip(A + 0.5, 0, 255).astype(np.uint8)).save(out)


if __name__ == "__main__":
    cmd, a = sys.argv[1], sys.argv[2:]
    if cmd == "crop":
        crop(a[0], tuple(int(v) for v in a[1:5]), a[5], int(a[6]) if len(a) > 6 else 1024)
    elif cmd == "patch":
        import argparse
        ap = argparse.ArgumentParser()
        ap.add_argument("plate"); ap.add_argument("edit"); ap.add_argument("out")
        ap.add_argument("--zone", nargs=4, type=int, required=True)
        ap.add_argument("--crop", nargs=4, type=int)
        ap.add_argument("--thr", type=float, default=22)
        ap.add_argument("--grow", type=int, default=4)
        ap.add_argument("--whole", action="store_true")
        ap.add_argument("--ell", action="store_true")
        o = ap.parse_args(a)
        patch(o.plate, o.edit, o.out, o.zone, o.crop, o.thr, o.whole, o.grow, o.ell)
    elif cmd == "frame":
        frame(a[0], a[1], a[2:])
