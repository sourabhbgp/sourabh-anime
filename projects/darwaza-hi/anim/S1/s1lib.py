"""Scene 1 step 2 helpers (run with ../H/py): registration of Codex edits onto their key plate, difference mattes.
All plates 941x1672 (PS)."""
import sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
FR = PROJ / "board/frames"
sys.path.insert(0, str(PROJ / "anim/H"))
import hlib  # noqa: E402

PS = (941, 1672)


def rgb(p):
    return np.asarray(Image.open(p).convert("RGB").resize(PS, Image.LANCZOS), np.float32)


def frame(name):
    return rgb(FR / f"{name}.png")


def save(a, p):
    Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(p)


def save_mask(m, p):
    Image.fromarray(np.clip(m * 255 + 0.5, 0, 255).astype(np.uint8), "L").save(p)


def mask(p):
    return np.asarray(Image.open(p).convert("L").resize(PS, Image.LANCZOS), np.float32) / 255


def register(edit, key, box):
    """edit, key: float RGB arrays; box = the changed zone (x0,y0,x1,y1), excluded from matching."""
    e = cv2.cvtColor(edit.astype(np.uint8), cv2.COLOR_RGB2BGR)
    k = cv2.cvtColor(key.astype(np.uint8), cv2.COLOR_RGB2BGR)
    out = hlib.register(e, k, box)
    return cv2.cvtColor(out, cv2.COLOR_BGR2RGB).astype(np.float32)


def diffmask(A, K, zone, thr=22, close=9, grow=5, feather=3.0, keep_largest=0, exclude=None):
    """1 where A differs from K inside zone (x0,y0,x1,y1); holes filled, grown, feathered. exclude: list of boxes."""
    d = np.abs(A - K).max(axis=2)
    d = cv2.GaussianBlur(d, (0, 0), 1.2)
    m = (d > thr).astype(np.uint8)
    z = np.zeros_like(m)
    x0, y0, x1, y1 = zone
    z[y0:y1, x0:x1] = 1
    m &= z
    for b in exclude or []:
        m[b[1]:b[3], b[0]:b[2]] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (close, close)))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    if keep_largest:
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        if n > 1:
            order = np.argsort(-st[1:, cv2.CC_STAT_AREA])[:keep_largest] + 1
            m = np.isin(lab, order).astype(np.uint8)
    # fill holes
    ff = m.copy()
    h, w = m.shape
    msk = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(ff, msk, (0, 0), 1)
    m = m | (1 - ff)
    if grow:
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * grow + 1, 2 * grow + 1)))
    m = m.astype(np.float32) * z
    if feather:
        m = cv2.GaussianBlur(m, (0, 0), feather)
    return np.clip(m, 0, 1)


def comp(base, layer, a):
    a = a[..., None] if a.ndim == 2 else a
    return layer * a + base * (1 - a)
