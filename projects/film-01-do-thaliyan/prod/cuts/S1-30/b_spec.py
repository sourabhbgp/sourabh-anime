"""kit layers (code, no image) + spec.json for S1-30 and S1-33 (shared FACE-LOW set).
leaf : soft leaf shadows on the sunlit wall and jamb (multiply), drifting on FILM time + a slow sway, background camera.
dap  : leaf dapple on her picture-left shoulder (multiply, clipped to her matte, moves with her), breathing opacity.
shade: a 3% shade on the lit side; S1-30 holds it, S1-33 lifts it (light 3% stronger by the end)."""
from f4 import *
import json, math
P = L.load(A + 'BG-LOW.png'); H, W = P.shape[:2]
rng = np.random.default_rng(7)
def blobs(w, h, n, rmin, rmax, seed):
    r = np.random.default_rng(seed); m = np.zeros((h, w), np.float32); yy, xx = np.mgrid[0:h, 0:w]
    for _ in range(n):
        cx, cy, a, b, t = r.uniform(0, w), r.uniform(0, h), r.uniform(rmin, rmax), r.uniform(rmin, rmax) * 0.5, r.uniform(0, math.pi)
        X = (xx - cx) * math.cos(t) + (yy - cy) * math.sin(t); Y = -(xx - cx) * math.sin(t) + (yy - cy) * math.cos(t)
        m = np.maximum(m, ((X / a) ** 2 + (Y / b) ** 2 < 1).astype(np.float32))
    return m
# leaf: map 1700 x 1882 placed at x -700 (+ film drift); dark only over the wall and jamb (fades out by map x ~1500)
lw = 1700; lm = blobs(lw // 4, H // 4, 70, 18, 46, 3); lm = np.asarray(Image.fromarray((lm * 255).astype(np.uint8)).resize((lw, H), Image.BILINEAR), np.float32) / 255
lm = ndi.gaussian_filter(lm, 22)                                 # out of focus wall: soft shadows
fx = np.clip((1500 - np.arange(lw)) / 300, 0, 1); fx = fx * fx * (3 - 2 * fx)
S = 1 - 0.13 * lm * fx[None, :]; L.save_shadow(S, [0, 0, lw, H], A + 'leaf.png')
# dapple on her picture-left shoulder (maroon blouse in the sun): plate box x 1250..2000, y 1560..1882
m = np.load(T + 'm.npy'); bx0, by0, bx1, by1 = 1250, 1560, 2000, 1882
dm = blobs((bx1 - bx0) // 2, (by1 - by0) // 2, 12, 14, 34, 11); dm = np.asarray(Image.fromarray((dm * 255).astype(np.uint8)).resize((bx1 - bx0, by1 - by0), Image.BILINEAR), np.float32) / 255
dm = ndi.gaussian_filter(dm, 9) * ndi.gaussian_filter(m[by0:by1, bx0:bx1], 1.0)
S = 1 - 0.16 * dm; L.save_shadow(S, [0, 0, bx1 - bx0, by1 - by0], A + 'dap.png')
# shade: 3% on the lit side (wall, her lit cheek), fading toward picture right
gx = np.clip(1 - np.arange(W) / (W * 0.85), 0, 1); S = np.repeat((1 - 0.035 * (0.4 + 0.6 * gx))[None, :], H, 0)
L.save_shadow(S, [0, 0, W, H], A + 'shade.png')

PJ = json.load(open(D + 'patches.json'))['zones']
CH = [1204, 36, 2140, 1846]
def spec(cut, frames, t0, cam, breath, sched, shade_op, chscale):
    v = 4.0                                                      # leaf drift, plate px per film second
    leaf_slide = [[f, round(v * (t0 + f / 24) - 340 + 6 * math.sin(2 * math.pi * (t0 + f / 24) / 3.7), 2), round(2 * math.sin(2 * math.pi * (t0 + f / 24) / 5.3), 2), 'smooth'] for f in range(0, frames + 1, 3)]
    dap_op = [[f, round(0.75 + 0.25 * math.sin(2 * math.pi * (t0 + f / 24) / 3.7), 3), 'smooth'] for f in range(0, frames + 1, 3)]
    # the camera IS the background's camera (55% of the push); the character takes the rest as a whole-layer scale
    # about one fixed point (same for both cuts), so the plate never moves under the camera (the gate can measure it)
    ch = dict(slide=breath, scale=chscale, origin=[0.52 * W, 0.49 * H])
    lay = [dict(id='bg', src='BG-LOW.png', box=[0, 0, W, H]),
           dict(id='leaf', src='leaf.png', blend='multiply', box=[-700, 0, lw, H], slide=leaf_slide),
           dict(id='char', states={'base': 'CHAR-base.png'}, sched=[[0, 'base']], box=CH, figure=True, **ch)]
    for z, ly in (('UPPER', 'up'), ('LOWER', 'lo'), ('EYES', 'ey')):
        names = sorted({s for _, s in sched.get(ly, []) if s})
        if not names: continue                                   # round 1: UPPER no longer used (brows stay the base)
        lay.append(dict(id=ly, box=PJ[z], states={n: 'p-%s-%s.png' % (n, z) for n in names}, sched=sched[ly], **ch))
    lay.append(dict(id='dap', src='dap.png', blend='multiply', box=[bx0, by0], op=dap_op, **ch))
    lay.append(dict(id='shade', src='shade.png', blend='multiply', box=[0, 0, W, H], op=shade_op))
    return dict(cut=cut, frames=frames, iw=W, ih=H, cam=cam, layers=lay)
s30 = spec('S1-30', 67, 84.0,
           [dict(f=0, z=1.0, cx=0.5, cy=0.5), dict(f=67, z=round(1.06 ** .55, 5), cx=0.511, cy=0.4945, ease='lin')],
           [[0, 0, 0], [44, 0, -2.6, 'smooth'], [67, 0, -2.6]],
           dict(lo=[[0, None], [39, 'seen_ib']],     # round 1: every eye state on the EYES layer, under the base brows
                ey=[[0, None], [19, 'blinkhalf'], [20, 'blinkshut'], [22, 'blinkhalf'], [23, 'dropped'], [39, 'seen_ib']]),
           [[0, 1.0]], [[0, 1.0], [67, round(1.06 ** .45, 5), 'lin']])
s33 = spec('S1-33', 132, 90.5,
           [dict(f=0, z=round(1.06 ** .55, 5), cx=0.511, cy=0.4945), dict(f=132, z=round(1.18 ** .55, 5), cx=0.533, cy=0.4835, ease='lin')],
           [[0, 0, -2.6], [97, 0, -2.6], [120, 0, -6.1, 'smooth'], [132, 0, -6.1]],
           # round 1: the smile eyes (lids part-way, lower lids up, irises DOWN on the plate) arrive at f10 over the
           # edited cheeks-lift lower face; f41 and f47 change only the mouth (no upper-face pop)
           dict(lo=[[0, 'seen_ib'], [4, 'cheeks_ib'], [10, 'cheeks2'], [41, 'smile_ib3'], [47, 'smile2']],
                ey=[[0, 'seen_ib'], [4, 'cheeks_ib'], [10, 'smile2'], [89, 'sblinkhalf2'], [91, 'sblinkshut'], [95, 'sblinkhalf2'], [97, 'smile2']]),
           [[0, 1.0], [132, 0.0, 'lin']], [[0, round(1.06 ** .45, 5)], [132, round(1.18 ** .45, 5), 'lin']])
for s in (s30, s33): json.dump(s, open(T + 'spec-%s.json' % s['cut'], 'w'), indent=1)
print('ok')
