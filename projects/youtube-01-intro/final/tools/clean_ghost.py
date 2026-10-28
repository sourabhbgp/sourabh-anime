"""After a region redraw that moves his head (S1-02m from S1-02n, the head-turn drawings): wall pixels where the OLD hero
was and the NEW hero is not are refilled from the surrounding original wall (multi-scale normalised blur, neutral grey),
so no ghost of the old head stays. Usage: clean_ghost.py <plate_with_old_hero> <old_hero_mask.png> <new.png> <out.png> x0,y0,x1,y1"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
plate, omask, new, out = sys.argv[1:5]; x0, y0, x1, y1 = map(int, sys.argv[5].split(","))
P = np.asarray(Image.open(plate).convert("RGB")).astype(float); N = np.asarray(Image.open(new).convert("RGB")).astype(float)
H, W, _ = N.shape
om = np.asarray(Image.open(omask).convert("L").resize((W, H), Image.BILINEAR)) > 80
om = nd.binary_dilation(om, iterations=next((int(a) for a in sys.argv[6:] if a.isdigit()), 6))
L = N @ [0.3, 0.59, 0.11]; sat = N.max(-1) - N.min(-1)
nh = (sat > 25) | (L < 45)                                       # his colour and black hair
lab, n = nd.label(nh); sz = nd.sum(nh, lab, range(1, n + 1)); nh = np.isin(lab, 1 + np.nonzero(sz > 3000)[0])
nh = nd.binary_dilation(nd.binary_fill_holes(nh), iterations=2)
box = np.zeros((H, W), bool); box[y0:y1, x0:x1] = True
LP = P @ [0.3, 0.59, 0.11]
tips = nd.binary_dilation((LP < nd.median_filter(LP, 21) - 18) & nd.binary_dilation(om, iterations=40) & ~nd.binary_dilation(om, iterations=4), iterations=3)
hole = box & (om | tips) if "--tips" in sys.argv else box & om
sb = np.zeros((H, W), bool)
for a_ in sys.argv[6:]:
    if a_.startswith("--speckbox="):                                # per-shot: where old hair tips are left (repeatable)
        q = list(map(int, a_[11:].split(","))); sb[q[1]:q[3], q[0]:q[2]] = True
specks = (LP < nd.median_filter(LP, 21) - 25) & ~nh & sb
lab_, n_ = nd.label(specks); sz_ = nd.sum(specks, lab_, range(1, n_ + 1))
hole |= nd.binary_dilation(np.isin(lab_, 1 + np.nonzero(sz_ < 1500)[0]), iterations=3)
LPk = P @ [0.3, 0.59, 0.11]
known = (~om & ~nh & (LPk > nd.median_filter(LPk, 41) - 10) & (LPk > 90)).astype(float)  # plain wall only
fill = np.zeros_like(N); done = ~hole
for sg in (5, 12, 30, 80, 200):                                  # plain wall: isotropic fill from wall pixels only
    den = nd.gaussian_filter(known, sg); f = np.stack([nd.gaussian_filter(P[..., c] * known, sg) for c in range(3)], -1) / np.maximum(den, 1e-6)[..., None]
    ok = ((den > 0.2) | (sg == 200)) & ~done; fill[ok] = f[ok]; done |= ok
for a_ in sys.argv[6:]:
    if a_.startswith("--vbox="):                                  # a vertical structure (door frame): fill along columns
        q = list(map(int, a_[7:].split(","))); vb = np.zeros((H, W), bool); vb[q[1]:q[3], q[0]:q[2]] = True
        kv = (~hole).astype(float)
        den = nd.gaussian_filter1d(kv, 40, axis=0); f = np.stack([nd.gaussian_filter1d(P[..., c] * kv, 40, axis=0) for c in range(3)], -1) / np.maximum(den, 1e-6)[..., None]
        ok = vb & hole & (den > 0.1); fill[ok] = f[ok]
fill = np.repeat((fill @ [0.3, 0.59, 0.11])[..., None], 3, -1)
for a_ in sys.argv[6:]:
    if a_.startswith("--fill="):                                    # a clean wall plate (model edit without him)
        Fp = np.asarray(Image.open(a_[7:]).convert("RGB")).astype(float); fill = np.repeat((Fp @ [0.3, 0.59, 0.11])[..., None], 3, -1)
bg = np.where((hole & ~nh)[..., None], fill, P)                 # under his new figure the plate stays (fades to the same tee)                          # the original wall, old head painted out
ramp = np.zeros((H, W)); ramp[y0:y1, x0:x1] = 1
ramp = nd.distance_transform_edt(ramp)                         # feather toward the box edges (not toward frame edges)
for side, cond in ((0, y0 == 0), (1, x0 == 0), (2, y1 == H), (3, x1 == W)):
    pass
ramp = np.clip(ramp / 40.0, 0, 1)
if y0 == 0: ramp[:40] = np.maximum(ramp[:40], ramp[40:41])
keep = (nd.gaussian_filter((nh & box).astype(float), 1.0) * ramp)[..., None]  # only his new figure comes from the redraw
Image.fromarray(np.clip(N * keep + bg * (1 - keep), 0, 255).round().astype(np.uint8)).save(out); print(out, int(hole.sum()))
