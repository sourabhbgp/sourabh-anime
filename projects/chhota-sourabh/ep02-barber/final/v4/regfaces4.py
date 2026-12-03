"""v4 (MORE-HAIR-BRIEF): add ONLY the new cut hair (final method: edit pixels that are darker than the current, inside the face ellipse, minus the current head hair; tone matched) from the denser-hair 1:1 face edits (final/v4/draw/H4-<k>.png)
onto the current faces (v3 final/frames/<k>.png, betrayal-test/v2/reg/<k>.png), so expression, head hair and
everything else stay the current pixels.
Register each edit to the current crop (ORB + similarity), then paste only strokes the edit made DARKER on light
pixels (skin, eye whites, cape) that are not next to a drawn line of the current face, with a soft alpha.
Region: the face ellipse (a bit larger) + the cape below it; per-key exclusion boxes (brush, barber hand).
Writes final/v4/frames/<k>.png, betrayal-test/v2/reg4/<k>.png (+ add-<k>.png alpha), final/v4/regfaces4.json.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy python final/v4/regfaces4.py"""
import cv2, numpy as np, json, sys
from pathlib import Path
from scipy import ndimage as ndi

C = {}
C.update(json.load(open("final/crops-v3.json")))
fc = json.load(open("final/crops.json")); C["S1-08r1"] = fc["S1-08r1"]; C["S1-08r2"] = fc["S1-08r2"]
bc = json.load(open("betrayal-test/v2/crops.json")); bc["FA-sad"] = bc["FA"]
BT = list(bc)
C.update(bc)
EXCL = json.load(open("final/v4/excl.json")) if Path("final/v4/excl.json").exists() else {}
Path("final/v4/frames").mkdir(exist_ok=True); Path("betrayal-test/v2/reg4").mkdir(exist_ok=True)
lum = lambda x: x.astype(np.float32) @ np.array([0.114, 0.587, 0.299], np.float32)
rep = {}
for k, (x0, y0, x1, y1) in C.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:]:
        continue
    if k in BT:
        cur_p, dst_p = f"betrayal-test/v2/reg/{k}.png", f"betrayal-test/v2/reg4/{k}.png"
    else:
        cur_p, dst_p = f"final/frames/{k}.png", f"final/v4/frames/{k}.png"
    full = cv2.imread(cur_p)
    S = 1024 / (x1 - x0)
    up = cv2.resize(full[y0:y1, x0:x1], (1024, 1024), interpolation=cv2.INTER_LANCZOS4)
    ed = cv2.imread(f"final/v4/draw/H4-{k}.png")
    g1, g2 = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (up, ed)]
    orb = cv2.ORB_create(8000); a, da = orb.detectAndCompute(g1, None); b, db = orb.detectAndCompute(g2, None)
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
    src = np.float32([b[i.queryIdx].pt for i in m]); dst = np.float32([a[i.trainIdx].pt for i in m])
    M, inl = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=2.0, maxIters=10000)
    A = np.vstack([M, [0, 0, 1]]); T = np.array([[1 / S, 0, x0], [0, 1 / S, y0], [0, 0, 1]]) @ A
    w = cv2.warpAffine(ed, T[:2], (full.shape[1], full.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    # registration error on inliers, in full-frame px
    res = (cv2.transform(src[None], M)[0] - dst)[inl[:, 0] > 0]
    err = float(np.median(np.hypot(*res.T))) / S
    # paste the edit over the face ellipse (as v1-v3), but keep the CURRENT head hair (large dark areas, so the
    # fringe and hair outline never change) and pull the edit's skin tone onto the current one.
    Lc, Lw = lum(full), lum(w)
    fc, wf = full.astype(np.float32), w.astype(np.float32)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + int(0.06 * (y1 - y0))
    inner = np.zeros(full.shape[:2], np.uint8)
    cv2.ellipse(inner, (cx, cy), (int(0.2 * (x1 - x0)), int(0.2 * (y1 - y0))), 0, 0, 360, 1, -1)
    sk = (inner > 0) & (Lc > 130) & (Lw > 130) & (np.abs(fc - wf).sum(2) < 60)
    wf = wf - (wf[sk] - fc[sk]).mean(0)                              # tone match (edits drift a few levels)
    reg = np.zeros(full.shape[:2], np.float32)
    cv2.ellipse(reg, (cx, cy), (int(0.40 * (x1 - x0)), int(0.42 * (y1 - y0))), 0, 0, 360, 1, -1)
    for (a0, b0, a1, b1) in EXCL.get(k, []):
        reg[b0:b1, a0:a1] = 0
    reg = cv2.GaussianBlur(reg, (0, 0), 0.025 * (x1 - x0))
    dark = Lc < 75
    lab, n = ndi.label(dark)
    big = np.zeros_like(dark)
    if n:
        sz = ndi.sum(dark, lab, range(1, n + 1))
        big = np.isin(lab, 1 + np.where(sz > 0.004 * (x1 - x0) ** 2 * 2)[0])   # head hair, pupils are smaller
    prot = cv2.GaussianBlur(ndi.binary_dilation(big, iterations=2).astype(np.float32), (0, 0), 1.2)
    d = Lc - lum(wf)
    alpha = reg * (1 - prot) * np.clip((d - 10) / 25, 0, 1)        # only where the edit is darker: its hair; blush and lines stay current
    alpha = cv2.GaussianBlur(alpha, (0, 0), 0.5)
    # cape: new dark strokes on the light cape below the face (crop only)
    box = np.zeros(full.shape[:2], bool); box[cy + int(0.25 * (y1 - y0)):y1 - 6, x0 + 6:x1 - 6] = True
    sat = (fc.max(2) - fc.min(2)) / np.maximum(fc.max(2), 1)
    cape = box & (Lc > 165) & (sat < 0.3) & (Lc - Lw > 30)
    cape = cv2.GaussianBlur(ndi.binary_dilation(ndi.binary_opening(cape, iterations=1), iterations=1).astype(np.float32), (0, 0), 0.7)
    alpha = np.maximum(alpha, cape * (1 - reg))
    w = wf
    out = full * (1 - alpha[..., None]) + w * alpha[..., None]
    cv2.imwrite(dst_p, np.clip(out, 0, 255).astype(np.uint8))
    tag = f"betrayal-test/v2/reg4/add-{k}.png" if k in BT else f"final/v4/frames/add-{k}.png"
    cv2.imwrite(tag, (alpha * 255).astype(np.uint8))
    s = float(np.hypot(M[0, 0], M[1, 0]))
    rep[k] = dict(scale=round(s, 4), inliers=int(inl.sum()), n=len(m), reg_err_px=round(err, 2), added_px=int((alpha > 0.5).sum()))
    print(k, rep[k])
old = json.load(open("final/v4/regfaces4.json")) if Path("final/v4/regfaces4.json").exists() and len(sys.argv) > 1 else {}
old.update(rep)
json.dump(old, open("final/v4/regfaces4.json", "w"), indent=1)
