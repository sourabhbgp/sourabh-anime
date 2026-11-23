"""Register the E3-03 zoom layers: E3-03a inside E3-03b, E3-03b inside E3-03c, and each pose plate on its key
(similarity transform: SIFT on the inner layer at half size, RANSAC). The drawer outpainted each outer layer from
the inner one at half size (work/v3/E3), and Codex redrew a little, so the build uses these measured matrices.
Writes e3-register.json (2x3 matrices, inner full-res px -> outer px, plus scale, rotation, rect in outer %).
Run once (../H/py register_e3.py); build_v3.py reads the json, and re-registers if a frame is newer than it."""
import json
from pathlib import Path
import cv2, numpy as np

HERE = Path(__file__).resolve().parent
FR = HERE.parents[1] / "board/frames"
JS = HERE / "e3-register.json"
PAIRS = [("E3-03a", "E3-03b"), ("E3-03b", "E3-03c"), ("E3-03a2", "E3-03a"), ("E3-03b2", "E3-03b"), ("E3-03c2", "E3-03c")]


def measure(inner, outer):
    cv2.setRNGSeed(7)
    a = cv2.imread(str(FR / f"{inner}.png"), cv2.IMREAD_GRAYSCALE)
    b = cv2.imread(str(FR / f"{outer}.png"), cv2.IMREAD_GRAYSCALE)
    ha, wa = a.shape; hb, wb = b.shape
    f = 2 if inner.rstrip("2") != outer else 1
    a2 = cv2.resize(a, (wa // f, ha // f), interpolation=cv2.INTER_AREA) if f > 1 else a
    sift = cv2.SIFT_create(6000)
    ka, da = sift.detectAndCompute(a2, None)
    kb, db = sift.detectAndCompute(b, None)
    m = cv2.BFMatcher().knnMatch(da, db, k=2)
    good = [x for x, y in m if x.distance < 0.75 * y.distance]
    pa = np.float32([ka[g.queryIdx].pt for g in good]) * f
    pb = np.float32([kb[g.trainIdx].pt for g in good])
    M, inl = cv2.estimateAffinePartial2D(pa, pb, method=cv2.RANSAC, ransacReprojThreshold=3.0, maxIters=20000)
    s = float(np.hypot(M[0, 0], M[1, 0]))
    return dict(M=M.tolist(), scale=s, rot_deg=float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))),
                matches=len(good), inliers=int(inl.sum()),
                rect=[100 * M[0, 2] / wb, 100 * M[1, 2] / hb, 100 * s * wa / wb, 100 * s * ha / hb])


def run():
    out = {f"{i}>{o}": measure(i, o) for i, o in PAIRS}
    json.dump(out, open(JS, "w"), indent=1)
    return out


def affine(inner, outer):
    stale = not JS.exists() or any((FR / f"{n}.png").stat().st_mtime > JS.stat().st_mtime for p in PAIRS for n in p)
    d = run() if stale else json.load(open(JS))
    return np.array(d[f"{inner}>{outer}"]["M"], dtype=np.float64)


if __name__ == "__main__":
    for k, v in run().items():
        print(k, "inliers", v["inliers"], "/", v["matches"], "scale", round(v["scale"], 4), "rot", round(v["rot_deg"], 3),
              "rect", [round(x, 2) for x in v["rect"]])
