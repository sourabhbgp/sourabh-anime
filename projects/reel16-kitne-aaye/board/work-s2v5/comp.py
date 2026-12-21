"""Scene 2 v5 compositing helpers (run with .venv-parler/bin/python: needs cv2).

Every drawing is a Codex edit of the master; Codex redraws the whole picture, so only the changed region is kept:
  align  : register the edit to the base on everything OUTSIDE the change box (ECC, affine), so lines meet to the pixel
  paste  : paste the aligned edit inside a feathered mask (box, or box limited to where the pixels really differ)
Outside the mask the result is the base, byte for byte (checked by `outside_diff`).
"""
import sys, json
import numpy as np, cv2
from PIL import Image

def load(p):
    return np.asarray(Image.open(p).convert('RGB')).astype(np.float32)

def save(a, p):
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p)

def box_mask(shape, boxes, feather=12):
    """boxes in fractions (x0,y0,x1,y1); returns float mask 0..1, feathered inward."""
    h, w = shape[:2]
    m = np.zeros((h, w), np.float32)
    for b in boxes:
        x0, y0, x1, y1 = [int(round(v * (w if i % 2 == 0 else h))) for i, v in enumerate(b)]
        m[y0:y1, x0:x1] = 1
    if feather:
        k = feather * 2 + 1
        m = cv2.erode(m, np.ones((feather, feather), np.uint8))
        m = cv2.GaussianBlur(m, (k, k), feather / 2)
    return m

def align(base, edit, change_boxes, scale_search=True):
    """Warp edit onto base. ECC affine estimated on grayscale with the change boxes masked out."""
    if edit.shape != base.shape:
        edit = cv2.resize(edit, (base.shape[1], base.shape[0]), interpolation=cv2.INTER_LANCZOS4)
    g1 = cv2.cvtColor(base.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    g2 = cv2.cvtColor(edit.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    keep = (1 - box_mask(base.shape, change_boxes, feather=0)).astype(np.uint8)
    warp = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    try:
        _, warp = cv2.findTransformECC(g1, g2, warp, cv2.MOTION_AFFINE if scale_search else cv2.MOTION_TRANSLATION,
                                       crit, keep, 5)
    except cv2.error as e:
        print('ECC failed, identity:', e)
    out = cv2.warpAffine(edit, warp, (base.shape[1], base.shape[0]), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP,
                         borderMode=cv2.BORDER_REPLICATE)
    return out, warp

def diff_mask(base, edit, boxes, thr=28, grow=6, feather=6):
    """Where edit really differs from base, limited to boxes; grown and feathered."""
    d = np.abs(base - edit).max(axis=2)
    m = (d > thr).astype(np.uint8) * box_mask(base.shape, boxes, feather=0).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    m = cv2.dilate(m, np.ones((grow * 2 + 1,) * 2, np.uint8)).astype(np.float32)
    k = feather * 2 + 1
    return cv2.GaussianBlur(m, (k, k), feather / 2) * box_mask(base.shape, boxes, feather=0)

def paste(base, edit, m):
    m3 = m[..., None]
    return base * (1 - m3) + edit * m3

def outside_diff(a, b, m):
    o = m < 0.001
    return float(np.abs(a - b).max(axis=2)[o].max()) if o.any() else 0.0

if __name__ == '__main__':
    # comp.py base.png edit.png out.png '[[x0,y0,x1,y1],...]' [diff|box] [feather]
    base, edit, out, boxes = load(sys.argv[1]), load(sys.argv[2]), sys.argv[3], json.loads(sys.argv[4])
    mode = sys.argv[5] if len(sys.argv) > 5 else 'box'
    fe = int(sys.argv[6]) if len(sys.argv) > 6 else 12
    al, warp = align(base, edit, boxes)
    m = diff_mask(base, al, boxes, feather=fe) if mode == 'diff' else box_mask(base.shape, boxes, fe)
    res = paste(base, al, m)
    save(res, out)
    save(m * 255, out.replace('.png', '.mask.png'))
    print('warp', np.round(warp, 4).tolist(), 'outside max diff', outside_diff(res, base, m))
