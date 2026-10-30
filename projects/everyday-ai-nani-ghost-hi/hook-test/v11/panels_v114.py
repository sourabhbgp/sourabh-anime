"""Hook v11.4 drawings (as panels_v113.py, plus: Y1's tear-like drip painted out with the cheek's own skin; the SH set
given a 220 px plain extension on the right, its last clean wall/bed columns stretched, so SH2's claw can be framed
left of Instagram's icon column). v11.3 notes: normalised: every panel uniformly scaled to 2160 px tall, then centre-cropped to at most
1440 wide (the 9:16 Y panels come out 1215 wide, exactly the frame at zoom 1); the 7 px grid-crop border line
replaced by the 9th row/column. (v11.2's loader kept the top 2160 rows of taller panels; see panels_v112.py.)
"""
from pathlib import Path

import numpy as np
from PIL import Image

ART = Path(__file__).resolve().parents[2] / "media/art/hook11"
PW, PH = 1440, 2160


PAD_R = {"SH1": 220, "SH2": 220, "SH3": 220, "SH4": 220}
# QA v11.3 #3: the thin drip from the inner corner of Y1's picture-right eye down the nose (raw px); filled with the
# skin 30 px to its right (plain cheek), feathered
FIX = {"Y1": [((768, 1262, 800, 1306), (30, 0))]}


def load(name):
    p = ART / f"{name}-hd.png"
    im = Image.open(p if p.exists() else ART / f"{name}.png").convert("RGB")
    a0 = np.asarray(im).astype(np.float32).copy()
    for (x0, y0, x1, y1), (dx, dy) in FIX.get(name, []):
        src = a0[y0 + dy:y1 + dy, x0 + dx:x1 + dx].copy()
        yy, xx = np.mgrid[y0:y1, x0:x1]
        m = np.minimum(np.minimum(xx - x0, x1 - 1 - xx), np.minimum(yy - y0, y1 - 1 - yy)) / 5.0
        m = np.clip(m, 0, 1)[..., None]
        a0[y0:y1, x0:x1] = a0[y0:y1, x0:x1] * (1 - m) + src * m
    E = 8  # the border line, cleaned before scaling
    a0[:E] = a0[E]; a0[-E:] = a0[-E - 1]; a0[:, :E] = a0[:, E:E + 1]; a0[:, -E:] = a0[:, -E - 1:-E]
    im = Image.fromarray(a0.round().astype(np.uint8))
    w, h = im.size
    nw = round(w * PH / h)
    im = im.resize((nw, PH), Image.LANCZOS)
    if nw > PW:
        l = (nw - PW) // 2
        im = im.crop((l, 0, l + PW, PH))
    a = np.asarray(im).astype(np.float32)
    pr = PAD_R.get(name, 0)
    if pr:  # the last clean columns (the claw ends about 20 px before the edge) stretched, softened
        from scipy.ndimage import gaussian_filter
        col = a[:, -12:-8].mean(1)                       # (rows, 3): the edge's colour per row
        col = gaussian_filter(col, (10, 0))              # smoothed along the wall (no row streaks)
        k = np.linspace(0, 1, pr)[None, :, None]
        s = np.repeat(col[:, None, :], pr, 1) * (1 - 0.55 * k ** 1.3)  # the light falls off along the wall
        b = np.clip(k * 4, 0, 1)                         # the first columns blend from the drawn edge
        s = s * b + a[:, -9:-8] * (1 - b)
        a = np.concatenate([a[:, :-8], s], 1)
    return a
