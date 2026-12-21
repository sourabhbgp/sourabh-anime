"""Item E: Papa's exit drawings onto the approved empty-arch still (H-thumb-up-r1), figure only.
Run: .venv-parler/bin/python comp_papa.py <name> [<name> ...]   (edits <name>.png, Codex redraws of the smile still)
Matte = a SOLID silhouette of the new figure: changed pixels vs the empty arch inside the exit box, thin redraw lines
opened away, closed (also with a tall kernel so a dark trouser over the dark almirah base line never leaves a band),
holes filled, largest pieces only; the boy's raised thumb is never touched. 1x composite -> Real-ESRGAN x2 -> pasted
onto the approved 2x still with the 2x matte (outside it the still is byte-identical, printed).
"""
import sys, os, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work-s2v5'))
from comp import load, save, align, paste

ESR = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD = os.path.expanduser('~/tools/realesrgan/models')
base = load('base-H-thumb-up.png'); H, W = base.shape[:2]
A2 = load('../frames/S2-H-thumb-up-r1.png')
X0, Y0, X1, Y1 = 0, 190, 380, 975
EXIT = [[X0 / W, Y0 / H, X1 / W, Y1 / H]]
Z = np.zeros((H, W), np.uint8); Z[Y0:Y1, X0:X1] = 1
Z[640:, 316:] = 0                     # the boy's raised thumb and hair
os.makedirs('masks', exist_ok=True); os.makedirs('x1', exist_ok=True); os.makedirs('out2x', exist_ok=True)
for name in sys.argv[1:]:
    e = load(name + '.png')
    if e.shape != base.shape:
        e = cv2.resize(e, (W, H), interpolation=cv2.INTER_LANCZOS4)
    ae, warp = align(base, e, EXIT)
    d = (np.abs(ae - base).max(axis=2) > 26).astype(np.uint8) * Z
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(d, 8)
    d = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 1500]).astype(np.uint8)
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
