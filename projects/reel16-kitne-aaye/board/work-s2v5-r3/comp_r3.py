"""Fix round 3 art (FIXES-S2V5-V3.md): Papa's exit drawings onto the approved empty-arch still (H-thumb-up-r1), figure only.
Same method as round 2's comp_papa.py (in-place Codex edits, solid figure matte from the diff vs the empty arch, Real-ESRGAN x2,
pasted onto the approved 2x still, 0 px changed outside the matte), plus ADD: polygons (1x aligned coords) that are forced into
the matte where the figure has the same tone as the almirah behind it (A1: the dark grey vest over the dark green almirah
fell out of round 2's diff matte and left a hole in his back).
Run: .venv-parler/bin/python comp_r3.py <codex 1x png> <name> [add-key]
"""
import sys, os, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'work-s2v5'))
from comp import load, save, align, paste

ESR = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD = os.path.expanduser('~/tools/realesrgan/models')
os.chdir(HERE)
base = load('../work-s2v5-r2/base-H-thumb-up.png'); H, W = base.shape[:2]
A2 = load('../frames/S2-H-thumb-up-r1.png')
X0, Y0, X1, Y1 = 0, 190, 380, 975
EXIT = [[X0 / W, Y0 / H, X1 / W, Y1 / H]]
Z = np.zeros((H, W), np.uint8); Z[Y0:Y1, X0:X1] = 1
Z[640:, 316:] = 0                     # the boy's raised thumb and hair
# polygons forced into the matte, 1x aligned coords (x, y)
ADD = {
    # step3: the vest back between the body edge and the strap, shoulder to hem (round 2 hole at 1x x 58-100, y 392-535)
    'step3': [[(40, 392), (63, 384), (86, 398), (100, 420), (104, 460), (112, 520), (118, 545), (40, 545)]],
    # step2b-d: the vest back from the shoulder down along its outline to the bag (same tone fall-out, 1x x 127-165, y 385-480)
    'step2b-d': [[(110, 378), (135, 385), (152, 400), (162, 420), (165, 445), (164, 480), (167, 520), (171, 548), (120, 548), (110, 450)]],
}
for d in ('masks', 'x1', 'out2x'):
    os.makedirs(d, exist_ok=True)

src, name = sys.argv[1], sys.argv[2]
add = ADD.get(sys.argv[3], []) if len(sys.argv) > 3 else []
e = load(src)
if e.shape != base.shape:
    e = cv2.resize(e, (W, H), interpolation=cv2.INTER_LANCZOS4)
ae, warp = align(base, e, EXIT)
save(ae, f'x1/{name}-aligned.png')
d = (np.abs(ae - base).max(axis=2) > 26).astype(np.uint8) * Z
d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(d, 8)
d = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 1500]).astype(np.uint8)
for poly in add:
    cv2.fillPoly(d, [np.array(poly, np.int32)], 1)
d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((31, 5), np.uint8))      # bridge any horizontal band
d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((5, 15), np.uint8))
ff = d.copy(); fm = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, fm, (W - 1, 0), 1); d = (d | (1 - ff)) * Z
d = cv2.dilate(d, np.ones((5, 5), np.uint8)) * Z
m = cv2.GaussianBlur(d.astype(np.float32), (5, 5), 1.0) * Z
ring = (cv2.dilate(d, np.ones((15, 15), np.uint8)) > 0) & (m < 0.02) & (np.abs(ae - base).max(axis=2) < 40)
if ring.sum() > 50:
    g = (base[ring].mean(0) + 1) / (ae[ring].mean(0) + 1); ae = np.clip(ae * g[None, None], 0, 255)
save(paste(base, ae, m), f'x1/{name}.png'); save(m * 255, f'masks/{name}.png')
subprocess.run([ESR, '-i', f'x1/{name}.png', '-o', f'x1/{name}-x2.png', '-m', MOD, '-n', 'realesr-animevideov3', '-s', '2'],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
X2 = load(f'x1/{name}-x2.png')
m2 = cv2.GaussianBlur(cv2.resize(m, (A2.shape[1], A2.shape[0]), interpolation=cv2.INTER_LINEAR), (5, 5), 1.2); m2[m2 < 0.004] = 0
out = paste(A2, X2, m2); save(out, f'out2x/{name}.png'); save(m2 * 255, f'masks/{name}-2x.png')
print(name, 'warp', np.round(warp, 3).tolist(), 'outside max diff', float(np.abs(load(f'out2x/{name}.png') - A2).max(axis=2)[m2 == 0].max()))
