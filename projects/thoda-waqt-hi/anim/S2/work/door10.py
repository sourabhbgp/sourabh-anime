"""v10 door, QA-v9 #5: ONE face (S2-13b's) for all of shot 4, the leaf strips from the drawn in-betweens.
- S2-13a-f: S2-13a with S2-13b's head (face, hair) pasted in a feathered ellipse (13b is 1 px up against 13a: aligned).
- S2-13a1-f, S2-13a2-f: S2-13b (her figure, arm down, as in a1/a2) with only the door leaf strip (x >= the leaf's left
  edge - 3) taken from plates/S2-13a1-fix.png / S2-13a2-fix.png, feathered 3 px. Her body ends left of the leaf.
Out: plates/door10/*.png"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
F = HERE.parents[1] / "board" / "frames"
A = np.asarray(Image.open(F / "S2-13a.png").convert("RGB"), np.float32)
B = np.asarray(Image.open(F / "S2-13b.png").convert("RGB"), np.float32)
B = np.concatenate([B[:1], B], 0)[:1672]
H, W = A.shape[:2]


def ellipse_mask(cx, cy, rx, ry, feather):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(feather)), np.float32)[..., None] / 255


def save(a, name):
    Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(HERE / "plates" / "door10" / f"{name}.png")


m = ellipse_mask(*map(float, __import__("sys").argv[1:5]), 14) if len(__import__("sys").argv) > 4 else \
    ellipse_mask(445, 430, 175, 215, 14)
save(A * (1 - m) + B * m, "S2-13a-f")
xx = np.arange(W)[None, :, None].astype(np.float32)
for n, leaf in (("S2-13a1", 774), ("S2-13a2", 853)):
    a = np.asarray(Image.open(HERE / "plates" / f"{n}-fix.png").convert("RGB"), np.float32)
    w = np.clip((xx - (leaf - 6)) / 6, 0, 1)
    save(B * (1 - w) + a * w, f"{n}-f")
save(B, "S2-13b-a")   # 13b aligned to 13a (1 px), so the leaf strips sit on it exactly
print("ok")
