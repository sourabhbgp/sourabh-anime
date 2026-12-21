"""Gold iris -> the lead's brown LEFT iris, by value-matched lookup from the master's own two eyes."""
import numpy as np, cv2
from comp import load
SKIN = np.array([250, 175, 120], np.float32)
def iris_sel(img, box):
    x0, y0, x1, y1 = box
    c = img[y0:y1, x0:x1].astype(np.float32)
    hsv = cv2.cvtColor(np.clip(c, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    sel = (hsv[..., 1] > 120) & (hsv[..., 2] >= 50) & (np.sqrt(((c - SKIN) ** 2).sum(-1)) > 35)
    return c, hsv, sel
_M = load('M0.png')
_cg, _hg, _sg = iris_sel(_M, (483, 704, 498, 719))
_cb, _hb, _sb = iris_sel(_M, (532, 704, 548, 719))
GV = np.sort(_hg[_sg][:, 2]); BB = _cb[_sb][np.argsort(_hb[_sb][:, 2])]
def to_brown(img, box):
    out = img.copy(); x0, y0, x1, y1 = box
    c, hsv, sel = iris_sel(img, box)
    n, lab, st, _ = cv2.connectedComponentsWithStats(sel.astype(np.uint8), 8)
    if n > 1:
        big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); sel = lab == big
    v = hsv[..., 2][sel]
    p = np.searchsorted(GV, v) / len(GV)
    idx = np.clip((p * (len(BB) - 1)).astype(int), 0, len(BB) - 1)
    lo = np.clip(idx - 3, 0, len(BB) - 1); hi = np.clip(idx + 3, 0, len(BB) - 1)
    col = (BB[lo] + BB[idx] + BB[hi]) / 3
    c2 = c.copy(); c2[sel] = col
    out[y0:y1, x0:x1] = c2
    return out
