"""Hook v3, K2 (2.75 to 5.00 s): smile drains to hurt. One fixed plate (F2) + the changing region from 9 drawings
(F2, IB23-2..8, F3) pasted with ONE fixed feathered mask, 4-frame crossfades, slow push 1.00 to 1.04.
Run: .venv-parler/bin/python projects/film-02-mummy-birthday/video/cuts/hook-v3/k2_face.py"""
import numpy as np, subprocess, os
from PIL import Image, ImageFilter
R = os.path.dirname(os.path.abspath(__file__))
H5 = os.path.join(R, '../../../frames/A-hook-s1-s2/h5')
OUT = os.path.join(R, 'out'); os.makedirs(OUT, exist_ok=True)
W, Hh, FPS = 1920, 1080, 24
files = ['F2.png'] + [f'ib23/IB23-{k}.png' for k in range(2, 9)] + ['F3.png']
load = lambda f: np.asarray(Image.open(os.path.join(H5, f)).convert('RGB').resize((1672, 941), Image.LANCZOS)).astype(np.float32)
fr = [load(f) for f in files]
base = fr[0]
# one fixed mask: union of real change vs the plate, dilated and feathered
diff = np.zeros(base.shape[:2], np.float32)
for a in fr[1:]:
    d = np.abs(a - base).mean(axis=2)
    d = np.asarray(Image.fromarray(d.astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32)
    diff = np.maximum(diff, d)
m = (diff > 22).astype(np.uint8) * 255
m = Image.fromarray(m).filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(14))
mask = np.asarray(m).astype(np.float32)[..., None] / 255.0
Image.fromarray((mask[..., 0] * 255).astype(np.uint8)).save(os.path.join(OUT, 'k2_mask.png'))
# align each drawing's HEAD on the ear (the ear should not move; redraws drift 7 to 15 px)
def match(a, b, box, rng=24):
    x0, y0, x1, y1 = box; ga = a.mean(axis=2); gb = b.mean(axis=2)
    t = gb[y0:y1, x0:x1]; t = t - t.mean(); best = None
    for dy in range(-rng, rng + 1):
        for dx in range(-rng, rng + 1):
            q = ga[y0 + dy:y1 + dy, x0 + dx:x1 + dx]; q = q - q.mean()
            sc = (q * t).sum() / np.sqrt((q * q).sum() * (t * t).sum() + 1e-9)
            if best is None or sc > best[0]: best = (sc, dx, dy)
    return best[1], best[2]
headm = np.zeros(base.shape[:2], np.float32); headm[:560, 650:] = 1
headm = np.asarray(Image.fromarray((headm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(20))).astype(np.float32)[..., None] / 255
comp = []
for a in fr:
    dx, dy = match(a, base, (820, 280, 920, 420))
    sh = np.roll(np.roll(a, -dy, axis=0), -dx, axis=1)
    layer = sh * headm + a * (1 - headm)
    comp.append(base * (1 - mask) + layer * mask)
    print('align', dx, dy)
# timing (frames at 24 fps, shot length 2.25 s = 54 f): hold F2 6 f, then 8 changes, F3 holds to the end
T = 54
keys = [0, 6, 10, 14, 18, 22, 27, 32, 37]   # start frame of each drawing; last (F3) from 37 to 54
XF = 0
def frame_at(t):
    for i in range(len(keys) - 1, -1, -1):
        if t >= keys[i]:
            if i + 1 < len(keys) and t >= keys[i + 1] - XF:
                w = (t - (keys[i + 1] - XF)) / XF
                return comp[i] * (1 - w) + comp[i + 1] * w
            if i > 0 and t < keys[i] and False: pass
            return comp[i]
    return comp[0]
p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{Hh}',
                      '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16',
                      os.path.join(OUT, 'K2-silent.mp4')], stdin=subprocess.PIPE)
for t in range(T):
    img = Image.fromarray(np.clip(frame_at(t), 0, 255).astype(np.uint8))
    s = 1.0 + 0.04 * (0.5 - 0.5 * np.cos(np.pi * t / (T - 1)))   # eased push
    cw, ch = 1672 / s, 941 / s
    cx, cy = 1672 * 0.55, 941 * 0.42                                # push toward her face
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    box = (max(0, box[0]), max(0, box[1]), min(1672, max(0, box[0]) + cw), min(941, max(0, box[1]) + ch))
    p.stdin.write(np.asarray(img.resize((W, Hh), Image.LANCZOS, box=box)).tobytes())
p.stdin.close(); p.wait()
print('ok', os.path.join(OUT, 'K2-silent.mp4'))
