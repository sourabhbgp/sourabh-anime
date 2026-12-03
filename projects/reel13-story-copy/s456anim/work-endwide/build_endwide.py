"""ENDWIDE: outpainted wide (Codex endwide-d, staged from guide2) with the original HD close of shot 61
(hd/61/d-closed-h-end-hd.png) pasted back pixel-identical in the centre, feathered edge.
Registration of close61.png in endwide-d.png (reg.py, NCC 0.83): scale 0.5995, x 102, y 239 (940-wide close)."""
import json, numpy as np
from PIL import Image, ImageFilter
S, X0, Y0 = 0.5995, 102, 239
CLOSE = Image.open('../hd/61/d-closed-h-end-hd.png').convert('RGB')          # 1440 x 2561
F = CLOSE.width / (940 * S)                                                  # wide upscale so the close lands 1:1
W = Image.open('endwide-d.png').convert('RGB')        # plain Lanczos: the soft close matches it; realesrgan invented crackle
WW, WH = round(940 * F), round(1672 * F)
W = W.resize((WW, WH), Image.LANCZOS)
A = np.asarray(W, np.float32).copy()
X, Y = round(X0 * F), round(Y0 * F)
cw, ch = CLOSE.size
# 1) remove the outpaint's second fan cup above the close's top edge: ceiling from 70 px (940 scale) to the left
def patch(x0, y0, x1, y1, dx, feather):
    x0, y0, x1, y1, dx = [round(v * F) for v in (x0, y0, x1, y1, dx)]
    src = A[y0:y1, x0 + dx:x1 + dx].copy()
    h, w = y1 - y0, x1 - x0
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)).astype(np.float32)
    m = np.clip(d / (feather * F), 0, 1)
    # bottom side runs into the close's top edge: keep it full strength there
    m[yy >= h - feather * F] = np.clip(np.minimum(xx, w - 1 - xx) / (feather * F), 0, 1)[yy >= h - feather * F]
    m = (m * m * (3 - 2 * m))[..., None]
    A[y0:y1, x0:x1] = A[y0:y1, x0:x1] * (1 - m) + src * m
patch(446, 186, 556, Y0 + 17, -120, 16)
# 1b) low-frequency tone match: the close minus the wide, blurred, carried outward with a decay
from scipy.ndimage import gaussian_filter
reg_ = A[Y:Y + ch, X:X + cw]
D = np.asarray(CLOSE, np.float32) - reg_
D = np.stack([gaussian_filter(D[..., k], 30) for k in range(3)], -1)
padL, padT, padR, padB = X, Y, WW - X - cw, WH - Y - ch
Dfull = np.pad(D, ((padT, padB), (padL, padR), (0, 0)), mode='edge')
yy, xx = np.mgrid[0:WH, 0:WW]
dist = np.hypot(np.clip(np.maximum(X - xx, xx - (X + cw - 1)), 0, None), np.clip(np.maximum(Y - yy, yy - (Y + ch - 1)), 0, None))
A += Dfull * np.exp(-dist / 160.0)[..., None]
# 2) paste the HD close, feathered only in an outer band
FEA = 36
yy, xx = np.mgrid[0:ch, 0:cw]
d = np.minimum(np.minimum(xx, cw - 1 - xx), np.minimum(yy, ch - 1 - yy)).astype(np.float32)
m = np.clip(d / FEA, 0, 1); m = (m * m * (3 - 2 * m))[..., None]
A[Y:Y + ch, X:X + cw] = A[Y:Y + ch, X:X + cw] * (1 - m) + np.asarray(CLOSE, np.float32) * m
out = Image.fromarray(np.clip(A + 0.5, 0, 255).astype(np.uint8))
out.save('ENDWIDE.png')
# identity check: inside the feather the close is untouched
inner = np.asarray(out)[Y + FEA:Y + ch - FEA, X + FEA:X + cw - FEA].astype(int)
ref = np.asarray(CLOSE)[FEA:ch - FEA, FEA:cw - FEA].astype(int)
print('size', out.size, 'rect', (X, Y, cw, ch), 'max diff inside feather', np.abs(inner - ref).max())
json.dump(dict(file='ENDWIDE.png', size=list(out.size), close_rect=dict(x=X, y=Y, w=cw, h=ch),
               identical_rect=dict(x=X + FEA, y=Y + FEA, w=cw - 2 * FEA, h=ch - 2 * FEA), feather_px=FEA,
               close_src='hd/61/d-closed-h-end-hd.png'), open('ENDWIDE.json', 'w'), indent=1)
