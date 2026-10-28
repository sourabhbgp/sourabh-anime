"""Test D: one finished shot from S1-03, drawn our way (traced GP line art + flat fills).
Hold, blink, small rigid head tilt about the neck (eased), hold, second blink. 3 s, 24 fps, on twos.

Changes from test B:
- hair is 2 flat tones (base + one light tone) in large smoothed shapes, not k-means blotches
- small colour regions (< 300 px at 3x) are merged into their neighbour; near-equal colours merged
- eyes are quantized on their own (white, gold iris, pupil, lash, skin) so whites and gold survive
- blink = a skin lid cel slides down over the eye with a lash line on its lower edge (cel method)
- head group (hair, face, ears, eyes, lids) rotates rigidly; body fills are extended under the head
  as an underlay so nothing behind the head is empty when it moves
Writes specs/D.json and out/D/D_bg.png (the frame with the hero inpainted out).
"""
import json, sys
import numpy as np, cv2
from skimage.morphology import skeletonize
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from strokes import to_json, S, catmull, taper

SRC = "/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final/art/graded3/S1-03.png"
X0, Y0, X1, Y1 = 520, 0, 900, 1080
K = 3
OUTDIR = sys.argv[1]  # out/D/
SPEC = sys.argv[2]

def c3(pts):  # source coords -> 3x crop coords
    return [((x - X0) * K, (y - Y0) * K) for x, y in pts]

HEAD_POLY = c3([(640, 60), (680, 12), (750, 2), (800, 12), (852, 60), (848, 128), (816, 140), (806, 150),
                (801, 176), (786, 196), (770, 213), (745, 209), (722, 198), (700, 188), (688, 205), (668, 200),
                (652, 175), (628, 140), (615, 90), (630, 40)])
PIVOT = np.array(c3([(733, 228)])[0], float)
EYES = {
    "L": dict(T=[(715, 149), (724, 150), (734, 152), (744, 154), (753, 157)],
              B=[(715, 152), (722, 161), (732, 164), (742, 165), (753, 160)],
              C=[(718, 157), (726, 160.5), (735, 162), (743, 161.3), (749, 159.5)],
              poly=[(714, 147), (735, 149), (754, 155), (752, 166), (735, 167), (718, 163), (713, 153)]),
    "R": dict(T=[(766, 162), (775, 162), (785, 162), (795, 164)],
              B=[(766, 164), (773, 170), (784, 172), (795, 168)],
              C=[(767, 166), (775, 168.5), (785, 169.5), (794, 167)],
              poly=[(766, 160), (780, 161), (795, 163), (794, 172), (780, 174), (767, 169)]),
}

full_src = cv2.imread(SRC)
src = full_src[Y0:Y1, X0:X1]
up = cv2.resize(src, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4)
bgr = cv2.bilateralFilter(up, 9, 30, 9)
H, W = bgr.shape[:2]
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
sat, val = hsv[..., 1] / 255.0, hsv[..., 2] / 255.0
yy = np.arange(H)[:, None].repeat(W, 1)

def poly_mask(poly, dil=0):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.array(poly, np.int32)], 1)
    if dil:
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * dil + 1, 2 * dil + 1)))
    return m.astype(bool)

head = poly_mask(HEAD_POLY)
eyepoly = {k: poly_mask(c3(e["poly"])) for k, e in EYES.items()}
eyes_any = eyepoly["L"] | eyepoly["R"]

