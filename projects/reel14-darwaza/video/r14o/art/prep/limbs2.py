"""item 5 (phone drop): n9's limbs.py again (same registration, same 'gone' under-layer), with
  a) the arm regions found in a WIDER box (x from 330, was 600), so the chest and low drawings keep their whole hand and
     phone (n9's box cut them with a straight edge at plate x 594);
  c) the ribbed cuff patch the 'gone' drawing left on the sweater inpainted to plain sweater (with the sweater's grain);
  b) one in-between 'mid05' (collar > chest): the chest drawing's arm turned and lifted part way back toward the collar
     drawing about the elbow (below the frame), so the fall has no 300 px jump.
Writes video/r14o/art/s9feat/his-hand-*.png and his-limb-mask.png (union, as n9)."""
import numpy as np, cv2
import scipy.ndimage as nd
from PIL import Image
A = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/art/r14n-s9/"
O = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14o/art/s9feat/"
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
    print(nm, "cc %.4f" % cc)
    return cv2.warpAffine(D, w, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def region(a, b, box, thr=18, minsz=3000, close=8, dil=10):
    H, W = a.shape[:2]
    d = cv2.GaussianBlur(np.abs(a - b).mean(2), (0, 0), 2); m = d > thr
    B = np.zeros((H, W), bool); x0, y0, x1, y1 = box; B[y0:y1, x0:x1] = True; m &= B
    lab, k = nd.label(m); sz = nd.sum(m, lab, range(1, k + 1)); m = np.isin(lab, 1 + np.where(sz > minsz)[0])
    m = nd.binary_closing(m, iterations=close); m = nd.binary_fill_holes(m)
    return nd.binary_dilation(m, iterations=dil) & B
def feather(m, s=3): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)

