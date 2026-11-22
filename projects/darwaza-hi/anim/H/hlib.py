"""Hook step 2 tools (run with ./py hlib.py <cmd>): uv env with rembg, opencv, scipy, pillow, numpy.

cmds:
  guide SHEET COLS ROWS PLATE BOX OUTPREFIX [CROP x0,y0,x1,y1]
      cut a sprite/in-between sheet into cells (white gutters auto-trimmed), scale each cell to the plate (or to the
      CROP region of the plate), register it on the plate by the background outside BOX (x0,y0,x1,y1), save
      OUTPREFIX01.png ... (full plate size; with CROP the cell is pasted into a copy of the plate)
  register SRC PLATE BOX OUT     register a full image (Codex edit) onto PLATE by the background outside BOX
"""
import sys, os
import numpy as np
import cv2
from PIL import Image


def load(p, size=None):
    im = Image.open(p).convert("RGB")
    if size and im.size != size:
        im = im.resize(size, Image.LANCZOS)
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)


def save(img, p):
    Image.fromarray(cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)).save(p)


def bg_mask(shape, box, pad=30):
    m = np.full(shape[:2], 255, np.uint8)
    x0, y0, x1, y1 = box
    m[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad] = 0
    return m


def similarity(src, dst, box, scale_only=False):
    orb = cv2.ORB_create(8000)
    g1 = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
    g2 = cv2.cvtColor(dst, cv2.COLOR_BGR2GRAY)
    k1, d1 = orb.detectAndCompute(g1, bg_mask(src.shape, box))
    k2, d2 = orb.detectAndCompute(g2, bg_mask(dst.shape, box))
    ms = cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(d1, d2, k=2)
    good = [m for m, n in (p for p in ms if len(p) == 2) if m.distance < 0.75 * n.distance]
    p1 = np.float32([k1[m.queryIdx].pt for m in good])
    p2 = np.float32([k2[m.trainIdx].pt for m in good])
    A, inl = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=3.0)
    s = np.sqrt(A[0, 0] ** 2 + A[1, 0] ** 2)
    rot = np.degrees(np.arctan2(A[1, 0], A[0, 0]))
    print(f"  matches {len(good)} inliers {int(inl.sum())} scale {s:.4f} rot {rot:.2f} shift {A[0,2]:.1f},{A[1,2]:.1f}")
    return A


def register(src, dst, box):
    A = similarity(src, dst, box)
    return cv2.warpAffine(src, A, (dst.shape[1], dst.shape[0]), flags=cv2.INTER_LANCZOS4,
                          borderMode=cv2.BORDER_REPLICATE)


def cells(sheet, cols, rows):
    white = sheet.min(axis=2) > 225
    def runs(prof, n):
        out, st = [], None
        for i, w in enumerate(list(prof) + [True]):
            if not w and st is None:
                st = i
            elif w and st is not None:
                if i - st > 40:
                    out.append((st, i))
                st = None
        return out
    cs = runs(white.mean(0) > 0.9, cols)
    rs = runs(white.mean(1) > 0.9, rows)
    if len(cs) != cols or len(rs) != rows:
        H, W = sheet.shape[:2]
        print(f"  gutter detect gave {len(cs)}x{len(rs)}, falling back to an even split")
        cs = [(int(i * W / cols) + 3, int((i + 1) * W / cols) - 3) for i in range(cols)]
        rs = [(int(j * H / rows) + 3, int((j + 1) * H / rows) - 3) for j in range(rows)]
    return [sheet[r0:r1, c0:c1] for r0, r1 in rs for c0, c1 in cs]


def cmd_guide(sheet, cols, rows, plate, box, prefix, crop=None):
    sh = load(sheet)
    P = load(plate)
    for i, c in enumerate(cells(sh, int(cols), int(rows))):
        if crop:
            x0, y0, x1, y1 = crop
            up = cv2.resize(c, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
            full = P.copy()
            full[y0:y1, x0:x1] = up
        else:
            full = cv2.resize(c, (P.shape[1], P.shape[0]), interpolation=cv2.INTER_CUBIC)
        print(f"{prefix}{i+1:02d}")
        try:
            reg = register(full, P, box) if not crop else full
        except Exception as e:
            print("  register failed:", e); reg = full
        save(reg, f"{prefix}{i+1:02d}.png")


if __name__ == "__main__":
    c = sys.argv[1]
    box = lambda s: tuple(int(v) for v in s.split(","))
    if c == "guide":
        cmd_guide(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], box(sys.argv[6]), sys.argv[7],
                  box(sys.argv[8]) if len(sys.argv) > 8 else None)
    elif c == "register":
        P = load(sys.argv[3])
        S = load(sys.argv[2], (P.shape[1], P.shape[0]))
        save(register(S, P, box(sys.argv[4])), sys.argv[5])
