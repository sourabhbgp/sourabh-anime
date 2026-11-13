"""S1-35: legs-only layers from S1-34's approved drawings dz-1..8 (r4). Colour extractor = S1-34 r4/rim4.legs (skin,
dhoti cream, dark chappals next to the feet), run on the D image (1670x941). Measures the feet."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
R4 = 'prod/cuts/S1-34/r4/'
def rgba(p):
    a = np.asarray(Image.open(p).convert('RGBA'), np.float32); return a[..., :3], a[..., 3] / 255
def legs(r, a, dil=10, ytop=520):
    H = r.shape[0]; R, G, B = r[..., 0], r[..., 1], r[..., 2]; op = a > 0.5
    yy = np.arange(H)[:, None]
    skin = op & (R > 115) & (R - B > 85) & (R - G > 50) & (G > B)
    cream = op & (R > 185) & (G > 160) & (B > 115) & (R - B > 18) & (R - B < 115) & (R >= G) & (G >= B) & (yy < 800)
    core = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_opening(skin | cream, iterations=3), iterations=4))
    dark = op & (r.max(2) < 135)
    feet = ndi.binary_opening(skin, iterations=3) & (yy >= 800)
    m = core | (dark & ndi.binary_dilation(core, iterations=5)) | (dark & ndi.binary_dilation(feet, iterations=dil) & (yy >= 800))
    holes = ndi.binary_fill_holes(m) & ~m; lab, k = ndi.label(holes)
    if k: sz = ndi.sum(holes, lab, range(1, k + 1)); m = m | np.isin(lab, 1 + np.where(sz < 400)[0])
    m = m | (op & ndi.binary_dilation(core, iterations=2))
    m[:ytop] = False
    lab, k = ndi.label(m)                       # keep the big pieces only (legs), drop specks of bicycle
    if k:
        sz = ndi.sum(m, lab, range(1, k + 1)); m = np.isin(lab, 1 + np.where(sz > 3000)[0])
    return m
def feet(m, y0=845):
    sub = m[y0:]; lab, k = ndi.label(sub); out = []
    for i in range(1, k + 1):
        ys, xs = np.where(lab == i)
        if len(xs) < 300: continue
        yl = ys.max(); low = xs[ys >= yl - 6]
        out.append(dict(toe=int(xs.min()), heel=int(xs.max()), low_y=int(yl + y0), low_x=(int(low.min()), int(low.max())), n=len(xs)))
    return sorted(out, key=lambda d: d['toe'])
if __name__ == '__main__':
    for n in range(1, 9):
        r, a = rgba(R4 + 'dz-%d.png' % n); m = legs(r, a)
        np.save('/tmp/s1lib/s35/legm-%d.npy' % n, m)
        print(n, feet(m))
