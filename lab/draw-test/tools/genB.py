"""Test B: trace our hero (S1-03) into Grease Pencil strokes.
Lines: dark-line mask -> skeleton (centerline) -> polylines with width from the distance transform.
Thick dark masses (hair, dark shirt seams wider than a line) are not skeletonized: their contour
becomes a closed line and their colour becomes a fill.
Fills: k-means flat colours over the hero's non-line pixels -> region contours -> GP fill strokes.
Writes specs/B.json (+ an npz of the stroke data used by test C) and debug masks.
"""
import json, sys
import numpy as np, cv2
from skimage.morphology import skeletonize
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from strokes import to_json, S, resample

SRC = "/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final/art/graded3/S1-03.png"
X0, Y0, X1, Y1 = 540, 20, 880, 560
K = 3  # upscale
OUT = sys.argv[1]
SPEC = sys.argv[2]

bgr = cv2.imread(SRC)[Y0:Y1, X0:X1]
bgr = cv2.resize(bgr, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4)
bgr = cv2.bilateralFilter(bgr, 9, 30, 9)
H, W = bgr.shape[:2]
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
sat, val = hsv[..., 1] / 255.0, hsv[..., 2] / 255.0

# --- hero mask: saturated core (skin, shirt, collar) + dark parts touching it (hair, outlines)
core = (sat > 0.22) & (val > 0.2)
core = cv2.morphologyEx(core.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
dark = (val < 0.24).astype(np.uint8)
cand = ((core > 0) | (dark > 0)).astype(np.uint8)
cand = cv2.morphologyEx(cand, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
n, lab, stats, _ = cv2.connectedComponentsWithStats(cand, 8)
keep = np.zeros(n, bool)
for i in range(1, n):
    if stats[i, cv2.CC_STAT_AREA] > 2000 and (core[lab == i].sum() > 500):
        keep[i] = True
hero = keep[lab]
# fill holes
nb, lb = cv2.connectedComponents((~hero).astype(np.uint8), connectivity=4)
border = set(np.unique(np.r_[lb[0], lb[-1], lb[:, 0], lb[:, -1]]).tolist())
hero = hero | ((lb > 0) & ~np.isin(lb, list(border)))
cv2.imwrite(OUT + "dbg_hero.png", hero.astype(np.uint8) * 255)

# --- line mask: locally dark (blackhat) or absolutely dark
bh = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
lines = ((bh > 38) | (val < 0.16)) & cv2.dilate(hero.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
lines = cv2.morphologyEx(lines.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
# thick masses (hair etc.): survive an opening wider than any line
thick = cv2.morphologyEx(lines, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
n2, lab2, st2, _ = cv2.connectedComponentsWithStats(thick, 8)
thick = np.isin(lab2, [i for i in range(1, n2) if st2[i, cv2.CC_STAT_AREA] > 600]).astype(np.uint8)
thin = lines & (1 - cv2.dilate(thick, np.ones((3, 3), np.uint8)))
cv2.imwrite(OUT + "dbg_lines.png", (1 - lines) * 255)
cv2.imwrite(OUT + "dbg_thick.png", (1 - thick) * 255)

# --- centerlines
dist = cv2.distanceTransform(lines, cv2.DIST_L2, 3)
sk = skeletonize(thin > 0)
NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
ys, xs = np.nonzero(sk)
pix = set(zip(ys.tolist(), xs.tolist()))
def nbrs(p):
    return [(p[0] + dy, p[1] + dx) for dy, dx in NB if (p[0] + dy, p[1] + dx) in pix]
deg = {p: len(nbrs(p)) for p in pix}
visited_edges = set()
paths = []
starts = [p for p in pix if deg[p] != 2] + [p for p in pix if deg[p] == 2]
for s in starts:
    for nb in nbrs(s):
        e = frozenset((s, nb))
        if e in visited_edges:
            continue
        path = [s, nb]
        visited_edges.add(e)
        prev, cur = s, nb
        while deg[cur] == 2:
            nxt = [q for q in nbrs(cur) if q != prev]
            if not nxt:
                break
            e = frozenset((cur, nxt[0]))
            if e in visited_edges:
                break
            visited_edges.add(e)
            prev, cur = cur, nxt[0]
            path.append(cur)
            if cur == s:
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

INK = (0.10, 0.08, 0.08)
line_strokes = []
for path in paths:
    if len(path) < 6:
        continue
    P = np.array([(x, y) for y, x in path], float)
    r = np.array([dist[y, x] for y, x in path], float)
    P = smooth(P, 2)
    n_out = max(4, int(len(P) / 3))
    idx = np.linspace(0, len(P) - 1, n_out)
    Pr = np.stack([np.interp(idx, np.arange(len(P)), P[:, 0]), np.interp(idx, np.arange(len(P)), P[:, 1])], 1)
    rr = np.interp(idx, np.arange(len(r)), r)
    rr = np.clip(rr * 0.85, 0.6, 6)
    line_strokes.append(S(Pr, rr, INK, tag="line"))

# --- fills: k-means flat colours over non-line hero pixels
inner = hero & (lines == 0)
pix_bgr = bgr[inner].astype(np.float32)
NCOL = 12
crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
_, labels, centers = cv2.kmeans(pix_bgr, NCOL, None, crit, 3, cv2.KMEANS_PP_CENTERS)
labmap = np.full((H, W), -1, np.int32)
labmap[inner] = labels.ravel()
# grow labels into line pixels so fills sit under the lines without gaps
known = labmap >= 0
idx_map = cv2.distanceTransformWithLabels((~known).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]
ky, kx = np.nonzero(known)
lut = np.zeros(idx_map.max() + 1, np.int32)
lut[idx_map[ky, kx]] = labmap[ky, kx]
full = lut[idx_map]
full[~hero] = -1
full = cv2.medianBlur((full + 1).astype(np.uint8), 7).astype(np.int32) - 1
fills = []
for c in range(NCOL):
    m = (full == c).astype(np.uint8)
    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    col = centers[c][::-1] / 255.0
    for cn in cnts:
        a = cv2.contourArea(cn)
        if a < 60:
            continue
        P = cn[:, 0, :].astype(float)
        P = cv2.approxPolyDP(P.astype(np.float32), 0.8, True)[:, 0, :].astype(float)
        if len(P) < 3:
            continue
        fills.append((a, S(P, 0, col.tolist(), "fill", layer="fill", tag=f"fill{c}")))
fills.sort(key=lambda t: -t[0])
fill_strokes = [f for _, f in fills]

# thick masses: contour as a closed ink line (fill comes from the k-means layer: they are "hair" colour)
mass_strokes = []
cnts, _ = cv2.findContours(thick, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
for cn in cnts:
    if cv2.contourArea(cn) < 200:
        continue
    P = cv2.approxPolyDP(cn[:, 0, :].astype(np.float32), 0.8, True)[:, 0, :].astype(float)
    if len(P) >= 3:
        mass_strokes.append(S(P, 1.6, INK, cyclic=True, tag="mass"))
# the dark masses are drawn as dark fills too (k-means usually has a black cluster, but make it explicit)
for cn in cnts:
    if cv2.contourArea(cn) < 200:
        continue
    P = cv2.approxPolyDP(cn[:, 0, :].astype(np.float32), 0.8, True)[:, 0, :].astype(float)
    if len(P) >= 3:
        col = np.median(bgr[thick > 0], axis=0)[::-1] / 255.0
        fill_strokes.append(S(P, 0, col.tolist(), "fill", layer="shadow", tag="massfill"))

drawing = fill_strokes + line_strokes + mass_strokes
np.save(OUT + "drawing.npy", np.array(drawing, dtype=object), allow_pickle=True)
spec = {"W": W, "H": H, "bg": [0.62, 0.62, 0.62], "out": OUT + "gp_",
        "frames": [{"frame": 1, "strokes": to_json(drawing)},
                   {"frame": 2, "strokes": to_json(line_strokes + mass_strokes)}],
        "frame_end": 2}
json.dump(spec, open(SPEC, "w"))
print(f"size {W}x{H}  line strokes {len(line_strokes)}  mass outlines {len(mass_strokes)}  fills {len(fill_strokes)}  points {sum(len(s['pts']) for s in drawing)}")
