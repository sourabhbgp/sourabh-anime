"""Scene 2 R3b compositing helpers. Re-uses round v5's comp.py (align = ECC affine registered on everything outside the
change boxes; paste = feathered mask; outside the mask the base is kept byte for byte)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work-s2v5'))
import numpy as np, cv2
from comp import load, save, align, box_mask, paste, outside_diff

def px(img, b):
    h, w = img.shape[:2]
    return [int(round(b[0] * w)), int(round(b[1] * h)), int(round(b[2] * w)), int(round(b[3] * h))]

def solid(m, close=15, grow=2):
    """fill holes, close gaps, keep the largest piece"""
    m = (m > 0).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 1:
        m = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    ff = m.copy(); hh, ww = ff.shape; fm = np.zeros((hh + 2, ww + 2), np.uint8)
    cv2.floodFill(ff, fm, (0, 0), 1); m = m | (1 - ff)
    if grow:
        m = cv2.dilate(m, np.ones((grow * 2 + 1,) * 2, np.uint8))
    return m

def feather(m, f=2):
    k = f * 2 + 1
    return cv2.GaussianBlur(m.astype(np.float32), (k, k), f / 2)

def diffmask(a, b, box, thr=30):
    m = np.zeros(a.shape[:2], np.uint8)
    x0, y0, x1, y1 = px(a, box)
    d = np.abs(a - b).max(axis=2) > thr
    m[y0:y1, x0:x1] = d[y0:y1, x0:x1]
    return m

def affine_layer(img, m, scale, center, target):
    """scale image+mask about center (px) and move center to target (px)"""
    cx, cy = center; tx, ty = target
    M = np.float32([[scale, 0, tx - scale * cx], [0, scale, ty - scale * cy]])
    h, w = img.shape[:2]
    i2 = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_AREA if scale < 1 else cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    m2 = cv2.warpAffine(m.astype(np.float32), M, (w, h), flags=cv2.INTER_LINEAR)
    return i2, m2

def rgba(img, m, path):
    a = np.dstack([np.clip(img, 0, 255), np.clip(m, 0, 1) * 255]).astype(np.uint8)
    cv2.imwrite(path, cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA))
