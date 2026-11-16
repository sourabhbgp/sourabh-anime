"""The one-outside-view layer for the step-2 pictures (v9), and Mom's mouths on the graded S2-11b.
- step2 in-betweens of the head lift (S2-11bc-head-1..3, made on S2-11b): graded like S2-11 (build_window.py).
- step2 lean in-betweens (S2-16ab-lean-1/2, S2-16bc-lean-1/2: the room above blends 16a/16b): S2-14a's view through
  their bars, as S2-16a/b/c.
- the hand in-betweens (S2-14ab-hand-*, S2-14bc-touch-*) are made on S2-14a/b, whose view IS the reference: unchanged.
- S2-11b-m1..m3: plates/win/S2-11b.png with step2/lipsync/mouth1..3.png pasted at box (650, 560) (state 0 = the plate).
Run after build_window.py (imports it: its outputs are rebuilt the same)."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import build_window as BW
from common import OUTDIR

S2 = OUTDIR.parents[1]
INB = S2 / "step2" / "inbetween" / "frames"


def loadp(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


H, W = BW.H, BW.W
for k in (1, 2, 3):
    n = f"S2-11bc-head-{k}"
    a = loadp(INB / f"{n}.png")
    w = BW.view_weight(a, n, BW.WIN11)
    BW.save(n, a * (1 - w[..., None]) + BW.grade_with(a, BW.class_stats(a, w), BW.REF_ST) * w[..., None])
for n in ("S2-16ab-lean-1", "S2-16ab-lean-2", "S2-16bc-lean-1", "S2-16bc-lean-2"):
    a = loadp(INB / f"{n}.png")
    w = BW.view_weight(a, n, BW.WIN16, BW.CURTAIN16)
    x14, y14 = 41.4 + 0.945 * BW.XX, -15.0 + 0.940 * BW.YY
    src = np.stack([nd.map_coordinates(BW.REF[..., c], [y14, x14], order=1, mode="nearest") for c in range(3)], -1)
    ok = nd.map_coordinates(BW.ref_w, [y14, x14], order=1, mode="constant", cval=0) * (y14 >= 0)
    own = BW.grade_with(a, BW.class_stats(a, w), BW.REF_ST)
    fill = src * ok[..., None] + own * (1 - ok[..., None])
    BW.save(n, a * (1 - w[..., None]) + fill * w[..., None])
base = Image.open(OUTDIR / "S2-11b.png").convert("RGB")
for k in (1, 2, 3):
    m = Image.open(S2 / "step2" / "lipsync" / f"mouth{k}.png").convert("RGBA")
    im = base.copy()
    im.paste(m, (650, 560), m)
    im.save(OUTDIR / f"S2-11b-m{k}.png")
print("step2 window plates done")
