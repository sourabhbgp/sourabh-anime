"""Thoda Waqt S1 final shot (S1-08c4q): cut the cry-state sheet into registered lower-face patches.

sheet2.png = Codex 3x2 sheet of the face crop face.png (plate box x 200..520, y 560..880, 320 px).
Each cell is lined up with face.png on the parts that never change (hair, nose, ear, collar, shirt: everything outside
the lower-face ellipse), the skin tone is matched in a ring around the ellipse, and the lower face (mouth, lips, chin,
jaw by the mouth) is saved as state<i>.png (RGBA, face.png size, soft ellipse). check.png = plate face + every state,
check-zoom.png = the same at 3x around the mouth.
Run: python3 make_states.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
BOX = (200, 560, 320)                     # plate x, y, size of face.png
CX, CY, RX, RY = 166.0, 192.0, 47.0, 33.0  # lower-face ellipse in face.png px (mouth, lips, chin)
NAMES = ["press", "quiver_a", "quiver_b", "quiver_c", "catch", "exhale"]
SHEET = "sheet2.png"   # round 2 (stronger, phone-readable); round 1 sheet.png was too subtle at phone size


def gray(a):
    return a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11


def cells(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.int16)
    white = a.min(axis=2) > 225

    def runs(m):
        out, s = [], None
        for i, v in enumerate(list(m) + [True]):
            if not v and s is None:
                s = i
            elif v and s is not None:
                if i - s > 60:
                    out.append((s, i))
                s = None
        return out
    im = Image.open(path).convert("RGB")
    return [im.crop((x0, y0, x1, y1)) for (y0, y1) in runs(white.mean(1) > 0.9) for (x0, x1) in runs(white.mean(0) > 0.9)]


def place(cell, W, s, dx, dy):
    """cell scaled so its width is W*s, centred on a W canvas, shifted by dx, dy."""
    cw, ch = cell.size
    w, h = round(W * s), round(W * s * ch / cw)
    canvas = Image.new("RGB", (W, W))
    canvas.paste(cell.resize((w, h), Image.LANCZOS), (round((W - w) / 2 + dx), round((W - h) / 2 + dy)))
    return np.asarray(canvas, np.float32)


def main():
    face = Image.open(HERE / "face.png").convert("RGB")
    W = face.size[0]
    F = np.asarray(face, np.float32)
    yy, xx = np.mgrid[0:W, 0:W]
    d = ((xx - CX) / RX) ** 2 + ((yy - CY) / RY) ** 2
    keep = (d > 2.2) & (yy < 260) & (xx > 20) & (xx < 300) & (yy > 20)   # unchanged parts used for the fit
    g0 = gray(F)
    info = []
    states = []
    for i, cell in enumerate(cells(HERE / SHEET)):
        best = None
        for s in np.arange(0.92, 1.081, 0.01):
            for dx in range(-20, 21, 2):
                for dy in range(-20, 21, 2):
                    e = np.abs(gray(place(cell, W, s, dx, dy))[keep] - g0[keep]).mean()
                    if best is None or e < best[0]:
                        best = (e, s, dx, dy)
        _, s0, dx0, dy0 = best
        for s in np.arange(s0 - 0.01, s0 + 0.0101, 0.0025):
            for dx in range(dx0 - 2, dx0 + 3):
                for dy in range(dy0 - 2, dy0 + 3):
                    e = np.abs(gray(place(cell, W, s, dx, dy))[keep] - g0[keep]).mean()
                    if e < best[0]:
                        best = (e, s, dx, dy)
        e, s, dx, dy = best
        A = place(cell, W, s, dx, dy)
        ring = (d > 1.0) & (d < 1.9)
        A = A + (F[ring].mean(0) - A[ring].mean(0))
        alpha = np.clip((1.0 - d) / 0.45, 0, 1)
        out = HERE / f"state{i}.png"
        Image.fromarray(np.dstack([np.clip(A, 0, 255), alpha * 255]).astype(np.uint8), "RGBA").save(out)
        info.append({"state": i, "name": NAMES[i], "scale": round(float(s), 4), "shift": [int(dx), int(dy)],
                     "err": round(float(e), 2)})
        states.append(out)
        print(f"state{i} {NAMES[i]}: scale {s:.4f} shift {dx},{dy} err {e:.2f}")
    (HERE / "box.json").write_text(json.dumps({"plate": "S1-08c4q.png", "box": list(BOX),
                                               "ellipse": [CX, CY, RX, RY], "fits": info}, indent=1))
    n = len(states) + 1
    sheet = Image.new("RGB", (W * n, W))
    zoom = Image.new("RGB", (330 * n, 240))
    for k, img in enumerate([face] + [None] * len(states)):
        if img is None:
            c = face.convert("RGBA")
            c.alpha_composite(Image.open(states[k - 1]))
            img = c.convert("RGB")
        sheet.paste(img, (W * k, 0))
        zoom.paste(img.crop((110, 140, 220, 220)).resize((330, 240), Image.LANCZOS), (330 * k, 0))
    sheet.save(HERE / "check.png")
    zoom.save(HERE / "check-zoom.png")


if __name__ == "__main__":
    main()
