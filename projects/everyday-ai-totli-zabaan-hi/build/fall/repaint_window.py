"""Scene 1 and 2 window, evening to pale daylight. Only glass pixels change: blue and blue-green pixels inside each frame's window box, one identical sky colour everywhere, the
tree silhouettes kept as a soft sage where they read. Originals go to build/fall/pats/window-old/ once; every run reads those. Writes the same names in build/up and board/ekonte.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/repaint_window.py"""
import os, sys, json, shutil
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); OLD = os.path.join(HERE, 'pats/window-old'); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
SKY = np.float32([212, 232, 246]); TREE = np.float32([150, 178, 168])     # BGR, the same on every frame
A = [[(46, 342), (103, 388), (103, 1018), (46, 1046)], [(0, 320), (5, 320), (5, 1042), (0, 1042)]]
POLY = {n: A for n in ['S1-03bL', 'S1-03b'] + [f'S1-09W{i}' for i in range(1, 9)]}          # panes in build/up px; sash and frame stay out
POLY['S1-06Rb'] = [[(0, 0), (101, 0), (101, 448), (0, 498)], [(175, 0), (252, 0), (252, 410), (175, 434)]]
POLY['S1-08a'] = [[(74, 372), (149, 420), (149, 1075), (74, 1075)], [(0, 340), (34, 345), (34, 1066), (0, 1072)]]
POLY['S1-11c'] = POLY['S1-11d'] = [[(91, 50), (165, 125), (165, 892), (91, 902)], [(0, 0), (50, 0), (50, 906), (0, 906)]]
for n in ['S2-04aF', 'S2-02aF', 'S2-02aL', 'S2-02aM']: POLY[n] = [[(80, 0), (311, 0), (311, 832), (80, 782)]]
for n in ['S2-05bF', 'S2-05bG', 'S2-05bH']: POLY[n] = [[(67, 358), (133, 400), (133, 1052), (67, 1074)], [(0, 335), (21, 335), (21, 1076), (0, 1076)]]
B5 = [[(48, 362), (105, 408), (105, 1000), (48, 1000)], [(0, 330), (8, 330), (8, 1010), (0, 1010)]]
for n in ['S1-05b', 'S1-05b-clean'] + [f'S1-05p{i}' for i in range(1, 9)]: POLY[n] = B5
ONLY = sys.argv[1:]                                        # names to run; never rerun S2-02aL or M from window-old (it holds their old mouths)
PATS = os.path.join(HERE, 'pats')
log = {}
for n, polys in POLY.items():
    if ONLY and n not in ONLY: continue
    for folder, tag in (((PATS, 'up'),) if n.endswith('-clean') else ((UP, 'up'), (EK, 'ekonte'))):
        o = os.path.join(OLD, f'{n}-{tag}.png')
        if not os.path.exists(o): shutil.copy(os.path.join(folder, n + '.png'), o)
        im = cv2.imread(o); H, W = im.shape[:2]; k = H / 2496.
        sc = W / cv2.imread(os.path.join(OLD, f'{n}-up.png')).shape[1]
        pm = np.zeros((H, W), np.uint8)
        for q in polys: cv2.fillPoly(pm, [np.int32(np.float32(q) * sc)], 1)
        x0, y0, x1, y1 = 0, 0, W, int(1100 * sc) + 1
        r = im[y0:y1, x0:x1]; h = cv2.cvtColor(r, cv2.COLOR_BGR2HSV); hh = h[..., 0].astype(np.float32); s = h[..., 1].astype(np.float32); v = h[..., 2].astype(np.float32)
        m = ((hh > 70) & (hh < 145) & (s > 30)).astype(np.uint8) & pm[y0:y1, x0:x1]                      # blue sky and blue-green trees
        ks = max(3, int(round(3 * sc)) | 1); el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ks, ks)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, el); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ks * 3, ks * 3)))
        nl, lb, st, _ = cv2.connectedComponentsWithStats(m, 8)
        keep = [i for i in range(1, nl) if st[i, 4] > 300 * sc * sc]; m = np.isin(lb, keep).astype(np.uint8)
        inv = ((1 - m) & pm[y0:y1, x0:x1]).astype(np.uint8); nl, lb, st, _ = cv2.connectedComponentsWithStats(inv, 8)
        for i in range(1, nl):                                # small dark holes in the trees are glass too; they never touch the pane edge
            if st[i, 4] < 900 * sc * sc: m[lb == i] = 1
        al = cv2.GaussianBlur(m.astype(np.float32), (0, 0), max(.6, 1.2 * sc))
        al = np.clip((al - .3) / .4, 0, 1)
        px = m > 0; hi = np.percentile(v[px], 90) if px.any() else 1; lo = np.percentile(v[px], 8) if px.any() else 0
        t = np.clip((hi * .86 - v) / max(hi * .86 - lo, 1), 0, 1); t = cv2.GaussianBlur(t, (0, 0), 2 * sc + .5)[..., None]
        new = SKY * (1 - t) + TREE * t
        out = im.copy(); out[y0:y1, x0:x1] = np.clip(r * (1 - al[..., None]) + new * al[..., None] + .5, 0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(folder, n + '.png'), out)
        if tag == 'up':
            d_ = np.abs(out.astype(int) - im).max(2) > 0; yy, xx = np.where(d_); left_m = (hh > 88) & (hh < 135) & (s > 70) & (al < .5) & (pm[y0:y1, x0:x1] > 0)
            log[n] = dict(bbox=[int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())] if len(xx) else None, glass_px=int(m.sum()), blue_left_in_panes=int((left_m).sum()))
print(json.dumps(log)); p_ = os.path.join(HERE, 'pats/window-log.json'); o_ = json.load(open(p_)) if os.path.exists(p_) else {}; o_.update(log); json.dump(o_, open(p_, 'w'), indent=1)
