"""a8 (round 2): ONE bicycle behind the legs. bike-raw.png = the base with the legs erased and the bicycle completed
(crank, pedal, chainwheel, chain). Per cycle drawing the LEGS ONLY are taken (by colour: skin, cream dhoti, their ink
line, the chappals) and put over that one bicycle, through the same leg mask. Also the new head (head2-raw.png).
Out: /tmp/s1lib/s34/cyc2-<name>.png, head2.png."""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-34'); import s1lib as L, a3
import scipy.ndimage as ndi
C = 'prod/cuts/S1-34/'; T = '/tmp/s1lib/s34/'; NAMES = [1, 'N2', 3, 'N4', 5, 'F2', 'F3a', 'N8']
def legs(r, a, LM):
    R, G, B = r[..., 0], r[..., 1], r[..., 2]; op = a > 0.5
    skin = op & (R > 115) & (R - B > 45) & (R - G > 18) & (G > B)
    cream = op & (R > 185) & (G > 160) & (B > 115) & (R - B > 18) & (R - B < 115) & (R >= G) & (G >= B)
    core = ndi.binary_opening(skin | cream, iterations=3) & (LM > 0.5)
    core = ndi.binary_fill_holes(ndi.binary_closing(core, iterations=4))
    dark = op & (r.max(2) < 135)
    yy = np.arange(r.shape[0])[:, None]; feet = ndi.binary_opening(skin, iterations=3) & (LM > 0.5) & (yy >= 765)
    m = core | (dark & ndi.binary_dilation(core, iterations=5)) | (dark & ndi.binary_dilation(feet, iterations=22) & (yy >= 765))
    m = ndi.binary_fill_holes(m) | (op & ndi.binary_dilation(core, iterations=2))
    return ndi.gaussian_filter(m.astype(np.float32), 0.7) * a
if __name__ == '__main__':
    LM = a3.polymask(a3.POLY, 4); r1, a1 = a3.r1, a3.a1
    br, ba = a3.reg(C + 'bike-raw.png', a3.LEGBOX)
    import a7; tcol, tm = a7.tyre(); br = br * (1 - tm[..., None]) + tcol * tm[..., None]; ba = np.maximum(ba, tm)      # rear tyre from the registered drawings (the plate came 1% small: a notch at the mask edge)
    crops = []
    for n in NAMES:
        r, a = a3.rgba(T + 'cyc-%s.png' % n); lm = legs(r, a, LM)
        rr = br * (1 - lm[..., None]) + r * lm[..., None]; aa = np.maximum(ba * (1 - lm), lm)      # legs over the one bicycle
        R2, A2 = a3.mix(LM, rr, aa); a3.save(R2, A2, T + 'cyc2-%s.png' % n)
        mg = np.zeros_like(R2); mg[..., 0] = 255; mg[..., 2] = 255
        im = Image.fromarray(np.clip(R2 * A2[..., None] + mg * (1 - A2[..., None]), 0, 255).astype(np.uint8)).crop((560, 540, 1100, 941)); ImageDraw.Draw(im).text((6, 4), str(n), fill=(255, 255, 0)); crops.append(im)
    S = Image.new('RGB', (4 * 540, 2 * 401)); [S.paste(im, ((i % 4) * 540, (i // 4) * 401)) for i, im in enumerate(crops)]; S.resize((1620, 602), Image.LANCZOS).save(C + 'chk/legs-on-bike.jpg', quality=92)
    r, a = a3.reg(C + 'head2-raw.png', a3.HEADBOX); HM = a3.polymask(a3.HEAD, 4); hr, ha = a3.mix(HM, r, a); a3.save(hr, ha, T + 'head2.png')
    hs = Image.new('RGB', (3 * 440, 480))
    for i, (x, y) in enumerate(((r1, a1), (hr, ha), (r, a))):
        mg = np.zeros_like(x); mg[..., 0] = 255; mg[..., 2] = 255
        hs.paste(Image.fromarray(np.clip(x * y[..., None] + mg * (1 - y[..., None]), 0, 255).astype(np.uint8)).crop((580, 20, 800, 260)).resize((440, 480), Image.LANCZOS), (i * 440, 0))
    hs.save(C + 'chk/head2-pair.jpg', quality=92)
