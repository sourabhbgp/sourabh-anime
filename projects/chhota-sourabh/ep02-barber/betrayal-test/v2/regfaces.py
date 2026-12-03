"""Register the 1:1 hair-edit crops (v2/draw/H-*.png) back onto the full registered faces -> v2/reg/<k>.png."""
import cv2, numpy as np, json
C = json.load(open("v2/crops.json")); C["FA-sad"] = C["FA"]
BASE = {k: k for k in C}; BASE["FA-sad"] = "FA"
rep = {}
for k, (x0, y0, x1, y1) in C.items():
    full = cv2.imread(f"reg/{BASE[k]}.png"); crop = full[y0:y1, x0:x1]
    S = 1024 / (x1 - x0)
    up = cv2.resize(crop, (1024, 1024), interpolation=cv2.INTER_LANCZOS4)
    ed = cv2.imread(f"v2/draw/H-{k}.png")
    g1, g2 = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (up, ed)]
    orb = cv2.ORB_create(8000); a, da = orb.detectAndCompute(g1, None); b, db = orb.detectAndCompute(g2, None)
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
    src = np.float32([b[i.queryIdx].pt for i in m]); dst = np.float32([a[i.trainIdx].pt for i in m])
    M, inl = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=3.0, maxIters=8000)
    A = np.vstack([M, [0, 0, 1]]); T = np.array([[1 / S, 0, x0], [0, 1 / S, y0], [0, 0, 1]]) @ A
    w = cv2.warpAffine(ed, T[:2], (full.shape[1], full.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    # feathered ellipse over the face inside the crop box
    mask = np.zeros(full.shape[:2], np.float32)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + int(0.06 * (y1 - y0))
    cv2.ellipse(mask, (cx, cy), (int(0.40 * (x1 - x0)), int(0.42 * (y1 - y0))), 0, 0, 360, 1, -1)
    mask = cv2.GaussianBlur(mask, (0, 0), 0.025 * (x1 - x0))[..., None]
    out = full * (1 - mask) + w * mask
    cv2.imwrite(f"v2/reg/{k}.png", out.astype(np.uint8))
    s = float(np.hypot(M[0, 0], M[1, 0])); rep[k] = dict(scale=round(s, 4), inliers=int(inl.sum()), n=len(m))
    print(k, rep[k])
json.dump(rep, open("v2/regfaces.json", "w"), indent=1)
