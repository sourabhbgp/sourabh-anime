"""S1-29-B round 3 (Sourabh note, code only, no image): the door swings in with NO hand on it, and N1 of check r2.
1 fingers: in L2..L4 the four fingers on the free edge are painted out. The strip of the leaf around them (wood, its
  edge line and its alpha) is replaced by the same strip from just below (planks are vertical), feathered. Wood only.
2 N1: the wood bottom of each drawn state is found by colour (grey wood, not the brown shadow under it) and fitted as
  ONE straight line; every column is stretched from that line to the same flat bottom on the sill (D y 1010), then the
  last 3 rows are darkened as the leaf's bottom edge line. No step, no dark band.
She is not touched: `amma` is the arms-down base drawing on every frame she shows (poses from r2).
Run: prod/lib/py prod/cuts/S1-29-B/r3.py   (reads /tmp/s1lib/s29b/r1, writes /tmp/s1lib/s29b/r3)"""
import sys; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from scipy import ndimage as ndi
from r1a import *
R = T + 'r1/'; R3 = T + 'r3/'
DW, DH = DR[2] - DR[0], DR[3] - DR[1]; ED = L.load(T + 'empty-open.png')[DR[1]:DR[3], DR[0]:DR[2]]
ox0, ox1, oy0, oy1 = DOOR[0] - DR[0] + 6, DOOR[0] + DOOR[2] - DR[0] - 20, DOOR[1] - DR[1], DOOR[1] + DOOR[3] - DR[1] - 19
SILL = oy1 + 19; YB = 1010; SPAN = 260; out = []; hands = []
for i in range(1, 7):
    c = L.load(R + 'D%d.png' % i); d = np.abs(L.blur(c, 1.2) - L.blur(ED, 1.2)).max(2)
    k = d > 20; z = np.zeros_like(k); z[oy0:oy1, ox0:ox1 + 20] = True; k &= z
    k = ndi.binary_fill_holes(ndi.binary_closing(k, iterations=4)); k = ndi.binary_opening(k, iterations=2)
    lab, n = ndi.label(k); k = lab == 1 + int(np.argmax(ndi.sum(k, lab, range(1, n + 1))))
    col = k[150:900].mean(0); xe = int(np.where(col > 0.6)[0].min())
    a = np.load(R + 'leaf-L%d.npy' % i)[..., 3] / 255; c2 = c.copy()
    # ---- 1 fingers out (before the stretch, on the drawing itself)
    hand = k.copy(); hand[:, xe - 1:] = False; hand[:560] = False; hand[750:] = False; note = 'no fingers'
    if i in (2, 3, 4) and hand.sum() > 50:
        hy = np.where(hand.any(1))[0]; y0, y1 = hy.min() - 7, hy.max() + 14; h = y1 - y0; x0, x1 = xe - 60, xe + 70; sh = h + 6
        w = np.ones((h, x1 - x0), np.float32); f = np.clip(np.minimum((np.arange(h) + 1) / 4.0, (h - np.arange(h)) / 8.0), 0, 1)[:, None]
        g = np.clip((x1 - x0 - np.arange(x1 - x0)) / 10.0, 0, 1)[None, :]; w = w * f * g
        c2[y0:y1, x0:x1] = c[y0:y1, x0:x1] * (1 - w[..., None]) + c[y0 + sh:y1 + sh, x0:x1] * w[..., None]
        a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - w) + a[y0 + sh:y1 + sh, x0:x1] * w
        a[y0 + 4:y1 - 8, :xe - 6] = 0                         # nothing left of the free edge at the finger rows
        note = 'fingers rows %d..%d painted out (strip x %d..%d from %d px below)' % (hy.min(), hy.max(), x0, x1, sh)
        hands.append((i, xe, y0, y1))
    a[800:, :xe - 3] = 0                                      # nothing left of the free edge near the floor
    c = c2.copy()
    # ---- 2 one straight bottom line
    cols = np.array([x for x in range(xe, ox1 + 20) if k[:, x].sum() > 300])
    r, g_, b = c[..., 0], c[..., 1], c[..., 2]; wood = k & (r + g_ + b > 190) & (b > 0.62 * r)       # grey-blue wood, not the brown shadow or floor
    lowc = np.array([np.where(wood[700:, x])[0].max() + 700 if wood[700:, x].any() else -1 for x in cols], np.float32); ok = lowc > 0
    for _ in range(4):
        p = np.polyfit(cols[ok], lowc[ok], 1); res = lowc - np.polyval(p, cols); ok = (lowc > 0) & (np.abs(res) < max(2.5, 1.5 * np.std(res[ok])))
    line = np.polyval(p, cols) - 5                             # 5 px inside the wood, above its drawn outline
    for x, yb in zip(cols, line):
        ya = yb - SPAN; yy = np.arange(int(ya), YB); src = ya + (yy - ya) * (yb - ya) / (YB - ya)
        s0 = np.floor(src).astype(int); u = (src - s0)[:, None]; c2[yy, x] = c[s0, x] * (1 - u) + c[np.minimum(s0 + 1, DH - 1), x] * u
        a[int(ya):YB, x] = 1
    c2[YB - 3:YB, xe:ox1 + 20] *= np.float32([0.25, 0.45, 0.7])[:, None, None]      # the leaf's bottom edge line, the same on every column
    a[YB:SILL, :] = 0; a[YB - 1] *= 0.6; a[:, ox1 + 20:] = 0; a[SILL:] = 0
    print('L%d free edge x %d; wood bottom line y %.1f (free end) .. %.1f (hinge end), fit on %d of %d columns, now flat y %d; %s' % (i, xe, line[0], line[-1], ok.sum(), len(cols), YB, note))
    np.save(R3 + 'leaf-L%d.npy' % i, np.dstack([c2, a * 255]).astype(np.float32))
    out.append(np.dstack([c2, a * 255]))
mg = np.float32([255, 0, 255])
def on(p): al = p[..., 3:] / 255; return p[..., :3] * al + mg * (1 - al)
L.save(np.vstack([cv2.resize(on(p)[900:1040], None, fx=1.5, fy=3, interpolation=cv2.INTER_NEAREST) for p in out]), R3 + 'chk-bottom.png')
L.save(np.hstack([cv2.resize(on(out[i - 1])[440:780, xe - 110:xe + 110], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC) for i, xe, y0, y1 in hands]), R3 + 'chk-nohand.png')
