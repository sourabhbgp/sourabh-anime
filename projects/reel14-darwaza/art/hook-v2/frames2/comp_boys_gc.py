"""H8: paste only the boys (and their lane shadows) of a Codex lane drawing onto the locked H8-clean plate.
usage: comp_boys_gc.py PLATE EDIT OUT BOXES   BOXES = "x0,y0,x1,y1;..." one per boy (plate coords), body + feet.
EDIT is registered to PLATE (ECC affine on the house/sky above y 700). Body = GrabCut inside each box; shadow =
pixels in the box's lower part that are darker than the plate (lane only). Outside the matte the plate is untouched.
Also writes OUT-mask.png (labels 1..n in box order)."""
import cv2, numpy as np, sys, os
plate_p, edit_p, out_p, bx = sys.argv[1:5]
P = cv2.imread(plate_p); E = cv2.imread(edit_p); H, W = P.shape[:2]
if E.shape[:2] != (H, W): E = cv2.resize(E, (W, H), interpolation=cv2.INTER_LANCZOS4)
reg = np.zeros((H, W), np.uint8); reg[:700] = 255
A = np.eye(2, 3, dtype=np.float32)
cc, A = cv2.findTransformECC(cv2.cvtColor(P, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255,
                             cv2.cvtColor(E, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, A, cv2.MOTION_AFFINE,
                             (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), reg, 5)
print("ecc", round(cc, 4))
Wd = cv2.warpAffine(E, A, (W, H), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
lab = np.zeros((H, W), np.uint8); alpha = np.zeros((H, W), np.float32)
for k, b in enumerate(bx.split(";"), 1):
    x0, y0, x1, y1 = (int(v) for v in b.split(","))
    m = np.zeros((H, W), np.uint8); bg = np.zeros((1, 65), np.float64); fg = np.zeros((1, 65), np.float64)
    cv2.grabCut(Wd, m, (x0, y0, x1 - x0, y1 - y0), bg, fg, 8, cv2.GC_INIT_WITH_RECT)
    body = np.isin(m, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
    n, l, st, _ = cv2.connectedComponentsWithStats(body)
    if n > 1:
        keep = max(range(1, n), key=lambda i: st[i, 4]); body = (l == keep).astype(np.uint8)
    ff = body.copy(); cv2.floodFill(ff, None, (0, 0), 1); body = body | (1 - ff)
    # shadow: lane pixels in the lower 30% of the box that got darker
    sh = np.zeros_like(body)
    ys = y1 - int(0.3 * (y1 - y0))
    dark = (P[ys:y1, x0:x1].astype(int).sum(2) - Wd[ys:y1, x0:x1].astype(int).sum(2)) > 45
    sh[ys:y1, x0:x1] = cv2.morphologyEx(dark.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    mk = cv2.dilate(body | sh, np.ones((3, 3), np.uint8))
    lab[mk > 0] = k
    yy, xx = np.where(body > 0)
    print("boy", k, "body x", xx.min(), xx.max(), "y", yy.min(), yy.max(), "area", int(body.sum()))
alpha = cv2.GaussianBlur((lab > 0).astype(np.float32), (0, 0), 1.2); alpha[lab == 0] = 0
out = (Wd * alpha[..., None] + P * (1 - alpha[..., None])).round().astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p); cv2.imwrite(out_p.replace(".png", "-mask.png"), lab)
print("max diff outside matte", int(np.abs(out.astype(int) - P.astype(int)).max(axis=2)[alpha == 0].max()))
