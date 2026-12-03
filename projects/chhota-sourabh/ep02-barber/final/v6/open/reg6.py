"""v6 opening: register the new Codex drawings onto the locked plate (board/frames/S1-01a.png), as final/open/reg.py does.
F-* against final/open/draw/N-clean.png, CB-* against the plate's cape crop; INS-nose against crops-ecu.png (-> ins.json).
Run from final/v6/open: uv run --with opencv-python-headless --with numpy python reg6.py [ids]"""
import cv2, numpy as np, json, sys
from pathlib import Path
H = Path(__file__).parent; O = H / "../../open"
plate = cv2.imread(str(H / "../../../board/frames/S1-01a.png"))
PH, PW = plate.shape[:2]
C = json.load(open(O / "crops.json"))
(H / "reg").mkdir(exist_ok=True)


def sim(a_img, b_img):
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


ids = sys.argv[1:] or ["F-up", "F-giveup", "CB-h1", "CB-h2", "CB-drop"]
nc = cv2.imread(str(O / "draw/N-clean.png"))
x0, y0, x1, y1 = C["face"]
up = cv2.resize(plate[y0:y1, x0:x1], (1254, 1254), interpolation=cv2.INTER_LANCZOS4)
A, inl, n = sim(up, nc)
TN = crop_T(C["face"], 1254) @ A
for k in ids:
    if k.startswith("CB"):
        x0, y0, x1, y1 = C["cape"]
        pc = cv2.copyMakeBorder(plate, 0, max(0, y1 - PH), 0, 0, cv2.BORDER_CONSTANT)[y0:y1, x0:x1]
        up2 = cv2.resize(pc, (1254, 1254), interpolation=cv2.INTER_LANCZOS4)
        A2, i2, n2 = sim(up2, cv2.imread(str(H / f"draw/{k}.png")))
        put(k, crop_T(C["cape"], 1254) @ A2, i2, n2)
    else:
        A2, i2, n2 = sim(nc, cv2.imread(str(H / f"draw/{k}.png")))
        put(k, TN @ A2, i2, n2)
# the nose close-up: plate -> INS-nose image coords (crop 326,740 .. 626,1273 of the plate, enlarged to 941 wide)
ecu = cv2.imread(str(H / "draw/INS-nose.png")); ref = cv2.imread(str(H / "crops-ecu.png"))
E, ie, ne = sim(ecu, ref)                      # maps crop-enlargement points onto the redrawn image
S = 941 / 300
P2C = np.array([[S, 0, -326 * S], [0, S, -740 * S], [0, 0, 1]])
A_ecu = (E @ P2C)[:2]
print("INS-nose", ie, ne, A_ecu.round(4).tolist())
old = json.load(open(H / "reg6.json")) if (H / "reg6.json").exists() else {}
old.update(rep); old["INS-nose"] = dict(A=A_ecu.tolist(), inliers=ie, n=ne)
json.dump(old, open(H / "reg6.json", "w"), indent=1)