# ---------- hero mask
core = ((sat > 0.22) & (val > 0.2)).astype(np.uint8)
core = cv2.morphologyEx(core, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
dark = (val < 0.24)
near_core = cv2.dilate(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))).astype(bool)
dark = dark & ((yy < 900 * K) | near_core)  # the rug under his feet is dark too: only keep dark next to him there
cand = (core.astype(bool) | dark).astype(np.uint8)
cand = cv2.morphologyEx(cand, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
n, lab, stats, _ = cv2.connectedComponentsWithStats(cand, 8)
keep = np.zeros(n, bool)
for i in range(1, n):
    if stats[i, cv2.CC_STAT_AREA] > 3000 and core[lab == i].sum() > 2000:
        keep[i] = True
hero = keep[lab]
nb, lb = cv2.connectedComponents((~hero).astype(np.uint8), connectivity=4)
border = set(np.unique(np.r_[lb[0], lb[-1], lb[:, 0], lb[:, -1]]).tolist())
holes = (lb > 0) & ~np.isin(lb, list(border))
small_holes = np.zeros_like(holes)
for i in np.unique(lb[holes]):
    if (lb == i).sum() < 4000:  # tiny holes are part of him; big ones (arm loop, between legs) are background
        small_holes |= lb == i
hero = hero | small_holes
cv2.imwrite(OUTDIR + "dbg_hero.png", hero.astype(np.uint8) * 255)

# ---------- background with the hero removed (source res)
m1 = cv2.resize(hero.astype(np.uint8), (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA)
mfull = np.zeros(full_src.shape[:2], np.uint8)
mfull[Y0:Y1, X0:X1] = (m1 > 0).astype(np.uint8)
mfull = cv2.dilate(mfull, np.ones((9, 9), np.uint8))
bg = cv2.inpaint(full_src, mfull * 255, 9, cv2.INPAINT_TELEA)
cv2.imwrite(OUTDIR + "D_bg.png", bg)

# ---------- lines
bh = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
lines = ((bh > 38) | (val < 0.16)) & cv2.dilate(hero.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
lines = cv2.morphologyEx(lines.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
thick = cv2.morphologyEx(lines, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
n2, lab2, st2, _ = cv2.connectedComponentsWithStats(thick, 8)
thick = np.isin(lab2, [i for i in range(1, n2) if st2[i, cv2.CC_STAT_AREA] > 600]).astype(np.uint8)
thin = lines & (1 - cv2.dilate(thick, np.ones((3, 3), np.uint8)))
dist = cv2.distanceTransform(lines, cv2.DIST_L2, 3)
sk = skeletonize(thin > 0)
NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
ys, xs = np.nonzero(sk)
pix = set(zip(ys.tolist(), xs.tolist()))
def nbrs(p):
    return [(p[0] + dy, p[1] + dx) for dy, dx in NB if (p[0] + dy, p[1] + dx) in pix]
deg = {p: len(nbrs(p)) for p in pix}
seen, paths = set(), []
for s0 in [p for p in pix if deg[p] != 2] + [p for p in pix if deg[p] == 2]:
    for nb_ in nbrs(s0):
        e = frozenset((s0, nb_))
        if e in seen:
            continue
        seen.add(e)
        path, prev, cur = [s0, nb_], s0, nb_
        while deg[cur] == 2:
            nxt = [q for q in nbrs(cur) if q != prev]
            if not nxt:
                break
            e = frozenset((cur, nxt[0]))
            if e in seen:
                break
            seen.add(e)
            prev, cur = cur, nxt[0]
            path.append(cur)
            if cur == s0:
                break
        paths.append(path)

def smooth(P, k=2):
    if len(P) < 5:
        return P
    pad = np.vstack([np.repeat(P[:1], k, 0), P, np.repeat(P[-1:], k, 0)])
    ker = np.ones(2 * k + 1) / (2 * k + 1)
    out = np.stack([np.convolve(pad[:, 0], ker, "valid"), np.convolve(pad[:, 1], ker, "valid")], 1)
    out[0], out[-1] = P[0], P[-1]
    return out

INK = (0.09, 0.07, 0.07)
def inside_frac(P, mask):
    xi = np.clip(P[:, 0].round().astype(int), 0, W - 1)
    yi = np.clip(P[:, 1].round().astype(int), 0, H - 1)
    return mask[yi, xi].mean()

eyes_dil = cv2.dilate(eyes_any.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
eyes_near = cv2.dilate(eyes_any.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))).astype(bool)
head_lines, body_lines = [], []
for path in paths:
    if len(path) < 6:
        continue
    P = smooth(np.array([(x, y) for y, x in path], float), 2)
    r = np.array([dist[y, x] for y, x in path], float)
    idx = np.linspace(0, len(P) - 1, max(4, len(P) // 3))
    Pr = np.stack([np.interp(idx, np.arange(len(P)), P[:, 0]), np.interp(idx, np.arange(len(P)), P[:, 1])], 1)
    rr = np.clip(np.interp(idx, np.arange(len(r)), r) * 0.85, 0.6, 6)
    if inside_frac(Pr, eyes_dil) > 0.5:
        continue  # eye interiors are drawn by the eye fills
    if np.hypot(*(Pr.max(0) - Pr.min(0))) < 16 and inside_frac(Pr, eyes_near) > 0.5:
        continue  # tiny loops and specks next to the eyes (read as a ring around a shut eye)
    (head_lines if inside_frac(Pr, head) > 0.5 else body_lines).append(S(Pr, rr, INK, tag="line"))

cnts, _ = cv2.findContours(thick, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
for cn in cnts:
    if cv2.contourArea(cn) < 500:
        continue
    P = cv2.approxPolyDP(cn[:, 0, :].astype(np.float32), 0.8, True)[:, 0, :].astype(float)
    if len(P) >= 3:
        (head_lines if inside_frac(P, head) > 0.5 else body_lines).append(S(P, 1.6, INK, cyclic=True, tag="mass"))

# ---------- flat colour label map
inner = hero & (lines == 0) & ~eyes_any
lab_img = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32)
er = cv2.erode(inner.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)  # avoid edge halos when sampling
NCOL = 14
crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
_, _, centers = cv2.kmeans(lab_img[er], NCOL, None, crit, 3, cv2.KMEANS_PP_CENTERS)
# merge near-equal centres
groups = list(range(NCOL))
for i in range(NCOL):
    for j in range(i):
        if np.linalg.norm(centers[i] - centers[j]) < 12:
            groups[i] = groups[j]
            break
d2 = ((lab_img[inner][:, None, :] - centers[None]) ** 2).sum(-1)
lbl = np.array(groups)[d2.argmin(1)]
labmap = np.full((H, W), -1, np.int32)
labmap[inner] = lbl
# hair: two flat tones in big smooth shapes
head_near = cv2.dilate(head.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))).astype(bool)
hairzone = hero & head_near & (((val < 0.40) & (sat < 0.45)) | ((sat < 0.25) & (val < 0.80))) & ~eyes_any
hz = cv2.morphologyEx(hairzone.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)).astype(bool)
g = cv2.GaussianBlur(gray, (0, 0), 5)
hz_in = cv2.erode(hz.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))).astype(bool)
hair_hi = hz_in & (g > 62)  # sheen only inside the hair mass, never on the rim (rim greys are wall blend)
hair_hi = cv2.morphologyEx(hair_hi.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
hair_hi = cv2.morphologyEx(hair_hi, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))).astype(bool) & hz
n4, l4, st4, _ = cv2.connectedComponentsWithStats(hair_hi.astype(np.uint8), 8)
hair_hi = np.isin(l4, [i for i in range(1, n4) if st4[i, cv2.CC_STAT_AREA] > 1500])
HB, HI = 100, 101
labmap[hz] = HB
labmap[hair_hi] = HI
colors = {}
for c in set(groups):
    colors[c] = (cv2.cvtColor(centers[c].reshape(1, 1, 3).astype(np.uint8), cv2.COLOR_LAB2BGR)[0, 0][::-1] / 255.0).tolist()
