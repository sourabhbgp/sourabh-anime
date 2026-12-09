"""paste.py + tone match: before pasting, the edit is shifted by a smooth field (plate - edit, normalized-blur over
pixels inside the box that did NOT change), so a redrawn background of a slightly different shade does not show the
mask as a ghost. Usage: paste_tone.py plate edit out mask_out y0,y1,x0,x1 ..."""
import sys, cv2, numpy as np, scipy.ndimage as nd
plate_p, edit_p, out_p, mask_p = sys.argv[1:5]
boxes = [tuple(map(int, b.split(','))) for b in sys.argv[5:]]
P = cv2.imread(plate_p); E = cv2.imread(edit_p)
g = lambda x: cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32)
keep = np.ones(P.shape[:2], np.uint8)
for y0, y1, x0, x1 in boxes: keep[y0:y1, x0:x1] = 0
W = np.eye(2, 3, dtype=np.float32)
_, W = cv2.findTransformECC(g(P), g(E), W, cv2.MOTION_AFFINE,
                            (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), keep, 5)
Er = cv2.warpAffine(E, W, (P.shape[1], P.shape[0]), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP,
                    borderMode=cv2.BORDER_REPLICATE).astype(float)
Pf = P.astype(float)
box = 1 - keep
d0 = cv2.GaussianBlur(np.abs(Pf - Er).mean(2), (0, 0), 2)
# tone field from pixels that differ only by shade (small diff), in and around the boxes
calm = (d0 < 12) & nd.binary_dilation(box > 0, iterations=60)
w = cv2.GaussianBlur(calm.astype(np.float32), (0, 0), 40) + 1e-4
corr = np.dstack([cv2.GaussianBlur(((Pf - Er)[..., c] * calm).astype(np.float32), (0, 0), 40) / w for c in range(3)])
Ec = Er + corr
d = cv2.GaussianBlur(np.abs(Pf - Ec).mean(2), (0, 0), 2) > 14
d = d & (box > 0)
d = nd.binary_closing(d, iterations=8); d = nd.binary_fill_holes(d); d = nd.binary_dilation(d, iterations=10)
d = d & (nd.binary_erosion(box, iterations=2))
m = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 4)[..., None]
m[box[..., None] == 0] = 0
out = (Pf * (1 - m) + Ec * m).round().clip(0, 255).astype(np.uint8)
cv2.imwrite(out_p, out); cv2.imwrite(mask_p, (m[..., 0] * 255).astype(np.uint8))
diff_out = np.abs(out.astype(int) - P.astype(int)).max(2)[keep > 0]
print('changed px outside boxes:', int((diff_out > 0).sum()), ' mask area px:', int((m > 0.01).sum()),
      ' mean tone corr:', np.round(corr[box > 0].mean(0), 1).tolist())
