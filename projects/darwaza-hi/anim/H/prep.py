"""Hook step 2 prep: mattes, masks and sprites for build_step2.py. Run: ./py prep.py
Writes work/*.png (masks as 8-bit alpha, sprites as RGBA) in plate px (941x1672)."""
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi

F = "../../board/frames/"
W = "work/"
SZ = (941, 1672)


def L(p):
    return np.asarray(Image.open(p).convert("RGB").resize(SZ, Image.LANCZOS), np.float32)


def savem(m, p):
    Image.fromarray(np.clip(m * 255, 0, 255).astype(np.uint8)).save(W + p)


def rembg_alpha(img):
    from rembg import remove, new_session
    global _S
    try:
        _S
    except NameError:
        _S = new_session("isnet-anime")
    return np.asarray(remove(Image.fromarray(img.astype(np.uint8)), session=_S))[..., 3].astype(np.float32) / 255


def clean(m, close=9, min_area=300):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= min_area:
            keep[lab == i] = 1
    return ndi.binary_fill_holes(keep).astype(np.float32)


def feather(m, sigma):
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), sigma)


# ---- H-01: one fixed mask over both figures and every in-between (union of rembg mattes), room outside = H-01b
t_draw = [F + "H-01a.png"] + [f"turn/r/e0{k}.png" for k in range(2, 8)] + ["turn/r/H-01b.png"]
U = np.zeros(SZ[::-1], np.float32)
for p in t_draw:
    a = rembg_alpha(L(p))
    U = np.maximum(U, (a > 0.3).astype(np.float32))
U[1060:] = 0                      # the table and what is on it stay H-01b's
U[:, :60] = 0                     # the sweater on his chair at the left edge stays
U = cv2.dilate(U, np.ones((41, 41), np.uint8))
U[1075:] = 0
savem(feather(U, 14), "M1.png")

# ---- H-02: figure + reflection + shadow matte per drawing, from the difference to the empty hall
E = L("run/r/empty.png")
for name in ["H-02a", "c02", "c03", "c04", "c05", "c06", "c07", "c08", "c11", "c12", "c13", "H-02b"]:
    D = L(F + "H-02a.png") if name == "H-02a" else L(f"run/r/{name}.png")
    d = np.abs(D - E).max(2)
    m = (d > 26).astype(np.uint8)
    m[:120] = 0
    # long straight horizontal runs = tile seams redrawn in the empty plate, never the figure
    horiz = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((1, 61), np.uint8))
    m = m & (1 - cv2.dilate(horiz, np.ones((5, 9), np.uint8)))
    a = (rembg_alpha(D) > 0.4).astype(np.uint8)
    near = cv2.dilate(a, np.ones((31, 31), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for i in range(1, n):
        comp = lab == i
        if st[i, cv2.CC_STAT_AREA] >= 400 and (near[comp].any()):
            keep[comp] = 1
    m = np.maximum(ndi.binary_fill_holes(keep).astype(np.float32), a.astype(np.float32))
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    savem(feather(m, 2.0), f"m2-{name}.png")

# ---- H-03: body mask (a -> b at the thud); the glasses sprites are made by prep_glasses.py
EA, EB = L("fall/r/empty-a.png"), L("fall/r/empty-b.png")
d = np.abs(EA - EB).max(2)
mb = d > 24
mb[1010:] = False                  # the floor streaks below the body stay plate a
mb[:300] = False
mb = clean(mb, 15, 2000)
mb = cv2.dilate(mb, np.ones((31, 31), np.uint8))
mb[1030:] = 0
savem(feather(mb, 10), "M3body.png")
print("done")
