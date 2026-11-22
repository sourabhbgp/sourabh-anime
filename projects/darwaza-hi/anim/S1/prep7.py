"""S1-07 prep (lane shot): his figure mattes and walk registration, her pose layers, her eyes-open face patches.
Writes r/7-*.png, m/7-*.png, walk/fit.json, lipsync/m07{a,b}/face{0..3}.png. Run: ../H/py prep7.py"""
import json
import numpy as np, cv2
from PIL import Image
from rembg import remove, new_session
import s1lib as L

SES = new_session("isnet-anime")
K7A, K7B, K7C = L.frame("S1-07a"), L.frame("S1-07b"), L.frame("S1-07c")
HERZONE = (140, 640, 335, 1000)          # the doorway: her figure
CROP = (140, 660, 420, 1158)             # the crop her pose edits were drawn on


def his_matte(A):
    a = np.asarray(remove(Image.fromarray(A.astype(np.uint8)), session=SES))[..., 3] / 255.0
    m = (a > 0.5).astype(np.uint8)
    m[:870] = 0
    m[:1000, :292] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    m = cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32)
    return cv2.GaussianBlur(m, (0, 0), 1.2)


def fig_fit(A, mA, B, mB):
    """similarity mapping figure A onto figure B, from ORB matches on head + upper body."""
    orb = cv2.ORB_create(4000)
    def kp(X, m):
        mm = ((m > 0.5) * 255).astype(np.uint8)
        mm[1180:] = 0
        return orb.detectAndCompute(cv2.cvtColor(X.astype(np.uint8), cv2.COLOR_RGB2GRAY), mm)
    k1, d1 = kp(A, mA); k2, d2 = kp(B, mB)
    ms = cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(d1, d2, k=2)
    good = [m for m, n in (p for p in ms if len(p) == 2) if m.distance < 0.8 * n.distance]
    p1 = np.float32([k1[m.queryIdx].pt for m in good]); p2 = np.float32([k2[m.trainIdx].pt for m in good])
    M, inl = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=4.0)
    print(f"   fit: {len(good)} matches {int(inl.sum())} inliers scale {np.hypot(M[0,0],M[1,0]):.3f} shift {M[0,2]:.1f},{M[1,2]:.1f}")
    return M


fit = {}
figs = {"07a": K7A, "07b": K7B}
for n in ["W1", "W2", "W3"]:
    figs[n] = L.register(L.rgb(f"walk/{n}.png"), K7A, (0, 850, 941, 1672))
for n in ["R1", "R2", "R3"]:
    figs[n] = L.register(L.rgb(f"walk/{n}.png"), K7B, (0, 850, 941, 1672))
mats = {}
for n, A in figs.items():
    mats[n] = his_matte(A)
    L.save(A, f"r/7-{n}.png"); L.save_mask(mats[n], f"m/7-{n}.png")
    print(n, "matte px", int((mats[n] > 0.5).sum()))
for n in ["W1", "W2", "W3"]:
    print(n)
    fit[n] = fig_fit(figs[n], mats[n], K7A, mats["07a"]).tolist()
fit["07a"] = [[1, 0, 0], [0, 1, 0]]
# 07a -> 07b: head-based (the poses differ): scale and shift from measured head boxes (see STEP2-NOTES)
s, (ax, ay), (bx, by) = 1.07, (367.0, 990.0), (566.0, 972.0)
fit["AB"] = [[s, 0, bx - s * ax], [0, s, by - s * ay]]
json.dump(fit, open("walk/fit.json", "w"), indent=1)

# ---- her pose layers (full plates), matte = where she differs from 07c inside the doorway
def from_crop(edit_path, src_crop_path, src_full):
    x0, y0, x1, y1 = CROP
    E = L.rgb(edit_path); S = L.rgb(src_crop_path)
    Ereg = L.register(E, S, (200, 300, 760, 1672))
    Ereg = np.asarray(Image.fromarray(np.clip(Ereg, 0, 255).astype(np.uint8)).resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32)
    F = src_full.copy(); F[y0:y1, x0:x1] = Ereg
    return F

her = {"a": K7A, "ab": from_crop("walk/Mab.png", "work/m07a-crop.png", K7A), "b": K7B, "bc": from_crop("walk/Mbc.png", "work/m07b-crop.png", K7B)}
for k, A in her.items():
    m = L.diffmask(A, K7C, HERZONE, thr=24, exclude=[(290, 880, 340, 1000)], keep_largest=2, close=7, grow=3, feather=1.2)
    L.save(A, f"r/7-M{k}.png"); L.save_mask(m, f"m/7-M{k}.png")
    print("her", k, int((m > 0.5).sum()))

# ---- eyes-open face patches (90 px face box at 215,760), aligned on hair and outline
def cells(p):
    import sys; sys.path.insert(0, "../../../../scripts")
    from align_mouths import grid_cells
    return grid_cells(p)

for tag, K in (("m07a", K7A), ("m07b", K7B)):
    x0, y0, S = 215, 760, 90
    F = K[y0:y0 + S, x0:x0 + S]
    up = 4
    Fu = cv2.resize(F, (S * up, S * up), interpolation=cv2.INTER_CUBIC)
    yy, xx = np.mgrid[0:S * up, 0:S * up] / up
    inner = ((xx - 46) / 24) ** 2 + ((yy - 50) / 28) ** 2 < 1
    ring = ~inner
    for i, c in enumerate(cells(f"lipsync/{tag}/mouths-grid.png")):
        C = np.asarray(c.convert("RGB").resize((S * up, S * up), Image.LANCZOS), np.float32)
        best = None
        for sc in np.arange(0.92, 1.081, 0.01):
            w = round(S * up * sc)
            Cs = cv2.resize(C, (w, w), interpolation=cv2.INTER_AREA)
            for dx in range(-24, 25, 3):
                for dy in range(-24, 25, 3):
                    M = np.float32([[1, 0, (S * up - w) / 2 + dx], [0, 1, (S * up - w) / 2 + dy]])
                    P = cv2.warpAffine(Cs, M, (S * up, S * up), borderMode=cv2.BORDER_REPLICATE)
                    e = np.abs(P - Fu)[ring].mean()
                    if best is None or e < best[0]:
                        best = (e, P)
        P = cv2.resize(best[1], (S, S), interpolation=cv2.INTER_AREA)
        yy1, xx1 = np.mgrid[0:S, 0:S]
        d = ((xx1 - 46) / 22) ** 2 + ((yy1 - 52) / 24) ** 2
        rg = (d > 1) & (d < 1.7)
        P = P + (F[rg].mean(0) - P[rg].mean(0))
        al = np.clip((1 - d) / 0.4, 0, 1)
        Image.fromarray(np.dstack([np.clip(P, 0, 255), al * 255]).astype(np.uint8), "RGBA").save(f"lipsync/{tag}/face{i}.png")
        print(tag, i, "ring err", round(best[0], 2))
