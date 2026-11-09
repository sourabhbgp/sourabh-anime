"""how does FINAL5's Scene 5 colour relate to the plate render: per channel LUT fit, residual by region"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from walklib import *
pairs = [('N5-02', 2660, (119.1, 39.54, 817.2)), ('N5-02', 2645, (107.31, 33.65, 832.56))]
for p, n, c in pairs:
    F = read_frames(n, 1)[0].astype(np.float32); R = render(p, *c)
    for ch in range(3):
        a, b = R[..., ch].ravel(), F[..., ch].ravel()
        print(p, n, 'BGR'[ch], 'ratio by mine-level bins', [round(float(np.median(b[(a >= lo) & (a < lo + 20)] / np.maximum(a[(a >= lo) & (a < lo + 20)], 1))), 3) if ((a >= lo) & (a < lo + 20)).sum() > 500 else None for lo in range(20, 240, 20)])
    # spatial: median ratio of luma in a 4 x 6 grid
    lF = F.mean(2); lR = R.mean(2) + 1
    g = [[round(float(np.median(lF[i * 320:(i + 1) * 320, j * 270:(j + 1) * 270] / lR[i * 320:(i + 1) * 320, j * 270:(j + 1) * 270])), 3) for j in range(4)] for i in range(6)]
    print(' spatial luma ratio grid', g)
