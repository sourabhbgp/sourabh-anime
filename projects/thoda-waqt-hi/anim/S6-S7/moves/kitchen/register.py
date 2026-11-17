"""kalign: register P2, P3 to P1's camera (ORB on the static room, people/stove masked; similarity fit, RANSAC).
cv venv:  python register.py -> kitchen/frames/P2-reg.png, P3-reg.png, work/reg.json, work/reg-flicker.gif"""
import json, sys, cv2, numpy as np
from pathlib import Path
from PIL import Image
KF = Path(__file__).resolve().parents[2] / "kitchen" / "frames"
W = Path(__file__).resolve().parent / "work"
P1 = cv2.imread(str(KF / "P1.png")); H, Wd = P1.shape[:2]
# people + stove action zones in 1080 px (ZONES of kcomp are 941 px)
sc = 1080 / 941
mask = np.full((H, Wd), 255, np.uint8)
for x0, y0, x1, y1 in [(150, 560, 500, 1400), (620, 580, 900, 1460), (430, 760, 720, 1010)]:
    cv2.rectangle(mask, (int((x0 - 30) * sc), int((y0 - 60) * sc)), (int((x1 + 30) * sc), int((y1 + 30) * sc)), 0, -1)
orb = cv2.ORB_create(8000)
g1 = cv2.cvtColor(P1, cv2.COLOR_BGR2GRAY)
k1, d1 = orb.detectAndCompute(g1, mask)
out, frames = {}, [Image.open(KF / "P1.png").convert("RGB")]
for nm in ("P2", "P3"):
    P = cv2.imread(str(KF / f"{nm}.png")); g = cv2.cvtColor(P, cv2.COLOR_BGR2GRAY)
    k2, d2 = orb.detectAndCompute(g, None)
    m = cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(d2, d1, k=2)
    good = [a for a, b in (x for x in m if len(x) == 2) if a.distance < 0.75 * b.distance]
    src = np.float32([k2[a.queryIdx].pt for a in good]); dst = np.float32([k1[a.trainIdx].pt for a in good])
    A, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=3.0, maxIters=20000)
    # refine with ECC on the masked room
    try:
        _, A = cv2.findTransformECC(g1.astype(np.float32), g.astype(np.float32), cv2.invertAffineTransform(A).astype(np.float32),
                                    cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), mask, 5)
        A = cv2.invertAffineTransform(A); how = "orb+ecc"
    except cv2.error as e:
        how = "orb"
    R = cv2.warpAffine(P, A, (Wd, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
    gap = cv2.warpAffine(np.full((H, Wd), 255, np.uint8), A, (Wd, H), flags=cv2.INTER_NEAREST) < 128
    R[gap] = P1[gap]                                         # fill the border gap from P1
    cv2.imwrite(str(KF / f"{nm}-reg.png"), R)
    room = mask > 0
    e0 = float(np.abs(P.astype(float) - P1)[room].mean()); e1 = float(np.abs(R.astype(float) - P1)[room].mean())
    s = float(np.hypot(A[0, 0], A[1, 0])); rot = float(np.degrees(np.arctan2(A[1, 0], A[0, 0])))
    out[nm] = dict(A=A.tolist(), scale=round(s, 4), rot_deg=round(rot, 3), tx=round(float(A[0, 2]), 1),
                   ty=round(float(A[1, 2]), 1), inliers=int(inl.sum()), matches=len(good), how=how,
                   room_err_before=round(e0, 2), room_err_after=round(e1, 2), gap_px=int(gap.sum()))
    print(nm, out[nm] | {"A": None}, flush=True)
    d = np.abs(R.astype(float) - P1).max(2); d[~room] = 0
    cv2.imwrite(str(W / f"reg-diff-{nm}.png"), np.clip(d * 3, 0, 255).astype(np.uint8))
    frames.append(Image.fromarray(cv2.cvtColor(R, cv2.COLOR_BGR2RGB)))
(W / "reg.json").write_text(json.dumps(out, indent=1))
sm = [f.resize((540, 960)) for f in frames]
sm[0].save(W / "reg-flicker.gif", save_all=True, append_images=sm[1:], duration=400, loop=0)
