#!/usr/bin/env python3
"""Scene 2 shot 05 head fix (Sourabh 2026-12-02, FULL-v1: 'the head and hair are not aligned').
The S2-05a plate's hair piled up high and loose off the skull, the picture-left eyebrow was drawn ON TOP of the fringe
and the temple hairline had thin scratchy strokes on the skin. art/s2/head/S2-05a-hair.png is an in-place edit of the
plate that changes only the hair (registered: 0,0 shift on the window, desk and shirt). This pastes that new head
(hair + forehead + brows) over EVERY drawing of shot 05 with one fixed matte, so the head stays locked across all 16
drawings; each drawing keeps its own eyes, mouth, hand, tin and lid.
Originals are kept in s2anim/fix3/orig/ (run once; re-running starts from orig/).
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s2anim/fix3/head05.py"""
import shutil
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).parent
SHOT = HERE.parent / "shots/05"
ORIG = HERE / "orig"
PRJ = HERE.parents[1]
NEW = PRJ / "art/s2/head/S2-05a-hair.png"
PLATE = PRJ / "board/frames/S2-05a.png"
HEAD = (110, 360, 890, 1010)          # x0, y0, x1, y1 (board px): the whole head with hair and ears
FORE_Y = 848
EYES = [(452, 888, 50, 19), (607, 888, 52, 19)]       # eye ellipses (cx, cy, rx, ry): each drawing keeps its own eyes
LOW_Y = 915                            # below this line only hair (sides over the ears) comes from the new head


def hair(rgb):
    a = rgb.astype(int)
    lum, sat = a.mean(2), a.max(2) - a.min(2)
    return (lum < 75) & (sat < 50)


def matte(plate, new):
    h, w = plate.shape[:2]
    m = np.zeros((h, w), bool)
    x0, y0, x1, y1 = HEAD
    hm = hair(plate) | hair(new)
    sub = np.zeros_like(m)
    sub[y0:y1, x0:x1] = True
    m = ndimage.binary_dilation(hm & sub, iterations=5)
    # forehead + brows: the skin between the hair and the eyes, inside the face outline
    face = np.zeros_like(m)
    face[y0:LOW_Y + 4, 300:760] = True  # forehead, brows and the skin round the eyes
    m |= face
    m[FORE_Y + 90:, :] = False         # nothing below the eyes (hand, paratha, chin)
    m &= sub
    m = ndimage.gaussian_filter(m.astype(np.float32), 2.5)
    yy0 = np.arange(h, dtype=np.float32)[:, None]
    ramp = np.clip((LOW_Y + 4 - yy0) / 24.0, 0, 1)        # the face below the eyes fades back to the drawing over 24 px
    hairm = ndimage.gaussian_filter((ndimage.binary_dilation(hm & sub, iterations=5)).astype(np.float32), 2.5)
    m = np.maximum(np.minimum(m, np.maximum(ramp, 0)), np.where(yy0 > LOW_Y - 20, hairm, 0) * (yy0 < FORE_Y + 90))
    yy, xx = np.mgrid[0:h, 0:w]
    for cx, cy, rx, ry in EYES:
        r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
        m *= np.clip((r - 0.92) / 0.16, 0, 1).astype(np.float32)   # soft edge from 0.92 to 1.08 of the ellipse
    return m


def match_skin(plate, new):
    """the redraw's skin came out a little lighter (+8 to 11 on the cheeks): scale its warm skin pixels to the plate's
    tone, measured on the cheeks and chin (areas the edit did not touch), so no tone step shows at the matte edge."""
    areas = [(410, 915, 470, 945), (600, 915, 680, 945), (520, 960, 600, 980)]
    pa = np.concatenate([plate[y0:y1, x0:x1].reshape(-1, 3) for x0, y0, x1, y1 in areas]).astype(np.float32)
    na = np.concatenate([new[y0:y1, x0:x1].reshape(-1, 3) for x0, y0, x1, y1 in areas]).astype(np.float32)
    k = pa.mean(0) / na.mean(0)
    n = new.astype(np.float32)
    skin = (n[..., 0] > 110) & (n[..., 0] - n[..., 2] > 50)
    skin = ndimage.gaussian_filter(skin.astype(np.float32), 1.5)[..., None]
    return (n * (1 - skin) + n * k * skin).clip(0, 255).astype(np.uint8)


def main():
    ORIG.mkdir(exist_ok=True)
    plate = np.asarray(Image.open(PLATE).convert("RGB"))
    new = np.asarray(Image.open(NEW).convert("RGB").resize((plate.shape[1], plate.shape[0]), Image.LANCZOS))
    new = match_skin(plate, new)
    m = matte(plate, new)[..., None]
    Image.fromarray((m[..., 0] * 255).astype("uint8")).save(HERE / "matte05.png")
    for f in sorted(SHOT.glob("05-*.png")):
        o = ORIG / f.name
        if not o.exists():
            shutil.copy2(f, o)
        d = np.asarray(Image.open(o).convert("RGB")).astype(np.float32)
        out = d * (1 - m) + new.astype(np.float32) * m
        Image.fromarray(out.round().clip(0, 255).astype("uint8")).save(f)
        print(f.name)


if __name__ == "__main__":
    main()
