"""Video-only cleanup of the old-plate ghost in H-push2-r1 / H-push3-r1 (the still files stay untouched).
Bare night table = the fixers' own pushbase{k} (seamless-cloned clean table) through build.grade(.,3), Lanczos 2x.
Replaced only: inside the plate's OLD place, outside its NEW place and outside his arm. Output: work/clean/H-push{k}.png"""
import os, sys, numpy as np, cv2
os.environ['NIGHT'] = '1'
WD = 'board/work-s2v5'; sys.path.insert(0, os.path.abspath(WD)); cwd = os.getcwd(); os.chdir(WD)
import build
from comp import load
os.chdir(cwd)
OUT = 'video/s2v5/work/clean'; os.makedirs(OUT, exist_ok=True)
def ell(cx, cy, a, b, s=2):
    m = np.zeros((3342, 1882), np.uint8); cv2.ellipse(m, (int(cx * s), int(cy * s)), (int(a * s), int(b * s)), 0, 0, 360, 255, -1); return m > 0
SK = np.array([(206, 160, 123), (195, 152, 120), (187, 148, 116), (196, 130, 88), (188, 120, 78), (179, 140, 112), (182, 129, 94)], np.float32)
for k, (dx, dy) in {2: (-4, 38), 3: (-8, 75)}.items():
    st = cv2.cvtColor(cv2.imread(f'board/frames/S2-H-push{k}-r1.png'), cv2.COLOR_BGR2RGB).astype(np.float32)
    pb = build.grade(load(f'{WD}/tablebare-clean.png'), 3)
    up = cv2.resize(pb, (1882, 3342), interpolation=cv2.INTER_LANCZOS4)
    old = ell(282, 1072, 112, 72); new = cv2.dilate(ell(282 + dx, 1072 + dy, 106, 66).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    # his arm: skin pixels near the plate, the component that comes down from the shawl, plus its ink outline
    box = np.zeros(old.shape, bool); box[1700:2350, 300:900] = True
    sk = ((np.sqrt(((st[:, :, None] - SK[None, None]) ** 2).sum(-1)).min(-1) < 34) & box).astype(np.uint8)
    n, lab, stt, _ = cv2.connectedComponentsWithStats(sk, 4)
    # the arm = the skin piece that crosses the row y=1885 between x 520 and 760 and reaches into the old plate
    cand = [l for l in np.unique(lab[1885, 520:760]) if l and (lab == l)[old].sum() > 50]
    arm = np.isin(lab, cand).astype(np.uint8)
    dist = np.sqrt(((st[:, :, None] - SK[None, None]) ** 2).sum(-1)).min(-1)
    ink = st.max(2) < 70                                   # his outline and finger lines
    loose = (((dist < 70) | ink) & (st.min(2) < 140) & box & (cv2.dilate(arm, np.ones((61, 61), np.uint8)) > 0)).astype(np.uint8)
    n2, lab2, _, _ = cv2.connectedComponentsWithStats(loose, 8)
    arm = np.isin(lab2, [l for l in np.unique(lab2[arm > 0]) if l]).astype(np.uint8)
    arm = cv2.morphologyEx(arm, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    ff = arm.copy(); fm = np.zeros((arm.shape[0] + 2, arm.shape[1] + 2), np.uint8); cv2.floodFill(ff, fm, (0, 0), 1); arm = arm | (1 - ff)
    comp = cv2.dilate(arm, np.ones((3, 3), np.uint8)) > 0                # the skin itself
    cs, _ = cv2.findContours(arm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    hull = np.zeros_like(arm); cv2.fillPoly(hull, [cv2.convexHull(np.vstack(cs))], 1); arm = hull & cv2.dilate(arm, np.ones((19, 19), np.uint8))   # the whole arm and hand, no holes
    armcore = comp
    arm = cv2.dilate(arm, np.ones((9, 9), np.uint8)) > 0
    print(k, 'arm comps', cand, 'arm px', int(arm.sum()))
    white = cv2.dilate(((st.min(2) > 110) & old & ~new).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0   # rice / steel left at the old place, also beside the hand
    skin = (np.sqrt(((st[:, :, None] - SK[None, None]) ** 2).sum(-1)).min(-1) < 30)
    m = ((old & ~new & ~arm) | (white & old & ~new & ~armcore)).astype(np.float32)
    m = cv2.GaussianBlur(m, (7, 7), 1.5)
    # colour-match the patch to the still on a ring of clean table just outside the old place
    ring = (cv2.dilate(old.astype(np.uint8), np.ones((41, 41), np.uint8)) > 0) & ~old & ~new & ~arm & box
    tb = (st[..., 0] > 85) & (st[..., 0] < 170) & (st[..., 1] > 45) & (st[..., 1] < 100) & (st[..., 2] < 70); ring &= tb
    gain = np.median(st[ring] / np.maximum(up[ring], 1), 0); print(k, 'gain', gain.round(3), 'patch px', int((m > 0.5).sum()))
    mb = (m > 0.02).astype(np.uint8) * 255
    mb = cv2.dilate(mb, np.ones((5, 5), np.uint8))
    ys, xs = np.nonzero(mb); ctr = (int((xs.min() + xs.max() + 1) // 2), int((ys.min() + ys.max() + 1) // 2))
    src = np.clip(up * gain, 0, 255).astype(np.uint8); dst = np.clip(st, 0, 255).astype(np.uint8)
    pc = cv2.seamlessClone(src, dst, mb, ctr, cv2.NORMAL_CLONE).astype(np.float32)   # Poisson: the patch meets the still's own table at its edge
    res = st * (1 - m[..., None]) + pc * m[..., None]
    # proof: nothing outside the patch changed
    print(k, 'changed outside the patch:', int(((np.abs(res - st).max(2) > 0.5) & (m == 0)).sum()))
    cv2.imwrite(f'{OUT}/H-push{k}.png', cv2.cvtColor(np.clip(res, 0, 255).round().astype(np.uint8), cv2.COLOR_RGB2BGR))
    cv2.imwrite(f'{OUT}/mask-push{k}.png', (m * 255).astype(np.uint8)); dbg = st.copy(); dbg[arm] = dbg[arm] * 0.5 + np.array([0, 255, 0]) * 0.5; dbg[m > 0.5] = dbg[m > 0.5] * 0.5 + np.array([255, 0, 0]) * 0.5; cv2.imwrite(f'{OUT}/dbg-push{k}.jpg', cv2.cvtColor(dbg[1800:2450, 250:950].astype(np.uint8), cv2.COLOR_RGB2BGR))
