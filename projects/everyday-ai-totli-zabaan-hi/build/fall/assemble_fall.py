"""Scene 1 C3 (2026-11-04): the pill-box knock as drawn in-betweens (reel-art in-between method).
Input: board/chatgpt/fall-fix/fall-inbetweens.png (4x2: frame 1 = start, 8 = end, 6 in-betweens; the framing drifts a
little per cell). The start/end keys (cells/S1-07k1.png, S1-07k2.png) are a different crop and redraw (their tray and his
legs sit differently against the arm), so pasting the grid's arm onto the key left a seam and a step in the sleeve
(first try, build/fall/check-frames-v1 in the notes). So the eight frames all come from the grid, in one drawing style:
  - each cell is cut (gutters trimmed), aligned to cell 1 on the TRAY (plate, bowl, glass, tray edge: a similarity fit,
    RANSAC on SIFT matches at 2x), which is what the hand and the box touch;
  - only the moving regions (her forearm and hand, the box and the tablets) are pasted over ONE fixed plate (cell 1),
    with a feathered mask, so the tray, the bed and his legs do not shimmer;
  - every frame is cut to the same 9:16 window.
Writes board/ekonte/S1-07f1..f8.png (297x528) and build/fall/check-frames.jpg, align.json. The builder upscales them x4
(Real-ESRGAN animevideov3, as every panel).
Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/assemble_fall.py
"""
import os, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
FF = os.path.join(PRJ, 'board/chatgpt/fall-fix'); EK = os.path.join(PRJ, 'board/ekonte')
grid = cv2.imread(os.path.join(FF, 'fall-inbetweens.png'))
T = 3                                                  # trim the gutter rows/columns off every cell
XS = [(0, 297), (302, 604), (612, 916), (923, 1214)]; YS = [(0, 644), (650, 1295)]
cells = [grid[y0 + T:y1 - T, x0 + T:x1 - T] for y0, y1 in YS for x0, x1 in XS]
H0, W0 = cells[0].shape[:2]
WIN_Y = (54, 54 + int(round(W0 * 16 / 9)))            # the 9:16 window on cell 1 (legs cut a little, the tray kept whole)
# cell-1 fractions: the moving zones (forearm and hand; the box and the tablets off the edge) and the tray (alignment)
ZONES = [(0.0, 0.40, 0.86, 0.585), (0.66, 0.42, 1.0, 0.96)]
TRAY = (0.0, 0.58, 0.66, 0.93)
sift = cv2.SIFT_create(8000)

def zone_map(h, w):
    z = np.zeros((h, w), np.float32)
    for x0, y0, x1, y1 in ZONES:
        z[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 1
    return z

def tray_mask(h, w):
    m = np.zeros((h, w), np.uint8); x0, y0, x1, y1 = TRAY
    m[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 255
    return m

def feat(im, mask=None, up=2.0):
    g = cv2.cvtColor(cv2.resize(im, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2GRAY)
    m = None if mask is None else cv2.resize(mask, None, fx=up, fy=up, interpolation=cv2.INTER_NEAREST)
    kp, d = sift.detectAndCompute(g, m)
    return np.float32([k.pt for k in kp]) / up, d

P0, D0 = feat(cells[0], tray_mask(H0, W0))

def align(src):
    p, d = feat(src)
    m = cv2.BFMatcher().knnMatch(d, D0, k=2)
    g = [a for a, b in m if a.distance < 0.75 * b.distance]
    s = np.float32([p[a.queryIdx] for a in g]); t = np.float32([P0[a.trainIdx] for a in g])
    M, inl = cv2.estimateAffinePartial2D(s, t, ransacReprojThreshold=2.0, maxIters=10000)
    return M, int(inl.sum())

plate = cells[0]
zone = cv2.GaussianBlur(zone_map(H0, W0), (0, 0), 5)
frames, log = [plate], {'f1': dict(plate=True)}
for i, src in enumerate(cells[1:], start=2):
    M, n = align(src)
    wp = cv2.warpAffine(src, M, (W0, H0), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    cov = cv2.warpAffine(np.full(src.shape[:2], 255, np.uint8), M, (W0, H0), flags=cv2.INTER_LINEAR)
    dif = cv2.GaussianBlur(np.abs(wp.astype(np.float32) - plate.astype(np.float32)).max(2), (0, 0), 1.5)
    mk = cv2.dilate((dif > 26).astype(np.uint8), np.ones((11, 11), np.uint8))
    mk = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 3) * zone
    # where the cell does not reach (a few px at an edge after the fit) keep the replicated edge only inside the zone
    comp = plate.astype(np.float32) * (1 - mk[..., None]) + wp.astype(np.float32) * mk[..., None]
    frames.append(np.clip(comp + 0.5, 0, 255).astype(np.uint8))
    tm = (tray_mask(H0, W0) > 0) & (cov > 250)
    err = float(np.abs(wp.astype(np.float32) - plate.astype(np.float32)).max(2)[tm].mean())
    log[f'f{i}'] = dict(inliers=n, scale=round(float(np.hypot(M[0, 0], M[1, 0])), 4),
                        rot_deg=round(float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))), 2),
                        shift=[round(float(M[0, 2]), 1), round(float(M[1, 2]), 1)], tray_err=round(err, 1),
                        pasted_pct=round(100 * float((mk > 0.5).mean()), 1), uncovered_px=int((cov < 250).sum()))
out = []
for i, f in enumerate(frames, start=1):
    w = f[WIN_Y[0]:WIN_Y[1]]
    cv2.imwrite(os.path.join(EK, f'S1-07f{i}.png'), w); out.append(w)
print(json.dumps(log))
json.dump(dict(log, window_y=WIN_Y, cell=[W0, H0]), open(os.path.join(HERE, 'align.json'), 'w'), indent=1)
cv2.imwrite(os.path.join(HERE, 'check-frames.jpg'), np.hstack([cv2.resize(x, (W0, WIN_Y[1] - WIN_Y[0])) for x in out]))
# midpoint check of the eased steps is not needed (frames change by cut, on twos); a full-size strip of the moving zone:
cv2.imwrite(os.path.join(HERE, 'check-zone.jpg'),
            np.hstack([cv2.resize(x[int(0.30 * len(x)):int(0.95 * len(x))], None, fx=2, fy=2) for x in out]))
