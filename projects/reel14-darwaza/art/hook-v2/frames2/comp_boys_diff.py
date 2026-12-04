"""H8: paste only the boys (+ shadows) of a Codex lane drawing onto the locked H8-clean plate, by difference.
usage: comp_boys_diff.py PLATE EDIT OUT BOXES [THR]   (boxes = one per boy, plate coords; largest diff component per box)"""
import cv2, numpy as np, sys, os
plate_p, edit_p, out_p, bx = sys.argv[1:5]; thr = int(sys.argv[5]) if len(sys.argv) > 5 else 60
P = cv2.imread(plate_p); E = cv2.imread(edit_p); H, W = P.shape[:2]
if E.shape[:2] != (H, W): E = cv2.resize(E, (W, H), interpolation=cv2.INTER_LANCZOS4)
reg = np.zeros((H, W), np.uint8); reg[:700] = 255
if os.environ.get("REG"):
    reg[:] = 0
    for b in os.environ["REG"].split(";"):
        x0, y0, x1, y1 = (int(v) for v in b.split(",")); reg[y0:y1, x0:x1] = 255
    for b in bx.split(";"):
        x0, y0, x1, y1 = (int(v) for v in b.split(",")); reg[y0:y1, x0:x1] = 0
A = np.eye(2, 3, dtype=np.float32)
cc, A = cv2.findTransformECC(cv2.cvtColor(P, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255,
                             cv2.cvtColor(E, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, A, cv2.MOTION_AFFINE,
                             (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), reg, 5)
print("ecc", round(cc, 4))
Wd = cv2.warpAffine(E, A, (W, H), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
if os.environ.get('SAVEWARP'): cv2.imwrite(os.environ['SAVEWARP'], Wd)
d = cv2.GaussianBlur(np.abs(Wd.astype(int) - P.astype(int)).sum(2).astype(np.float32), (0, 0), 1.5)
lab = np.zeros((H, W), np.uint8)
cuts = [c for c in (sys.argv[6] if len(sys.argv) > 6 else "").split("|") if c]
for k, b in enumerate(bx.split(";"), 1):
    x0, y0, x1, y1 = (int(v) for v in b.split(","))
    s = (d[y0:y1, x0:x1] > thr).astype(np.uint8)
    s = cv2.morphologyEx(s, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int((os.environ.get("CLOSE", "11").split(",") * 9)[k - 1]),) * 2))
    n, l, st, _ = cv2.connectedComponentsWithStats(s)
    keep = max(range(1, n), key=lambda i: st[i, 4]); c = (l == keep).astype(np.uint8)
    ff = np.pad(c, 1); cv2.floodFill(ff, None, (0, 0), 1); holes = (1 - ff[1:-1, 1:-1]).astype(np.uint8)
    hm = int((os.environ.get("HOLEMAX", "1000000000").split(",") * 9)[k - 1])
    nh, lh, sth, _ = cv2.connectedComponentsWithStats(holes)
    for i in range(1, nh):
        if sth[i, 4] <= hm: c[lh == i] = 1
    c = cv2.dilate(c, np.ones((5, 5), np.uint8))
    for cu in cuts:
        kk, bb = cu.split(":")
        if int(kk) == k:
            cx0, cy0, cx1, cy1 = (int(v) for v in bb.split(","))
            c[max(cy0 - y0, 0):max(cy1 - y0, 0), max(cx0 - x0, 0):max(cx1 - x0, 0)] = 0
    for kb in [e for e in os.environ.get("KEYCOL", "").split("|") if e]:
        kk, bb = kb.split(":")
        if int(kk) == k:   # inside this box keep only skin / shirt-blue / dark ink, drop wood, stone, wall
            cx0, cy0, cx1, cy1 = (int(v) for v in bb.split(","))
            labc = cv2.cvtColor(Wd[cy0:cy1, cx0:cx1], cv2.COLOR_BGR2LAB).astype(int)
            Lc, ac, bc = labc[..., 0], labc[..., 1], labc[..., 2]
            ok = ((Lc > 120) & (bc > 150) & (ac > 135)) | (bc < 118) | (Lc < 45)
            sub = c[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0]
            sub[~ok] = 0
    for af in [e for e in os.environ.get("ARMFLOOD", "").split("|") if e]:
        kk, bb, sd = af.split(":")
        if int(kk) == k:   # inside this box: the limb by an ink-bounded flood from seeds, plus the blue shirt
            cx0, cy0, cx1, cy1 = (int(v) for v in bb.split(","))
            sub = Wd[cy0:cy1, cx0:cx1]; hh, ww = sub.shape[:2]
            Lc = cv2.cvtColor(sub, cv2.COLOR_BGR2LAB)[..., 0]; bc = cv2.cvtColor(sub, cv2.COLOR_BGR2LAB)[..., 2].astype(int)
            fl = np.zeros((hh, ww), np.uint8)
            for pt in sd.split(";"):
                px, py = (int(v) for v in pt.split(","))
                ffm = np.zeros((hh + 2, ww + 2), np.uint8); ffm[1:-1, 1:-1] = (Lc < 70)
                cv2.floodFill(cv2.bilateralFilter(sub, 5, 25, 5), ffm, (px - cx0, py - cy0), 0, (14,) * 3, (14,) * 3, cv2.FLOODFILL_MASK_ONLY | (255 << 8) | 4)
                fl |= (ffm[1:-1, 1:-1] == 255).astype(np.uint8)
            fl = cv2.morphologyEx(fl, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
            keep = fl | (bc < 118).astype(np.uint8)
            keep = cv2.dilate(keep, np.ones((5, 5), np.uint8))
            sub_c = c[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0]
            sub_c[:] = sub_c & keep
    n2, l2, st2, _ = cv2.connectedComponentsWithStats(c)
    c = (l2 == max(range(1, n2), key=lambda i: st2[i, 4])).astype(np.uint8)
    lab[y0:y1, x0:x1][c > 0] = k
    yy, xx = np.where(lab == k); print("boy", k, "x", xx.min(), xx.max(), "y", yy.min(), yy.max())
alpha = cv2.GaussianBlur((lab > 0).astype(np.float32), (0, 0), 1.5); alpha[lab == 0] = 0
out = (Wd * alpha[..., None] + P * (1 - alpha[..., None])).round().astype(np.uint8)
tmp = os.path.join(os.path.dirname(out_p), "." + os.path.basename(out_p).replace(".png", ".tmp.png"))
cv2.imwrite(tmp, out); os.replace(tmp, out_p); cv2.imwrite(out_p.replace(".png", "-mask.png"), lab)
print("max diff outside matte", int(np.abs(out.astype(int) - P.astype(int)).max(axis=2)[alpha == 0].max()))
ov = out.copy(); ov[lab > 0] = (ov[lab > 0] * 0.5 + np.array([0, 0, 255]) * 0.5).astype(np.uint8)
cv2.imwrite(os.environ.get("CHK", "/tmp/x.jpg"), np.hstack([out[780:1400, 200:941], ov[780:1400, 200:941]]))
