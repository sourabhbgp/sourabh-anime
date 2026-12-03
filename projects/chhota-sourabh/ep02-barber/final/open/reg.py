"""Register the Codex drawings of the opening onto the locked plate (board/frames/S1-01a.png).
N-clean and SC-* against their plate crops; every face edit against N-clean (same 1254 space), then to the plate.
Writes open/reg/<id>.png (plate size) and open/reg.json. Run: uv run --with opencv-python-headless --with numpy python reg.py"""
import cv2, numpy as np, json, sys
from pathlib import Path
H = Path(__file__).parent
plate = cv2.imread(str(H / "../../board/frames/S1-01a.png"))
PH, PW = plate.shape[:2]
C = json.load(open(H / "crops.json"))
(H / "reg").mkdir(exist_ok=True)


def sim(a_img, b_img):
    """similarity that maps b_img points onto a_img"""
    g1, g2 = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (a_img, b_img)]
    orb = cv2.ORB_create(10000)
    a, da = orb.detectAndCompute(g1, None); b, db = orb.detectAndCompute(g2, None)
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
    src = np.float32([b[i.queryIdx].pt for i in m]); dst = np.float32([a[i.trainIdx].pt for i in m])
    M, inl = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=2.0, maxIters=10000)
    return np.vstack([M, [0, 0, 1]]), int(inl.sum()), len(m)


def crop_T(box, size):
    x0, y0, x1, y1 = box; S = size / (x1 - x0)
    return np.array([[1 / S, 0, x0], [0, 1 / S, y0], [0, 0, 1]])


rep = {}
def put(k, T, inl, n):
    ed = cv2.imread(str(H / f"draw/{k}.png"))
    w = cv2.warpAffine(ed, T[:2], (PW, PH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    cv2.imwrite(str(H / f"reg/{k}.png"), w)
    rep[k] = dict(scale=round(float(np.hypot(T[0, 0], T[1, 0])), 4), dx=round(float(T[0, 2]), 2), dy=round(float(T[1, 2]), 2), inliers=inl, n=n)
    print(k, rep[k])


ids = sys.argv[1:] or ["N-clean", "N-full", "F-half", "F-blink2", "F-squint", "F-puff", "F-side", "SC-open", "SC-half"]
nc = cv2.imread(str(H / "draw/N-clean.png"))
x0, y0, x1, y1 = C["face"]
up = cv2.resize(plate[y0:y1, x0:x1], (1254, 1254), interpolation=cv2.INTER_LANCZOS4)
A, inl, n = sim(up, nc)
TN = crop_T(C["face"], 1254) @ A
for k in ids:
    if not (H / f"draw/{k}.png").exists():
        print("missing", k); continue
    if k == "N-clean":
        put(k, TN, inl, n)
    elif k.startswith("SC") or k.startswith("CB"):      # scissors alternates; v5 cape-struggle drawings (crop "cape")
        ck = "scissors" if k.startswith("SC") else "cape"
        x0, y0, x1, y1 = C[ck]
        pc = cv2.copyMakeBorder(plate, 0, max(0, y1 - PH), 0, 0, cv2.BORDER_CONSTANT)[y0:y1, x0:x1]
        up2 = cv2.resize(pc, (1254, 1254), interpolation=cv2.INTER_LANCZOS4)
        A2, i2, n2 = sim(up2, cv2.imread(str(H / f"draw/{k}.png")))
        put(k, crop_T(C[ck], 1254) @ A2, i2, n2)
    else:
        A2, i2, n2 = sim(nc, cv2.imread(str(H / f"draw/{k}.png")))
        put(k, TN @ A2, i2, n2)
old = json.load(open(H / "reg.json")) if (H / "reg.json").exists() else {}
old.update(rep)
json.dump(old, open(H / "reg.json", "w"), indent=1)
