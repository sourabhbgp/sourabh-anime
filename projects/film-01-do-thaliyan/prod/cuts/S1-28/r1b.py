"""S1-28 round 1, step b: cut the 16 sprite cells, scale each back to key crop px (region 360..1170 x 60..600),
register it on the pump (column + bracket, which never moves) and paste it into a copy of the key, so image 2 of
each edit has the pose at our exact place. Out: /tmp/s1lib/r28/guide-NN.png, prod/cuts/S1-28/guide-NN.png (refs)."""
import sys, numpy as np, cv2; sys.path.insert(0, 'prod/lib'); import s1lib as L
D = 'prod/cuts/S1-28/'; K = L.load(D + 'woman-key-raw.png'); S = L.load(D + 'pump-sheet-raw.png')
H, W = S.shape[:2]; cw, ch = W / 4, H / 4
R = K[60:600, 360:1170]; tpl = cv2.cvtColor(R[280:470, 600:760].astype(np.uint8), cv2.COLOR_RGB2GRAY)   # pump column under the bracket
for k in range(16):
    i, j = divmod(k, 4); c = S[int(i * ch) + 3:int((i + 1) * ch) - 3, int(j * cw) + 3:int((j + 1) * cw) - 3]
    c = cv2.resize(c, (810, 540), interpolation=cv2.INTER_CUBIC)
    g = cv2.cvtColor(c.astype(np.uint8), cv2.COLOR_RGB2GRAY); res = cv2.matchTemplate(g, tpl, cv2.TM_CCOEFF_NORMED)
    _, sc, _, (mx, my) = cv2.minMaxLoc(res); dx, dy = 600 - mx, 280 - my
    Mt = np.float32([[1, 0, dx], [0, 1, dy]]); c2 = cv2.warpAffine(c, Mt, (810, 540), borderMode=cv2.BORDER_REPLICATE)
    G = K.copy(); G[60:600, 360:1170] = c2
    L.save(G, D + 'guide-%02d.png' % (k + 1)); print(k + 1, 'match %.2f shift %d %d' % (sc, dx, dy))
