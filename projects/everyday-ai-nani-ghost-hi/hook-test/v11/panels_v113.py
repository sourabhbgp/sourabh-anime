"""Hook v11.3 drawings, normalised: every panel uniformly scaled to 2160 px tall, then centre-cropped to at most
1440 wide (the 9:16 Y panels come out 1215 wide, exactly the frame at zoom 1); the 7 px grid-crop border line
replaced by the 9th row/column. (v11.2's loader kept the top 2160 rows of taller panels; see panels_v112.py.)
"""
from pathlib import Path

import numpy as np
from PIL import Image

ART = Path(__file__).resolve().parents[2] / "media/art/hook11"
PW, PH = 1440, 2160


def load(name):
    p = ART / f"{name}-hd.png"
    im = Image.open(p if p.exists() else ART / f"{name}.png").convert("RGB")
    a0 = np.asarray(im).astype(np.float32).copy()
    E = 8  # the border line, cleaned before scaling
    a0[:E] = a0[E]; a0[-E:] = a0[-E - 1]; a0[:, :E] = a0[:, E:E + 1]; a0[:, -E:] = a0[:, -E - 1:-E]
    im = Image.fromarray(a0.round().astype(np.uint8))
    w, h = im.size
    nw = round(w * PH / h)
    im = im.resize((nw, PH), Image.LANCZOS)
    if nw > PW:
        l = (nw - PW) // 2
        im = im.crop((l, 0, l + PW, PH))
    return np.asarray(im).astype(np.float32)
