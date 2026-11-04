"""N4-04 O-night and its press poses: the door zone of R8 came back with a blue halo and a dark frame (from the lifted S3-22a patch). Halo painted to wall, frame to wood, blue floor on our side of the door to night floor, then night grade and the lamp wedge. Run with lab/draw-test/.venv/bin/python."""
import os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n, s4_frames as f
K = 1404 / 941
P = lambda pts: [(int(x * K), int(y * K)) for x, y in pts]
def fix(r):
    a = r.astype(np.float32)
    halo = np.zeros(r.shape[:2], np.uint8)
    cv2.fillPoly(halo, [np.int32(P([(598, 22), (852, 0), (852, 36), (622, 40), (620, 700), (598, 700)]))], 255)
    a = cv2.inpaint(r, halo, 9, cv2.INPAINT_TELEA).astype(np.float32)
    # frame to wood
    fr = n.poly(r.shape, P([(622, 38), (850, 38), (850, 66), (665, 66), (665, 690), (622, 692)]), 1)[..., None]
    lum = a.mean(2, keepdims=True); wood = np.clip(lum * 1.6 + 70, 0, 255) * np.float32((.2, .42, .85)); a = a * (1 - fr) + wood * fr
    # floor on our side of the door: blue pushed to the warm floor's colour, tile lines kept, soft edge
    rows = np.arange(r.shape[0])[:, None]
    blue = ((a[..., 0] > a[..., 2] - 12) & (rows > 700 * K) & (rows < 960 * K)).astype(np.float32); blue[:, :int(600 * K)] = 0
    blue = cv2.GaussianBlur(cv2.dilate(blue, np.ones((15, 15), np.uint8)), (0, 0), 16)[..., None] * (1 - n.poly(r.shape, P([(851, 0), (941, 0), (941, 790), (851, 830)]), 1))[..., None]
    lum = a.mean(2, keepdims=True); flo = np.clip(lum * 2.05, 0, 255) * np.float32((.72, .86, 1.0)); a = a * (1 - blue) + flo * blue
    return a
def night(a):
    g = n.grade(a, [(380, 620, 400, 460, 1.0)], gain=(.72, .49, .51), lift=(30, 19, 19), extra=[(1000, 1820, 360, 240, .62)])
    wd = n.poly(a.shape, P([(668, 700), (860, 700), (850, 600), (760, 560)]), 14)[..., None]
    fade = np.clip((np.arange(a.shape[0], dtype=np.float32) - 520 * K) / (190 * K), 0, 1)[:, None, None] ** 1.3 * .7
    return g * (1 - wd * fade) + (np.float32((60, 110, 170)) + a * .2) * wd * fade
r = f.up('R8-O-night', 'N4-04-O-night-raw'); base = fix(r); g = night(base); print(n.stats(g)); n.save('N4-04-O-night', g)
np.save(os.path.join(n.HERE, 's4/O-base.npy'), base.astype(np.float32))
# press poses: each cell of R9 back to the 380x320 raw crop (x 540 to 920, y 1020 to 1340), pasted on the graded plate through the hand zone. The tablet goes with the closed fingers.
g9 = cv2.imread(os.path.join(f.K, 'R9-O-press.png')); H, W = g9.shape[:2]; 
wcol = (g9.min(2) > 235).mean(0) > .9; xs = np.where(wcol)[0]; gl, gr = xs.min(), xs.max()
C = [g9[:, :gl], g9[:, gr + 1:]]
for i, c in enumerate(C, 1):
    cu = os.path.join(f.T, f'R9-c{i}.png'); cv2.imwrite(cu, c); u = cu[:-4] + '-x4.png'
    import subprocess; subprocess.run(['./realesrgan-ncnn-vulkan', '-i', cu, '-o', u, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
    x0, y0, x1, y1 = [int(v * K) for v in (540, 1020, 920, 1340)]; iu = cv2.imread(u); c4 = cv2.resize(iu, (x1 - x0, round((x1 - x0) * iu.shape[0] / iu.shape[1])), interpolation=cv2.INTER_AREA)[:y1 - y0].astype(np.float32)  # uniform, top-aligned: ChatGPT added height at the bottom
    fr = base.copy(); old = fr.copy()
    m = np.zeros(r.shape[:2], np.float32); m[y0:y1, x0:x1] = 1; m[y0:y0 + 3] = 0
    # hand zone only: blanket outside stays the plate's
    zone = n.poly(r.shape, P([(545, 1140), (610, 1090), (760, 1070), (900, 1080), (905, 1230), (800, 1270), (640, 1300), (545, 1320)]), 5)
    fr[y0:y1, x0:x1] = old[y0:y1, x0:x1] * (1 - zone[y0:y1, x0:x1, None]) + c4 * zone[y0:y1, x0:x1, None]
    gg = night(fr); print(i, n.stats(gg)); n.save(f'N4-04-O-press{i}', gg)
