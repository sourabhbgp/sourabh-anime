"""The Codex in-place edits into patches on the x2 (4x for E, 6x for N4) plates: Real-ESRGAN x2 of the Codex image, scaled to its crop,
registered (translation) on the composed old state outside the moving region, colour-matched on the mask ring, and cut with ONE fixed
feathered mask per move (the union of what moves in that move), so the room never changes. Out: up4/cx-<name>.png + up4/boxes.json.
pick-a goes on I12-pick at x1 (the insert never needs the 4x plate). Run with the sandbox off (Vulkan)."""
import json, os, subprocess, shutil
import numpy as np
from PIL import Image, ImageFilter
import e6port as E, up4
CX = E.HERE + '/cx'; OUT = up4.OUT
CROPS = json.load(open(f'{CX}/crops.json'))
def big(name):
    p = f'{CX}/esr/{name}.png'
    if not os.path.exists(p):
        os.makedirs(f'{CX}/esr', exist_ok=True)
        subprocess.run([up4.ESR, '-i', f'{CX}/out-{name}.png', '-o', p, '-n', 'realesr-animevideov3-x2', '-s', '2', '-m', up4.MOD], check=True, capture_output=True)
    return Image.open(p).convert('RGB')
def base4(plate, extra=()):
    """the composed old state at the up4 scale (plate + up4 patches)"""
    a = np.asarray(Image.open(f'{OUT}/{plate}.png').convert('RGB'), np.float32).copy(); bx = json.load(open(f'{OUT}/boxes.json'))
    for n in extra:
        p = np.asarray(Image.open(f'{OUT}/{n}.png'), np.float32); x, y = bx[n]; h, w = p.shape[:2]; al = p[..., 3:] / 255
        a[y:y + h, x:x + w] = a[y:y + h, x:x + w] * (1 - al) + p[..., :3] * al
    return a
