"""Press redo (sheet D2): one fit for the fixed-camera 2x2 (her static hand, cell 1), his hand + handset + cord matte."""
import sys, json, os
sys.path.insert(0, os.path.dirname(__file__))
from anim_lib import *
F = ROOT + '/final/'
H, W = 1536, 1024
os.chdir(ROOT + '/anim')
plateD = load('work/plateD.png'); pB = load('work/plateB.png')
k5 = load(F + 'S1-05.png'); k6 = load(F + 'S1-06.png')
cells = cut_grid('sheets/D2/grid.png', 2, 2)
S, TX, TY = 0.9035, 25.1, 209.7
yy, xx = np.mgrid[0:H, 0:W]
herk = skin_like(k5) & (np.abs(k5 - pB).sum(-1) > 30); herk = ndi.binary_dilation(herk, iterations=3)
outs = []
for i, c in enumerate(cells, 1):
    c = resize(c, (1024, 1024))
    full = warp(c, S, TX, TY, (H, W))
    valid = ndi.binary_erosion(warp(np.ones((1024, 1024), np.float32), S, TX, TY, (H, W), order=0) > 0.5, iterations=3)
    dd = ndi.gaussian_filter(np.abs(full - plateD).sum(-1), 1.5)
    whiteish = (full.min(-1) > 140) & ((full.max(-1) - full.min(-1)) < 90)
    orange = (full[..., 0] > 190) & (full[..., 1] > 70) & (full[..., 1] < 160) & (full[..., 2] < 100) & valid & (dd > 60)
    orange &= (xx > 250) & (xx < 950) & (yy > 300) & (yy < 1000)
    orange = ndi.binary_opening(orange, iterations=2)
    lab, n = ndi.label(orange); sz = ndi.sum(orange, lab, range(1, n + 1)); btn = lab == (np.argmax(sz) + 1)
    cy, cx = ndi.center_of_mass(btn)
    region = ((xx > 430) & (yy < 1000)) | ((np.abs(xx - cx) < 80) & (yy >= 1000) & (yy < 1420))
    region &= ~herk
    m = (dd > 35) & valid & region
    m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m); sz = ndi.sum(m, lab, range(1, n + 1))
    m = np.isin(lab, [j + 1 for j, v in enumerate(sz) if v > 1500])
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=4)) & valid & region
    a = np.clip(ndi.gaussian_filter(m.astype(np.float32), 1.2) * 1.5, 0, 1)
    save(full, 'work/D2/al-%02d.png' % i); save(valid * 255, 'work/D2/valid-%02d.png' % i); save(to_rgba(full, a), 'work/D2/L-%02d.png' % i)
    outs.append(resize(comp(plateD, [to_rgba(full, a)]), (256, 384)))
    print(i, 'button at', int(cx), int(cy))
save(np.concatenate([resize(k5, (256, 384))] + outs + [resize(k6, (256, 384))], 1), 'work/D2/strip.png')