hb_col = np.median(up[hz & ~hair_hi & (lines == 0)], 0)[::-1] / 255.0
hi_col = np.median(up[hair_hi & (lines == 0)], 0)[::-1] / 255.0
colors[HB], colors[HI] = hb_col.tolist(), hi_col.tolist()

def fill_nearest(lm, valid):
    known = lm >= 0
    idx = cv2.distanceTransformWithLabels((~known).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]
    ky, kx = np.nonzero(known)
    lut = np.full(idx.max() + 1, -1, np.int32)
    lut[idx[ky, kx]] = lm[ky, kx]
    out = lut[idx]
    out[~valid] = -1
    return out

full = fill_nearest(labmap, hero)
# the shirt navy cluster also caught dark-blue-ish shading inside the black shorts: no navy below the hem
blue = [c for c, v in colors.items() if v[2] - v[0] > 0.05]
full[np.isin(full, blue) & (yy > 548 * K)] = -1
full = fill_nearest(full, hero)
# merge small regions into neighbours (removes halos and specks)
for _ in range(2):
    rm = np.zeros((H, W), bool)
    for c in np.unique(full[full >= 0]):
        n3, l3, st3, _ = cv2.connectedComponentsWithStats((full == c).astype(np.uint8), 8)
        small = [i for i in range(1, n3) if st3[i, cv2.CC_STAT_AREA] < 300]
        if small:
            rm |= np.isin(l3, small)
    full[rm] = -1
    full = fill_nearest(full, hero)