def gray(a): return a.mean(2)
def register(img, ref, roi_out, R=24):
    """integer shift (dx, dy) of img onto ref, scored outside the moving region (roi_out = weight map)"""
    best = None; g, r = gray(img)[::4, ::4], gray(ref)[::4, ::4]; w = roi_out[::4, ::4]
    for dy in range(-R // 4, R // 4 + 1):
        for dx in range(-R // 4, R // 4 + 1):
            s = np.roll(np.roll(g, dy, 0), dx, 1); e = (((s - r) ** 2) * w)[8:-8, 8:-8].mean()
            if best is None or e < best[0]: best = (e, dx * 4, dy * 4)
    _, bx, by = best; g, r = gray(img), gray(ref)
    for dy in range(by - 4, by + 5):
        for dx in range(bx - 4, bx + 5):
            s = np.roll(np.roll(g, dy, 0), dx, 1); e = (((s - r) ** 2) * roi_out)[40:-40:2, 40:-40:2].mean()
            if e < best[0]: best = (e, dx, dy)
    return best[1], best[2], best[0]
def ellipse(h, w, cx, cy, rx, ry):
    y, x = np.mgrid[0:h, 0:w]; return (((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1).astype(np.float32)
# move: (plate, x1 crop key, up scale vs crop px, states for the base, drawings, roi ellipse in crop px (cx, cy, rx, ry), key patches whose alpha joins the mask)
MOVES = {
 'press5': ('M-medium', 'med', 2, (), ['press5-mid'], (400, 800, 330, 260), ['hand5']),
 'press6': ('M-medium', 'med', 2, ('head6',), ['press6-mid'], (400, 800, 330, 260), ['hand6']),
 'fist':   ('M-medium', 'med', 2, ('head8',), ['fist-mid'], (360, 760, 300, 240), ['fist']),
 'lips':   ('S13a', 's13', 2, (), ['lips-1', 'lips-2'], (430, 700, 300, 600), []),
 'stop':   ('N4-PEAK-dry', 'peak', 2, ('k-tear8',), ['peak-stop'], (380, 560, 230, 260), []),
}
def run():
    boxes = json.load(open(f'{OUT}/boxes.json')); log = {}
    for mv, (pl, ck, S, st, draws, roi, keys) in MOVES.items():
        x, y, w = CROPS[ck]; h = round(w * 16 / 9); X, Y, Wb, Hb = x * S, y * S, w * S, h * S
        full = base4(pl, st); ref = full[Y:Y + Hb, X:X + Wb]
        R = ellipse(h, w, *roi); R = np.asarray(Image.fromarray((R * 255).astype(np.uint8)).resize((Wb, Hb)), np.float32) / 255
        imgs = {}
        for d in draws:
            im = np.asarray(big(d).resize((Wb, Hb), Image.LANCZOS), np.float32)
            dx, dy, err = register(im, ref, 1 - R); im = np.roll(np.roll(im, dy, 0), dx, 1); imgs[d] = im; log[d] = dict(shift=(dx, dy), err=round(float(err), 1))
        # the fixed mask: what moves in this move (drawings vs the base, and the key patches' alpha), inside the roi, grown and feathered
        m = np.zeros((Hb, Wb), np.float32)
        for im in imgs.values(): m = np.maximum(m, (np.abs(gray(im) - gray(ref)) > 22).astype(np.float32))
        for k in keys:
            p = np.asarray(Image.open(f'{OUT}/{k}.png'))[..., 3].astype(np.float32) / 255; bx, by = boxes[k]
            tmp = np.zeros_like(full[..., 0]); tmp[by:by + p.shape[0], bx:bx + p.shape[1]] = p; m = np.maximum(m, (tmp[Y:Y + Hb, X:X + Wb] > .05).astype(np.float32))
        m = m * (R > .5)
        mi = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))     # close holes
        mi = mi.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(14))
        m = np.asarray(mi, np.float32) / 255 * R
        ring = (m > .05) & (m < .6)
        for d, im in imgs.items():
            g = np.array([ref[..., c][ring].mean() / max(im[..., c][ring].mean(), 1) for c in range(3)], np.float32); im = np.clip(im * g, 0, 255)
            ys, xs = np.nonzero(m > 0.002); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            rgba = np.dstack([im[y0:y1, x0:x1], m[y0:y1, x0:x1] * 255]).clip(0, 255).astype(np.uint8)
            Image.fromarray(rgba).save(f'{OUT}/cx-{d}.png'); boxes[f'cx-{d}'] = [int(X + x0), int(Y + y0)]; log[d]['gain'] = [round(float(v), 3) for v in g]
        Image.fromarray((m * 255).astype(np.uint8)).save(f'{CX}/mask-{mv}.png')
    # pick-a on I12-pick at x1 (2x plate): crop is the whole plate
    im = np.asarray(big('pick-a').resize((1882, 3344), Image.LANCZOS), np.float32); ref = E.plate_arr('I12-pick')
    R = ellipse(3344, 1882, 700, 900, 760, 900); dx, dy, err = register(im, ref, 1 - R); im = np.roll(np.roll(im, dy, 0), dx, 1); log['pick-a'] = dict(shift=(dx, dy), err=round(float(err), 1))
    m = (np.abs(gray(im) - gray(ref)) > 22).astype(np.float32) * (R > .5)
    mi = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(14))
    m = np.asarray(mi, np.float32) / 255 * R; ring = (m > .05) & (m < .6)
    g = np.array([ref[..., c][ring].mean() / max(im[..., c][ring].mean(), 1) for c in range(3)], np.float32); im = np.clip(im * g, 0, 255)
    ys, xs = np.nonzero(m > 0.002); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    Image.fromarray(np.dstack([im[y0:y1, x0:x1], m[y0:y1, x0:x1] * 255]).clip(0, 255).astype(np.uint8)).save(f'{OUT}/cx-pick-a.png'); boxes['cx-pick-a'] = [int(x0), int(y0)]
    Image.fromarray((m * 255).astype(np.uint8)).save(f'{CX}/mask-pick.png'); log['pick-a']['gain'] = [round(float(v), 3) for v in g]
    json.dump(boxes, open(f'{OUT}/boxes.json', 'w'), indent=0); json.dump(log, open(f'{CX}/patch-log.json', 'w'), indent=1); print(json.dumps(log))
if __name__ == '__main__':
    run()
