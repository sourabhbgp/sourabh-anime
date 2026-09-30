"""Lip flap mouths for one talking panel, from a ChatGPT 2x2 grid of the same face.

Usage:
  python align_mouths.py crop <panel.png> <x> <y> <size> <out-dir>
      cut the square face box (panel pixels) to <out-dir>/face.png; upload face-1024.png to the
      art chat and ask for the 2x2 mouth grid (closed, slightly open, open, wide "aa").
  python align_mouths.py cut <out-dir> <grid.png> <mx> <my>
      mx, my = mouth centre in face.png pixels. Cuts the grid, lines each face up with face.png
      (scale and shift search on eyes, nose and cheeks, which do not change), matches the skin tone
      in a ring around the mouth and saves mouth0..3.png (RGBA, face.png size, soft ellipse).
Lab test and reasoning: lab/lip-flap/README.md. Mouth states per line: scripts/lipflap.py.
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image


def gray(a):
    return a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11


def grid_cells(path):
    """The four panels of a white-gutter 2x2 grid (same rule as crop_grid.py)."""
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    white = a.min(axis=2) > 225

    def runs(mask):
        out, start = [], None
        for i, m in enumerate(list(mask) + [True]):
            if not m and start is None:
                start = i
            elif m and start is not None:
                if i - start > 40:
                    out.append((start, i))
                start = None
        return out
    cols, rows = runs(white.mean(axis=0) > 0.9), runs(white.mean(axis=1) > 0.9)
    return [im.crop((x0, y0, x1, y1)) for (y0, y1) in rows for (x0, x1) in cols]


def place(img, W, s, dx, dy):
    w = round(W * s)
    canvas = Image.new("RGB", (W, W))
    canvas.paste(img.resize((w, w), Image.LANCZOS), (round((W - w) / 2 + dx), round((W - w) / 2 + dy)))
    return np.asarray(canvas, np.float32)


def cut(out, grid, mx, my):
    face = Image.open(out / "face.png").convert("RGB")
    W = face.size[0]
    F = np.asarray(face, np.float32)
    rx, ry = 0.2 * W, 0.135 * W                       # mouth ellipse
    ref = (int(mx - 0.3 * W), int(my - 0.34 * W), int(mx + 0.3 * W), int(my - 0.06 * W))
    x0, y0, x1, y1 = [max(0, min(W, v)) for v in ref]
    yy, xx = np.mgrid[0:W, 0:W]
    d = ((xx - mx) / rx) ** 2 + ((yy - my) / ry) ** 2
    cells = grid_cells(grid)
    if len(cells) != 4:
        sys.exit(f"expected a 2x2 grid, found {len(cells)} panels")
    q = 0.5                                           # coarse search on a half-size copy
    Wq = round(W * q)
    g0q = gray(np.asarray(face.resize((Wq, Wq)), np.float32))[int(y0 * q):int(y1 * q), int(x0 * q):int(x1 * q)]
    g0 = gray(F)[y0:y1, x0:x1]
    info = []
    for i, cell in enumerate(cells):
        best = None
        for s in np.arange(0.9, 1.11, 0.01):
            for dx in range(-24, 25, 2):
                for dy in range(-24, 25, 2):
                    e = np.abs(gray(place(cell, Wq, s, dx, dy))[int(y0 * q):int(y1 * q), int(x0 * q):int(x1 * q)] - g0q).mean()
                    if best is None or e < best[0]:
                        best = (e, s, dx / q, dy / q)
        _, s0, dx0, dy0 = best
        best = None
        for s in np.arange(s0 - 0.01, s0 + 0.011, 0.0025):
            for dx in range(int(dx0) - 3, int(dx0) + 4):
                for dy in range(int(dy0) - 3, int(dy0) + 4):
                    e = np.abs(gray(place(cell, W, s, dx, dy))[y0:y1, x0:x1] - g0).mean()
                    if best is None or e < best[0]:
                        best = (e, s, dx, dy)
        e, s, dx, dy = best
        A = place(cell, W, s, dx, dy)
        ring = (d > 1.0) & (d < 1.8)
        A = A + (F[ring].mean(0) - A[ring].mean(0))   # match skin tone
        alpha = np.clip((1.0 - d) / 0.35, 0, 1)       # soft edge
        Image.fromarray(np.dstack([np.clip(A, 0, 255), alpha * 255]).astype(np.uint8), "RGBA").save(out / f"mouth{i}.png")
        info.append({"mouth": i, "scale": round(float(s), 4), "shift": [int(dx), int(dy)], "err": round(float(e), 2)})
        print(f"mouth{i}: scale {s:.4f} shift {dx},{dy} err {e:.2f}")
    meta = json.loads((out / "box.json").read_text())
    meta.update({"mouth": [mx, my], "fits": info})
    (out / "box.json").write_text(json.dumps(meta, indent=1))
    sheet = Image.new("RGB", (W * 5, W))                # check sheet: original + four mouths
    sheet.paste(face, (0, 0))
    for i in range(4):
        c = face.convert("RGBA")
        c.alpha_composite(Image.open(out / f"mouth{i}.png"))
        sheet.paste(c.convert("RGB"), (W * (i + 1), 0))
    sheet.save(out / "check.png")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "crop":
        panel, x, y, size, out = sys.argv[2], *map(int, sys.argv[3:6]), Path(sys.argv[6])
        out.mkdir(parents=True, exist_ok=True)
        f = Image.open(panel).convert("RGB").crop((x, y, x + size, y + size))
        f.save(out / "face.png")
        f.resize((1024, 1024), Image.LANCZOS).save(out / "face-1024.png")
        (out / "box.json").write_text(json.dumps({"panel": Path(panel).name, "box": [x, y, size]}, indent=1))
    elif cmd == "cut":
        cut(Path(sys.argv[2]), sys.argv[3], float(sys.argv[4]), float(sys.argv[5]))
    else:
        sys.exit(__doc__)
