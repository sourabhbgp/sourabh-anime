"""Quick look: where each pose plate differs from its key (registered). Writes work/diff-<a>-<b>.png."""
import sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
HERE = Path(__file__).resolve().parent
FR = HERE.parents[3] / "board/frames"
PS = (941, 1672)
def rgb(n): return np.asarray(Image.open(FR / f"{n}.png").convert("RGB").resize(PS, Image.LANCZOS), np.float32)
pairs = [p.split(":") for p in sys.argv[1:]]
for a, b in pairs:
    A, Bm = rgb(a), rgb(b)
    d = np.abs(A - Bm).max(2)
    ys, xs = np.where(cv2.GaussianBlur(d, (0, 0), 2) > 30)
    print(a, b, "mean", round(float(d.mean()), 2), "bbox", (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None)
    vis = np.concatenate([A, Bm, np.repeat(np.clip(d * 3, 0, 255)[..., None], 3, 2)], 1)
    Image.fromarray(vis.astype(np.uint8)).resize((941 * 3 // 3, 1672 // 3)).save(HERE / f"work/diff-{a}-{b}.png")
