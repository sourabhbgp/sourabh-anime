"""fit the crop (x, y, w) of a plate that reproduces a FINAL5 frame (ECC on a downscaled copy, then report psnr and colour)"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from walklib import *
p, n = sys.argv[1], int(sys.argv[2]); U = 2.0
SRC = sys.argv[6] if len(sys.argv) > 6 else FINAL5
F = read_frames(n, 1, SRC)[0]
im = plate(p)
# ECC: frame -> plate, model affine (we expect scale + translation only)
g1 = cv2.cvtColor(F, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
g2 = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
x, y, w = [float(v) for v in sys.argv[3:6]]
k = U * w / 1080
Mi = np.float32([[k, 0, U * x], [0, k, U * y]])                # frame px -> plate px
cc, Mi = cv2.findTransformECC(g1, g2, Mi, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-7), None, 5)
k = (Mi[0, 0] + Mi[1, 1]) / 2
w = k * 1080 / U; x = (Mi[0, 2] - 0.5 * k + 0.5) / U; y = (Mi[1, 2] - 0.5 * k + 0.5) / U
r = render(p, x, y, w)
print(p, n, 'cc', round(cc, 4), 'M', np.round(Mi, 4).tolist(), 'crop', round(x, 2), round(y, 2), round(w, 2), 'psnr', round(psnr(r, F), 2),
      'mean frame', np.round(F.reshape(-1, 3).mean(0), 2), 'mean mine', np.round(r.reshape(-1, 3).mean(0), 2))
