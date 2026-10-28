"""Hook v11.2 drawings, normalised: every panel uniformly scaled to 2160 px tall (the 2057 px D0/D1/D3 are 5% up,
then centre-cropped to 1440 wide; taller panels keep their top 2160 rows), the 7 px grid-crop border line replaced by
the 9th row/column, the phone's triple-lens bump in MD blurred and darkened (no brand look), and the P panels given a
plain extension on the right (their last columns stretched and softened) so the phone can sit clear of
Instagram's right-side icons and caption without cutting his face.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ART = Path(__file__).resolve().parents[2] / "media/art/hook11"
PW, PH = 1440, 2160
PAD = {"P1": (160, 0), "P2": (160, 0), "P3": (160, 0)}  # (right, bottom) extension, panel px
LENS = {"MD": (865, 1020, 975, 1125)}  # the camera bump on the phone back (box in the drawing's px)


def raw(name):
    p = ART / f"{name}-hd.png"
    if p.exists():
        im = Image.open(p).convert("RGB")
    else:  # the art agent's -hd copy not there yet: the same step it uses (1440 wide, Lanczos)
        im = Image.open(ART / f"{name}.png").convert("RGB")
        im = im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS)
    if name in LENS:
        a = np.asarray(im).astype(np.float32)
        x0, y0, x1, y1 = LENS[name]
        sub = Image.fromarray(a[y0 - 30:y1 + 30, x0 - 30:x1 + 30].astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))
        sub = np.asarray(sub).astype(np.float32) * 0.75
        yy, xx = np.mgrid[y0 - 30:y1 + 30, x0 - 30:x1 + 30]
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + 8, (y1 - y0) / 2 + 8
        d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
        m = np.clip((1.25 - d) / 0.35, 0, 1)[..., None]
        a[y0 - 30:y1 + 30, x0 - 30:x1 + 30] = a[y0 - 30:y1 + 30, x0 - 30:x1 + 30] * (1 - m) + sub * m
        im = Image.fromarray(a.round().astype(np.uint8))
    return im


def load(name):
    im = raw(name)
    w, h = im.size
    if h < PH:
        nw = round(w * PH / h)
        im = im.resize((nw, PH), Image.LANCZOS)
        l = (nw - PW) // 2
        im = im.crop((l, 0, l + PW, PH))
    a = np.asarray(im).astype(np.float32)[:PH, :PW].copy()
    E = 8
    a[:E] = a[E]; a[-E:] = a[-E - 1]; a[:, :E] = a[:, E:E + 1]; a[:, -E:] = a[:, -E - 1:-E]
    if name in PAD:
        pr, pb = PAD[name]
        s = Image.fromarray(a[:, -32:-8].round().astype(np.uint8)).resize((32 + pr, a.shape[0]), Image.BICUBIC)
        a = np.concatenate([a[:, :-32], np.asarray(s.filter(ImageFilter.GaussianBlur(3))).astype(np.float32)], 1)
        if pb:
            s = Image.fromarray(a[-32:-8].round().astype(np.uint8)).resize((a.shape[1], 32 + pb), Image.BICUBIC)
            a = np.concatenate([a[:-32], np.asarray(s.filter(ImageFilter.GaussianBlur(4))).astype(np.float32)], 0)
    return a
