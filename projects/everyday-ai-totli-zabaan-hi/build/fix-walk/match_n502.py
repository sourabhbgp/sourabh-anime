"""find FINAL5 frame <-> builder time for N5-02 by rendering the builder's crop and comparing"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from walklib import *
fr = read_frames(2645, 30)
a0, b1 = 1.80 - 1 / 30, 3.40                          # N5-02 kb tween: a0 = a - join/2 .. b1 = b (next join 0)
K0, K1 = (100, 30, 842), (140, 50, 790)
def key(t):
    u = min(max((t - a0) / (b1 - a0), 0), 1)
    z0, z1 = 1080 / (K0[2] * 2), 1080 / (K1[2] * 2)       # GSAP tweens scale and x, y (x = -X * sc * z) linearly
    z = z0 + (z1 - z0) * u; tx = -K0[0] * 2 * z0 + (-K1[0] * 2 * z1 + K0[0] * 2 * z0) * u; ty = -K0[1] * 2 * z0 + (-K1[1] * 2 * z1 + K0[1] * 2 * z0) * u
    return -tx / z / 2, -ty / z / 2, 1080 / z / 2
for d in (-2, -1, 0, 1, 2):
    s = []
    for i in (0, 15, 29):
        t = (2645 + i) / 30 - 86.15 + d / 60
        s.append(psnr(render('N5-02', *key(t)), fr[i]))
    print('offset half-frames', d, [round(v, 2) for v in s])
