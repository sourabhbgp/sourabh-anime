"""S3-02t: after make_s2.py B. One glass on all frames (t4's). t5 to t8: t4 with only the fingers from each cell, each cell first shifted so its palm sits on t4's palm."""
import os, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
F = {n: cv2.imread(os.path.join(UP, f'S3-02t{n}.png')) for n in range(1, 9)}; b = F[4].copy(); H, W = b.shape[:2]
g = json.load(open(os.path.join(HERE, 's3/t_box.json')))
PX0, PY0, PX1, PY1 = g['palm']; tpl = cv2.cvtColor(b[PY0:PY1, PX0:PX1], cv2.COLOR_BGR2GRAY)
gm = np.zeros((H, W), np.float32); gm[:, g['glass_x']:] = 1; gm[:640] = 0; gm[1830:] = 0; gm = cv2.GaussianBlur(gm, (0, 0), 3)[..., None]
fm = np.zeros((H, W), np.float32); cv2.fillPoly(fm, [np.int32(g['fingers'])], 1); fm = cv2.GaussianBlur(fm, (0, 0), 6)[..., None]
log = {}
for n in F:
    f = F[n].astype(np.float32)
    if n <= 3:
        o = f * (1 - gm) + b * gm
    elif n == 4: o = b.astype(np.float32)
    else:
        r = cv2.matchTemplate(cv2.cvtColor(F[n], cv2.COLOR_BGR2GRAY)[PY0 - 60:PY1 + 60, PX0 - 60:PX1 + 60], tpl, cv2.TM_CCOEFF_NORMED); _, v, _, l = cv2.minMaxLoc(r); dx, dy = l[0] - 60, l[1] - 60
        s = cv2.warpAffine(F[n], np.float32([[1, 0, -dx], [0, 1, -dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        o = b * (1 - fm) + s * fm; log[n] = [dx, dy, round(float(v), 3)]
    o = np.clip(o + .5, 0, 255).astype(np.uint8); cv2.imwrite(os.path.join(UP, f'S3-02t{n}.png'), o); cv2.imwrite(os.path.join(EK, f'S3-02t{n}.png'), cv2.resize(o, (468, 832), interpolation=cv2.INTER_AREA))
print(log)
d = {n: int((np.abs(cv2.imread(os.path.join(UP, f'S3-02t{n}.png')).astype(int) - b).max(2) > 2).sum()) for n in range(5, 9)}; print('changed vs t4', d)
