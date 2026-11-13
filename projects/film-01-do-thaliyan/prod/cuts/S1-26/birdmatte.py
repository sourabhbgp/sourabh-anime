"""S1-26 own matte for a bird on a redrawn sheet cell (the library mattes failed here: rembg finds ~1% of the bird,
the plain difference matte loses brown wing over the brown mat). Difference from the registered template crop,
closed and hole-filled, then GrabCut refines the edge with sure-FG = strong difference, sure-BG = far from it.
Shadows (darker mat, same hue) are kept out by the library's shadow test inside matte_diff."""
import numpy as np, cv2
from scipy import ndimage as ndi
import s1lib as L
def disk(r): y, x = np.ogrid[-r:r + 1, -r:r + 1]; return x * x + y * y <= r * r
def flowwarp(Xr, T, box):
    """T warped onto Xr by dense optical flow (DIS) fitted with the bird box filled by smooth flow from around it:
    a redrawn mat edge (shifted weave, moved roll) then cancels in the difference; the bird does not (flow cannot draw it)."""
    g = lambda a: cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    fl = dis.calc(g(Xr), g(T), None)                     # for each Xr px, where it is in T
    a, b, c, d = box; w = np.ones(T.shape[:2], np.float32); w[b:d, a:c] = 0
    for k in range(2):                                    # replace flow in the box by a heavy blur of the flow around it
        num = cv2.GaussianBlur(fl[..., k] * w, (0, 0), 25); den = cv2.GaussianBlur(w, (0, 0), 25) + 1e-6
        fl[..., k] = np.where(w > 0, fl[..., k], num / den)
    h, wd = T.shape[:2]; gx, gy = np.meshgrid(np.arange(wd, dtype=np.float32), np.arange(h, dtype=np.float32))
    return cv2.remap(np.float32(T), gx + fl[..., 0], gy + fl[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def birdmatte(Xr, T, box, close=9, ring=18, flow=True):
    a, b, c, d = box
    if flow: T = flowwarp(Xr, T, box)
    inb = L.boxmask(T.shape, [[a, b, c, d]])
    D = L.matte_diff(Xr, T, thr=18, minsize=200, feather=0.01) > 0.5
    D &= inb
    C = ndi.binary_fill_holes(ndi.binary_closing(D, structure=disk(close)))
    lab, n = ndi.label(C)
    if n > 1:
        s = ndi.sum(C, lab, range(1, n + 1)); C = np.isin(lab, 1 + np.where(s >= 0.08 * s.max())[0])
    g = np.full(T.shape[:2], cv2.GC_BGD, np.uint8)
    g[ndi.binary_dilation(C, structure=disk(ring)) & inb] = cv2.GC_PR_BGD
    g[C] = cv2.GC_PR_FGD
    g[ndi.binary_erosion(C, iterations=3) & D] = cv2.GC_FGD
    bg, fg = np.zeros((1, 65)), np.zeros((1, 65))
    img = np.clip(Xr, 0, 255).astype(np.uint8)[..., ::-1].copy()
    cv2.grabCut(img, g, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
    M = (g == cv2.GC_FGD) | (g == cv2.GC_PR_FGD)
    M = ndi.binary_fill_holes(ndi.binary_opening(M, iterations=1))
    lab, n = ndi.label(M)
    if n > 1:
        s = ndi.sum(M, lab, range(1, n + 1)); M = np.isin(lab, 1 + np.where(s >= 0.08 * s.max())[0])
    return M

# ---- colour cleanup for the ground poses: the redrawn mat roll under the feet comes in with the difference;
# a Lab colour histogram (bird px from the clean flight mattes vs mat px of the template) cuts it off.
def lab(a): return cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).reshape(-1, 3) // 16
def hist(px):
    h = np.zeros((16, 16, 16), np.float64); np.add.at(h, (px[:, 0], px[:, 1], px[:, 2]), 1)
    h = ndi.gaussian_filter(h, 0.8); return h / h.sum()
def colour_model(bird_imgs, bird_ms, mat_img, mat_m):
    hb = hist(np.concatenate([lab(X)[m.ravel()] for X, m in zip(bird_imgs, bird_ms)])); hm = hist(lab(mat_img)[mat_m.ravel()])
    return hb, hm
def colour_clean(X, M, model, keep=0.08):
    hb, hm = model; q = lab(X); r = (hb[q[:, 0], q[:, 1], q[:, 2]] + 1e-7) / (hm[q[:, 0], q[:, 1], q[:, 2]] + 1e-7)
    bird = (r > 1.0).reshape(M.shape)
    C = ndi.binary_fill_holes(ndi.binary_closing(M & bird, structure=disk(4))) & M
    C = ndi.binary_opening(C, iterations=1); lab_, n = ndi.label(C)
    if n > 1:
        s = ndi.sum(C, lab_, range(1, n + 1)); C = np.isin(lab_, 1 + np.where(s >= keep * s.max())[0])
    return C
