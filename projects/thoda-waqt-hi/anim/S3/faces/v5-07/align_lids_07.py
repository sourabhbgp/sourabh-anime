"""v5 copy for the NEW S3-07a/b/c (v5-07/). Align the Codex lid edits (raw/<plate>-<who>-<state>.png) to their face crop and cut feathered eye patches.

For each face in boxes.json ([x, y, size] in plate px):
  1. fit scale + shift of each edit to the face crop on the pixels that should not change (median error, so the
     changed lids do not pull the fit);
  2. find the two eyes from where the CLOSED edit differs from the crop (the two biggest changed blobs in the eye
     band), pad them, and make ONE feathered ellipse mask per face (the same for half and closed);
  3. write <plate>-<who>-<state>.png = RGBA patch at face-crop size (alpha = the eye mask), fits.json, and
     work/look-<plate>-<who>.png (open | half | closed at 3x, plus the changed-outside-mask map).
Scene 3 copy of anim/blinks/S2/align_s2.py; adds a tone match (mean colour on a ring just outside the mask).
Run with .venv-parler (numpy, scipy, PIL):  python align_lids.py
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
FACES = HERE.parent
BOXES = {f"S3-07{c}|him": [180, 680, 200] for c in "abc"}   # the NEW S3-07 (2026-11-17 redraw): one head, eyes only change
EYES = json.loads((HERE / "eyes.json").read_text()) if (HERE / "eyes.json").exists() else {}   # manual override
WORK = FACES / "work"
WORK.mkdir(exist_ok=True)


def gray(a):
    return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11


def fit(face, raw):
    """Best (err, scale, dx, dy) of raw over face (both float RGB); dx, dy in face px of raw's top-left offset."""
    s = face.shape[0]
    gf = gray(face)
    rng = np.random.default_rng(0)
    ys = rng.integers(int(.04 * s), int(.96 * s), 5000)
    xs = rng.integers(int(.04 * s), int(.96 * s), 5000)
    best = None
    for sc in np.arange(0.97, 1.0301, 0.005):
        w = s * sc
        r = gray(np.asarray(raw.resize((round(w), round(w)), Image.BICUBIC), np.float32))
        for dx in np.arange(-8, 8.01, 1.0):
            for dy in np.arange(-8, 8.01, 1.0):
                ox, oy = (s - w) / 2 + dx, (s - w) / 2 + dy
                rx, ry = np.round(xs - ox).astype(int), np.round(ys - oy).astype(int)
                ok = (rx >= 0) & (ry >= 0) & (rx < r.shape[1]) & (ry < r.shape[0])
                e = np.median(np.abs(r[ry[ok], rx[ok]] - gf[ys[ok], xs[ok]]))
                if best is None or e < best[0]:
                    best = (float(e), float(sc), float(dx), float(dy))
    return best


def place(raw, s, sc, dx, dy, up=4):
    """raw resized by sc and placed on an s x s canvas (sub-pixel via a 4x canvas)."""
    w = s * sc * up
    big = Image.new("RGB", (s * up, s * up))
    big.paste(raw.resize((round(w), round(w)), Image.LANCZOS),
              (round((s * up - w) / 2 + dx * up), round((s * up - w) / 2 + dy * up)))
    return np.asarray(big.resize((s, s), Image.LANCZOS), np.float32)


def eye_boxes(face, closed, key):
    if key in EYES:
        return EYES[key]
    s = face.shape[0]
    d = nd.gaussian_filter(np.abs(gray(closed) - gray(face)), 1.5)
    band = np.zeros_like(d, bool)
    band[int(.12 * s):int(.80 * s), int(.03 * s):int(.97 * s)] = True
    lab, n = nd.label((d > 22) & band)
    sizes = nd.sum(np.ones_like(d), lab, range(1, n + 1))
    idx = np.argsort(sizes)[::-1][:2] + 1
    out = []
    for i in idx:
        yy, xx = np.where(lab == i)
        out.append([int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())])
    return sorted(out)


def ellipse_mask(s, boxes, pad=0.35, feather=0.012):
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    m = np.zeros((s, s), np.float32)
    for x0, y0, x1, y1 in boxes:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        rx, ry = (x1 - x0) / 2 * (1 + pad) + 2, (y1 - y0) / 2 * (1 + pad * 1.6) + 2
        m = np.maximum(m, (((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1).astype(np.float32))
    return np.clip(nd.gaussian_filter(m, max(1.0, feather * s)), 0, 1)


def main():
    fits, eyes = {}, {}
    for key, (x, y, s) in BOXES.items():
        n, who = key.split("|")
        face = np.asarray(Image.open(HERE / "crops" / f"{n}-{who}-face.png").convert("RGB"), np.float32)
        al = {}
        for st in ("half", "closed"):
            raw = Image.open(HERE / "raw" / (f"S3-07a-{who}-closed.png" if (st == "closed" and n != "S3-07c") else f"{n}-{who}-{st}.png")).convert("RGB")   # one closed drawing for a, b; 07c (v10, a new pose) has its own
            e, sc, dx, dy = fit(face, raw)
            al[st] = place(raw, s, sc, dx, dy)
            fits[f"{n}-{who}-{st}"] = dict(err=round(e, 2), scale=round(sc, 3), shift_crop_px=[dx, dy])
            print(key, st, fits[f"{n}-{who}-{st}"], flush=True)
        boxes = eye_boxes(face, al["closed"], key)
        eyes[key] = boxes
        m = ellipse_mask(s, boxes)
        ring = (nd.gaussian_filter((m > 0.02).astype(np.float32), 3) > 0.02) & (m < 0.02)
        for st in al:   # tone match: the edit's colour on the ring = the plate's
            al[st] = al[st] + (face[ring].mean(0) - al[st][ring].mean(0))
        tiles = [face]
        for st in ("half", "closed"):
            rgba = np.dstack([al[st], m * 255]).clip(0, 255).astype(np.uint8)
            Image.fromarray(rgba, "RGBA").save(FACES / "lids" / f"{n}-{who}-{st}.png")
            tiles.append(face * (1 - m[..., None]) + al[st] * m[..., None])
        # drift outside the mask (what the edit changed that we do NOT paste): for the record
        out = np.abs(gray(al["closed"]) - gray(face)) * (1 - m)
        fits[f"{n}-{who}-outside_mask_p95"] = round(float(np.percentile(out, 95)), 1)
        k = 3 if s <= 300 else 1
        sheet = np.concatenate([np.asarray(Image.fromarray(t.clip(0, 255).astype(np.uint8)).resize((s * k, s * k), Image.LANCZOS))
                                for t in tiles], 1)
        Image.fromarray(sheet).save(WORK / f"look-{n}-{who}.png")
    (HERE / "fits-07.json").write_text(json.dumps(dict(fits=fits, eyes=eyes), indent=1))


if __name__ == "__main__":
    main()
