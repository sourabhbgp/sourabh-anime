"""FINAL2 QA fault 2: re-render C17 shot S2d (the moment, J2 frames 1136..1291) from its HyperFrames plates with the push moved up.
camera as compositions/s1test.html: kb transform-origin 540,960, scale z, translate x,y; one sine.inOut fromTo 42.100 + 5.2 s;
panel p1 (02aM) fades in 44.100 (0.667 s sine.inOut), p2 (02aL) fades in 45.266; black dip 0 -> 0.95 over 46.9..47.3 sine.inOut."""
import numpy as np, cv2, math, json, os
FIT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 's2d_fit.json')))   # per-channel gain/offset to the J2 frames (old camera, PSNR 34.6 to 42.7 dB)
IMG = 'video-s1test-C17/assets/img/'
L = cv2.imread(IMG + 'S2d-S2-02aL.jpg').astype(np.float32); M = cv2.imread(IMG + 'S2d-S2-02aM.jpg').astype(np.float32)
sine = lambda u: -(math.cos(math.pi * min(max(u, 0), 1)) - 1) / 2
OLD = dict(z=(1.3, 1.8), x=(84.24, 116.64), y=(249.60, 428.54))
NEW = dict(z=(1.3, 1.8), x=(84.24, 116.64), y=(-140.0, 178.54))   # start: the box ends above y 1500; end: 250 px up (QA), her face stays in
J2_TO_C17 = 127
def frame(nj, cam=NEW):
    t = (nj + J2_TO_C17) / 30
    e = sine((t - 42.1) / 5.2)
    z, x, y = [cam[k][0] + (cam[k][1] - cam[k][0]) * e for k in 'zxy']
    for k, v in (('x', x), ('y', y)):
        lim = (z - 1) * (540 if k == 'x' else 960); assert -lim - 1e-6 <= v <= lim + 1e-6, (k, v, lim)
    s = z / 2   # image px are 2x layout px
    A = np.float32([[s, 0, 540 + x - z * 540], [0, s, 960 + y - z * 960]])
    w = lambda im: cv2.warpAffine(im, A, (1080, 1920), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    a1 = sine((t - 44.1) / 0.667); a2 = sine((t - 45.266) / 0.667)
    out = w(L)
    if a1 > 0: out = out * (1 - a1) + w(M) * a1
    if a2 > 0: out = out * (1 - a2) + w(L) * a2
    d = 0.95 * sine((t - (47.3 - 0.4)) / 0.4) if t >= 46.9 else 0
    out = out * (1 - d)
    out = np.stack([out[..., c] * FIT[c][0] + FIT[c][1] for c in range(3)], -1)
    return np.clip(out + .5, 0, 255).astype(np.uint8)
