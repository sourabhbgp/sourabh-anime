"""Register each Codex edit onto the locked key (similarity, ORB, RANSAC), all at 1080x1920."""
import cv2, numpy as np, json, os
H = os.path.dirname(os.path.abspath(__file__))
key = cv2.resize(cv2.imread(f"{H}/keys/key-a.png"), (1080, 1920), interpolation=cv2.INTER_CUBIC)
cv2.imwrite(f"{H}/reg/key.png", key)
g1 = cv2.cvtColor(key, cv2.COLOR_BGR2GRAY)
orb = cv2.ORB_create(8000); a, da = orb.detectAndCompute(g1, None)
out = {}
for n in ["P-clean", "DE1", "DE2", "DS1", "DS2", "DS3", "DS4", "FB-stun", "FB-shock"]:
    p = f"{H}/draw/{n}-raw.png"
    if not os.path.exists(p): continue
    d = cv2.resize(cv2.imread(p), (1080, 1920), interpolation=cv2.INTER_CUBIC)
    b, db = orb.detectAndCompute(cv2.cvtColor(d, cv2.COLOR_BGR2GRAY), None)
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
    src = np.float32([b[x.queryIdx].pt for x in m]); dst = np.float32([a[x.trainIdx].pt for x in m])
    M, inl = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=2.0, maxIters=5000)
    w = cv2.warpAffine(d, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    cv2.imwrite(f"{H}/reg/{n}.png", w)
    diff = np.abs(w.astype(int) - key.astype(int)).sum(2)
    out[n] = dict(scale=round(float(np.hypot(M[0, 0], M[1, 0])), 4), tx=round(float(M[0, 2]), 1), ty=round(float(M[1, 2]), 1),
                  inliers=int(inl.sum()), median_diff=float(np.median(diff)))
    print(n, out[n])
json.dump(out, open(f"{H}/reg/reg.json", "w"), indent=1)
