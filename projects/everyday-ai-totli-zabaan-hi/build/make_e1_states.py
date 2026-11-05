"""Reel eight Scene 4 E1: local patches for make_hf_e1.py (2026-11-05). Nothing redrawn: every patch is cut from board/chatgpt/s4-final via build/up-e1 (Real-ESRGAN x2 of the padded frames).
Native px = the 941x1672 frames; files are 2x. Writes build/e1-states/<name>.png (RGBA, 2x) and states.json {name: [x, y] native top left}.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_e1_states.py [hands] [heads] [peak] [call]   (no args: all)
Peak: P-word is the one geometry (bindi, nose, ears, jaw, tear). Eyes and brows of the other states are cut to two soft shapes and shifted so the eye corners land on P-word's; mouths come from mouths-P-word.png only."""
import json, os, sys
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.join(HERE, 'up-e1'); OUT = os.path.join(HERE, 'e1-states'); os.makedirs(OUT, exist_ok=True)
JS = os.path.join(OUT, 'states.json'); BOX = json.load(open(JS)) if os.path.exists(JS) else {}
rd = lambda n: cv2.imread(os.path.join(UP, n + '.png'))
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))
def save(name, im, alpha):
    """im BGR 2x full plate, alpha 0..1 full plate: cropped to the alpha's box"""
    ys, xs = np.nonzero(alpha > .004); x0, x1, y0, y1 = xs.min() & ~1, (xs.max() + 2) & ~1, ys.min() & ~1, (ys.max() + 2) & ~1
    a = np.clip(alpha[y0:y1, x0:x1] * 255 + .5, 0, 255).astype(np.uint8)
    cv2.imwrite(os.path.join(OUT, name + '.png'), np.dstack([np.clip(im[y0:y1, x0:x1], 0, 255).astype(np.uint8), a]))
    BOX[name] = [x0 / 2, y0 / 2]
def rect(x0, y0, x1, y1, fe=8):
    a = np.zeros((3344, 1882), np.float32); a[y0 * 2:y1 * 2, x0 * 2:x1 * 2] = 1
    return cv2.GaussianBlur(a, (0, 0), fe) if fe else a
def poly(pts, fe=9):
    a = np.zeros((3344, 1882), np.uint8); cv2.fillPoly(a, [np.int32(np.array(pts) * 2)], 255)
    return cv2.GaussianBlur(a.astype(np.float32) / 255, (0, 0), fe * 2 / 2.355 * 1.6)
