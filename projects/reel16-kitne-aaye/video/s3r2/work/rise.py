"""Papa straightens and bends in eased steps: his head and torso (drawn in FRONT of his arm) are one whole layer, moved straight down by a few pixels, never turned or stretched.
The arm, the hand on the shoulder, shawl, chair, desk and the boy stay the still's pixels. -> src1x/<name>.png"""
import sys, os, cv2, numpy as np
R16 = '/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; os.chdir(R16 + 'board/work-s3'); sys.dont_write_bytecode = True; sys.path.insert(0, '.')
import fix1
NW = fix1.NW; D = R16 + 'video/s3r2/work/src1x/'; O = R16 + 'board/work-s3/out-fix/'; L1 = R16 + 'video/s3r1/work/src1x/'; DESK = 1262 + 110
rd = lambda p: cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype(np.float32)
SH = [(0, 0), (478, 0), (478, 470), (446, 496), (436, 518), (418, 541), (400, 561), (384, 578), (378, 586), (373, 610), (366, 632), (350, 665), (330, 701), (310, 737), (283, 785), (262, 815), (240, 843), (230, 858), (222, 875), (212, 897), (207, 920), (207, 960), (210, 1010), (197, 1028), (190, 1044), (189, DESK), (0, DESK)]
LI = [(0, 0), (478, 0), (478, 520), (425, 560), (413, 587), (400, 606), (385, 622), (370, 637), (362, 652), (352, 680), (340, 702), (318, 735), (298, 767), (270, 803), (240, 838), (215, 868), (209, 882), (197, 906), (195, 922), (197, 960), (200, 1012), (193, 1034), (189, 1050), (188, DESK), (0, DESK)]
def move(X, P, d):
    P = [(x + 2.2 if 586 < y < 1012 and x > 190 else x, y) for x, y in P]                                    # the whole ink line of the chest goes with him
    h, w = X.shape[:2]; Z = 4; m = np.zeros((h * Z, w * Z), np.uint8); cv2.fillPoly(m, [np.int32(np.float32(P) * Z)], 255); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    r = X - NW; ink = np.abs(r).max(2); T = np.float32([[1, 0, 0], [0, 1, d]]); sh = lambda z: cv2.warpAffine(z, T, (w, h), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    fig = cv2.morphologyEx((ink > 7).astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(fig); fig = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 150]).astype(np.uint8)
    inner = cv2.dilate(fig, np.ones((3, 3), np.uint8)) * (m > 0); clean = X * (1 - (inner * m)[..., None]) + NW * (inner * m)[..., None]      # the wall where he was
    ms, rs, fs = sh(m), sh(r), sh((inner > 0).astype(np.float32)); wall = (np.abs(clean - NW).max(2) < 7)
    a = np.where(wall, 1., np.clip(np.abs(rs).max(2) / 45, 0, 1)) * ms * fs; a[DESK - 2:] = 0
    chair = np.zeros((h, w), np.uint8); cv2.fillPoly(chair, [np.int32([(196, 1040), (206, 1022), (222, 1012), (330, 1008), (330, DESK), (196, DESK)])], 1); a[chair > 0] = 0
    o = clean * (1 - a[..., None]) + (NW + rs) * a[..., None]; o[DESK - 2:] = X[DESK - 2:]; return np.clip(o, 0, 255)
J = {'lift-talk-lo': (O + '2-lift-talk.png', LI, 13), 'lift-smile-lo': (L1 + '2-lift-smile.png', LI, 13),
     'rise-1': (O + '2-shawl-aa.png', SH, 54), 'rise-2': (O + '2-shawl-aa.png', SH, 26), 'rise-3': (O + '2-shawl-aa.png', SH, 8), 'bend-0': (O + '2-shawl-talk.png', SH, 26)}
if __name__ == '__main__':
    for n, (p, P, d) in J.items():
        X = rd(p); o = move(X, P, d); cv2.imwrite(D + n + '.png', cv2.cvtColor(o.round().astype(np.uint8), cv2.COLOR_RGB2BGR)); print(n, 'changed px right of x 480:', int((np.abs(o - X).max(2)[:, 480:] > 0).sum()))
