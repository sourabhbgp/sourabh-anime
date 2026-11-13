"""S1-23/24 HAND layers. Every drawing is a full-frame in-place edit on the HAND-N master, registered on the plate.
Per drawing: ARM = the cel forearm and hand (and, in the pinch drawings, the lifted roti edge) cut on its ink outline;
SHADOW = only the darkening the drawing puts on the mat, as a soft black layer (so no redrawn mat weave is pasted and
nothing shimmers under the hand). The plate itself is never changed."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T, numpy as np
from scipy import ndimage as ndi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = os.path.join(T.PROJ, 'prod/masters/HAND-N.png'); T.plate2x(M, 'plate.png'); os.makedirs('reg', exist_ok=True); os.makedirs('out', exist_ok=True)
P0 = T.load('plate.png'); H, W = P0.shape[:2]
# THE CUT'S PLATE. Every hand drawing (all are edits of K2) came back with the mat weave repainted and the steel plate
# about 45 px (1x) to the right of the HAND-N master. So this cut uses ONE fixed lower plate: HAND-K2-clean.png (the K2
# picture with the arm removed, one more in-place edit), pasted below a soft line across the cement floor; above the
# line it is the master. It is the same picture on every frame of the cut.
CLEAN = T.register_edit(M, 'HAND-K2-clean.png', [(0, 300, 1672, 941)], 'reg/CLEAN.png')
_yy = np.mgrid[0:H, 0:W][0]; LOW = np.clip((_yy - 1090) / 50.0, 0, 1)[..., None]
P = CLEAN * LOW + P0 * (1 - LOW); T.save(P, 'plate-cut.png')
NAMES = ['K2', 'IBA', 'DIP', 'IBB', 'K3', 'IBC', 'IBD', 'K4']
EXC = [(0, 300, 1420, 941)]                                   # the arm, its shadow and the roti edge live here (1x px)
BX0, BY0, BX1, BY1 = 0, 600, 2840, 1760                       # paste box, 2x px
yy, xx = np.mgrid[0:H, 0:W]; inbox = (xx < BX1) & (yy >= BY0) & (yy < BY1)
def dm(a, b, s): return np.abs(T.blur(a, s) - T.blur(b, s)).max(2)
def tex(a):
    l = T.lum(a); h = l - ndi.gaussian_filter(l, 3); return np.sqrt(ndi.gaussian_filter(h * h, 5))
prev = []
for n in NAMES:
    X = T.register_edit(M, 'HAND-%s.png' % n, EXC, 'reg/%s.png' % n)
    # ARM+ = the cel arm together with the dark core of its own shadow (difference from the plate), cut as one piece:
    # in this warm light skin and shadowed mat cannot be told apart by an automatic test (two tries failed), so the
    # static drawings keep their own shadow core, and only the soft outer shadow is the separate black layer.
    ring = ((dm(X, P, 1.0) > 34) | (dm(X, P, 3.0) > 30)) & inbox
    ring = ndi.binary_closing(ring, iterations=4)
    pad = np.pad(ring, ((0, 0), (1, 0)), constant_values=True)            # the arm leaves the frame at the left edge: close it there
    arm = ndi.binary_fill_holes(pad)[:, 1:]
    arm = ndi.binary_opening(arm, iterations=3); lab, k = ndi.label(arm); sz = ndi.sum(arm, lab, range(1, k + 1))
    arm = lab == (1 + int(np.argmax(sz)))                                 # one piece only: no stray specks of the edit's post or rim
    arm = ndi.binary_fill_holes(ndi.binary_closing(arm, iterations=6))
    a_arm = np.clip(ndi.gaussian_filter(ndi.binary_dilation(arm, iterations=1).astype(np.float32), 2.0), 0, 1)
    # shadow: how much darker the drawing is than the plate, outside the arm, low-passed (no weave detail)
    lp, lx = T.lum(T.blur(P, 6)), T.lum(T.blur(X, 6))
    sh = np.clip(1 - lx / np.maximum(lp, 1), 0, 0.75); sh = np.where(sh > 0.07, sh, 0) * inbox * (yy > 1150)
    grown = ndi.binary_dilation(arm, iterations=6)
    sh = np.where(grown, 0, sh); sh = ndi.gaussian_filter(sh, 5)
    sh = np.maximum(sh, ndi.gaussian_filter(np.where(grown, ndi.maximum_filter(sh, 25), 0), 4) * 0.0)
    T.save_rgba(X[BY0:BY1, BX0:BX1], a_arm[BY0:BY1, BX0:BX1], 'out/arm-%s.png' % n)
    T.save_rgba(np.zeros_like(X[BY0:BY1, BX0:BX1]), sh[BY0:BY1, BX0:BX1], 'out/sh-%s.png' % n)
    comp = P * (1 - sh[..., None]); comp = X * a_arm[..., None] + comp * (1 - a_arm[..., None])
    mg = np.zeros_like(P); mg[..., 0] = 255; mg[..., 2] = 255
    onm = X * a_arm[..., None] + mg * (1 - a_arm[..., None])
    prev.append(np.vstack([comp[BY0:BY1, :2400], onm[BY0:BY1, :2400]])[::3, ::3]); print(n, 'arm px', int(arm.sum()), 'shadow max %.2f' % sh.max())
json.dump({'x': BX0, 'y': BY0, 'w': BX1 - BX0, 'h': BY1 - BY0}, open('out/box.json', 'w'))
T.save(np.vstack([np.hstack(prev[:4]), np.hstack(prev[4:])]), 'chk-states.jpg', 88)

# ---- the travelling arm (frames 0 to 21): the K2 arm ALONE, drawn on transparency from K2 (HAND-K2-arm.png), so it can
# slide over the plate without dragging any mat weave with it. Fitted on K2's arm, toned to it; its shadow is a soft
# black layer made from its own shape (dropped straight below, never ahead of the fingers).
from PIL import Image
import cv2
A = np.asarray(Image.open('HAND-K2-arm.png').convert('RGBA').resize((1672, 941), Image.LANCZOS), np.float32)
K1 = T.load('HAND-K2.png', (1672, 941)); al1 = A[..., 3] / 255
zone = ndi.binary_erosion(al1 > 0.9, iterations=3)
(sc, dx, dy, e), _ = T.fit_sim(K1, A[..., :3].copy(), zone)
T.esr('HAND-K2-arm.png', 'HAND-K2-arm-x2.png', 2)
A2 = np.asarray(Image.open('HAND-K2-arm-x2.png').convert('RGBA').resize((W, H), Image.LANCZOS), np.float32)
Mx = np.float32([[sc, 0, (1 - sc) * W / 2 + 2 * dx], [0, sc, (1 - sc) * H / 2 + 2 * dy]])
A2 = cv2.warpAffine(A2, Mx, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
al = np.clip(A2[..., 3] / 255, 0, 1); rgb = A2[..., :3]
K2 = T.load('reg/K2.png'); core = ndi.binary_erosion(al > 0.95, iterations=6)
skin = core & (xx > 700); cloth = core & (xx < 560)
for zn in (skin, cloth):                                       # tone to the K2 drawing in the plate (skin and sleeve separately)
    g = np.median(K2[zn], 0) / np.maximum(np.median(rgb[zn], 0), 1)
    wz = ndi.gaussian_filter(zn.astype(np.float32), 30)[..., None]
    rgb = rgb * (1 + (g - 1) * np.clip(wz * 2.5, 0, 1))
al = np.clip((ndi.gaussian_filter(al, 1.0) - 0.5) / 0.4, 0, 1)
T.save_rgba(rgb[BY0:BY1, BX0:BX1], al[BY0:BY1, BX0:BX1], 'out/arm-K2T.png')
sh = ndi.shift(ndi.gaussian_filter(al, 18), (92, 8), order=1) * 0.80 * np.clip((yy - 1215) / 30.0, 0, 1) * np.clip((xx - 150) / 350.0, 0, 1)
sh = np.clip(sh, 0, 0.45) * (1 - al)
T.save_rgba(np.zeros_like(rgb[BY0:BY1, BX0:BX1]), sh[BY0:BY1, BX0:BX1], 'out/sh-K2T.png')
comp = P * (1 - sh[..., None]); comp = rgb * al[..., None] + comp * (1 - al[..., None])
T.save(np.vstack([comp[BY0:BY1, :2400], K2[BY0:BY1, :2400]])[::2, ::2], 'chk-K2T.jpg', 90)
print('K2 arm cel: scale %.4f shift %.2f,%.2f err %.2f' % (sc, dx, dy, e))
