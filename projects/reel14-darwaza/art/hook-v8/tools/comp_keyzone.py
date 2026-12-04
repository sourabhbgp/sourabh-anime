"""Paste an in-between (Codex edit) onto the locked plate, inside the union of the two key frames' silhouettes.
usage: comp_keyzone.py PLATE EDIT OUT KEY_A KEY_B [--grow 45] [--thr 26] [--fromkey x0,y0,x1,y1:KEY]
- key silhouettes = |KEY - PLATE| > 30 (keys are pixel-identical to the plate outside her); zone = union, grown.
- EDIT registered to PLATE by ECC affine on everything outside the zone; matte = diff > thr inside the zone,
  closed, holes filled, largest parts kept, feathered 2 px. --fromkey pastes that box straight from KEY (slipper)."""
import cv2, numpy as np, sys, os, argparse
ap = argparse.ArgumentParser(); ap.add_argument("plate"); ap.add_argument("edit"); ap.add_argument("out")
ap.add_argument("ka"); ap.add_argument("kb"); ap.add_argument("--grow", type=int, default=45)
ap.add_argument("--thr", type=int, default=26); ap.add_argument("--fromkey", default=""); ap.add_argument("--sareebox", default=""); ap.add_argument("--tightbox", default="")
a = ap.parse_args()
P = cv2.imread(a.plate); E = cv2.imread(a.edit); H, W = P.shape[:2]
if E.shape[:2] != (H, W): E = cv2.resize(E, (W, H), interpolation=cv2.INTER_LANCZOS4)
def sil(k):
    K = cv2.imread(k); m = (np.abs(K.astype(int) - P.astype(int)).max(2) > 30).astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
zone = cv2.dilate(sil(a.ka) | sil(a.kb), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (a.grow * 2 + 1,) * 2))
tight = cv2.dilate(sil(a.ka) | sil(a.kb), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
for bx in [b for b in a.tightbox.split(";") if b]:   # inside: zone = the keys' own silhouettes (+7 px) only
    x0, y0, x1, y1 = (int(v) for v in bx.split(",")); zone[y0:y1, x0:x1] = tight[y0:y1, x0:x1]
reg = (1 - zone).astype(np.uint8) * 255
A = np.eye(2, 3, dtype=np.float32)
cc, A = cv2.findTransformECC(cv2.cvtColor(P, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255,
                             cv2.cvtColor(E, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, A, cv2.MOTION_AFFINE,
                             (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), reg, 5)
w = cv2.warpAffine(E, A, (W, H), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
d = cv2.GaussianBlur(np.abs(w.astype(np.int16) - P.astype(np.int16)).max(2).astype(np.uint8), (0, 0), 2)
m = ((d > a.thr) & (zone > 0)).astype(np.uint8) * 255
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
cn, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
m = np.zeros_like(m); cv2.drawContours(m, [c for c in cn if cv2.contourArea(c) > 1500], -1, 255, -1)
m = cv2.dilate(m, np.ones((7, 7), np.uint8)) & (zone * 255)
for bx in [b for b in a.sareebox.split(";") if b]:   # inside: keep only saree-coloured edit pixels (+ their ink edge)
    x0, y0, x1, y1 = (int(v) for v in bx.split(",")); sub = w[y0:y1, x0:x1].astype(np.float32)
    k = (sub[..., 1] / (sub[..., 2] + 1) < 0.70).astype(np.uint8)
    k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); k = cv2.dilate(k, np.ones((5, 5), np.uint8))
    m[y0:y1, x0:x1] &= (k * 255)
al = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 2); al[zone == 0] = 0
out = (w * al[..., None] + P * (1 - al[..., None])).round().astype(np.uint8)
for fk in [f for f in a.fromkey.split("|") if f]:
    bx, kp = fk.split(":"); x0, y0, x1, y1 = (int(v) for v in bx.split(",")); K = cv2.imread(kp)
    out[y0:y1, x0:x1] = K[y0:y1, x0:x1]
tmp = os.path.join(os.path.dirname(a.out), "." + os.path.basename(a.out).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, a.out)
dd = np.abs(out.astype(int) - P.astype(int)).max(2)
print("ecc", round(cc, 4), "max diff outside zone", int(dd[zone == 0].max()), "matte %", round(100 * float((al > 0).mean()), 2))
ov = out.copy(); s = al > 0.02; ov[s] = (ov[s] * 0.5 + np.array([0, 0, 255]) * 0.5).astype(np.uint8)
cv2.imwrite(a.out.replace(".png", "-check.jpg"), cv2.resize(np.hstack([out, ov]), None, fx=0.5, fy=0.5))
