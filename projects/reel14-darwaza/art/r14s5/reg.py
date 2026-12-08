import sys, cv2, numpy as np
def load(p): return cv2.imread(p)
def ecc(base, mov, mask=None):
    """affine warp of mov onto base, estimated on grey, mask = where to estimate (uint8)"""
    g0 = cv2.cvtColor(base, cv2.COLOR_BGR2GRAY).astype(np.float32); g1 = cv2.cvtColor(mov, cv2.COLOR_BGR2GRAY).astype(np.float32)
    if g1.shape != g0.shape: mov = cv2.resize(mov, (base.shape[1], base.shape[0]), interpolation=cv2.INTER_LANCZOS4); g1 = cv2.cvtColor(mov, cv2.COLOR_BGR2GRAY).astype(np.float32)
    W = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6)
    _, W = cv2.findTransformECC(cv2.GaussianBlur(g0,(0,0),1.5), cv2.GaussianBlur(g1,(0,0),1.5), W, cv2.MOTION_AFFINE, crit, mask, 5)
    out = cv2.warpAffine(mov, W, (base.shape[1], base.shape[0]), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    return out, W
def shift(W, h, w):
    pts = np.array([[0,0],[w,0],[0,h],[w,h],[w/2,h/2]], np.float32)
    A = W[:, :2]; t = W[:, 2]
    return float(np.abs(pts @ A.T + t - pts).max())
if __name__ == "__main__":
    b, m = load(sys.argv[1]), load(sys.argv[2])
    out, W = ecc(b, m)
    print("max shift px %.2f" % shift(W, *b.shape[:2]))
    d = np.abs(out.astype(int) - b.astype(int)).max(2)
    ys, xs = np.where(cv2.GaussianBlur((d > 40).astype(np.uint8)*255, (0,0), 3) > 60)
    if len(xs): print("changed bbox", xs.min(), ys.min(), xs.max(), ys.max())
    if len(sys.argv) > 3: cv2.imwrite(sys.argv[3], out)
