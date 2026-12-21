"""The new in-between drawings into the locked picture: only Papa (and the shawl he lifts) is taken; wall = the stills' own smooth wall, desk, book, chair-side and the boy = the still's pixels.
comp.py name ...  -> src1x/<name>.png (1148 x 2039)"""
import sys, os, cv2, numpy as np
R16 = '/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; os.chdir(R16 + 'board/work-s3'); sys.dont_write_bytecode = True; sys.path.insert(0, '.')
import fix1                                                         # NW = the one wall under all S3-2 stills
D = R16 + 'video/s3r2/work/'; NW = fix1.NW[110:1782, :941]; DESK = 1262
rd = lambda p: cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype(np.float32)
def shift(E, B):                                                    # whole pixels only, on the boy's face and left hand
    g = lambda z: cv2.cvtColor(np.clip(z, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY); O = []
    for x0, y0, x1, y1 in ((560, 540, 760, 720), (700, 640, 860, 760), (770, 1220, 930, 1370)):
        r = cv2.matchTemplate(g(B)[y0:y1, x0:x1], g(E)[y0 + 10:y1 - 10, x0 + 10:x1 - 10], cv2.TM_CCOEFF_NORMED); _, v, _, l = cv2.minMaxLoc(r); O.append((l[0] - 10, l[1] - 10, round(float(v), 3)))
    dx, dy = np.median(np.array(O)[:, :2], 0).round(); print('shift', O, '->', dx, dy); return cv2.warpAffine(E, np.float32([[1, 0, dx], [0, 1, dy]]), (941, 1672), borderMode=cv2.BORDER_REPLICATE)
def poly(P, f=1): m = np.zeros((1672, 941), np.uint8); cv2.fillPoly(m, [np.int32(P)], 1); return cv2.GaussianBlur(m.astype(np.float32), (2 * f + 1,) * 2, f / 2)
def tone(E, B, keep):                                               # one colour fit on pixels that did not change
    d = np.abs(E - B).max(2); ok = keep & (d < 40); X = np.c_[E[ok][::7], np.ones(ok.sum())[::7]]; M = np.linalg.lstsq(X, B[ok][::7], rcond=None)[0]; return np.clip(E @ M[:3].astype(np.float32) + M[3].astype(np.float32), 0, 255)
SPEC = {'shawl-a': dict(base='2-lift-smile', src='video/s3r1/work/src1x/', zone=[[(0, 0), (478, 0), (478, 735), (660, 735), (660, 800), (560, 800), (560, DESK), (0, DESK)]], low=None),
        'lean-a': dict(base='2-shawl-smile', src='board/work-s3/out-fix/', zone=[[(0, 0), (535, 0), (535, 640), (478, 735), (478, DESK), (0, DESK)]], low=(0, DESK - 6, 330, 1420)),
        'lean-q': dict(base='2-shawl-smile', src='board/work-s3/out-fix/', zone=[[(0, 0), (535, 0), (535, 640), (478, 735), (478, DESK), (0, DESK)]], low=(0, DESK - 6, 330, 1420))}
def comp(n):
    s = SPEC[n]; full = rd(R16 + s['src'] + s['base'] + '.png'); B = full[110:1782, :941]; E = shift(rd(D + f'art/{n}.png'), B)
    Z = np.max([poly(p) for p in s['zone']], 0); keep = Z == 0; keep[:, 500:] &= True; E = tone(E, B, keep)
    # wall in the drawing: near its own local wall colour and joined to the open wall
    y, x = np.mgrid[0:1672, 0:941].astype(np.float32); d = np.abs(E - NW).max(2); w = ((d < 20) & (y < DESK - 3)).astype(np.uint8); nn, lab, st, _ = cv2.connectedComponentsWithStats(w, connectivity=4)
    tee = poly([(440, 780), (560, 700), (760, 800), (760, DESK), (330, DESK), (380, 850)]) > .5; ids = {lab[60, 700], lab[60, 850], lab[300, 800]} - {0}     # the open wall, and the piece between Papa and the boy
    for i in range(1, nn):                                              # small gaps behind the arm and the chair stay as drawn: bounded by ink, no seam
        k = lab == i
        if st[i, 4] > 3000 and not tee[k].mean() > .4 and x[k].mean() > 330: ids.add(i)
    wall = np.isin(lab, list(ids)).astype(np.uint8)
    wall = cv2.morphologyEx(wall, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); fg = cv2.GaussianBlur(cv2.dilate(1 - wall, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), .6); fg[DESK - 2:] = 0
    new = NW * (1 - fg[..., None]) + E * fg[..., None]; zz = Z.copy(); zz[DESK - 2:] = 0; o = B * (1 - zz[..., None]) + new * zz[..., None]
    if s['low']:                                                    # the hand over the desk: whole shape, with its soft shadow left out
        x0, y0, x1, y1 = s['low']; sk = ((E[..., 0] > 150) & (E[..., 0] - E[..., 2] > 62) & (np.abs(E - B).max(2) > 22)).astype(np.uint8); q = np.zeros_like(sk); q[y0:y1, x0:x1] = sk[y0:y1, x0:x1]
        ink = (E.mean(2) < 100).astype(np.uint8); clo = ((E[..., 2] > E[..., 0] + 4) & (np.abs(E - B).max(2) > 18)).astype(np.uint8); q[y0:y1, x0:x1] |= clo[y0:y1, x0:x1]
        q = cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); nn, lab, st, _ = cv2.connectedComponentsWithStats(q, connectivity=8)
        if nn > 1: q = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
        q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); q |= cv2.dilate(q, np.ones((9, 9), np.uint8)) & ink; q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); q[:y0] = 0; q[:, x1:] = 0
        sh = cv2.GaussianBlur(cv2.warpAffine(q.astype(np.float32), np.float32([[1, 0, 5], [0, 1, 12]]), (941, 1672)), (0, 0), 8) * .28; sh[:DESK] = 0; sh[:, 1:][B[:, 1:].mean(2) < 0] = 0
        o = o * (1 - sh[..., None]) + np.float32([40, 40, 58]) * sh[..., None]; a = cv2.GaussianBlur(q.astype(np.float32), (3, 3), .6)[..., None]; o = o * (1 - a) + E * a
    full = full.copy(); full[110:1782, :941] = o; cv2.imwrite(D + f'src1x/{n}.png', cv2.cvtColor(np.clip(full, 0, 255).round().astype(np.uint8), cv2.COLOR_RGB2BGR))
    df = np.abs(o - B).max(2); print(n, 'boy head/right side changed px:', int((df[:, 540:] > 1).sum() if n != 'shawl-a' else (df[:, 665:] > 1).sum()))
if __name__ == '__main__':
    for n in sys.argv[1:]: comp(n)
