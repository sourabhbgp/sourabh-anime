"""Bar repair (pixel copy, no drawing): in both exterior plates the son's head was drawn IN FRONT of the right sash's lower rail.
With the glass cut away that leaves a dark stub on the rail. For every rail and mullion, columns (rows) of the bar band that differ a lot
from the bar's own median profile (hair, shirt: dark, not wood) are replaced by that median profile, feathered over 3 px.
Out: W_rep.png (S9-window 2x), H_rep.png (S9-house 2x, before the registration warp)."""
import json, os, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f'{HERE}/../..')
g = json.load(open(f'{HERE}/grid.json')); gw = g['S9-window_2x']; gh = dict(g['S9-house_2x']); gh['L'] = 622.5
def fix(im, axis, lo, hi, a, b, pad, th=55, skip=()):
    """bar between lo..hi (perpendicular coords, 2x px), running a..b along; pad px of edge included"""
    lo = int(np.floor(lo)) - pad; hi = int(np.ceil(hi)) + pad; a = int(a); b = int(b)
    band = im[lo:hi, a:b].astype(np.float32) if axis == 'h' else im[a:b, lo:hi].astype(np.float32).transpose(1, 0, 2)
    prof = np.median(band, axis=1, keepdims=True)                      # (rows across the bar, 1, 3)
    dev = np.abs(band - prof).mean(2)                                  # (across, along)
    bad = (np.percentile(dev, 75, axis=0) > th) | (dev.max(0) > th * 2.2)
    for s0, s1 in skip: bad[max(int(s0) - 6 - a, 0):max(int(s1) + 6 - a, 0)] = False      # junctions with crossing bars stay as drawn
    bad = cv2.dilate(bad.astype(np.uint8)[None], np.ones((1, 13), np.uint8))[0].astype(bool)
    for s0, s1 in skip: bad[max(int(s0) - 3 - a, 0):max(int(s1) + 3 - a, 0)] = False
    w = cv2.GaussianBlur(bad.astype(np.float32)[None], (0, 0), 1.5)[0]; w = np.maximum(w, bad)
    new = band * (1 - w[None, :, None]) + prof * w[None, :, None]
    if axis == 'h': im[lo:hi, a:b] = np.clip(new + .5, 0, 255).astype(np.uint8)
    else: im[a:b, lo:hi] = np.clip(new.transpose(1, 0, 2) + .5, 0, 255).astype(np.uint8)
    return int(bad.sum())
def run(src, G, out, pad):
    im = cv2.imread(src); n = {}
    xl, xm0, xm1, xc0, xc1, xr = (G[k] for k in ('L', 'm1a', 'm1b', 'ca', 'cb', 'R'))
    for s, (a, b) in (('L', (xl + 2, xc0 - 2)), ('R', (xc1 + 2, xr - 2))):
        sk = [(xm0, xm1)] if s == 'L' else []
        n['r1' + s] = fix(im, 'h', G['r1a_' + s], G['r1b_' + s], a, b, pad, skip=sk)
        n['r2' + s] = fix(im, 'h', G['r2a_' + s], G['r2b_' + s], a, b, pad, skip=sk)
    ytop = min(G['Ttop_L'], G['Ttop_R']) + 2; ybot = max(G['B_L'], G['B_R']) - 2
    sk = [(G['r1a_L'], G['r1b_L']), (G['r2a_L'], G['r2b_L']), (G['r1a_R'], G['r1b_R']), (G['r2a_R'], G['r2b_R']), (ytop - 40, max(G['Ttop_L'], G['Ttop_R']) + 8), (ybot - 8, ybot + 40)]
    n['m1'] = fix(im, 'v', xm0, xm1, ytop, ybot, pad, skip=sk); n['c'] = fix(im, 'v', xc0, xc1, ytop, ybot, pad, skip=sk)
    cv2.imwrite(out, im); print(os.path.basename(out), 'replaced columns per bar', n)
run(f'{P}/build/up-s78/S9-window.png', gw, f'{HERE}/W_rep.png', 4)
run(f'{P}/build/up-s78/S9-house.png', gh, f'{HERE}/H_rep.png', 2)
