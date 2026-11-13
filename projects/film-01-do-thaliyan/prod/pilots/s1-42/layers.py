"""layers.py: build the S1-42 layer images + layers.json (every rect in WIDE base px, 1672 x 941) into video/s1-prod/s1-42/assets.
Whole-image scale + shift registration only (ECC); only the moving region is pasted, one fixed feathered mask per part."""
import json, os
import numpy as np, cv2
OUT = "../../../video/s1-prod/s1-42/assets"
os.makedirs(OUT, exist_ok=True)
crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 400, 1e-7)
def grey(a, s=2):
    return cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), s)
def ecc(ref, mov, mask=None, mode=cv2.MOTION_AFFINE):
    """transform M with mov(M p) ~ ref(p); returns sx, sy, tx, ty (shear dropped)"""
    M = np.eye(2, 3, dtype=np.float32)
    cc, M = cv2.findTransformECC(grey(ref), grey(mov), M, mode, crit, mask, 5)
    return float(cc), float(M[0, 0]), float(M[1, 1]), float(M[0, 2]), float(M[1, 2])
def into(ref_shape, mov_up, sx, sy, tx, ty, k=2):
    """resample the whole upscaled moving image into the reference frame (k x raw)"""
    M = np.array([[sx, 0, tx * k], [0, sy, ty * k]], np.float32)
    return cv2.warpAffine(mov_up, M, (ref_shape[1], ref_shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
def rectmask(shape, x0, y0, x1, y1, feather):
    m = np.zeros(shape[:2], np.float32)
    m[y0:y1, x0:x1] = 1
    return cv2.GaussianBlur(m, (0, 0), feather)
def edge_alpha(h, w, left, top, bottom):
    ax = np.ones(w, np.float32); ay = np.ones(h, np.float32)
    s = lambda n: (lambda u: u * u * (3 - 2 * u))(np.linspace(0, 1, n, dtype=np.float32))
    if left: ax[:left] = s(left)
    if top: ay[:top] = s(top)
    if bottom: ay[-bottom:] = s(bottom)[::-1]
    return np.outer(ay, ax)
def fit(a, hh, ww):
    """outputs differ by a pixel in size: pad (edge) or crop at the right and bottom to the plate's size; ECC absorbs the rest"""
    a = a[:hh, :ww]
    return cv2.copyMakeBorder(a, 0, hh - a.shape[0], 0, ww - a.shape[1], cv2.BORDER_REPLICATE)
def save_rgba(path, bgr, alpha):
    cv2.imwrite(path, np.dstack([bgr, np.clip(alpha * 255, 0, 255).astype(np.uint8)]))

L = {}
wide = cv2.imread("up/END-M-wide.png"); cv2.imwrite(OUT + "/wide.png", wide)
L["wide"] = {"x": 0, "y": 0, "w": 1672, "h": 941}
rm = json.load(open("up/END-M-mid.json")); mid = cv2.imread("up/END-M-mid.png")
save_rgba(OUT + "/mid.png", mid, edge_alpha(mid.shape[0], mid.shape[1], 150, 150, 150))
L["mid"] = {k: rm[k] for k in "xywh"}
r2 = json.load(open("up/END-M-mw2.json"))           # rect in mid image px
fm = rm["w"] / mid.shape[1]
mwrect = {"x": rm["x"] + r2["x"] * fm, "y": rm["y"] + r2["y"] * rm["h"] / mid.shape[0], "w": r2["w"] * fm, "h": r2["h"] * rm["h"] / mid.shape[0]}
L["mw"] = mwrect
plate_raw = cv2.imread("END-M-mw2-raw.png"); plate_up_raw = cv2.imread("up/END-M-mw2-raw.png"); plate_up = cv2.imread("up/END-M-mw2.png")
# colour field: the one fitted for the FIRST MW plate (same painting before the region edit). A fresh fit on the edited
# plate is thrown off inside the changed doorway and floor strip, where the mid plate still shows the old drawing.
_o = cv2.imread("up/END-M-mw.png").astype(np.float32) - cv2.imread("up/END-M-mw-raw.png").astype(np.float32)
# inside the doorway the field holds the difference of two different interiors: fill it there from its surroundings
_s = cv2.resize(_o, (418, 235), interpolation=cv2.INTER_AREA)
_m = np.zeros((235, 418), np.uint8); _m[int(330 / 4):int(850 / 4), int(1040 / 4):int(1330 / 4)] = 255
_s = np.dstack([cv2.inpaint(np.clip(_s[..., c] * 2 + 128, 0, 255).astype(np.uint8), _m, 9, cv2.INPAINT_TELEA) for c in range(3)]).astype(np.float32)
_s = cv2.GaussianBlur((_s - 128) / 2, (0, 0), 3)
_big = cv2.resize(_s, (_o.shape[1], _o.shape[0]), interpolation=cv2.INTER_CUBIC)
_w = cv2.GaussianBlur(cv2.resize(_m, (_o.shape[1], _o.shape[0])).astype(np.float32) / 255, (0, 0), 40)[..., None]
_o = _o * (1 - _w) + _big * _w
print("colour field in the doorway after the fill, mean per channel:", _o[900:1500, 2250:2500].mean((0, 1)))
corr = cv2.resize(_o, (plate_up_raw.shape[1], plate_up_raw.shape[0]), interpolation=cv2.INTER_LINEAR)
plate_up = np.clip(plate_up_raw.astype(np.float32) + corr, 0, 255).astype(np.uint8)
H, W = plate_raw.shape[:2]
# --- Amma base: register the edit to the clean plate on everything but the doorway, paste only the doorway
amma_raw = fit(cv2.imread("MW2-amma-raw.png"), H, W)
nodoor = np.full((H, W), 255, np.uint8); nodoor[370:800, 1080:1300] = 0
cc, sx, sy, tx, ty = ecc(plate_raw, amma_raw, nodoor); print("amma -> plate", cc, sx, sy, tx, ty)
amma_up = into(plate_up.shape, fit(cv2.imread("up/MW2-amma-raw.png"), 2 * H, 2 * W), sx, sy, tx, ty)
amma_c = np.clip(amma_up.astype(np.float32) + corr, 0, 255)
DOOR = (1104, 396, 1270, 790)
md = rectmask(plate_up.shape, *[2 * v for v in DOOR], 8)[..., None]
mw0 = plate_up.astype(np.float32) * (1 - md) + amma_c * md
save_rgba(OUT + "/mw.png", mw0.astype(np.uint8), edge_alpha(2 * H, 2 * W, 130, 130, 130))
cv2.imwrite("chk-mw0.png", mw0.astype(np.uint8))
# residual between the edit and the plate on the mask's feather ring (should be small: the frame wood)
ring = (md[..., 0] > 0.05) & (md[..., 0] < 0.95)
print("door ring mean abs diff:", float(np.abs(plate_up.astype(np.float32) - amma_c)[ring].mean()))
# --- hem states: register each to the Amma base edit on her upper body + door frame, paste only the hem region
upper = np.zeros((H, W), np.uint8); upper[385:640, 1090:1290] = 255
hem = rectmask(plate_up.shape, 2 * 1138, 2 * 662, 2 * 1268, 2 * 780, 7)      # below the hands only: the pallu above stays the base drawing
hem = hem * (rectmask(plate_up.shape, 2 * 1108, 2 * 400, 2 * 1267, 2 * 788, 4) > 0.5)        # never outside the door opening
yy = np.arange(plate_up.shape[0], dtype=np.float32)[:, None] / 2
hem = hem * np.clip((770 - yy) / 8, 0, 1)                                                     # feet stay the base drawing: fade out 762..770
ys, xs = np.where(hem > 0.01); bx0, bx1, by0, by1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
f = mwrect["w"] / (2 * W)
for name in ("hemH", "hemA"):
    raw = fit(cv2.imread("MW3-%s-raw.png" % name), H, W)
    cc, sx2, sy2, tx2, ty2 = ecc(amma_raw[385:640, 1090:1290], raw[385:640, 1090:1290], None, cv2.MOTION_TRANSLATION); print(name, "-> amma", cc, tx2, ty2)
    # chain: plate p -> amma (sx p + tx) -> state (+ t2)
    up = into(plate_up.shape, fit(cv2.imread("up/MW3-%s-raw.png" % name), 2 * H, 2 * W), sx, sy, tx + tx2, ty + ty2)
    c = np.clip(up.astype(np.float32) + corr, 0, 255)
    save_rgba(OUT + "/%s.png" % name, c[by0:by1, bx0:bx1].astype(np.uint8), hem[by0:by1, bx0:bx1])
    L[name] = {"x": mwrect["x"] + bx0 * f, "y": mwrect["y"] + by0 * f, "w": (bx1 - bx0) * f, "h": (by1 - by0) * f}
    full = mw0 * (1 - hem[..., None]) + c * hem[..., None]
    cv2.imwrite("chk-%s.png" % name, full.astype(np.uint8))
    hr = (hem > 0.05) & (hem < 0.95)
    print(name, "hem ring mean abs diff vs base:", float(np.abs(mw0 - c)[hr].mean()))
# --- pump woman: two states, pasted on the wide (crop 0,520 .. 418,755 of the wide, drawn at 4x)
src = cv2.imread("crops/pump-src.png"); pu = cv2.imread("pump-up-raw.png"); pdn = cv2.imread("pump-down-raw.png")
nw = np.full(src.shape[:2], 255, np.uint8); nw[470:910, 330:690] = 0
cc, a, b, c_, d = ecc(src, pu, nw); print("pump-up -> src", cc, a, b, c_, d)
cc2, _, _, e, g = ecc(pu[:, 700:], pdn[:, 700:], None, cv2.MOTION_TRANSLATION); print("pump-down -> up", cc2, e, g)
pm = rectmask(src.shape, 345, 488, 672, 898, 10)
ys, xs = np.where(pm > 0.01); bx0, bx1, by0, by1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
for name, im, t in (("pump0", pu, (c_, d)), ("pump1", pdn, (c_ + e, d + g))):
    r = into(src.shape, im, a, b, t[0], t[1], k=1)
    save_rgba(OUT + "/%s.png" % name, r[by0:by1, bx0:bx1], pm[by0:by1, bx0:bx1])
    L[name] = {"x": bx0 / 4, "y": 520 + by0 / 4, "w": (bx1 - bx0) / 4, "h": (by1 - by0) / 4}
    pr = (pm > 0.05) & (pm < 0.95)
    print(name, "pump ring mean abs diff vs wide crop:", float(np.abs(src.astype(np.float32) - r)[pr].mean()))
# --- roof mask for the growing sun edge (front slope of the tin roof, MW raw px), soft edge
poly = np.array([[205, 378], [612, 203], [1482, 123], [1400, 292]], np.int32)
rmk = np.zeros((H, W), np.uint8); cv2.fillPoly(rmk, [poly], 255); rmk = cv2.GaussianBlur(rmk, (0, 0), 3)
x0, y0, x1, y1 = 190, 110, 1500, 392
cv2.imwrite(OUT + "/roofmask.png", np.dstack([np.full((y1 - y0, x1 - x0, 3), 255, np.uint8), rmk[y0:y1, x0:x1]]))
f1 = mwrect["w"] / W
L["roof"] = {"x": mwrect["x"] + x0 * f1, "y": mwrect["y"] + y0 * f1, "w": (x1 - x0) * f1, "h": (y1 - y0) * f1}
json.dump(L, open(OUT + "/layers.json", "w"), indent=1)
print(json.dumps(L, indent=1))
