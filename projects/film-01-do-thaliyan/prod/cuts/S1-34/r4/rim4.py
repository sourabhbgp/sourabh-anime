"""r4/rim4: ONE rear tyre for every drawing. The round 3 union mask edge crossed the rear tyre, and each drawing draws the
tyre a little smaller than the base, so the tyre split at the edge 8 times a second once the verge was gone.
Rim layer = the base's own tyre; where the base's rear foot hides it, and at its old break (lower right), the tyre of
r4/bike-raw.png (Codex edit: the base with the shins and feet removed) is mapped onto the base's tyre by fitting an
ellipse to the inner rim edge in both. Per drawing, inside ZONE (the rear wheel below the chain): rim layer, with the
drawing's own legs and feet (by colour, round 2 extractor) over it. Out: r4/dz-<n>.png for n in 1..8 and look.
Use: prod/lib/py prod/cuts/S1-34/r4/rim4.py"""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw
import scipy.ndimage as ndi
R4 = 'prod/cuts/S1-34/r4/'; W, H = 1670, 941
ZONE = [(872, 790), (990, 742), (1060, 712), (1135, 712), (1135, 941), (872, 941)]
BREAK = [995, 765, 1105, 890]
C0 = (990.0, 706.0)

def rgba(p):
    a = np.asarray(Image.open(p).convert('RGBA').resize((W, H), Image.LANCZOS), np.float32); return a[..., :3], a[..., 3] / 255
def save(r, a, p): Image.fromarray(np.dstack([np.clip(r, 0, 255), np.clip(a, 0, 1) * 255]).astype(np.uint8), 'RGBA').save(p)
def poly(pts, s=2.0):
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon(pts, fill=255)
    return np.clip(ndi.gaussian_filter(np.asarray(im, np.float32) / 255, s), 0, 1)

def legs(r, a, dil=10):
    """round 2 a8.legs, the feet dilation cut from 22 to `dil` so the drawing's own tyre next to a chappal stays out."""
    R, G, B = r[..., 0], r[..., 1], r[..., 2]; op = a > 0.5
    yy = np.arange(H)[:, None]
    skin = op & (R > 115) & (R - B > 85) & (R - G > 50) & (G > B)        # tighter than round 2: the pale rim (212,175,143) is not skin
    cream = op & (R > 185) & (G > 160) & (B > 115) & (R - B > 18) & (R - B < 115) & (R >= G) & (G >= B) & (yy < 760)   # dhoti only above the tyre
    core = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_opening(skin | cream, iterations=3), iterations=4))
    dark = op & (r.max(2) < 135)
    feet = ndi.binary_opening(skin, iterations=3) & (yy >= 765)
    m = core | (dark & ndi.binary_dilation(core, iterations=5)) | (dark & ndi.binary_dilation(feet, iterations=dil) & (yy >= 765))
    holes = ndi.binary_fill_holes(m) & ~m; lab, k = ndi.label(holes)
    if k: sz = ndi.sum(holes, lab, range(1, k + 1)); m = m | np.isin(lab, 1 + np.where(sz < 400)[0])   # small holes only (never the wheel's inside)
    m = m | (op & ndi.binary_dilation(core, iterations=2))
    return m

def inner_edge(a, thetas, block=None):
    """first opaque pixel going out from the hub along each ray (the wheel is empty inside): the rim's inner edge."""
    pts = []
    for th in thetas:
        t = np.radians(th); c, s = np.cos(t), np.sin(t)
        for rr in np.arange(70, 200, 0.5):
            x, y = C0[0] + rr * c * 0.62, C0[1] + rr * s
            xi, yi = int(round(x)), int(round(y))
            if not (0 <= xi < W and 0 <= yi < H): break
            if a[yi, xi] > 0.5:
                if block is None or not block[yi, xi]: pts.append((x, y))
                break
    return np.float32(pts)

if __name__ == '__main__':
    rb, ab = rgba('prod/cuts/S1-34/r3/base.png'); rc, ac = rgba(R4 + 'bike-raw.png')
    Lb = legs(rb, ab, 22); brk = np.zeros((H, W), bool); brk[BREAK[1]:BREAK[3], BREAK[0]:BREAK[2]] = True
    # per ray, the base's and the bike's inner rim edge on the clean right arc (no legs, no break, no stays); least squares
    # base = s * bike + t per axis, outliers (> 2.5 px) dropped and refitted
    blk = ndi.binary_dilation(Lb, iterations=6) | brk; pb, pc = [], []
    for th in range(-58, 66, 2):
        b = inner_edge(ab, [th], blk); c = inner_edge(ac, [th])
        if len(b) and len(c): pb.append(b[0]); pc.append(c[0])
    pb, pc = np.float64(pb), np.float64(pc); keep = np.ones(len(pb), bool)
    for it in range(3):
        sol = [np.linalg.lstsq(np.c_[pc[keep, k], np.ones(keep.sum())], pb[keep, k], rcond=None)[0] for k in (0, 1)]
        res = np.hypot(*(pb[:, k] - (sol[k][0] * pc[:, k] + sol[k][1]) for k in (0, 1))); keep = res < 2.5
    print('rim map sx %.4f tx %.1f sy %.4f ty %.1f, %d of %d rays, rms %.2f px' % (sol[0][0], sol[0][1], sol[1][0], sol[1][1], keep.sum(), len(pb), np.sqrt((res[keep] ** 2).mean())))
    Mw = np.float32([[sol[0][0], 0, sol[0][1]], [0, sol[1][0], sol[1][1]]])
    rw = cv2.warpAffine(rc, Mw, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); aw = np.clip(cv2.warpAffine(ac, Mw, (W, H)), 0, 1)
    # rim layer: base, with the mapped tyre where the base's foot hides it and over the break
    fill = np.maximum(ndi.gaussian_filter(ndi.binary_dilation(Lb, iterations=9).astype(np.float32), 2.0), ndi.gaussian_filter(brk.astype(np.float32), 9.0) * (ndi.distance_transform_edt(~brk) < 20))   # soft seam at the break box
    Z = poly(ZONE); fill = fill * Z
    rimR = rb * (1 - fill[..., None]) + rw * fill[..., None]; rimA = ab * (1 - fill) + aw * fill
    save(rimR, rimA, R4 + 'rim-layer.png')
    names = ['1', '2', '3', '4', '5', '6', '7', '8', 'look']
    for n in names:
        r, a = (rb, ab) if n == '1' else rgba(R4 + 'dr-%s.png' % n)
        lm = ndi.gaussian_filter(legs(r, a).astype(np.float32), 0.7)
        lr = rimR * (1 - lm[..., None]) + r * lm[..., None]; la = np.maximum(rimA * (1 - lm), a * lm)
        save(r * (1 - Z[..., None]) + lr * Z[..., None], a * (1 - Z) + la * Z, R4 + 'dz-%s.png' % n)
    # check sheet: zone of each drawing on grey
    sh = Image.new('RGB', (5 * 300, 2 * 260))
    for i, n in enumerate(names):
        t = Image.open(R4 + 'dz-%s.png' % n).crop((860, 640, 1160, 900)); bg = Image.new('RGBA', t.size, (150, 150, 150, 255)); bg.alpha_composite(t)
        sh.paste(bg.convert('RGB'), ((i % 5) * 300, (i // 5) * 260))
    sh.save('/tmp/s1lib/s34r3/dz-sheet.png'); print('done')
