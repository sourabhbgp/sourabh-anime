"""Opening layers (2026-11-09 v3). Run with an OpenCV python (~/Desktop/blender-experiments/.venv/bin/python).
In: board/chatgpt/s1-opening/{D1,D1-x2,D2,D2-x2,D3-raw2,D4-leaves}.png, s1-polish/K-03t1__closed.png
Out (this folder): W1.png (D1 x2 RGBA, panes cut), W2.png (D2 warped into D1 x4 coords, colour matched, RGBA),
D3.png (room plate in K-03t1 px, K pasted unchanged), LV.png (leaves), RF.png (reflection), geom.json"""
import cv2, numpy as np, json, os
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../../..")
A = f"{P}/board/chatgpt/s1-opening"
rd = lambda n: cv2.imread(f"{A}/{n}", cv2.IMREAD_UNCHANGED)

def key_alpha(im):
    """hole alpha (1 = glass) from the flat green, and the colour unmixed from green on the edge"""
    f = im[..., :3].astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]
    gr = g - np.maximum(r, b)
    a = np.clip((gr - 30) / 150, 0, 1)
    key = np.array([0, 255, 0], np.float32)
    un = (f - a[..., None] * key) / np.maximum(1 - a[..., None], 1e-3)
    un = np.clip(un, 0, 255)
    # despill the 2 px rim outside the hole
    rim = cv2.dilate((gr > 12).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    un[..., 1] = np.where(rim, np.minimum(un[..., 1], (un[..., 0] + un[..., 2]) / 2 + 6), un[..., 1])
    return un, a

def pane_quads(im, sx):
    """the 3 pane quads (sub-pixel, line fits), coords divided by sx (image px per D1-original px)"""
    f = im[..., :3].astype(int); m = ((f[..., 1] - np.maximum(f[..., 0], f[..., 2])) > 120).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    quads = []
    for i in range(1, n):
        if st[i, 4] < 2000 * sx * sx / 4: continue
        cs, _ = cv2.findContours((lab == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        c = cs[0].reshape(-1, 2).astype(np.float32)
        ap = cv2.approxPolyDP(cs[0], 3 * sx, True).reshape(-1, 2).astype(np.float32)
        if len(ap) != 4: ap = cv2.boxPoints(cv2.minAreaRect(cs[0])).astype(np.float32)
        # order TL TR BR BL
        s = ap.sum(1); d = ap[:, 0] - ap[:, 1]
        ap = np.array([ap[np.argmin(s)], ap[np.argmax(d)], ap[np.argmax(s)], ap[np.argmin(d)]])
        lines = []
        for k in range(4):
            p, q = ap[k], ap[(k + 1) % 4]; L = np.linalg.norm(q - p); u = (q - p) / L; nrm = np.array([-u[1], u[0]])
            t = (c - p) @ u; dd = (c - p) @ nrm
            sel = (t > 0.15 * L) & (t < 0.85 * L) & (np.abs(dd) < 3 * sx)
            vx, vy, x0, y0 = cv2.fitLine(c[sel], cv2.DIST_HUBER, 0, 0.01, 0.01).ravel()
            lines.append((np.array([x0, y0]), np.array([vx, vy])))
        cor = []
        for k in range(4):
            (p1, d1), (p2, d2) = lines[k - 1], lines[k]
            M = np.array([d1, -d2]).T; ts = np.linalg.solve(M, p2 - p1); cor.append(p1 + ts[0] * d1)
        # contour px are the green px; the true edge is half a px outside
        cor = np.array(cor); cen = cor.mean(0); cor = cen + (cor - cen) * (1 + 0.5 / np.linalg.norm(cor - cen, axis=1, keepdims=True))
        quads.append((cor / sx).tolist())
    quads.sort(key=lambda q: q[0][0])
    return quads

g = {}
D1o, D1x, D2o, D2x = rd("D1.png"), rd("D1-x2.png"), rd("D2.png"), rd("D2-x2.png")
q1 = pane_quads(D1x, 2.0); q2 = pane_quads(D2x, 2.0)          # q2 in D2-original px
q1o = pane_quads(D1o, 1.0)
print("D1 panes (x2 fit):", np.round(q1, 1).tolist()); print("D1 panes (orig fit) diff px:", np.abs(np.array(q1) - np.array(q1o)).max().round(2))
print("D2 panes:", np.round(q2, 1).tolist())
g["panes_D1"] = q1
# D2 -> D1 homography on the 12 pane corners
src = np.float32(q2).reshape(-1, 2); dst = np.float32(q1).reshape(-1, 2)
Hm, _ = cv2.findHomography(src, dst, 0)
res = np.linalg.norm(cv2.perspectiveTransform(src[None], Hm)[0] - dst, axis=1)
print("D2->D1 homography corner residual (D1 px): max %.2f mean %.2f" % (res.max(), res.mean()))
g["H_D2_D1"] = Hm.tolist(); g["H_resid_D1px"] = [float(res.max()), float(res.mean())]
# W1: D1 x2 with holes
un, a = key_alpha(D1x)
yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
bx = np.array(q1).reshape(-1, 2) * 2; x0, y0 = bx.min(0) - 12; x1, y1 = bx.max(0) + 12
a[~((xx > x0) & (xx < x1) & (yy > y0) & (yy < y1))] = 0
W1 = np.dstack([un, (1 - a) * 255]).astype(np.uint8); cv2.imwrite(f"{H}/W1.png", W1)
# verify key matte vs polygons
pm = np.zeros(a.shape, np.uint8)
for q in q1: cv2.fillPoly(pm, [np.int32(np.array(q) * 2 * 16)], 1, cv2.LINE_8, shift=4)
iou = ((a > 0.5) & (pm > 0)).sum() / ((a > 0.5) | (pm > 0)).sum(); print("D1 key matte vs polygons IoU %.4f" % iou); g["iou_D1"] = float(iou)
# W2: D2 x2 keyed, warped into D1 x4 coords over the D2 footprint
un2, a2 = key_alpha(D2x)
c2 = np.float32([[0, 0], [941, 0], [941, 1672], [0, 1672]])
fp = cv2.perspectiveTransform(c2[None], Hm)[0]; print("D2 footprint in D1 px:", fp.round(1).tolist())
X0, Y0 = np.floor(fp.min(0)) - 2; X1, Y1 = np.ceil(fp.max(0)) + 2
S4 = 4.0
T = np.array([[S4, 0, -X0 * S4], [0, S4, -Y0 * S4], [0, 0, 1]]) @ Hm @ np.diag([0.5, 0.5, 1])   # D2x2 px -> W2 px
size = (int((X1 - X0) * S4), int((Y1 - Y0) * S4))
pre = np.dstack([un2 * (1 - a2[..., None]), (1 - a2)]).astype(np.float32)     # premultiplied, alpha = wall
wp = cv2.warpPerspective(pre, T, size, flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, -1))
valid = cv2.warpPerspective(np.ones(D2x.shape[:2], np.float32), T, size, flags=cv2.INTER_LINEAR)
al = np.clip(wp[..., 3], 0, 1); col = wp[..., :3] / np.maximum(al[..., None], 1e-3)
# colour match to D1 (low frequency gain map on the wall)
D1up = cv2.resize(cv2.cvtColor(W1, cv2.COLOR_BGRA2BGR).astype(np.float32), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
d1c = D1up[int(Y0 * 4):int(Y0 * 4) + size[1], int(X0 * 4):int(X0 * 4) + size[0]]
w = ((al > 0.99) & (valid > 0.99)).astype(np.float32)
w1 = (cv2.resize(W1[..., 3], None, fx=2, fy=2)[int(Y0 * 4):int(Y0 * 4) + size[1], int(X0 * 4):int(X0 * 4) + size[0]] > 250).astype(np.float32)
w *= w1
sig = 60
num = cv2.GaussianBlur(d1c * w[..., None], (0, 0), sig); den = cv2.GaussianBlur(col * w[..., None], (0, 0), sig)
gain = np.clip(num / np.maximum(den, 1), 0.75, 1.33)
glob = (d1c * w[..., None]).sum((0, 1)) / (col * w[..., None]).sum((0, 1)); print("D2 global gains BGR", glob.round(3))
g["D2_global_gain_bgr"] = glob.tolist()
col2 = np.clip(col * gain, 0, 255)
mb = lambda x: (x * w[..., None]).sum((0, 1)) / w.sum()
print("wall mean BGR  D1 %s  D2 raw %s  D2 matched %s" % (mb(d1c).round(1), mb(col).round(1), mb(col2).round(1)))
a_out = al * np.clip(valid, 0, 1)
W2 = np.dstack([col2, a_out * 255]).astype(np.uint8)
# the hole stays a hole: alpha in the panes stays 0 but outside D2 footprint alpha is 0 too, so keep a validity mask
cv2.imwrite(f"{H}/W2.png", W2); cv2.imwrite(f"{H}/W2valid.png", (np.clip(valid, 0, 1) * 255).astype(np.uint8))
g["W2_origin_D1px"] = [float(X0), float(Y0)]; g["W2_scale"] = S4
# D3 room plate: K pasted unchanged into the registered outpaint
K = rd("../s1-polish/K-03t1__closed.png")[..., :3]; R = rd("D3-raw2.png")[..., :3]
s = cv2.SIFT_create(); gy = lambda x: cv2.cvtColor(x, cv2.COLOR_BGR2GRAY)
k1, d1 = s.detectAndCompute(gy(K), None); k2, d2 = s.detectAndCompute(gy(R), None)
mm = cv2.BFMatcher().knnMatch(d1, d2, k=2); good = [p for p, q in mm if p.distance < 0.7 * q.distance]
sp = np.float32([k1[p.queryIdx].pt for p in good]); dp = np.float32([k2[p.trainIdx].pt for p in good])
Aff, inl = cv2.estimateAffinePartial2D(dp, sp, method=cv2.RANSAC, ransacReprojThreshold=2)
OX, OY = 430, 64
Aff[:, 2] += [OX, OY]
big = cv2.warpAffine(R, Aff, (1800, 1800), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
reg = big[OY:OY + 1672, OX:OX + 941]
# colour-match the outpaint to K on a band just inside K's border
band = np.zeros((1672, 941), np.float32); band[:] = 1; band[60:-60, 60:-60] = 0
gk = (K.astype(np.float32) * band[..., None]).sum((0, 1)) / (reg * band[..., None]).sum((0, 1)); print("outpaint gain to K", gk.round(3))
big *= gk
reg = reg * gk
# seam alignment: dense flow K -> outpaint inside K, extended outward and decaying, then the outpaint is remapped so its
# lines meet K's lines at the border; a low-frequency colour gain is extended the same way
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
Fl = dis.calc(gy(K), gy(np.clip(reg, 0, 255).astype(np.uint8)), None)
Mk = np.zeros((1800, 1800), np.float32); Fc = np.zeros((1800, 1800, 2), np.float32); Gc = np.zeros((1800, 1800, 3), np.float32)
bandm = np.zeros((1672, 941), np.float32); bandm[:] = 1; bandm[50:-50, 50:-50] = 0
Mk[OY:OY + 1672, OX:OX + 941] = bandm; Fc[OY:OY + 1672, OX:OX + 941] = Fl * bandm[..., None]
lg = np.log(np.maximum(cv2.GaussianBlur(K.astype(np.float32), (0, 0), 12), 1) / np.maximum(cv2.GaussianBlur(reg.astype(np.float32), (0, 0), 12), 1))
Gc[OY:OY + 1672, OX:OX + 941] = lg * bandm[..., None]
def extend(F, sig=40):
    num = cv2.GaussianBlur(F, (0, 0), sig); den = cv2.GaussianBlur(Mk, (0, 0), sig)
    return num / np.maximum(den, 1e-4)[..., None]
inK = np.zeros((1800, 1800), np.uint8); inK[OY:OY + 1672, OX:OX + 941] = 1
dist = cv2.distanceTransform(1 - inK, cv2.DIST_L2, 5)
dec = np.exp(-dist / 160)[..., None]
Fe = extend(Fc) * dec; Ge = extend(Gc) * dec
yy, xx = np.mgrid[:1800, :1800].astype(np.float32)
big = cv2.remap(big, xx + Fe[..., 0], yy + Fe[..., 1], cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
big = big * np.exp(np.clip(Ge, -0.3, 0.3))
reg = big[OY:OY + 1672, OX:OX + 941]
print("seam flow at the K border: median %.2f px" % np.median(np.linalg.norm(Fl[bandm > 0], axis=1)))
FE = 18                                                           # feather inside K's border (outside the shot-0 crop)
# K pixels exact from 23 px inside; shot 0 at z 1.048 crops 21 px left/right and 38 px top/bottom
m = np.clip((np.minimum.reduce([np.arange(941)[None, :].repeat(1672, 0), (940 - np.arange(941))[None, :].repeat(1672, 0),
                                np.arange(1672)[:, None].repeat(941, 1), (1671 - np.arange(1672))[:, None].repeat(941, 1)]) - 2) / 18.0, 0, 1)
m = m * m * (3 - 2 * m)
big[OY:OY + 1672, OX:OX + 941] = K * m[..., None] + reg * (1 - m[..., None])
cv2.imwrite(f"{H}/D3.png", np.clip(big, 0, 255).astype(np.uint8))
g["D3_K_offset"] = [OX, OY]; g["D3_size"] = [1800, 1800]; g["D3_inliers"] = int(inl.sum())
# leaves and reflection
cv2.imwrite(f"{H}/LV.png", rd("D4-leaves.png"))
top = cv2.flip(D1o[0:500, :, :3], 0)
rf = cv2.GaussianBlur(cv2.resize(top, (int((x1 - x0)), int((y1 - y0)))), (0, 0), 10)
cv2.imwrite(f"{H}/RF.png", rf); g["RF_box_D1x2"] = [float(x0), float(y0), float(x1), float(y1)]
json.dump(g, open(f"{H}/geom.json", "w"), indent=1)
print("ok")

# ---- D3 taller (2026-11-09): the vertical outpaint D3v-raw (x2 ESRGAN) behind D3, D3 pasted with its K offset ----
D3a = cv2.imread(f"{H}/D3.png").astype(np.float32)
V = rd("D3v-x2.png")[..., :3]
TOP = 450; CH = 2700
k1, d1 = s.detectAndCompute(gy(D3a.astype(np.uint8)), None); k2, d2 = s.detectAndCompute(gy(V), None)
mm = cv2.BFMatcher().knnMatch(d1, d2, k=2); good = [p for p, q in mm if p.distance < 0.7 * q.distance]
sp = np.float32([k1[p.queryIdx].pt for p in good]); dp = np.float32([k2[p.trainIdx].pt for p in good])
Av, inl = cv2.estimateAffinePartial2D(dp, sp, method=cv2.RANSAC, ransacReprojThreshold=2); print("D3v affine", Av.round(4).tolist(), int(inl.sum()))
Av[1, 2] += TOP
bigv = cv2.warpAffine(V, Av, (1800, CH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
regv = bigv[TOP:TOP + 1800]
gv = (D3a * 1).reshape(-1, 3).mean(0) / regv.reshape(-1, 3).mean(0); print("D3v gain", gv.round(3))
bigv *= gv; regv = bigv[TOP:TOP + 1800]
Fl = dis.calc(gy(D3a.astype(np.uint8)), gy(np.clip(regv, 0, 255).astype(np.uint8)), None)
Mk = np.zeros((CH, 1800), np.float32); Fc = np.zeros((CH, 1800, 2), np.float32); Gc = np.zeros((CH, 1800, 3), np.float32)
bandm = np.zeros((1800, 1800), np.float32); bandm[:60] = 1; bandm[-60:] = 1
Mk[TOP:TOP + 1800] = bandm; Fc[TOP:TOP + 1800] = Fl * bandm[..., None]
lg = np.log(np.maximum(cv2.GaussianBlur(D3a, (0, 0), 12), 1) / np.maximum(cv2.GaussianBlur(regv, (0, 0), 12), 1))
Gc[TOP:TOP + 1800] = lg * bandm[..., None]
inK = np.zeros((CH, 1800), np.uint8); inK[TOP:TOP + 1800] = 1
dist = cv2.distanceTransform(1 - inK, cv2.DIST_L2, 5); dec = np.exp(-dist / 200)[..., None]
Fe = extend(Fc) * dec; Ge = extend(Gc) * dec
yy, xx = np.mgrid[:CH, :1800].astype(np.float32)
bigv = cv2.remap(bigv, xx + Fe[..., 0], yy + Fe[..., 1], cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE) * np.exp(np.clip(Ge, -0.3, 0.3))
yv = np.arange(1800)[:, None].repeat(1800, 1); dm = np.minimum(yv, 1799 - yv).astype(np.float32)
mv = np.clip((dm - 2) / 24.0, 0, 1); mv = (mv * mv * (3 - 2 * mv))[..., None]
bigv[TOP:TOP + 1800] = D3a * mv + bigv[TOP:TOP + 1800] * (1 - mv)
# the outpaint drew a second fan canopy and a light patch above the real one: paint plain ceiling there
hole = np.zeros((CH, 1800), np.float32); hole[280:512, 880:1090] = 1
lum = cv2.cvtColor(np.clip(bigv, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
srcw = ((1 - hole) * (lum > 150)).astype(np.float32)
fill = cv2.GaussianBlur(bigv * srcw[..., None], (0, 0), 45) / np.maximum(cv2.GaussianBlur(srcw, (0, 0), 45), 1e-4)[..., None]
hm = cv2.GaussianBlur(hole, (0, 0), 6)[..., None]
bigv = bigv * (1 - hm) + fill * hm
cv2.imwrite(f"{H}/D3.png", np.clip(bigv, 0, 255).astype(np.uint8))
g["D3_K_offset"] = [OX, OY + TOP]; g["D3_size"] = [1800, CH]
json.dump(g, open(f"{H}/geom.json", "w"), indent=1)
print("D3 tall ok")
