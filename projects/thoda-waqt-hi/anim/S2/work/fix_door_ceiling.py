"""Repair the corridor-ceiling paste patch in the door in-betweens S2-13a1/a2 (board/work, the art agent's).
They are drawn on S2-13a (match 0.995, zero offset), so the strip of ceiling above her head (rows 0 to 300) between
x 440 and the moving leaf is replaced by the clean ceiling: S2-13a's own pixels left of x 590 (her hair
there is the same drawing), S2-13b's (1 px aligned) to the right; feathered edges. Out: plates/S2-13a1-fix.png,
plates/S2-13a2-fix.png (the originals are untouched)."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
F = HERE.parents[1] / "board"
A = np.asarray(Image.open(F / "frames/S2-13a.png").convert("RGB"), np.float32)
B = np.asarray(Image.open(F / "frames/S2-13b.png").convert("RGB"), np.float32)
B = np.concatenate([B[:1], B], 0)[:1672]          # 13b: 1671 tall, 1 px up against 13a
H, W = A.shape[:2]
xx = np.arange(W)[None, :].repeat(H, 0).astype(np.float32)
w13b = np.clip((xx - 590) / 30, 0, 1)             # source: 13a left of x 590, 13b from 620 (13a's leaf starts at 658)
SRC = A * (1 - w13b[..., None]) + B * w13b[..., None]
LEAF = {"S2-13a1": 774, "S2-13a2": 853}           # left edge of the moving leaf in each in-between
for n, leaf in LEAF.items():
    a = np.asarray(Image.open(F / f"work/{n}.png").convert("RGB"), np.float32)
    m = np.zeros((H, W), np.float32)
    m[:300, 440:leaf - 4] = 1
    m = nd.gaussian_filter(m, 5)
    m[:, leaf - 2:] = 0
    out = a * (1 - m[..., None]) + SRC * m[..., None]
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(HERE / "plates" / f"{n}-fix.png")
    print(n, "done")
