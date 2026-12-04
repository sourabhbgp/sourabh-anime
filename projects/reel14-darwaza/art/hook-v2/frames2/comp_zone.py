"""Paste the changed part of a Codex edit onto its locked base, pixel-identical outside the matte.
usage: comp_zone.py BASE EDIT OUT --zone x0,y0,x1,y1[;...] [--reg x0,y0,x1,y1;...] [--thr 28] [--grow 9] [--minarea 1500]
                    [--keep x0,y0,x1,y1;...]   (boxes forced fully into the matte, inside the zone)
- EDIT is registered to BASE by ECC (affine) on the --reg boxes (set only; default: everything outside the zone).
- matte = |EDIT - BASE| > thr inside the zone boxes, closed, holes filled, small bits dropped, grown, feathered 2.5 px.
- OUT written as .tmp then renamed. Prints the ECC score and the max diff outside the matte (must be 0).
- Writes OUT-check.jpg (result | matte overlay) in the scratch folder given by $CHECKDIR (default: next to EDIT)."""
import cv2, numpy as np, sys, os, argparse

ap = argparse.ArgumentParser()
ap.add_argument("base"); ap.add_argument("edit"); ap.add_argument("out")
ap.add_argument("--zone", required=True); ap.add_argument("--reg", default="")
ap.add_argument("--thr", type=int, default=28); ap.add_argument("--grow", type=int, default=9)
ap.add_argument("--minarea", type=int, default=1500); ap.add_argument("--keep", default="")
ap.add_argument("--noreg", action="store_true")
a = ap.parse_args()

boxes = lambda s: [tuple(int(v) for v in b.split(",")) for b in s.split(";") if b.strip()]
base = cv2.imread(a.base); ed = cv2.imread(a.edit)
H, W = base.shape[:2]
if ed.shape[:2] != (H, W):
    print("resize edit", ed.shape[:2], "->", (H, W)); ed = cv2.resize(ed, (W, H), interpolation=cv2.INTER_LANCZOS4)
zone = np.zeros((H, W), np.uint8)
for x0, y0, x1, y1 in boxes(a.zone): zone[y0:y1, x0:x1] = 255
if a.noreg:
    w = ed; print("no registration")
else:
    reg = np.zeros((H, W), np.uint8)
    if a.reg:
        for x0, y0, x1, y1 in boxes(a.reg): reg[y0:y1, x0:x1] = 255
    else:
        reg[:] = 255; reg[zone > 0] = 0
    g1 = cv2.cvtColor(ed, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g2 = cv2.cvtColor(base, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    A = np.eye(2, 3, dtype=np.float32)
    cc, A = cv2.findTransformECC(g2, g1, A, cv2.MOTION_AFFINE,
                                 (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), reg, 5)
    print("ecc", round(cc, 4), np.round(A, 4).tolist())
    w = cv2.warpAffine(ed, A, (W, H), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
d = cv2.GaussianBlur(np.abs(w.astype(np.int16) - base.astype(np.int16)).max(axis=2).astype(np.uint8), (0, 0), 2)
outside = d[zone == 0]
print("set diff outside zone: mean", round(float(outside.mean()), 2), "p99", int(np.percentile(outside, 99)))
mask = ((d > a.thr) & (zone > 0)).astype(np.uint8) * 255
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
mask = np.zeros_like(mask); cv2.drawContours(mask, [c for c in cnts if cv2.contourArea(c) > a.minarea], -1, 255, -1)
for x0, y0, x1, y1 in boxes(a.keep): mask[y0:y1, x0:x1] = 255
if a.grow: mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (a.grow, a.grow)))
mask = cv2.bitwise_and(mask, zone)
alpha = cv2.GaussianBlur(mask.astype(np.float32) / 255, (0, 0), 2.5); alpha[zone == 0] = 0
out = (w * alpha[..., None] + base * (1 - alpha[..., None])).round().astype(np.uint8)
d0 = cv2.imencode(".png", out)[1]
tmp = os.path.join(os.path.dirname(a.out) or ".", "." + os.path.basename(a.out).replace(".png", ".tmp.png"))
open(tmp, "wb").write(d0.tobytes()); os.replace(tmp, a.out)
print("max diff outside matte", int(np.abs(out.astype(int) - base.astype(int)).max(axis=2)[alpha == 0].max()),
      "matte %", round(100 * float((alpha > 0).mean()), 2))
ov = base.copy(); sel = alpha > 0.02
ov[sel] = (ov[sel] * 0.5 + np.array([0, 0, 255]) * 0.5).astype(np.uint8)
cd = os.environ.get("CHECKDIR", os.path.dirname(a.edit))
cv2.imwrite(os.path.join(cd, os.path.basename(a.out).replace(".png", "-check.jpg")),
            cv2.resize(np.hstack([out, ov]), None, fx=0.5, fy=0.5))
