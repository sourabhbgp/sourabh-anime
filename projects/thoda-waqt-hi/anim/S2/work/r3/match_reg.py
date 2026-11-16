"""Register S2-10 (box in plate %) onto Scene 1's last frame by masks: dark hair+tee silhouette (ROI) and the mustard
collar. Prints the best box and the per-feature offsets."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
S1 = Image.open(sys.argv[1]).convert('RGB')
P = Image.open('../../../board/frames/S2-10.png').convert('RGB')
pw, ph = P.size; bw = ph * 9 / 16; ox = (pw - bw) / 2
w, h = 270, 480
def masks(im):
    a = np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = 0.3 * r + 0.59 * g + 0.11 * b
    dark = (lum < 0.16)
    roi = np.zeros_like(dark); roi[int(h * .04):int(h * .55), int(w * .18):int(w * .9)] = True
    collar = (r > 0.45) & (r > g * 1.15) & (g > b * 1.6) & (b < 0.35)
    return nd.binary_opening(dark & roi, iterations=1), nd.binary_opening(collar, iterations=1)
D1, C1 = masks(S1)
def render(x, y, bwid):
    return P.resize((w, h), Image.BILINEAR, box=(ox + bw * x / 100, ph * y / 100, ox + bw * (x + bwid) / 100, ph * (y + bwid) / 100))
def iou(a, b): return (a & b).sum() / max((a | b).sum(), 1)
def score(x, y, bwid):
    D2, C2 = masks(render(x, y, bwid))
    return iou(D1, D2) + 1.5 * iou(C1, C2), iou(D1, D2), iou(C1, C2)
best = None
x0, y0, w0 = map(float, sys.argv[2:5]) if len(sys.argv) > 4 else (7, 7, 83.3)
for it, (sr, st) in enumerate([(0.08, 0.02), (0.02, 0.005)]):
    cx, cy, cw = (x0, y0, w0) if best is None else best[1:]
    for bwid in np.arange(cw * (1 - sr), cw * (1 + sr) + 1e-9, cw * st):
        for x in np.arange(cx - 4 + (0 if it == 0 else 3.4), cx + 4.01 - (0 if it == 0 else 3.4), 0.5 if it == 0 else 0.1):
            for y in np.arange(cy - 4 + (0 if it == 0 else 3.4), cy + 4.01 - (0 if it == 0 else 3.4), 0.5 if it == 0 else 0.1):
                if x < 0 or y < 0 or x + bwid > 100 or y + bwid > 100: continue
                s = score(x, y, bwid)
                if best is None or s[0] > best[0]: best = (s[0], x, y, bwid)
    print('pass', it, best, score(*best[1:]))
print('BOX', [round(v, 2) for v in best[1:]], 'zoom', round(100 / best[3], 4))
