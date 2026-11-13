"""S1-28 round 1, step c: register each edit on the key (pump, bracket, bucket, pad: never move) and write zoom
sheets of the handle region with a 20 px grid, to measure where the hands hold the handle."""
import sys, numpy as np, cv2; sys.path.insert(0, 'prod/lib'); import s1lib as L
D = 'prod/cuts/S1-28/'; W = '/tmp/s1lib/r28/'; K = L.load(D + 'woman-key-raw.png')
ex = [[380, 60, 1000, 960]]   # the woman, her arms and the handle sweep
for k in range(2, 9):
    X = L.load(D + 'edit-%02d-raw.png' % k); Xr, r = L.register(X, K, ex); L.save(Xr, W + 'e%02d.png' % k)
    print(k, 'scale %.4f dx %.1f dy %.1f' % (r['scale'], r['dx'], r['dy']))
    c = Xr[100:620, 480:1100].copy()
    for x in range(0, c.shape[1], 20): c[:, x] = c[:, x] * 0.6 + np.array([0, 0, 100]) if (x + 480) % 100 else [255, 0, 0]
    for y in range(0, c.shape[0], 20): c[y] = c[y] * 0.6 + np.array([0, 0, 100]) if (y + 100) % 100 else [255, 0, 0]
    L.save(c, W + 'z%02d.png' % k)
