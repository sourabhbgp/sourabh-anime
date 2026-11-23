"""Hook step 2 prep: register the Codex edits on their keys, mattes and masks. Writes r/*.png and work/*.png.
Run: ../../../H/py prep_h.py"""
import os, sys
os.environ.setdefault("U2NET_HOME", os.path.expanduser("~/.rembg"))
from pathlib import Path
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "H"))
import hlib
HERE = Path(__file__).resolve().parent
F = HERE.parents[3] / "board/frames"
SZ = (941, 1672)
(HERE / "r").mkdir(exist_ok=True); (HERE / "work").mkdir(exist_ok=True)


def L(p):
    return np.asarray(Image.open(p).convert("RGB").resize(SZ, Image.LANCZOS), np.float32)


def savem(m, name):
    Image.fromarray(np.clip(m * 255, 0, 255).astype(np.uint8)).save(HERE / "work" / name)


def saveimg(a, name):
    Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(HERE / "r" / name)


_S = None
def rembg_alpha(a):
    global _S
    from rembg import remove, new_session
    if _S is None:
        _S = new_session("isnet-anime")
    return np.asarray(remove(Image.fromarray(a.astype(np.uint8)), session=_S))[..., 3].astype(np.float32) / 255


def reg(src_path, base_path, box):
    """Similarity from SIFT matches outside `box` (the part that changes); if too few, from the whole picture."""
    S = hlib.load(str(src_path), SZ); P = hlib.load(str(base_path), SZ)
    sift = cv2.SIFT_create(6000)
    g1, g2 = cv2.cvtColor(S, cv2.COLOR_BGR2GRAY), cv2.cvtColor(P, cv2.COLOR_BGR2GRAY)
    for msk in (hlib.bg_mask(S.shape, box), None):
        k1, d1 = sift.detectAndCompute(g1, msk); k2, d2 = sift.detectAndCompute(g2, msk)
        if d1 is None or d2 is None or len(k1) < 20:
            continue
        ms = cv2.BFMatcher().knnMatch(d1, d2, k=2)
        good = [m for m, n in (q for q in ms if len(q) == 2) if m.distance < 0.7 * n.distance]
        if len(good) < 25:
            continue
        p1 = np.float32([k1[m.queryIdx].pt for m in good]); p2 = np.float32([k2[m.trainIdx].pt for m in good])
        A, inl = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=2.0)
        print(f"  {'bg' if msk is not None else 'all'} matches {len(good)} inliers {int(inl.sum())} scale {np.hypot(A[0,0],A[1,0]):.4f} shift {A[0,2]:.1f},{A[1,2]:.1f}")
        out = cv2.warpAffine(S, A, SZ, flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        return cv2.cvtColor(out, cv2.COLOR_BGR2RGB).astype(np.float32)
    raise RuntimeError("no registration")


def feather(m, s):
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)


# ---- H-00 turn: e2, e3 on H-00a; e4, e5 on H-00b (background outside the figure box)
BOX00 = (120, 150, 820, 1672)
# the background is thin in this close-up: e2 registers on it; e3/e4 use background-only matches (measured, saved in
# work/A_e*.npy: under 1 px); e5 is left as drawn (its registration was worse than none)
print("register e2"); saveimg(reg(HERE / "turn/e2.png", F / "H-00a.png", BOX00), "e2.png")
for k in ("e3", "e4"):
    S = hlib.load(str(HERE / f"turn/{k}.png"), SZ)
    A = np.load(HERE / f"work/A_{k}.npy")
    saveimg(cv2.cvtColor(cv2.warpAffine(S, A, SZ, flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE), cv2.COLOR_BGR2RGB).astype(np.float32), f"{k}.png")
saveimg(L(HERE / "turn/e5.png"), "e5.png")
U = np.zeros(SZ[::-1], np.float32)
for p in [F / "H-00a.png", F / "H-00b.png"] + [HERE / f"r/{k}.png" for k in ("e2", "e3", "e4", "e5")]:
    U = np.maximum(U, (rembg_alpha(L(p)) > 0.3).astype(np.float32))
U[:, :70] = 0
U = cv2.dilate(U, np.ones((41, 41), np.uint8)); U[:, :50] = 0
savem(feather(U, 14), "M00.png")

# ---- H-02 run: register c02..c08 on H-02a; mattes against the empty hall
BOX02 = (330, 150, 941, 1500)
for k in ["c02", "c03", "c04", "c05", "c06", "c07", "c08"]:
    print("register", k); saveimg(reg(HERE / f"run/{k}.png", F / "H-02a.png", BOX02), f"{k}.png")
print("register empty"); saveimg(reg(HERE / "run/empty.png", F / "H-02a.png", BOX02), "empty.png")
E = L(HERE / "r/empty.png")
for name in ["H-02a", "c02", "c03", "c04", "c05", "c06", "c07", "c08"]:
    D = L(F / "H-02a.png") if name == "H-02a" else L(HERE / f"r/{name}.png")
    d = np.abs(D - E).max(2)
    m = (d > 26).astype(np.uint8); m[:120] = 0
    horiz = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((1, 61), np.uint8))
    m = m & (1 - cv2.dilate(horiz, np.ones((5, 9), np.uint8)))
    a = (rembg_alpha(D) > 0.4).astype(np.uint8)
    near = cv2.dilate(a, np.ones((31, 31), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for i in range(1, n):
        comp = lab == i
        if st[i, cv2.CC_STAT_AREA] >= 400 and near[comp].any():
            keep[comp] = 1
    m = np.maximum(ndi.binary_fill_holes(keep).astype(np.float32), a.astype(np.float32))
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    savem(feather(m, 2.0), f"m2-{name}.png")

# ---- H-06 sink: s2, s3 on H-06a; s4, s5 on H-06b; one fixed mask (figures + glasses + flakes), room = H-06b
BOX06 = (0, 250, 900, 1672)
for k, base in [("s2", "H-06a"), ("s3", "H-06a"), ("s4", "H-06b"), ("s5", "H-06b")]:
    print("register", k); saveimg(reg(HERE / f"sink/{k}.png", F / f"{base}.png", BOX06), f"{k}.png")
B6 = L(F / "H-06b.png")
U = np.zeros(SZ[::-1], np.float32)
for p in [F / "H-06a.png", F / "H-06b.png"] + [HERE / f"r/{k}.png" for k in ("s2", "s3", "s4", "s5")]:
    D = L(p)
    U = np.maximum(U, (rembg_alpha(D) > 0.3).astype(np.float32))
    d = (np.abs(D - B6).max(2) > 30).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    U = np.maximum(U, d.astype(np.float32))
U[:200] = 0
U = cv2.morphologyEx(U.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)).astype(np.float32)
U = cv2.dilate(U, np.ones((21, 21), np.uint8))
savem(feather(U, 8), "M06.png")

# ---- H-07: blink (eyes box) and the feet shadows (strip box), registered on H-07
B7 = L(F / "H-07.png")
for k, src, box in [("eyes", "h07/eyes-closed.png", (330, 1090, 480, 1210)), ("feet", "h07/feet-shift.png", (560, 1170, 941, 1330))]:
    print("register", k)
    R = reg(HERE / src, F / "H-07.png", box)
    saveimg(R, f"h07-{k}.png")
    m = np.zeros(SZ[::-1], np.float32)
    x0, y0, x1, y1 = box
    d = (np.abs(R - B7).max(2) > 18).astype(np.float32)
    m[y0:y1, x0:x1] = 1
    m = m * cv2.dilate(d, np.ones((15, 15), np.uint8))
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    savem(feather(m, 5), f"M07-{k}.png")
print("done")
