"""nest.py <outer_up.png> <outer_scale> <x0,y0,x1,y1 box in outer base px> <redraw_raw.png> <redraw_up.png> <out_prefix>
Register a finer redraw of a crop back into its outer plate: whole-image scale + shift only (ECC, no warp of parts),
then match its low-frequency colour to the outer crop. Writes <out_prefix>.png (colour-matched, native upscale size)
and <out_prefix>.json (its placement rect in outer base px, float)."""
import sys, json
import numpy as np, cv2
outer_up, k, box, raw, up, pre = sys.argv[1], float(sys.argv[2]), [float(v) for v in sys.argv[3].split(",")], sys.argv[4], sys.argv[5], sys.argv[6]
O = cv2.imread(outer_up); R = cv2.imread(raw); U = cv2.imread(up)
h, w = R.shape[:2]
x0, y0, x1, y1 = box
crop = O[int(round(y0*k)):int(round(y1*k)), int(round(x0*k)):int(round(x1*k))]
C = cv2.resize(crop, (w, h), interpolation=cv2.INTER_AREA)
def prep(a):
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = cv2.GaussianBlur(g, (0, 0), 3)
    return g
M = np.eye(2, 3, dtype=np.float32)
crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 400, 1e-7)
cc, M = cv2.findTransformECC(prep(C), prep(R), M, cv2.MOTION_AFFINE, crit, None, 5)
# M maps crop coords -> redraw coords (warpAffine with WARP_INVERSE_MAP semantics): R(M p) ~ C(p)
print("ecc", cc, M.tolist())
sx, sy = float(M[0, 0]), float(M[1, 1])
print("shear terms (ignored, must be ~0):", float(M[0, 1]), float(M[1, 0]))
# keep only scale + shift: redraw u = sx*px + tx  ->  px = (u - tx)/sx (crop px at w x h), then to outer base px
tx, ty = float(M[0, 2]), float(M[1, 2])
f = (x1 - x0) / w
rect = {"x": x0 + (0 - tx) / sx * f, "y": y0 + (0 - ty) / sy * f, "w": w / sx * f, "h": h / sy * f, "box": box,
        "ecc": float(cc), "sx": sx, "sy": sy, "tx": tx, "ty": ty}
# colour: low-frequency difference between the outer crop and the registered redraw, added to the redraw
Minv = np.array([[sx, 0, tx], [0, sy, ty]], np.float32)
Rreg = cv2.warpAffine(R, Minv, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)  # redraw in crop coords
# big sigma inside (keeps the redraw's own painting), small sigma toward the borders (the feather band takes the outer
# plate's tone exactly, so no faint rectangle shows in flat sky or ground)
d = C.astype(np.float32) - Rreg.astype(np.float32)
lowB, lowS = cv2.GaussianBlur(d, (0, 0), 40), cv2.GaussianBlur(d, (0, 0), 9)
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
dist = np.minimum(np.minimum(xx, yy), h - 1 - yy)
wgt = np.clip(1 - dist / 170, 0, 1); wgt = (wgt * wgt * (3 - 2 * wgt))[..., None]
low = wgt * lowS + (1 - wgt) * lowB   # in crop coords
# bring the correction field into redraw coords, upscale to the upscaled redraw
lowR = cv2.warpAffine(low, Minv, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
lowU = cv2.resize(lowR, (U.shape[1], U.shape[0]), interpolation=cv2.INTER_CUBIC)
out = np.clip(U.astype(np.float32) + lowU, 0, 255).astype(np.uint8)
cv2.imwrite(pre + ".png", out)
json.dump(rect, open(pre + ".json", "w"), indent=1)
print(rect)
# residual after registration (edge misfit), for the notes
d = np.abs(prep(C) - prep(cv2.warpAffine(np.clip(R.astype(np.float32) + lowR, 0, 255).astype(np.uint8), Minv, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)))
print("mean abs residual (0..255, blurred grey):", float(d.mean()))
