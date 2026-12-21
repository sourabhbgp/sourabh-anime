"""Fix round 2 art: composite one Codex arm edit onto its approved still, only inside a tight arm matte.
Run: .venv-parler/bin/python comp_r2.py <name> <base1x> <edit> <approved2x> <out2x> '<zone px x0,y0,x1,y1 at 1x>' ['<exclude boxes json>'] [thr]
1. align the edit to the 1x base on everything outside the zone (comp.align, ECC affine)
2. matte = pixels that really differ inside the zone (opened, closed, holes filled, grown 3 px, feathered 3 px), minus excludes
3. 1x composite (gain matched at the matte edge) -> Real-ESRGAN x2 (same model as round 1) -> pasted onto the approved 2x
   still with the 2x matte: outside the matte the new still IS the approved still, byte for byte (printed).
"""
import sys, os, json, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work-s2v5'))
from comp import load, save, align, paste

ESR = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD = os.path.expanduser('~/tools/realesrgan/models')
name, b1, ed, a2, o2, zone = sys.argv[1:7]
excl = json.loads(sys.argv[7]) if len(sys.argv) > 7 else []
thr = int(sys.argv[8]) if len(sys.argv) > 8 else 30
os.makedirs('masks', exist_ok=True); os.makedirs('x1', exist_ok=True)
base = load(b1); H, W = base.shape[:2]
x0, y0, x1, y1 = json.loads(zone)
fr = [[x0 / W, y0 / H, x1 / W, y1 / H]]
e = load(ed)
if e.shape != base.shape:
    e = cv2.resize(e, (W, H), interpolation=cv2.INTER_LANCZOS4)
ae, warp = align(base, e, fr)
print('warp', np.round(warp, 4).tolist())
Z = np.zeros((H, W), np.uint8); Z[y0:y1, x0:x1] = 1
for bx in excl:
    Z[bx[1]:bx[3], bx[0]:bx[2]] = 0
d = (np.abs(ae - base).max(axis=2) > thr).astype(np.uint8) * Z
d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
ff = d.copy(); fm = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, fm, (0, 0), 1); d = d | (1 - ff)
n, lab, st, _ = cv2.connectedComponentsWithStats(d, 8)
keep = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 400]
d = np.isin(lab, keep).astype(np.uint8)
d = cv2.dilate(d, np.ones((7, 7), np.uint8)) * Z
m = cv2.GaussianBlur(d.astype(np.float32), (7, 7), 1.5) * Z
# gain match on a ring just outside the matte where both agree
ring = (cv2.dilate(d, np.ones((15, 15), np.uint8)) > 0) & (m < 0.02) & (np.abs(ae - base).max(axis=2) < 40)
if ring.sum() > 50:
    g = (base[ring].mean(0) + 1) / (ae[ring].mean(0) + 1); ae = np.clip(ae * g[None, None], 0, 255); print('gain', np.round(g, 3).tolist())
c1 = paste(base, ae, m)
save(c1, f'x1/{name}.png'); save(m * 255, f'masks/{name}.png')
subprocess.run([ESR, '-i', f'x1/{name}.png', '-o', f'x1/{name}-x2.png', '-m', MOD, '-n', 'realesr-animevideov3', '-s', '2'],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
A2 = load(a2); X2 = load(f'x1/{name}-x2.png')
m2 = cv2.resize(m, (A2.shape[1], A2.shape[0]), interpolation=cv2.INTER_LINEAR)
m2 = cv2.GaussianBlur(m2, (5, 5), 1.2); m2[m2 < 0.004] = 0
out = paste(A2, X2, m2)
save(out, o2); save(m2 * 255, f'masks/{name}-2x.png')
o = m2 == 0
print(name, 'outside matte max diff vs approved 2x:', float(np.abs(load(o2) - A2).max(axis=2)[o].max()), 'matte px 1x', int(d.sum()))
