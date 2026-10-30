"""Hook v11.4 drawings (as panels_v113.py, plus: Y1's tear-like drip painted out with the cheek's own skin; the SH set
given a 220 px extension on the right (v11.5: SH3's real wall and quilt mirrored at the edge, relit per drawing), so SH2's claw can be framed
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
QUILT_TOP = 1478  # the quilt's top edge at the SH drawings' right edge (normalised px)
# QA v11.3 #3: the thin drip from the inner corner of Y1's picture-right eye down the nose (raw px); filled with the
# skin 30 px to its right (plain cheek), feathered
FIX = {"Y1": [((768, 1262, 800, 1306), (30, 0))]}


def _base(name):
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
    return a


def load(name):
    a = _base(name)
    pr = PAD_R.get(name, 0)
    if pr:
        # QA v11.4 #2: the strip is the real wall and quilt: SH3's (the empty room) last 220 px mirrored at the edge,
        # so the wall's grain and the quilt's grid carry on, relit per row to this drawing's own edge colour (the
        # flashes' light on the wall), with a mild fall-off along the wall
        from scipy.ndimage import gaussian_filter
        ref = a if name == "SH3" else _base("SH3")
        tex = ref[:, -8 - pr:-8][:, ::-1]
        e_n = gaussian_filter(a[:, -14:-8].mean(1), (12, 0))
        e_r = gaussian_filter(ref[:, -14:-8].mean(1), (12, 0))
        ratio = np.clip(e_n / np.maximum(e_r, 1.0), 0.2, 14.0)[:, None, :]  # (a flash's white edge over SH3's dark one)
        k = np.linspace(0, 1, pr)[None, :, None]
        ext = np.clip(tex * ratio * (1 - 0.35 * k ** 1.3), 0, 255)
        # the seam: the drawing's last 24 columns cross-fade into the strip's mirrored first ones (no hard line)
        n = 24
        w = np.linspace(0, 1, n)[None, :, None]
        a = a[:, :-8].copy()
        a[:, -n:] = a[:, -n:] * (1 - w) + (tex[:, :n][:, ::-1] * ratio) * w
        a = np.concatenate([a, ext], 1)
        # the mirrored quilt makes a chevron at the mirror line: in the strip (and the seam's cross-fade) the quilt is
        # softened along x (its grid lines melt) and falls off into shadow, so it fades instead of folding
        h, w = a.shape[:2]
        x0 = w - pr - 24
        soft = gaussian_filter(a[:, x0:], (0, 22, 0))
        cx = np.clip((np.arange(w - x0)) / 40.0, 0, 1)[None, :, None]
        ry = np.clip((np.arange(h) - QUILT_TOP) / 30.0, 0, 1)[:, None, None]
        fall = 1 - 0.45 * np.clip((np.arange(w - x0)) / (pr + 24), 0, 1)[None, :, None]
        mix = cx * ry
        a[:, x0:] = a[:, x0:] * (1 - mix) + soft * fall * mix
    return a
