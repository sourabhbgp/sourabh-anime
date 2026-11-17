"""Cut the passing-scooter refs (board/frames/S0-scooter-{day,dusk}.png) to alpha sprites.
Flat cream background keyed out: everything connected to the border, plus enclosed see-through gaps
(spoke gaps, leg/arm gaps, grab-rail hole). Edge band unmixed from the background colour (no fringe)."""
import sys, json
from PIL import Image
import numpy as np
from scipy import ndimage as ndi

HERE = 'anim/S3/sprites'
SMALL_GAPS = [(413, 489, 424, 503), (1194, 735, 1204, 754)]   # x0,y0,x1,y1: grab-rail hole, fork/rim gap

def cut(name):
    rgb = np.asarray(Image.open(f'board/frames/S0-scooter-{name}.png').convert('RGB')).astype(float)
    bg = np.median(np.concatenate([rgb[:20, :300].reshape(-1, 3), rgb[-20:, -300:].reshape(-1, 3)]), 0)
    d = np.abs(rgb - bg).max(2)
    low = d < 14
    lab, nl = ndi.label(low)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    sizes = ndi.sum(low, lab, range(1, nl + 1))
    sl = ndi.find_objects(lab)
    keep_bg = np.zeros(nl + 1, bool)
    for i in range(1, nl + 1):
        if i in border or sizes[i - 1] >= 200:
            keep_bg[i] = True
            continue
        s = sl[i - 1]
        cx, cy = (s[1].start + s[1].stop) / 2, (s[0].start + s[0].stop) / 2
        if any(x0 <= cx <= x1 and y0 <= cy <= y1 for x0, y0, x1, y1 in SMALL_GAPS):
            keep_bg[i] = True
    bgmask = keep_bg[lab]
    # remove isolated specks left in the background
    fg = ~bgmask
    flab, fn = ndi.label(fg)
    fs = ndi.sum(fg, flab, range(1, fn + 1))
    big = np.zeros(fn + 1, bool); big[1:] = fs >= 50
    fg = big[flab]
    bgmask = ~fg
    band = ndi.binary_dilation(bgmask, iterations=3) & fg
    alpha = np.where(fg, 1.0, 0.0)
    ramp = np.clip((d - 6) / (70 - 6), 0, 1)
    alpha[band] = ramp[band]
    a3 = alpha[..., None]
    col = np.where(a3 > 0.02, (rgb - (1 - a3) * bg) / np.maximum(a3, 0.02), 0)
    col = np.clip(col, 0, 255)
    out = np.dstack([col, alpha * 255]).round().astype(np.uint8)
    return out, bg

if __name__ == '__main__':
    for n in ['day', 'dusk']:
        out, bg = cut(n)
        Image.fromarray(out, 'RGBA').save(f'{HERE}/scooter-{n}.png')
        print(n, 'bg', bg, 'opaque px', int((out[..., 3] == 255).sum()))
