"""Thoda Waqt S3-01b (his close profile at the grille): cut the Codex mouth sheet into registered mouth patches.
(Scene 3 copy of anim/S2/step2/lipsync/cut_mouths.py.)

sheet.png = Codex 2x2 sheet of the face crop face-1024.png (= face.png, key box x 650..810, y 560..720 of S2-11b,
160 px). Each cell is lined up with face.png on the parts that never change (hair, eyes, nose, door edge, blouse:
everything outside the mouth ellipse), the skin tone is matched on a ring around the ellipse, and the mouth (lips,
chin by the mouth) is saved as mouth<i>.png (RGBA, face.png size, soft ellipse). The S2 builder pastes mouth<i> at the
box (top-left 650, 560 of the key, scaled with the key) on the frames states.json names.
check.png = face + every mouth; check-zoom.png = the same at 4x around the mouth.
Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/S3/faces/lipsync/cut_mouths.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
FACES = HERE.parent
BOX = (210, 450, 240)                    # S3-01b x, y, size of the face crop (boxes.json "S3-01b|mouth")
CX, CY, RX, RY = 125.0, 146.0, 35.0, 21.0   # mouth ellipse in face px: lips, the profile edge by them
NAMES = ["closed", "slight", "aa", "o"]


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
    cw, ch = cell.size
    w, h = round(W * s), round(W * s * ch / cw)
    canvas = Image.new("RGB", (W, W))
    canvas.paste(cell.resize((w, h), Image.LANCZOS), (round((W - w) / 2 + dx), round((W - h) / 2 + dy)))
    return np.asarray(canvas, np.float32)


def main():
    face = Image.open(FACES / "crops/S3-01b-mouth-face.png").convert("RGB")
    W = face.size[0]
    F = np.asarray(face, np.float32)
    yy, xx = np.mgrid[0:W, 0:W]
    d = ((xx - CX) / RX) ** 2 + ((yy - CY) / RY) ** 2
    keep = (d > 3.0) & (xx > 12) & (xx < W - 12) & (yy > 12) & (yy < W - 12)   # face, hair, grille: never change
    g0 = gray(F)
    cs = cells(FACES / "raw/S3-01b-mouths.png")
    assert len(cs) == 4, f"expected 4 cells, got {len(cs)}"
    info, mouths = [], []
    for i, cell in enumerate(cs):
        best = None
        for s in np.arange(0.92, 1.081, 0.01):
            for dx in range(-8, 9):
                for dy in range(-8, 9):
                    e = np.abs(gray(place(cell, W, s, dx, dy))[keep] - g0[keep]).mean()
                    if best is None or e < best[0]:
                        best = (e, s, dx, dy)
        _, s0, dx0, dy0 = best
        for s in np.arange(s0 - 0.01, s0 + 0.0101, 0.0025):
            for dx in np.arange(dx0 - 1, dx0 + 1.01, 0.5):
                for dy in np.arange(dy0 - 1, dy0 + 1.01, 0.5):
                    e = np.abs(gray(place(cell, W, s, dx, dy))[keep] - g0[keep]).mean()
                    if e < best[0]:
                        best = (e, s, dx, dy)
        e, s, dx, dy = best
        A = place(cell, W, s, dx, dy)
        ring = (d > 1.0) & (d < 2.0)
        A = A + (F[ring].mean(0) - A[ring].mean(0))
        alpha = np.clip((1.0 - d) / 0.45, 0, 1)
        out = FACES / "mouths" / f"mouth{i}.png"
        Image.fromarray(np.dstack([np.clip(A, 0, 255), alpha * 255]).astype(np.uint8), "RGBA").save(out)
        info.append({"mouth": i, "name": NAMES[i], "scale": round(float(s), 4), "shift": [float(dx), float(dy)],
                     "err": round(float(e), 2)})
        mouths.append(out)
        print(f"mouth{i} {NAMES[i]}: scale {s:.4f} shift {dx},{dy} err {e:.2f}")
    (FACES / "mouths" / "box.json").write_text(json.dumps({"panel": "S3-01b.png", "box": list(BOX), "ellipse": [CX, CY, RX, RY],
                                               "fits": info}, indent=1))
    n = len(mouths) + 1
    sheet, zoom = Image.new("RGB", (W * n, W)), Image.new("RGB", (240 * n, 180))
    for k in range(n):
        img = face
        if k:
            c = face.convert("RGBA")
            c.alpha_composite(Image.open(mouths[k - 1]))
            img = c.convert("RGB")
        sheet.paste(img, (W * k, 0))
        zoom.paste(img.crop((80, 113, 160, 173)).resize((240, 180), Image.LANCZOS), (240 * k, 0))
    sheet.save(FACES / "work" / "mouth-check.png")
    zoom.save(FACES / "work" / "mouth-check-zoom.png")


if __name__ == "__main__":
    main()
