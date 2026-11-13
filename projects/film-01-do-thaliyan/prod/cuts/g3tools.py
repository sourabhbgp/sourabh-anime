"""Shared helpers for the G3 cuts (prod/cuts/<cut>/*.py). Plates are the approved masters upscaled 2x once (Real-ESRGAN
anime model, as in the pilots) to 3344x1882; every drawn state is pasted on that one plate."""
import os, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
PROJ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BIN = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD = os.path.expanduser('~/tools/realesrgan/models')
PW, PH = 3344, 1882
def esr(src, dst, s=2):
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        subprocess.run([BIN, '-i', src, '-o', dst, '-m', MOD, '-n', 'realesr-animevideov3', '-s', str(s)], check=True, capture_output=True)
    return dst
def plate2x(master, dst):
    """master png (1672x941) -> 2x plate png (3344x1882)."""
    if not os.path.exists(dst):
        tmp = dst[:-4] + '-esr.png'; esr(master, tmp, 2)
        Image.open(tmp).convert('RGB').resize((PW, PH), Image.LANCZOS).save(dst); os.remove(tmp)
    return dst
def load(p, size=None):
    im = Image.open(p).convert('RGB')
    if size and im.size != size: im = im.resize(size, Image.LANCZOS)
    return np.asarray(im, np.float32)
def lum(a): return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11
def blur(a, s): return ndi.gaussian_filter(a, (s, s, 0) if a.ndim == 3 else s)
def save(a, p, q=None):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    im.save(p, quality=q) if q else im.save(p)
def save_rgba(rgb, alpha, p):
    Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.clip(alpha, 0, 1) * 255]).astype(np.uint8), 'RGBA').save(p)
def phase_shift(a, b):
    """whole-image shift (dx, dy) that moves b onto a (sub-pixel, phase correlation on high-passed luminance)."""
    import cv2
    A = lum(a) - ndi.gaussian_filter(lum(a), 6); B = lum(b) - ndi.gaussian_filter(lum(b), 6)
    (dx, dy), r = cv2.phaseCorrelate(B.astype(np.float32), A.astype(np.float32)); return dx, dy, r
def move(a, dx, dy):
    return np.stack([ndi.shift(a[..., c], (dy, dx), order=3, mode='nearest') for c in range(a.shape[2])], -1)
def fit_sim(a, b, zone=None, scales=np.arange(0.985, 1.0151, 0.0025)):
    """uniform scale + shift that puts b on a (both same size), fitted on high-passed luminance inside zone (bool).
    Whole-image similarity only. Returns (scale, dx, dy, err) and the resampled b."""
    import cv2
    h, w = a.shape[:2]; A = lum(a) - ndi.gaussian_filter(lum(a), 5); best = None
    zone = np.ones((h, w), bool) if zone is None else zone
    for s in scales:
        Mx = np.float32([[s, 0, (1 - s) * w / 2], [0, s, (1 - s) * h / 2]])
        bs = cv2.warpAffine(b, Mx, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        Bh = lum(bs) - ndi.gaussian_filter(lum(bs), 5)
        (dx, dy), r = cv2.phaseCorrelate((Bh * zone).astype(np.float32), (A * zone).astype(np.float32))
        Mx[0, 2] += dx; Mx[1, 2] += dy
        bs = cv2.warpAffine(b, Mx, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        e = np.abs((lum(bs) - ndi.gaussian_filter(lum(bs), 5)) - A)[zone].mean()
        if best is None or e < best[0]: best = (e, s, dx, dy, bs)
    e, s, dx, dy, bs = best
    return (s, dx, dy, e), bs
def tone(c, b, w=None, sig=40, lim=18):
    """low-frequency tone match of c to b (drift only: differences over lim are drawn changes, left alone)."""
    D = np.clip(b - c, -lim, lim)
    if w is None: return np.clip(c + blur(D, sig), 0, 255)
    return np.clip(c + blur(D * w[..., None], sig) / np.maximum(ndi.gaussian_filter(w, sig)[..., None], 0.25), 0, 255)
def poly_mask(size, pts, feather):
    from PIL import ImageDraw
    im = Image.new('L', size, 0); ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=255)
    return np.clip(ndi.gaussian_filter(np.asarray(im, np.float32) / 255, feather), 0, 1)
def strip(frames_dir, out, fs, box, k=0.5, cols=6):
    from PIL import ImageDraw
    w, h = int((box[2] - box[0]) * k), int((box[3] - box[1]) * k)
    Wm = Image.new('RGB', (cols * w, ((len(fs) + cols - 1) // cols) * h))
    for i, f in enumerate(fs):
        im = Image.open(os.path.join(frames_dir, '%04d.png' % (f + 1))).crop(box).resize((w, h), Image.LANCZOS)
        ImageDraw.Draw(im).text((6, 4), 'f%d' % f, fill=(255, 255, 0)); Wm.paste(im, ((i % cols) * w, (i // cols) * h))
    Wm.save(out, quality=90)

def register_edit(master1x, edit_path, exclude, cache=None):
    """A full-frame in-place edit -> registered on the plate at 2x. The whole-image scale + shift is fitted at 1x on
    everything outside the exclude boxes (1x px), then applied to the 2x Real-ESRGAN upscale of the edit; tone is
    matched low-frequency outside the boxes. Returns the 2x float image. Nothing is warped."""
    import cv2
    if cache and os.path.exists(cache): return load(cache)
    P1 = load(master1x); h, w = P1.shape[:2]; E1 = load(edit_path, (w, h))
    zone = np.ones((h, w), bool)
    for x0, y0, x1, y1 in exclude: zone[y0:y1, x0:x1] = False
    zone[:8] = zone[-8:] = False; zone[:, :8] = zone[:, -8:] = False
    (s, dx, dy, e), _ = fit_sim(P1, E1, zone)
    up = edit_path[:-4] + '-x2.png'; esr(edit_path, up, 2)
    E2 = load(up, (PW, PH))
    Mx = np.float32([[s, 0, (1 - s) * PW / 2 + 2 * dx], [0, s, (1 - s) * PH / 2 + 2 * dy]])
    E2 = cv2.warpAffine(E2, Mx, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    P2 = load(os.path.join(os.path.dirname(edit_path), 'plate.png'))
    z2 = np.asarray(Image.fromarray(zone).resize((PW, PH), Image.NEAREST))
    E2 = tone(E2, P2, z2.astype(np.float32), sig=60)
    print('%s scale %.4f shift %.2f,%.2f hp-err %.2f plate rgb err outside %.2f' % (os.path.basename(edit_path), s, dx, dy, e, np.abs(E2 - P2)[z2].mean()))
    if cache: save(E2, cache)
    return E2
