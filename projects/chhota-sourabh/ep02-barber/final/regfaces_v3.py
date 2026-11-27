"""v3: register the S1-03Wr1 / S1-03r1 edits (hair map, then quiet-hope face: final/draw/H-*-hope.png) onto the board frames -> final/frames/<k>.png."""
import cv2, numpy as np, json
C = json.load(open("final/crops-v3.json")); rep = {}
for k, (x0, y0, x1, y1) in C.items():
    full = cv2.imread(f"board/frames/{k}.png"); crop = full[y0:y1, x0:x1]
    S = 1024 / (x1 - x0)
    up = cv2.resize(crop, (1024, 1024), interpolation=cv2.INTER_LANCZOS4)
    ed = cv2.imread(f"final/draw/H-{k}-hope.png")  # hair edit, then the quiet-hope face edit in the same chat
    g1, g2 = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (up, ed)]
    orb = cv2.ORB_create(8000); a, da = orb.detectAndCompute(g1, None); b, db = orb.detectAndCompute(g2, None)
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
    src = np.float32([b[i.queryIdx].pt for i in m]); dst = np.float32([a[i.trainIdx].pt for i in m])
    M, inl = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=3.0, maxIters=8000)
    A = np.vstack([M, [0, 0, 1]]); T = np.array([[1 / S, 0, x0], [0, 1 / S, y0], [0, 0, 1]]) @ A
    w = cv2.warpAffine(ed, T[:2], (full.shape[1], full.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    mask = np.zeros(full.shape[:2], np.float32)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + int(0.06 * (y1 - y0))
    cv2.ellipse(mask, (cx, cy), (int(0.40 * (x1 - x0)), int(0.42 * (y1 - y0))), 0, 0, 360, 1, -1)
    mask = cv2.GaussianBlur(mask, (0, 0), 0.025 * (x1 - x0))[..., None]
    out = full * (1 - mask) + w * mask
    cv2.imwrite(f"final/frames/{k}.png", out.astype(np.uint8))
    s = float(np.hypot(M[0, 0], M[1, 0])); rep[k] = dict(scale=round(s, 4), inliers=int(inl.sum()), n=len(m))
    print(k, rep[k])
json.dump(rep, open("final/regfaces-v3.json", "w"), indent=1)
