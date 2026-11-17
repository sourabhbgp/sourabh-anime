"""kalign: refine register.py with an ECC homography on the masked room (pyramid), keep the better of affine/homography."""
import json, cv2, numpy as np
from pathlib import Path
KF = Path(__file__).resolve().parents[2] / "kitchen" / "frames"; W = Path(__file__).resolve().parent / "work"
P1 = cv2.imread(str(KF / "P1.png")); H, Wd = P1.shape[:2]; sc = 1080 / 941
mask = np.full((H, Wd), 255, np.uint8)
for x0, y0, x1, y1 in [(150, 560, 500, 1400), (620, 580, 900, 1460), (430, 760, 720, 1010)]:
    cv2.rectangle(mask, (int((x0 - 30) * sc), int((y0 - 60) * sc)), (int((x1 + 30) * sc), int((y1 + 30) * sc)), 0, -1)
room = mask > 0
reg = json.loads((W / "reg.json").read_text())
g1 = cv2.GaussianBlur(cv2.cvtColor(P1, cv2.COLOR_BGR2GRAY), (0, 0), 1.5).astype(np.float32)
for nm in ("P2", "P3"):
    P = cv2.imread(str(KF / f"{nm}.png")); g = cv2.GaussianBlur(cv2.cvtColor(P, cv2.COLOR_BGR2GRAY), (0, 0), 1.5).astype(np.float32)
    A = np.array(reg[nm]["A"], np.float32)
    Hm = np.vstack([cv2.invertAffineTransform(A), [0, 0, 1]]).astype(np.float32)   # template(P1) -> input(P) map
    for lv in (4, 2, 1):
        S = np.diag([1 / lv, 1 / lv, 1]).astype(np.float32)
        a = cv2.resize(g1, None, fx=1 / lv, fy=1 / lv); b = cv2.resize(g, None, fx=1 / lv, fy=1 / lv)
        m = cv2.resize(mask, None, fx=1 / lv, fy=1 / lv, interpolation=cv2.INTER_NEAREST)
        Hl = S @ Hm @ np.linalg.inv(S)
        try:
            _, Hl = cv2.findTransformECC(a, b, Hl.astype(np.float32), cv2.MOTION_HOMOGRAPHY,
                                         (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), m, 3)
            Hm = np.linalg.inv(S) @ Hl @ S
        except cv2.error as e: print(nm, lv, "ecc fail", e)
    R = cv2.warpPerspective(P, Hm, (Wd, H), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP)
    gap = cv2.warpPerspective(np.full((H, Wd), 255, np.uint8), Hm, (Wd, H), flags=cv2.INTER_NEAREST | cv2.WARP_INVERSE_MAP) < 128
    R[gap] = P1[gap]
    e = float(np.abs(R.astype(float) - P1)[room].mean())
    print(nm, "homography room err", round(e, 2), "affine", reg[nm]["room_err_after"])
    if e < reg[nm]["room_err_after"]:
        cv2.imwrite(str(KF / f"{nm}-reg.png"), R)
        reg[nm].update(H=Hm.tolist(), how="orb+ecc affine > ecc homography", room_err_after=round(e, 2), gap_px=int(gap.sum()))
        d = np.abs(R.astype(float) - P1).max(2); d[~room] = 0
        cv2.imwrite(str(W / f"reg-diff-{nm}.png"), np.clip(d * 3, 0, 255).astype(np.uint8))
(W / "reg.json").write_text(json.dumps(reg, indent=1))
