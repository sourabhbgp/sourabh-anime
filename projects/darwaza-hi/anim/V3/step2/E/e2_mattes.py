"""Polish R1 #1: her figure mattes on the locked E2 picture (output px, E1-04's end framing), so no figure ever
crossfades. Reference for a figure = a plate where that spot is empty (low frequencies matched first, coarse diff).
Writes work/e2-<plate>.png (matte) + work/e2-mattes.png (check). Run: ../../../H/py e2_mattes.py"""
import sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import seglib as S  # noqa
import elib as E  # noqa
import epatch  # noqa: F401  (E1-04 to 1.04: E2's framing)
V = S.V
BOX = V.E104_END
# plate: (empty reference, zone in output px)
JOBS = {"E1-04": ("E2-02", (640, 845, 855, 935)), "E2-01a": ("E2-02", (650, 765, 790, 935)),
        "E2-01b": ("E2-02", (650, 765, 790, 935)), "E2-02": ("E2-01a", (345, 665, 535, 1185))}


def plate(n):
    return V.render_plate(n, BOX)


if __name__ == "__main__":
    tiles = []
    for n, (ref, zone) in JOBS.items():
        P, R = plate(n), plate(ref)
        x0, y0, x1, y1 = zone
        # per-channel gain/offset of P to R on the zone (the light), then a plain diff: her figure stays whole
        a, b = P[y0:y1, x0:x1].reshape(-1, 3), R[y0:y1, x0:x1].reshape(-1, 3)
        Pm = (P - a.mean(0)) / (a.std(0) + 1e-3) * b.std(0) + b.mean(0)
        m = E.diffmask(Pm, R, zone, thr=22, coarse=1.0, close=25, grow=5, feather=2, keep_largest=1)
        E.save_mask(m, HERE / f"work/e2-{n}.png")
        x0, y0, x1, y1 = zone
        vis = E.comp(P * 0.3, P, m)[y0:y1, x0:x1]
        tiles.append(Image.fromarray(np.clip(vis, 0, 255).astype(np.uint8)).resize(((x1 - x0) * 2, (y1 - y0) * 2)))
    Wt = sum(t.size[0] for t in tiles); Ht = max(t.size[1] for t in tiles)
    sh = Image.new("RGB", (Wt, Ht)); x = 0
    for t in tiles:
        sh.paste(t, (x, 0)); x += t.size[0]
    sh.save(HERE / "work/e2-mattes.png")