P = load(A + "ref/his-plate.png"); EX = [(700, 450, 1440, 2559), (500, 1500, 1440, 2559)]
BOX = (600, 450, 1440, 2559)          # n9's box for the under-layer (unchanged)
WBOX = (330, 450, 1440, 2559)         # the arms of the chest and low drawings reach left of x 600
R = {n: reg(P, f"his-hand-{n}", EX) for n in ("down", "mid0", "mid", "low", "gone")}
mg = region(P, R["gone"], BOX)
clean = P * (1 - feather(mg)[..., None]) + R["gone"] * feather(mg)[..., None]
# c) the cuff patch: ribbed strokes on the sweater, plate about x 1050-1320, y 2090-2370
G = cv2.cvtColor(np.clip(clean, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
hp = np.abs(G - cv2.GaussianBlur(G, (0, 0), 6))
pb = np.zeros(G.shape, bool); pb[2080:2380, 1040:1330] = True
rib = nd.binary_closing((cv2.GaussianBlur(hp, (0, 0), 3) > 6) & pb, iterations=6)
rib = nd.binary_fill_holes(rib); rib = nd.binary_dilation(rib, iterations=8) & pb
lab, k = nd.label(rib); sz = nd.sum(rib, lab, range(1, k + 1)); rib = np.isin(lab, 1 + np.where(sz > 2000)[0])
_e = np.zeros(G.shape, np.uint8); cv2.ellipse(_e, (1218, 2222), (128, 140), -15, 0, 360, 1, -1)
rib |= _e.astype(bool)                     # the whole patch (the detector alone left part of the strokes)
print("patch px", int(rib.sum()), "bbox", np.argwhere(rib).min(0).tolist() if rib.any() else None, np.argwhere(rib).max(0).tolist() if rib.any() else None)
u8 = np.clip(clean, 0, 255).astype(np.uint8)
inp = cv2.inpaint(u8, rib.astype(np.uint8) * 255, 15, cv2.INPAINT_TELEA).astype(np.float32)
inp = cv2.GaussianBlur(inp, (0, 0), 10) * rib[..., None] + inp * (1 - rib[..., None])     # no inpaint streaks
ring = nd.binary_dilation(rib, iterations=30) & ~rib & pb
sd = float((G - cv2.GaussianBlur(G, (0, 0), 2))[ring].std())
rng = np.random.default_rng(7); noise = cv2.GaussianBlur(rng.normal(0, 1, G.shape).astype(np.float32), (0, 0), 0.8)
noise *= sd / (noise[rib].std() + 1e-6)
inp += (noise * rib)[..., None]
f = feather(rib, 3)[..., None]
clean = clean * (1 - f) + inp * f
save(clean, O + "his-hand-gone.png")
U = mg.copy(); arms = {}
for n in ("down", "mid0", "mid", "low"):
    ma = region(R[n], R["gone"], WBOX if n in ("mid", "low") else BOX)
    arms[n] = ma
    ff = feather(ma)[..., None]
    save(clean * (1 - ff) + R[n] * ff, O + f"his-hand-{n}.png")
    U |= ma
    ys, xs = np.where(ma); print(n, "arm px", int(ma.sum()), "x", xs.min(), xs.max(), "y", ys.min(), ys.max())
# b) in-between: the chest drawing's arm turned about the elbow (below the frame) half way to the collar drawing.
# measured on the drawings (plate px): hand centre collar (1080, 1760), chest (740, 2140); wrist collar (1140, 2120),
# chest (980, 2400); the two forearm lines meet at the elbow, about (1232, 2673)
piv = np.array([1232.0, 2673.0]); h0 = np.array([1080.0, 1760.0]); h1 = np.array([740.0, 2140.0])
a0 = np.degrees(np.arctan2(*(h0 - piv)[::-1])); a1 = np.degrees(np.arctan2(*(h1 - piv)[::-1]))
r0, r1 = np.linalg.norm(h0 - piv), np.linalg.norm(h1 - piv)
t = 0.5
ang = (a0 - a1) * t; sc = 1 + (r0 / r1 - 1) * t
print("angles", round(a0, 1), round(a1, 1), "turn", round(ang, 1), "scale", round(sc, 3))
M = cv2.getRotationMatrix2D((float(piv[0]), float(piv[1])), -ang, sc)
H, W = P.shape[:2]
yy = np.mgrid[0:H, 0:W][0]
armc = region(R["mid"], R["gone"], WBOX, dil=1) & (yy > 1850)      # tight: no sweater rim (it haloed)
layer = np.dstack([R["mid"], armc.astype(np.float32) * 255])
wl = cv2.warpAffine(layer, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
wa = nd.binary_erosion(wl[..., 3] / 255 > 0.5, iterations=1)
fw = feather(wa, 1.2)[..., None]
mid05 = clean * (1 - fw) + wl[..., :3] * fw
save(mid05, O + "his-hand-mid05.png")
U |= nd.binary_dilation(wa, iterations=3)
# c) again on the drawings that carry their own rib patch (chest, low, the in-between): the cleaned under-layer's
# sweater there, away from the hand, cuff and watch (40 px clear of any skin or cuff pixel)
for n in ("mid", "low", "mid05"):
    im = load(O + f"his-hand-{n}.png")
    hsv = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    bx = np.zeros(hsv.shape[:2], bool); bx[2040:2420, 1060:1350] = True
    arm = (hsv[..., 1] > 70) & (hsv[..., 2] > 80)          # skin and cuff (the light rib strokes are grey: not arm)
    r = bx & ~nd.binary_dilation(arm & nd.binary_dilation(bx, iterations=60), iterations=40)
    f = feather(r, 4)[..., None]; im = im * (1 - f) + clean * f
    save(im, O + f"his-hand-{n}.png"); print(n, "sweater px from the clean layer", int(r.sum()))
save(np.stack([nd.binary_dilation(U, iterations=6) * 255.0] * 3, -1), O + "his-limb-mask.png")
print("union px", int(U.sum()), "bbox", np.argwhere(U).min(0).tolist(), np.argwhere(U).max(0).tolist())
