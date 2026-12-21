"""outline_test.py IN.png OUT.png: each figure as a black outline shape at 1/8 of a 1672 px frame (S5-2: she is 40 % of it = about 84 px), and the same x8 to look at."""
import sys, numpy as np, cv2
a = cv2.imread(sys.argv[1]).astype(np.float32); H, W = a.shape[:2]; bg = np.median(a[:40].reshape(-1, 3), 0)
m = ((np.abs(a-bg).max(2) > 26)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5)))
sh = (a.max(2)-a.min(2) < 22) & (a.mean(2) > 120); m[sh] = 0          # the grey floor shadow is not her
n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8); big = [i for i in range(1, n) if st[i, 4] > 8000]; print('figures', [st[i].tolist() for i in big])
out = []
for i in sorted(big, key=lambda i: st[i, 0]):
    x, y, w, h, _ = st[i]; f = (lab[y:y+h, x:x+w] == i).astype(np.uint8); ff = np.pad(f, 1); z = np.zeros((h+4, w+4), np.uint8); g = ff.copy(); cv2.floodFill(g, z, (0, 0), 1); f = ff | (1-g)
    s = cv2.resize(255-f*235, None, fx=84/h, fy=84/h, interpolation=cv2.INTER_AREA); c = np.full((110, 120), 255, np.uint8); c[13:13+s.shape[0], 60-s.shape[1]//2:60-s.shape[1]//2+s.shape[1]] = s; out.append(c)
o = np.hstack(out); cv2.imwrite(sys.argv[2], o); cv2.imwrite(sys.argv[2].replace('.png', '-x6.png'), cv2.resize(o, None, fx=6, fy=6, interpolation=cv2.INTER_NEAREST))
