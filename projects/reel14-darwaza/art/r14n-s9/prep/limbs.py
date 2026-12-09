"""arm-only plates on the locked plates (hand-action method). Each Codex drawing (Real-ESRGAN hd like the plates) is
ECC-registered on its plate (the limb's box excluded). His drop: ONE revealed under-layer (the 'gone' drawing inside
the old arm's region), then each in-between's own arm (its difference from 'gone') over it, so the ear and the
sweater under the arm never change between drawings. Her hand: the drawing inside its difference from the plate.
Writes feat/<name>.png (whole plates, equal to the plate outside the limb region) and feat/<set>-limb-mask.png."""
import numpy as np, cv2
import scipy.ndimage as nd
from PIL import Image
A = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/art/r14n-s9/"
def load(p): return np.asarray(Image.open(p).convert("RGB"), np.float32)
def save(a, p): Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(p)

def reg(P, nm, ex):
    H, W = P.shape[:2]
    D = np.asarray(Image.open(A + f"up/{nm}-hd.png").convert("RGB").resize((W, H), Image.LANCZOS), np.float32)
    g0 = cv2.cvtColor(P.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    g1 = cv2.cvtColor(D.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    m = np.ones((H, W), np.uint8)
    for x0, y0, x1, y1 in ex: m[y0:y1, x0:x1] = 0
    w = np.eye(2, 3, dtype=np.float32)
    cc, w = cv2.findTransformECC(g0, g1, w, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), m, 5)
    print(nm, "cc %.4f" % cc, np.round(w[:, 2], 2).tolist())
    return cv2.warpAffine(D, w, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)

def region(a, b, box, thr=18, minsz=3000, close=8, dil=10):
    H, W = a.shape[:2]
    d = cv2.GaussianBlur(np.abs(a - b).mean(2), (0, 0), 2)
    m = d > thr
    B = np.zeros((H, W), bool); x0, y0, x1, y1 = box; B[y0:y1, x0:x1] = True
    m &= B
    lab, k = nd.label(m); sz = nd.sum(m, lab, range(1, k + 1))
    m = np.isin(lab, 1 + np.where(sz > minsz)[0])
    m = nd.binary_closing(m, iterations=close); m = nd.binary_fill_holes(m)
    m = nd.binary_dilation(m, iterations=dil) & B
    return m

def feather(m, s=3): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)

# ---- his phone hand ----
P = load(A + "ref/his-plate.png"); EX = [(700, 450, 1440, 2559), (500, 1500, 1440, 2559)]
BOX = (600, 450, 1440, 2559)
R = {n: reg(P, f"his-hand-{n}", EX) for n in ("down", "mid0", "mid", "low", "gone")}
mg = region(P, R["gone"], BOX)
clean = P * (1 - feather(mg)[..., None]) + R["gone"] * feather(mg)[..., None]
save(clean, A + "feat/his-hand-gone.png")
U = mg.copy()
for n in ("down", "mid0", "mid", "low"):
    ma = region(R[n], R["gone"], BOX)
    f = feather(ma)[..., None]
    save(clean * (1 - f) + R[n] * f, A + f"feat/his-hand-{n}.png")
    U |= ma
    print(n, "arm px", int(ma.sum()))
save(np.stack([nd.binary_dilation(U, iterations=6) * 255.0] * 3, -1), A + "feat/his-limb-mask.png")
print("his union px", int(U.sum()), "bbox", np.argwhere(U).min(0).tolist(), np.argwhere(U).max(0).tolist())