def region_fills(lm, layer, tag, min_area=40):
    out = []
    for c in np.unique(lm[lm >= 0]):
        cnts, _ = cv2.findContours((lm == c).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        for cn in cnts:
            a = cv2.contourArea(cn)
            if a < min_area:
                continue
            P = cv2.approxPolyDP(cn[:, 0, :].astype(np.float32), 0.8, True)[:, 0, :].astype(float)
            if len(P) >= 3:
                out.append((a, [S(P, 0, colors[int(c)], "fill", layer=layer, tag=tag),
                                # same-colour edge stroke: closes the half-pixel gaps between neighbouring
                                # traced regions (they showed the wall through as thin light lines)
                                S(P, 1.3, colors[int(c)], "line", layer=layer, cyclic=True, tag=tag + "_edge")]))
    out.sort(key=lambda t: -t[0])
    return [x for _, f in out for x in f]

# body: labels outside the head, then grown under the head (underlay) up to 60 px
body_lm = full.copy()
body_lm[head] = -1
d_to_body = cv2.distanceTransform((body_lm < 0).astype(np.uint8), cv2.DIST_L2, 5)
body_lm = fill_nearest(body_lm, hero & ((~head) | (d_to_body < 60)))
head_lm = full.copy()
head_lm[~head] = -1
body_fills = region_fills(body_lm, "fill", "body")
head_fills = region_fills(head_lm, "line", "head")

# ---------- eyes: own small palette from the unfiltered upscale
eye_fills = []
for k, e in EYES.items():
    m = eyepoly[k]
    px = up[m].astype(np.float32)
    kk = 6
    _, el, ec = cv2.kmeans(px, kk, None, crit, 5, cv2.KMEANS_PP_CENTERS)
    em = np.full((H, W), -1, np.int32)
    em[m] = el.ravel()
    em = cv2.medianBlur((em + 1).astype(np.uint8), 3).astype(np.int32) - 1
    em[~m] = -1
    for c in range(kk):
        colors[1000 + 10 * ord(k) + c] = (ec[c][::-1] / 255.0).tolist()
    em2 = np.where(em >= 0, em + 1000 + 10 * ord(k), -1)
    eye_fills += region_fills(em2, "line", "eye" + k, min_area=15)

# skin colour for the lid cel: median skin just under each eye
SKIN_LID = {}
for k, e in EYES.items():
    bx = np.array(e["B"])
    sx, sy = int(bx[:, 0].mean()), int(bx[:, 1].max() + 4)
    SKIN_LID[k] = (np.median(up[(sy - Y0) * K - 3:(sy - Y0) * K + 3, (sx - X0) * K - 6:(sx - X0) * K + 6].reshape(-1, 3), 0)[::-1] / 255.0).tolist()

def lids(s):
    """Lid cel at closure s (0 open .. 1 shut): skin shape from lash top down to the lid edge + lash line."""
    out = []
    for k, e in EYES.items():
        T = catmull(c3(e["T"]), 30)
        B = catmull(c3(e["B"]), 30)
        C = catmull(c3(e["C"]), 30)  # the closed-eye line: a gentle downward curve, no upturned ends
        T2 = T + np.array([0, 3.0])  # lash centre sits just under the lash top
        Lc = T2 + s * (C - T2)  # the lash travels with the lid edge
        if s > 0:
            top = T - np.array([0, 5.0])  # above the old lash so it is fully covered
            bottom = Lc + np.array([0, 1.5])
            if s >= 1:  # shut: skin covers the whole opening and the lower lashes
                bottom = np.maximum(B + np.array([0, 2.5 * K]), Lc + 1.5)
            out.append(S(np.vstack([top, bottom[::-1]]), 0, SKIN_LID[k], "fill", layer="line", tag="lid" + k))
            if s >= 1:  # and the whole traced eye area, so no corner speck of iris or lash survives
                out.append(S(np.array(c3(e["poly"]), float), 0, SKIN_LID[k], "fill", layer="line", tag="lidp" + k))
                out.append(S(np.array(c3(e["poly"]), float), 1.3, SKIN_LID[k], "line", layer="line", cyclic=True, tag="lidpe" + k))
        rmax = 4.2 - 0.6 * s
        out.append(S(Lc, taper(30, rmax, 0.5, power=0.8, bias=0.5 if s >= 1 else 0.65), INK, layer="line", tag="lash" + k))
    return out

def rotate(strokes, deg):
    if not deg:
        return strokes
    a = np.radians(deg)
    R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    return [dict(s, pts=(s["pts"] - PIVOT) @ R.T + PIVOT) for s in strokes]

# ---------- timeline: 36 drawings on twos = 72 frames = 3 s
ND = 36
blink = np.zeros(ND)
for start in (6, 27):
    for i, sv in enumerate([0.5, 1.0, 1.0, 0.6, 0.25]):
        blink[start + i] = sv
tilt = np.zeros(ND)
t0, t1, ANG = 12, 22, 3.5  # clockwise (top of head toward the raised hand), eased in and out
for d in range(ND):
    u = np.clip((d - t0) / (t1 - t0), 0, 1)
    tilt[d] = ANG * (u * u * (3 - 2 * u))

for s in body_lines:
    s["layer"] = "shadow"
frames = []
for d in range(ND):
    headgroup = head_fills + eye_fills + lids(blink[d]) + head_lines
    strokes = body_fills + body_lines + rotate(headgroup, tilt[d])
    frames.append({"frame": d + 1, "strokes": to_json(strokes)})
json.dump({"W": W, "H": H, "out": OUTDIR + "gp_", "transparent": True, "percent": 150,
           "frames": frames, "frame_end": ND}, open(SPEC, "w"))
json.dump({"blink": blink.tolist(), "tilt": tilt.tolist()}, open(OUTDIR + "timeline.json", "w"))
print(f"{W}x{H}: body fills {len(body_fills)} body lines {len(body_lines)} head fills {len(head_fills)} "
      f"eye fills {len(eye_fills)} head lines {len(head_lines)}")