def shift(im, dx, dy):
    return cv2.warpAffine(im, np.float32([[1, 0, dx * 2], [0, 1, dy * 2]]), (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
# ---- thin plate spline, on a region of interest, 2x px, as make_n45_fix.tps_field
def tps(src, dst, roi, step=6):
    """read map on roi (x0,y0,x1,y1) in 2x px so that the pixel at src lands on dst"""
    x0, y0, x1, y1 = roi; P = np.float64(dst) / 1000; D = np.float64(src) - np.float64(dst); n = len(P)
    U = lambda r2: np.where(r2 > 0, r2 * np.log(np.maximum(r2, 1e-9)) / 2, 0)
    K = U(((P[:, None] - P[None]) ** 2).sum(2)) + np.eye(n) * 1e-5
    Q = np.hstack([np.ones((n, 1)), P]); L = np.zeros((n + 3, n + 3)); L[:n, :n] = K; L[:n, n:] = Q; L[n:, :n] = Q.T
    Wt = np.linalg.solve(L, np.vstack([D, np.zeros((3, 2))]))
    ys, xs = np.mgrid[y0:y1:step, x0:x1:step]; G = np.stack([xs.ravel(), ys.ravel()], 1).astype(np.float64) / 1000
    F = (U(((G[:, None] - P[None]) ** 2).sum(2)) @ Wt[:n] + np.hstack([np.ones((len(G), 1)), G]) @ Wt[n:]).reshape(xs.shape + (2,)).astype(np.float32)
    F = cv2.resize(F, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
    ym, xm = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    return xm + F[..., 0], ym + F[..., 1]
def warped(im, src, dst, roi):
    mx, my = tps(src, dst, roi); o = im.copy(); o[roi[1]:roi[3], roi[0]:roi[2]] = cv2.remap(im, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return o
RING = [(30, 620), (40, 800), (70, 960), (130, 965), (190, 985), (250, 990), (310, 985), (365, 965), (410, 930), (170, 1030), (300, 1030), (420, 960), (450, 820), (440, 660), (380, 560), (240, 535), (110, 555)]   # the head's surroundings stay put
# bindi, brow L in, brow L out, brow R in, brow R out, eye L, eye R, nose, mouth L, mouth R, mouth, earring (read off the 3x gridded crops, native px)
MARK = {'M5': [(288, 708), (277, 727), (195, 752), (305, 717), (353, 712), (247, 775), (328, 755), (305, 808), (275, 860), (335, 840), (303, 852), (161, 827)],
        'M6': [(290, 692), (280, 712), (205, 753), (312, 703), (357, 707), (263, 768), (342, 751), (318, 797), (292, 855), (345, 837), (320, 845), (169, 828)],
        'M8': [(290, 700), (278, 713), (200, 747), (308, 708), (357, 714), (250, 767), (333, 748), (308, 803), (282, 853), (337, 838), (310, 843), (164, 827)],
        'M9': [(293, 712), (285, 735), (213, 757), (308, 737), (353, 715), (263, 768), (337, 748), (317, 802), (283, 853), (350, 828), (317, 838), (170, 832)]}
HEADR = (30, 530, 462, 1040)
def morph(A, B, ma, mb, name, n):
    """features travel from one drawing to the other while the two fade: one face at every step (D3's method)"""
    roi = tuple(v * 2 for v in HEADR); ma2 = [(x * 2, y * 2) for x, y in ma + RING]; mb2 = [(x * 2, y * 2) for x, y in mb + RING]; al = rect(*HEADR)
    for k in range(1, n + 1):
        u = float(sm(k / (n + 1))); mid = [((1 - u) * a[0] + u * b[0], (1 - u) * a[1] + u * b[1]) for a, b in zip(ma2, mb2)]
        wa = warped(A, ma2, mid, roi).astype(np.float32); wb = warped(B, mb2, mid, roi).astype(np.float32)
        save(f'{name}{k}', wa * (1 - u) + wb * u, al)
# ---- hands
def clean_ghost():
    """M5: the open hand's ghost left of the pressing hand. Blanket cloned from just left of it, soft edge. M6 is an edit of M5: same patch. Fist: M9's left edge is a smear"""
    m5 = rd('M5-press').astype(np.float32); m6 = rd('M6-confused').astype(np.float32)
    g = poly([(462, 1165), (535, 1172), (532, 1222), (541, 1252), (534, 1274), (495, 1274), (470, 1258), (458, 1215)], 6)[..., None]
    src = shift(m5, 62, 22)
    return m5 * (1 - g) + src * g, g
def fix_m6(m6, m5c, g):
    return m6 * (1 - g) + m5c * g
def carry(im, dx, x_in=(490, 560), x_out=(775, 800), y_in=(1130, 1200), y_out=(1305, 1335)):
    """static, baked: hand and button carried dx to the right, falling to nothing toward the patch edges, so the button stays where it is in the other plates"""
    h, w = im.shape[:2]; ym, xm = np.mgrid[0:h, 0:w].astype(np.float32); xn, yn = xm / 2, ym / 2
    f = sm((xn - x_in[0]) / (x_in[1] - x_in[0])) * (1 - sm((xn - x_out[0]) / (x_out[1] - x_out[0]))) * sm((yn - y_in[0]) / (y_in[1] - y_in[0])) * (1 - sm((yn - y_out[0]) / (y_out[1] - y_out[0])))
    return cv2.remap(im, xm - f * dx * 2, ym, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def hands():
    R = (440, 1050, 805, 1345); al = rect(*R) * (1 - poly([(704, 1030), (704, 1128), (722, 1165), (770, 1200), (815, 1243), (830, 1030)], 3))   # QA M3: table, tiles and blanket edge stay M-medium's
    m5c, g = clean_ghost(); m6c = fix_m6(rd('M6-confused').astype(np.float32), m5c, g)
    save('hand5', carry(m5c, 8), al); save('hand6', carry(m6c, 30), al)
    # the fist: outside its left edge the blanket of M-medium (clean there); a drawn outline on the edge
    m9 = rd('M9-strain').astype(np.float32); m0 = rd('M-medium').astype(np.float32)
    edge = [(496, 1160), (484, 1166), (474, 1178), (469, 1194), (468, 1212), (472, 1228), (480, 1240)]
    out = poly([(440, 1150)] + edge + [(474, 1250), (440, 1250)], 3)[..., None]
    f = m9 * (1 - out) + m0 * out
    u8 = np.clip(f, 0, 255).astype(np.uint8); big = cv2.resize(u8[2200:2600, 860:1100], None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
    pts = ((np.array(edge) * 2 - (860, 2200)) * 4).astype(np.int32); cv2.polylines(big, [pts], False, (12, 10, 12), 18, cv2.LINE_AA)
    u8[2200:2600, 860:1100] = cv2.resize(big, (240, 400), interpolation=cv2.INTER_AREA)
    save('fist', u8.astype(np.float32), al)
# ---- heads
def heads():
    al = rect(*HEADR); L = {n: rd(p) for n, p in (('M4', 'M4-hurt'), ('M5', 'M5-press'), ('M6', 'M6-confused'), ('M8', 'M8-understands'), ('M9', 'M9-strain'))}
    for n, a in L.items(): save('head' + n[1], a.astype(np.float32), al)
    morph(L['M5'], L['M6'], MARK['M5'], MARK['M6'], 'turn56-', 7); morph(L['M8'], L['M9'], MARK['M8'], MARK['M9'], 'turn89-', 5)
    # the swallow: S13b registered on S13a (bindi, brows, eyes, nose, mouth, earring; chin and throat stay)
    a, b = rd('S13a'), rd('S13b')
    sa = [(249, 641), (225, 665), (175, 695), (273, 650), (305, 642), (223, 707), (310, 682), (290, 720), (278, 775), (345, 750), (310, 757), (173, 829)]
    sb = [(258, 647), (235, 668), (178, 697), (280, 655), (308, 646), (227, 703), (310, 677), (293, 717), (278, 770), (345, 745), (310, 750), (174, 826)]
    roi = tuple(v * 2 for v in (20, 530, 470, 1040))
    w = warped(b, [(x * 2, y * 2) for x, y in sb + RING], [(x * 2, y * 2) for x, y in sa + RING], roi)
    save('s13b', w.astype(np.float32), rect(20, 530, 470, 1040))
# ---- the peak
AFF = {'closed': (0, 0), 'press': (0, 1), 'aa': (0, 2), 'ee': (1, 0), 'blink': (1, 1), 'base': (1, 2)}
GX, GY = [(9, 867), (882, 1740), (1754, 2611)], [(9, 1191), (1208, 2390)]
def sheet():
    sh = rd('mouths-P-word'); W = rd('P-word'); x0, y0, x1, y1 = 400, 1280, 1400, 2240
    sift = cv2.SIFT_create(nfeatures=6000); ref = W[y0:y1, x0:x1]; kr, dr = sift.detectAndCompute(cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY), None); o = {}
    for n, (r, c) in AFF.items():
        cell = sh[GY[r][0]:GY[r][1], GX[c][0]:GX[c][1]]; kc, dc = sift.detectAndCompute(cv2.cvtColor(cell, cv2.COLOR_BGR2GRAY), None)
        g = [a for a, b in cv2.BFMatcher().knnMatch(dc, dr, k=2) if a.distance < .75 * b.distance]
        s = np.float32([kc[a.queryIdx].pt for a in g]); d = np.float32([kr[a.trainIdx].pt for a in g]) + (x0, y0)
        A, _ = cv2.estimateAffine2D(s, d, ransacReprojThreshold=4); o[n] = cv2.warpAffine(cell, A, (W.shape[1], W.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return o
MOUTH_C, MOUTH_R, MOUTH_A = (503, 948), (104, 66), -21
EYE_L = [(258, 866), (262, 800), (305, 745), (350, 712), (384, 708), (388, 738), (412, 748), (420, 800), (416, 846), (384, 880), (346, 882), (336, 866), (320, 866), (300, 874)]
EYE_R = [(412, 712), (470, 692), (540, 700), (560, 745), (562, 800), (540, 836), (470, 838), (440, 812), (420, 770)]
LID_L = [(300, 870), (302, 815), (345, 775), (400, 785), (414, 830), (385, 868), (345, 874)]
LID_R = [(452, 800), (470, 755), (525, 745), (556, 770), (548, 812), (480, 822)]
SHIFT = {'P-peak': ((0, -5), (0, -6)), 'P-strain': ((0, 7), (0, 5)), 'P-word': ((0, 0), (0, 0)), 'P-stop': ((-1, 3), (0, 1)), 'P-smile': ((-1, -3), (0, -4))}
def ring_match(c, ref, m):
    """gain per channel so the cell's skin meets the plate's at the patch edge"""
    r = (m > .1) & (m < .6); return (ref[r].mean(0) + 1) / (c[r].mean(0) + 1)
def peak():
    W = rd('P-word').astype(np.float32); cells = sheet()
    m = np.zeros(W.shape[:2], np.uint8); cv2.ellipse(m, (MOUTH_C[0] * 2, MOUTH_C[1] * 2), (MOUTH_R[0] * 2, MOUTH_R[1] * 2), MOUTH_A, 0, 360, 255, -1)
    m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 13)
    for n in ('closed', 'press', 'aa', 'ee'):
        c = cells[n].astype(np.float32); save('pm-' + n, c * ring_match(c, W, m), m)
    # her own smile: P-smile's mouth, moved to the same place
    sml = shift(rd('P-smile').astype(np.float32), 0, -6); save('pm-smile', sml * ring_match(sml, W, m), m)
    dot = np.zeros(W.shape[:2], np.float32); cv2.circle(dot, (396 * 2, 722 * 2), 40, 1, -1); dot = 1 - cv2.GaussianBlur(dot, (0, 0), 7)     # the bindi is P-word's in every state
    aL, aR = poly(EYE_L) * dot, poly(EYE_R) * dot
    for n, (sl, sr) in SHIFT.items():
        im = rd(n).astype(np.float32); a = shift(im, *sl); b = shift(im, *sr)
        save('pe-' + n[2:], (a * aL[..., None] + b * aR[..., None]) / np.maximum(aL + aR, 1e-3)[..., None], np.clip(aL + aR, 0, 1))
    ab = np.clip(poly(LID_L, 7) + poly(LID_R, 7), 0, 1); c = cells['blink'].astype(np.float32); save('pe-blink', c * ring_match(c, W, ab), ab)
def spline(pts, step=.5):
    p = np.float64(pts); q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(1, len(q) - 2):
        for u in np.linspace(0, 1, 40, endpoint=False):
            o.append(.5 * ((2 * q[i]) + (q[i + 1] - q[i - 1]) * u + (2 * q[i - 1] - 5 * q[i] + 4 * q[i + 1] - q[i + 2]) * u * u + (3 * q[i] - q[i - 1] - 3 * q[i + 1] + q[i + 2]) * u ** 3))
    o = np.array(o); L = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]; s = np.arange(0, L[-1], step)
    return np.stack([np.interp(s, L, o[:, 0]), np.interp(s, L, o[:, 1])], 1)
def cord():
    """QA M2: the cord in C-call, baked. The coil is M-medium's own, straightened along its centre line and laid along her far arm at the plate's 1.4x; the plain part over the rail is drawn to match"""
    C = rd('C-call').astype(np.float32); M = rd('M-medium').astype(np.float32)
    src = spline([(565, 1020), (590, 1032), (612, 1055), (637, 1085), (660, 1120), (675, 1140), (660, 1160), (640, 1185), (637, 1215)])
    dst = spline([(752, 1106), (778, 1128), (806, 1151), (838, 1169), (868, 1190), (895, 1222), (920, 1260), (960, 1312)])
    K, HW = 1.4, 9.5                                                          # plate ratio, the coil's half width in M px
    x0, y0, x1, y1 = 720, 1080, 941, 1340; ys, xs = np.mgrid[y0 * 2:y1 * 2, x0 * 2:x1 * 2].astype(np.float32); P = np.stack([xs.ravel() / 2, ys.ravel() / 2], 1)
    idx = np.zeros(len(P), np.int32); best = np.full(len(P), 1e9, np.float32)
    for k in range(0, len(dst), 2):
        d = ((P - dst[k]) ** 2).sum(1); m = d < best; best[m] = d[m]; idx[m] = k
    tan = np.gradient(dst, axis=0); tan /= np.linalg.norm(tan, axis=1, keepdims=True); nrm = np.stack([-tan[:, 1], tan[:, 0]], 1)
    off = ((P - dst[idx]) * nrm[idx]).sum(1); along = idx * .5
    st = np.gradient(src, axis=0); st /= np.linalg.norm(st, axis=1, keepdims=True); sn = np.stack([-st[:, 1], st[:, 0]], 1)
    si = np.clip((along / K / .5).astype(np.int32), 0, len(src) - 1)
    q = src[si] + sn[si] * (off / K)[:, None]
    h, w = ys.shape; tex = cv2.remap(M, (q[:, 0] * 2).reshape(h, w).astype(np.float32), (q[:, 1] * 2).reshape(h, w).astype(np.float32), cv2.INTER_CUBIC)
    a = np.clip((HW * K - np.abs(off)) / 1.5 + .5, 0, 1).reshape(h, w) * np.clip((along - 9) / 9, 0, 1).reshape(h, w)   # feathered into the sleeve
    tex = tex * .78 + cv2.GaussianBlur(tex, (0, 0), 7) * .22                                  # stripes as soft as the coil in the medium
    roi = C[y0 * 2:y1 * 2, x0 * 2:x1 * 2]
    sh = cv2.GaussianBlur(np.roll(a, (10, -4), (0, 1)), (0, 0), 7)[..., None]; roi *= 1 - .35 * sh       # its soft shadow on the arm
    C[y0 * 2:y1 * 2, x0 * 2:x1 * 2] = roi * (1 - a[..., None]) + tex * a[..., None]
    # the plain part: over the rail and down behind her shoulder
    u = np.clip(C, 0, 255).astype(np.uint8); pts = np.int32(spline([(520, 925), (520, 840), (520, 776), (525, 760), (531, 768), (531, 790)], 1) * 2 * 4)
    Y0, Y1, X0, X1 = 1480, 1900, 960, 1160; big = cv2.resize(u[Y0:Y1, X0:X1], None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); o = pts - (X0 * 4, Y0 * 4)
    cv2.polylines(big, [o], False, (14, 10, 12), 52, cv2.LINE_AA); cv2.polylines(big, [o], False, (196, 176, 232), 30, cv2.LINE_AA); cv2.polylines(big, [o + (-5, 0)], False, (226, 214, 244), 10, cv2.LINE_AA)
    sm_ = cv2.resize(big, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA)
    keep = poly([(505, 740), (545, 740), (545, 962), (536, 930), (505, 912)], 1)[Y0:Y1, X0:X1, None]    # stops at the gown's edge
    u[Y0:Y1, X0:X1] = u[Y0:Y1, X0:X1] * (1 - keep) + sm_ * keep
    cv2.imwrite(os.path.join(UP, 'C-call-cord.png'), u)
PRING = [(225, 800), (230, 960), (260, 1080), (400, 1095), (560, 1090), (650, 1000), (660, 850), (640, 720), (520, 660), (380, 650), (270, 690)]   # the peak head's outline stays
PWORD = [(395, 722), (384, 739), (282, 838), (428, 723), (541, 746), (398, 823), (311, 856), (467, 800), (541, 769), (464, 881), (510, 876), (454, 973), (561, 930), (505, 912)]
PDRY = [(397, 729), (388, 749), (286, 828), (426, 734), (546, 785), (403, 827), (301, 863), (464, 807), (551, 790), (474, 881), (515, 874), (441, 981), (564, 935), (502, 925)]
PHARD = [(406, 717), (403, 741), (286, 828), (428, 731), (546, 746), (406, 800), (304, 833), (467, 779), (546, 751), (469, 853), (515, 833)]
TEAR = [(318, 850), (345, 850), (340, 900), (348, 960), (360, 1000), (353, 1022), (326, 1022), (318, 1000), (324, 960), (320, 900)]
LIPHAND = [(325, 725), (395, 712), (475, 735), (565, 880), (660, 1030), (660, 1130), (560, 1065), (470, 905), (400, 835), (325, 780)]
def e2():
    """E2's new drawings: P-dry and P-hard's upper face are warped onto P-word's landmarks, so the fades carry no second head. S13-lips is whole, its hand also cut out to lower it"""
    roi = tuple(v * 2 for v in (205, 630, 680, 1115)); d2 = lambda L: [(x * 2, y * 2) for x, y in L]
    W = rd('P-word').astype(np.float32); dry = warped(rd('P-dry'), d2(PDRY + PRING), d2(PWORD + PRING), roi).astype(np.float32)
    save('pd-dry', dry, rect(238, 682, 640, 1079, 6)); tm = poly(TEAR, 3); cover = cv2.dilate(tm, np.ones((21, 21), np.uint8)); cover = cv2.GaussianBlur(cover, (0, 0), 5); save('pd-cover', dry, cover)
    hard = warped(rd('P-hard'), d2(PHARD + PRING), d2(PWORD[:11] + PRING), roi).astype(np.float32)
    dot = np.zeros(W.shape[:2], np.float32); cv2.circle(dot, (396 * 2, 722 * 2), 40, 1, -1); dot = 1 - cv2.GaussianBlur(dot, (0, 0), 7)
    ae = np.clip(poly(EYE_L) + poly(EYE_R), 0, 1) * dot; save('pe-hard', hard, ae)
    h = rd('P-hard').astype(np.float32); ys = np.arange(W.shape[0], dtype=np.float32)[:, None] / 2
    for k in range(1, 7):
        save(f'tear{k}', h, tm * sm((850 + k * 29 - ys) / 12))
    li = rd('S13-lips').astype(np.float32); save('lips-full', li, np.ones(W.shape[:2], np.float32)); am = poly(LIPHAND, 4)
    for k in range(1, 5):
        save(f'lips-hand{k}', shift(li, 22 * k, 40 * k), shift(am, 22 * k, 40 * k) * (1 - .2 * k))
def call():
    a = rd('C-call').astype(np.float32); al = rect(250, 740, 395, 872, 10)
    for n, p in (('slight', 'C-call-slight'), ('open', 'C-call-open')): save('cm-' + n, rd(p).astype(np.float32), al)
for x in (sys.argv[1:] or ['hands', 'heads', 'peak', 'cord', 'call', 'e2']): globals()[x]()
json.dump(BOX, open(JS, 'w'), indent=0)
print(len(BOX), 'patches')
