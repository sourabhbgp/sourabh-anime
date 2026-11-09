import numpy as np, cv2
UP='build/up-s78/'
def small(im): return cv2.GaussianBlur(cv2.cvtColor(cv2.resize(im, (470, 836), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, (0, 0), 2)
def align(a, b):
    M = np.eye(2, 3, dtype=np.float32)
    cc, M = cv2.findTransformECC(small(a), small(b), M, cv2.MOTION_AFFINE, (3, 200, 1e-6), None, 5)
    k = a.shape[1] / 470.0; M[:, 2] *= k
    return M, cc
I={n:cv2.imread(UP+n+'.png') for n in ['S8-07a2-wake','S8-07b2-rise','S8-08a2-freeze','S8-08b2-back']}
for r,n in [('S8-07a2-wake','S8-07b2-rise'),('S8-07a2-wake','S8-08a2-freeze'),('S8-07a2-wake','S8-08b2-back'),('S8-08a2-freeze','S8-08b2-back'),('S8-07b2-rise','S8-08a2-freeze')]:
    M,cc=align(I[r],I[n]); print(r,n,round(cc,3),np.round(M,3).tolist())
