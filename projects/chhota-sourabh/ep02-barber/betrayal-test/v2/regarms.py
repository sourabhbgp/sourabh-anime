import cv2, numpy as np
k = cv2.imread("../board/frames/S1-04Wr2.png")
for n in ["DS0", "DS1", "DR"]:
    d = cv2.imread(f"v2/draw/{n}-raw.png")
    g1, g2 = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (k, d)]
    orb = cv2.ORB_create(6000); a, da = orb.detectAndCompute(g1, None); b, db = orb.detectAndCompute(g2, None)
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
    src = np.float32([b[x.queryIdx].pt for x in m]); dst = np.float32([a[x.trainIdx].pt for x in m])
    M, inl = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=2.0, maxIters=5000)
    w = cv2.warpAffine(d, M, (k.shape[1], k.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    cv2.imwrite(f"v2/reg/{n}.png", w)
    print(n, round(float(np.hypot(M[0, 0], M[1, 0])), 4), round(float(M[0, 2]), 1), round(float(M[1, 2]), 1), int(inl.sum()))
