"""Inside a box, keep only the jeans (navy + their dark outline) from the edit; everything else from the true plate."""
import sys, cv2, numpy as np, scipy.ndimage as nd
src_p, plate_p, out_p = sys.argv[1:4]
y0, y1, x0, x1 = map(int, sys.argv[4].split(','))
S = cv2.imread(src_p).astype(np.float32); P = cv2.imread(plate_p).astype(np.float32)
b, g, r = S[..., 0], S[..., 1], S[..., 2]
v = S.max(2)
navy = (b > r + 4) & (v < 175)
navy = nd.binary_opening(navy, iterations=2)
lab, n = nd.label(navy); sizes = nd.sum(navy, lab, range(1, n + 1))
navy = np.isin(lab, 1 + np.where(sizes > 5000)[0])
navy = nd.binary_fill_holes(nd.binary_closing(navy, iterations=8))
jeans = nd.binary_dilation(navy, iterations=4)  # take the black outline too
jeans[:16] = jeans[16]
box = np.zeros(jeans.shape, bool); box[y0:y1, x0:x1] = True
take_plate = box & ~jeans
m = cv2.GaussianBlur(take_plate.astype(np.float32), (0, 0), 1.2)
# fade the box edge itself so no straight seam
fade = np.zeros(jeans.shape, np.float32); fade[y0:y1, x0:x1] = 1
fade = cv2.GaussianBlur(fade, (0, 0), 12)
m = (m * np.clip(fade * 2 - 0.0, 0, 1))[..., None]
out = S * (1 - m) + P * m
cv2.imwrite(out_p, out.round().clip(0, 255).astype(np.uint8))
print('plate px taken', int((m > 0.5).sum()))
