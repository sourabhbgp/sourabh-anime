"""a7 (round 1): cut the middle cells of the walk-past sheets, register each on its own pre-fill, key the green out,
bring the legs back to the body frame and paste them through the ONE leg mask on drawing 1 -> /tmp/s1lib/s34/cyc-<name>.png"""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-34'); import s1lib as L, a3, a6
import scipy.ndimage as ndi
C = 'prod/cuts/S1-34/'; T = '/tmp/s1lib/s34/'; W, H = 1670, 941
def key(x):
    r, g, b = x[..., 0], x[..., 1], x[..., 2]; k = g - np.maximum(r, b); a = 1 - np.clip((k - 25) / 55, 0, 1)
    x = x.copy(); x[..., 1] = np.minimum(g, np.maximum(r, b) + 6 + 0 * g); return x, a           # despill
def tyre():
    """the rear tyre where it is seen in most cycle drawings (rigid with the body): fills an arc a sheet cell left out"""
    yy, xx = np.mgrid[:H, :W]; e = lambda a, b: ((xx - 990) / a) ** 2 + ((yy - 706) / b) ** 2
    ring = (e(86, 150) > 1) & (e(118, 184) < 1); S = []; M = []
    for n in range(1, 9):
        r, a = a3.rgba(T + 'cyc-%d.png' % n); S.append(r); M.append((a > 0.9) & (r.max(2) < 120) & ring)
    M = np.array(M); S = np.array(S); cnt = M.sum(0); ok = cnt >= 5
    col = (S * M[..., None]).sum(0) / np.maximum(cnt, 1)[..., None]; return col, ndi.gaussian_filter(ok.astype(np.float32), 0.8)
if __name__ == '__main__':
    LM = a3.polymask(a3.POLY, 4); r1, a1 = a3.r1, a3.a1; tcol, tm = tyre(); done = {}
    for s, names in a6.SHEETS.items():
        if sys.argv[1:] and s not in sys.argv[1:]: continue
        out = np.asarray(Image.open(C + 'walk-%s-raw.png' % s).convert('RGB').resize((3 * a6.CW + 4 * a6.G, 2 * a6.CH + 3 * a6.G), Image.LANCZOS), np.float32)
        for row, name in enumerate(names):
            g, cs = a6.cells(name); x0, y0 = a6.G + (a6.CW + a6.G), a6.G + row * (a6.CH + a6.G)
            cell = out[y0:y0 + a6.CH, x0:x0 + a6.CW]; pre = np.asarray(cs[1], np.float32); dx, dy = g['shifts'][1]
            ox, oy = int(round(dx - g['wx0'])), int(round(dy - a6.WY0))                    # body frame -> cell
            ex = [max(0, 530 + ox), max(0, 480 + oy), min(a6.CW, 1085 + ox), a6.CH]
            X, info = L.register(cell, pre, [ex]); X, a = key(X)
            cx = np.arange(a6.CW) + g['wx0']; gy = g['Y0'] - a6.SLOPE * (cx - g['X0']) + 3 - a6.WY0 + 9      # nothing below the ground line (ruler, mark)
            a = a * (np.arange(a6.CH)[:, None] < gy[None, :])
            r = np.zeros((H, W, 3), np.float32); al = np.zeros((H, W), np.float32)
            bx0, by0 = max(0, -ox), max(0, -oy); bx1, by1 = min(W, a6.CW - ox), min(H, a6.CH - oy)
            r[by0:by1, bx0:bx1] = X[by0 + oy:by1 + oy, bx0 + ox:bx1 + ox]; al[by0:by1, bx0:bx1] = a[by0 + oy:by1 + oy, bx0 + ox:bx1 + ox]
            fill = tm * (1 - al); r = r * (1 - fill[..., None]) + tcol * fill[..., None]; al = np.maximum(al, fill)   # tyre arc under the legs
            rr, aa = a3.mix(LM, r, al); tag = name if (name not in done and not (s == 'C' and name == 'N2')) else name + 'b'; done[tag] = (rr, aa); a3.save(rr, aa, T + 'cyc-%s.png' % tag)
            print('%s (sheet %s row %d): scale %.4f shift %.1f,%.1f err %.2f  planted sole asked at body x %.1f' % (tag, s, row, info['scale'], info['dx'], info['dy'], info['err'], [v for k, v in a6.ROWS.items() if k == name][0][2]))
    names = list(done); x0, y0, x1, y1 = 520, 520, 1120, 941; k = 0.85
    S = Image.new('RGB', (3 * int((x1 - x0) * k), 2 * int((y1 - y0) * k)))
    for i, n in enumerate(names):
        r, a = done[n]; mg = np.zeros_like(r); mg[..., 0] = 255; mg[..., 2] = 255
        im = Image.fromarray(np.clip(r * a[..., None] + mg * (1 - a[..., None]), 0, 255).astype(np.uint8)).crop((x0, y0, x1, y1)); d = ImageDraw.Draw(im)
        fx = a6.ROWS[n if n in a6.ROWS else n.rstrip('b')][2]; d.line([(fx - x0, 900 - y0), (fx - x0, 421)], fill=(0, 255, 255)); d.text((6, 4), n, fill=(255, 255, 0))
        for x in range(550, 1120, 50): d.line([(x - x0, 0), (x - x0, 8)], fill=(255, 255, 0)); d.text((x - x0 + 2, 10), str(x), fill=(255, 255, 0))
        im = im.resize((int((x1 - x0) * k), int((y1 - y0) * k)), Image.LANCZOS); S.paste(im, ((i % 3) * im.width, (i // 3) * im.height))
    S.save(C + 'chk/new-legs.jpg', quality=92)
