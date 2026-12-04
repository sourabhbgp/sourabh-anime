"""H9: cut her (and the empty slipper) out of the registered Codex drawing by difference to the locked H9 plate;
move her layer back along the floor (scale S about the floor point under the door, VP) so her feet clear y LIMIT;
the slipper stays where it is drawn (on the curled corner). usage: h9_comp.py PLATE WARP OUT S"""
import cv2, numpy as np, sys, os
P = cv2.imread(sys.argv[1]); Wd = cv2.imread(sys.argv[2]); out_p = sys.argv[3]; s = float(sys.argv[4])
H, W = P.shape[:2]; VP = (285.0, 895.0)
d = cv2.GaussianBlur(np.abs(Wd.astype(int) - P.astype(int)).max(2).astype(np.uint8), (0, 0), 2)
def part(box, thr, close):
    x0, y0, x1, y1 = box; m = np.zeros((H, W), np.uint8); m[y0:y1, x0:x1] = d[y0:y1, x0:x1] > thr
    if box[0] == 0:   # her: also every clearly warm pixel (skin, maroon sleeve, saree) below the door glow
        warm = (Wd[..., 2].astype(int) - Wd[..., 0].astype(int)) > 35; warm[:930] = False
        m[y0:y1, x0:x1] |= warm[y0:y1, x0:x1]
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (close, close)))
    n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == max(range(1, n), key=lambda i: st[i, 4])).astype(np.uint8)
    ff = np.pad(m, 1); cv2.floodFill(ff, None, (0, 0), 1); m = m | (1 - ff[1:-1, 1:-1])
    if box[0] == 0:   # her zone: only the floor LEFT of the runner's left edge (drawn coords)
        zz = np.zeros_like(m); cv2.fillPoly(zz, [np.int32([[0, 850], [170, 850], [170, 925], [262, 925], [600, 1300], [600, 1450], [0, 1450]])], 1)
        m = m & zz
    return cv2.dilate(m, np.ones((5, 5), np.uint8))
her = part((0, 860, 480, 1450), int(os.environ.get("THR", 30)), 11)
her_big = part((0, 860, 480, 1450), int(os.environ.get("THR", 30)), int(os.environ.get("HCLOSE", 15)))
keepbig = np.zeros_like(her_big); keepbig[int(os.environ.get("BIGY", 1150)):] = 1; keepbig[940:, :170] = 1
her_big = her_big & keepbig
her = her | her_big
sl = part((640, 1080, 941, 1280), 30, 9)
ys, xs = np.where(her); print("her drawn x", xs.min(), xs.max(), "y", ys.min(), ys.max())
A = np.float32([[s, 0, VP[0] * (1 - s)], [0, s, VP[1] * (1 - s)]])
a = cv2.GaussianBlur(her.astype(np.float32), (0, 0), 1.2); a[her == 0] = 0
lay = cv2.warpAffine(Wd.astype(np.float32) * a[..., None], A, (W, H), flags=cv2.INTER_AREA)
aw = cv2.warpAffine(a, A, (W, H), flags=cv2.INTER_AREA)
hm = cv2.warpAffine(her, A, (W, H), flags=cv2.INTER_NEAREST)
ys, xs = np.where(hm); print("her placed x", xs.min(), xs.max(), "y", ys.min(), ys.max())
out = lay + P.astype(np.float32) * (1 - aw[..., None])
asl = cv2.GaussianBlur(sl.astype(np.float32), (0, 0), 1.2); asl[sl == 0] = 0
out = Wd * asl[..., None] + out * (1 - asl[..., None])
out = out.round().clip(0, 255).astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p)
cv2.imwrite(out_p.replace(".png", "-mask.png"), np.clip(hm * 255 + sl * 128, 0, 255).astype(np.uint8))
both = (aw > 0) | (asl > 0)
print("max diff outside her+slipper", int(np.abs(out.astype(int) - P.astype(int)).max(2)[~both].max()))
