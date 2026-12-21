"""second method: undo the push on each rendered frame, then the shift of whole patches against frame 522 (phase correlation) and the pixel gap. args DIR"""
import cv2, sys, numpy as np
cv2.setNumThreads(2); D = sys.argv[1]; z = lambda f: 1 + .04 * (f - 506) / 66; C = (.48 * 1080, .42 * 1920)
rd = lambda f: cv2.cvtColor(cv2.imread(f'{D}/{f:04d}.png'), cv2.COLOR_BGR2GRAY).astype(np.float32)
P = {'shoulder L': (465,560), 'shoulder R': (970,545), 'shawl fold': (560,610), 'wall frame': (720,130), 'almirah': (185,380), 'book': (640,1080)}; h = 64
def undo(f):
    k = z(f) / z(522); return cv2.warpAffine(rd(f), np.float32([[k, 0, C[0]*(1-k)], [0, k, C[1]*(1-k)]]), (1080,1920), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
g = rd(522); win = cv2.createHanningWindow((2*h, 2*h), cv2.CV_32F); w = {n: [0, 0, 0] for n in P}
for f in range(523, 572):
    u = undo(f)
    for n, (x, y) in P.items():
        a, b = g[y-h:y+h, x-h:x+h], u[y-h:y+h, x-h:x+h]; (dx, dy), _ = cv2.phaseCorrelate(a, b, win); q = np.hypot(dx, dy)
        w[n] = [max(w[n][0], q), f if q >= w[n][0] else w[n][1], max(w[n][2], np.abs(a-b).mean())]
print(D); [print(f'  {n:11s} worst shift {a:.2f} px at {f}, worst mean gap {m:.2f}/255') for n, (a, f, m) in w.items()]
