"""kgrid step 1: cut the 3x2 grid into panels, register each panel onto P1's camera (SIFT homography on the room
outside the people, then ECC), 941x1672 builder size.  PY cut_reg.py raw/grid-N.png -> panels/gN-<i>.png + reg.json"""
import sys, json
from pathlib import Path
import numpy as np, cv2
from PIL import Image
HERE = Path(__file__).resolve().parent; KIT = HERE.parent
PW, PH = 941, 1672
src = Path(sys.argv[1]); tag = src.stem.replace("grid-", "g")
G = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
# gutters: rows/cols that are near-white over most of the length
wcol = (G.min(2) > 235).mean(0); wrow = (G.min(2) > 235).mean(1)
def spans(w, n):
    idx = np.where(w < 0.6)[0]; segs = []; s = idx[0]; p = idx[0]
    for i in idx[1:]:
        if i != p + 1: segs.append((s, p + 1)); s = i
        p = i
    segs.append((s, p + 1)); segs = [x for x in segs if x[1] - x[0] > 100]
    assert len(segs) == n, segs
    return segs
cols, rows = spans(wcol, 3), spans(wrow, 2)
P1 = np.asarray(Image.open(KIT / "frames" / "P1.png").convert("RGB").resize((PW, PH), Image.LANCZOS))
# room mask on P1 (941 px): everything except people + stove zones
room = np.full((PH, PW), 255, np.uint8)
for x0, y0, x1, y1 in [(150, 560, 500, 1410), (615, 575, 905, 1465), (425, 755, 725, 1015)]:
    room[y0:y1, x0:x1] = 0
sift = cv2.SIFT_create(6000)
g1 = cv2.cvtColor(P1, cv2.COLOR_RGB2GRAY); k1, d1 = sift.detectAndCompute(g1, room)
(HERE / "panels").mkdir(exist_ok=True); out = {}
for i in range(6):
    (y0, y1), (x0, x1) = rows[i // 3], cols[i % 3]
    pan = G[y0:y1, x0:x1].astype(np.uint8)
    sc = PW / pan.shape[1]
    up = cv2.resize(pan, None, fx=sc, fy=sc, interpolation=cv2.INTER_LANCZOS4)
    g2 = cv2.cvtColor(up, cv2.COLOR_RGB2GRAY); k2, d2 = sift.detectAndCompute(g2, None)
    m = cv2.BFMatcher().knnMatch(d2, d1, k=2); good = [a for a, b in m if a.distance < 0.75 * b.distance]
    A = np.float32([k2[a.queryIdx].pt for a in good]); B = np.float32([k1[a.trainIdx].pt for a in good])
    H, inl = cv2.findHomography(A, B, cv2.RANSAC, 4.0)
    W = cv2.warpPerspective(up, H, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    # ECC refine (homography) on the room
    try:
        Hr = np.eye(3, dtype=np.float32)
        _, Hr = cv2.findTransformECC(g1.astype(np.float32), cv2.cvtColor(W, cv2.COLOR_RGB2GRAY).astype(np.float32), Hr,
                                     cv2.MOTION_HOMOGRAPHY, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6),
                                     room, 5)
        W = cv2.warpPerspective(W, Hr, (PW, PH), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    except cv2.error as e:
        print("ecc", e)
    err = float(np.abs(W.astype(np.float32) - P1)[room > 0].mean())
    Image.fromarray(W).save(HERE / "panels" / f"{tag}-{i+1}.png")
    out[f"{tag}-{i+1}"] = dict(inliers=int(inl.sum()), room_err=round(err, 1), scale=round(sc, 3))
    print(i + 1, out[f"{tag}-{i+1}"])
(HERE / f"reg-{tag}.json").write_text(json.dumps(out, indent=1))
