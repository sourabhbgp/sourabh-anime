"""WALK4 = walk3 with smoother motion (fix-walk4): W2/W3/W4 moves run from the cut through the next cut (no ease-out to a stop before a cut), W2 overshoot 4 frames asymmetric (no repeated frame 2633). WALK3 = walk2 with only one step after the camcorder (no settle on 96.817). Scene 5 walk, version 2 (reel eight): one cut per footstep, as board/fixes/WALK-DIRECTOR.md. Picture only; FINAL5's audio is copied.

Reuses build/fix-walk (walklib: grade, FINAL5 io; footfalls.json; colour.json; paths.json; the N5-03 and N5-08 cameras).

Stretch A, FINAL5 frames 2627..2736:
  2627..2647 W2 FEET  (drawing A)  2 frame blend out of N5-01 (2627, 2628); starts 24 px high, drops into contact on 2631 (footfall
                                    87.702), 3 frame settle, then a slow push 1.00 -> 1.04
  2648..2667 W3 HAND  (drawing B)  2 frame blend (2648, 2649); the whole image drifts 18 px to picture right, eased; 6 px settle on 2650
  2668..2685 W4 CHEST (drawing C)  2 frame blend (2668, 2669); push 1.00 -> 1.035, 6 px settle on 2670, rise after it
  2686..2736 W5 N5-03 as in fix-walk: hard cut at 2686, FINAL5's own pan, 8 px settle on 2689, half settle on 2708, door hold
Stretch B, FINAL5 frames 2883..2921: N5-08 push 832 -> 760 continues, 8 px settle on 2885, softer 5 px settle on 2905, dip as FINAL5.
Every frame is one whole-image crop of one still (or a 2 frame mix of two at a cut). New drawings upscaled 2x with Lanczos.

Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fix-walk4/make_walk4.py
"""
import os, sys, json, math, subprocess
HERE2 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE2), 'fix-walk'))
from walklib import *          # HERE (= build/fix-walk), P, FINAL5, s5_grade, plate, render, read_frames, ENC, psnr
import warnings; warnings.filterwarnings('ignore')
FPS = 30; f = 1 / FPS; tf = lambda n: n / FPS
RD = os.path.join(P, 'render/fix-walk')
ART = os.path.join(P, 'board/chatgpt/s5-walk')
FF = {i + 1: d['final5'] for i, d in enumerate(json.load(open(os.path.join(HERE, 'footfalls.json')))) if d.get('final5')}
c2, c3, c4, c5, c6, c8, c9 = FF[2], FF[3], FF[4], FF[5], FF[6], FF[11], FF[12]
C = np.array(json.load(open(os.path.join(HERE, 'colour.json'))), np.float64)
def G(R):
    x = R.reshape(-1, 3).astype(np.float64) / 255; b, g, r = x.T
    X = np.stack([np.ones_like(b), b, g, r, b * b, g * g, r * r, b * g, b * r, g * r, b ** 3, g ** 3, r ** 3], 1)
    return np.clip(X @ C * 255, 0, 255).reshape(R.shape)
def sio(u): u = min(max(u, 0.0), 1.0); return (1 - math.cos(math.pi * u)) / 2
def sin_(u): u = min(max(u, 0.0), 1.0); return 1 - math.cos(math.pi * u / 2)       # ease in (accelerates, like a fall)
def keyed(keys, t, ease=sio):
    if t <= keys[0][0]: return keys[0][1]
    for (ta, va), (tb, vb) in zip(keys, keys[1:]):
        if t <= tb: return va + (vb - va) * ease((t - ta) / (tb - ta))
    return keys[-1][1]
def settle(t, c, A, rise_after=0.0):
    """whole-image settle on footfall c: down A px, fastest on the footfall (down from c - 2f to c + 2f), then back up to
    A * rise_after over the next 7 frames (rise between steps)"""
    if t <= c - 2 * f: return 0.0
    if t <= c + 2 * f: return A * sio((t - (c - 2 * f)) / (4 * f))
    return A + (A * rise_after - A) * sio((t - (c + 2 * f)) / (7 * f))
# ---------------------------------------------------------------- new plates: Lanczos 2x, the Scene 5 grade
NEWP = {}
CFG = json.load(open(os.path.join(HERE2, 'shots.json')))      # which drawing each shot uses, and its framing anchor
def newplate(key):
    if key not in NEWP:
        im = cv2.imread(os.path.join(ART, CFG[key]['file']))
        im = cv2.resize(im, (2048, 3072), interpolation=cv2.INTER_LANCZOS4)
        im = np.clip(255.0 * (np.clip(im, 0, 255) / 255.0) ** CFG[key].get('gamma', 1.0), 0, 255)   # wall level matched to N5-02
        NEWP[key] = s5_grade(im).astype(np.float32)
    return NEWP[key]
def render_l(im, x, y, w, U=2.0, dx_out=0.0, dy_out=0.0, ss=2):
    """crop (x, y, w) scene px (h = w*16/9) -> 1080x1920, whole image offset (dx_out, dy_out) in output px, one Lanczos resample"""
    k = U * w / 1080 / ss
    ox = U * (x - dx_out * w / 1080) + 0.5 * k - 0.5
    oy = U * (y - dy_out * w / 1080) + 0.5 * k - 0.5
    M = np.float32([[k, 0, ox], [0, k, oy]])
    o = cv2.warpAffine(im, M, (1080 * ss, 1920 * ss), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    return cv2.resize(o, (1080, 1920), interpolation=cv2.INTER_AREA)
def zoom_crop(key, s):
    """crop for push factor s about the shot's anchor (scene px), base width W0"""
    c = CFG[key]; w = c['w0'] / s; ax, ay = c['anchor']; fx, fy = c['anchor_out']
    return ax - fx * w / 1080, ay - fy * w / 1080, w
# ---------------------------------------------------------------- the three new shots (frames inclusive; each also renders on the next shot's 2 blend frames)
W2 = (2627, 2649); W3 = (2648, 2669); W4 = (2668, 2685)
def w2(t):
    # 24 px high -> contact on 2631 (falls, fastest at contact), 3 px overshoot settle 2631..2634, then the push from 2634
    # walk4: overshoot 3 px on the frame after contact, eased back over 3 frames (was a 3 frame sine: 2632 == 2633, a dead frame)
    if t <= tf(2631): dy = keyed([(tf(2627), -24.0), (tf(2631), 0.0)], t, sin_)
    else:
        u = min((t - tf(2631)) / (4 * f), 1.0); dy = 3.0 * (u / 0.25 if u < 0.25 else 1 - sio((u - 0.25) / 0.75))
    # walk4: push from the cut, linear to the next cut (was 2634..2649 eased in and out: a stop before the cut)
    s = 1.0 + 0.04 * min(max((t - tf(2627)) / (tf(2649) - tf(2627)), 0.0), 1.0)
    return 'W2', zoom_crop('A', s), 0.0, dy
def w3(t):
    u = min(max((t - tf(2648)) / (tf(2669) - tf(2648)), 0.0), 1.0); dx = 18.0 * (0.5 * u + 0.5 * sin_(u))   # walk4: eased in, still moving at the cut (was sio: stopped)
    dy = settle(t, c3, 6.0, 0.15)
    return 'W3', zoom_crop('B', 1.0), dx, dy
def w4(t):
    s = 1.0 + 0.035 * min(max((t - tf(2668)) / (tf(2686) - tf(2668)), 0.0), 1.0)   # walk4: linear, still pushing into the hard cut at 2686 (was sio: stopped)
    dy = settle(t, c4, 6.0, -0.6)        # rise after the step: ends a few px above rest before the cut
    return 'W4', zoom_crop('C', s), 0.0, dy
KEY = {'W2': 'A', 'W3': 'B', 'W4': 'C'}
def rnew(spec):
    nm, (x, y, w), dx, dy = spec
    return render_l(newplate(KEY[nm]), x, y, w, dx_out=dx, dy_out=dy), dict(shot=nm, crop=[round(x, 2), round(y, 2), round(w, 2)], dx=round(dx, 2), dy=round(dy, 2))
# ---------------------------------------------------------------- N5-03 and N5-08: the cameras measured from FINAL5 (fix-walk/paths.json)
PATHS = json.load(open(os.path.join(HERE, 'paths.json')))
N503 = {r[0]: r[1:4] for r in PATHS['N5-03']}
def n503_base(n):
    if n <= 2716: x, y, w = N503[n]; x += (w - 850) / 2; return x, 12.0, 850.0
    a, b = (N503[2716][0] + (N503[2716][2] - 850) / 2, 12.0, 850.0), tuple(N503[2736])
    u = sio((n - 2716) / (2736 - 2716)); return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
def alpha03(n): return sio((n - 2704.55) / 8.0)
def dy03(t):
    # 8 px settle on 89.622 (frame 2689), back up, half settle (4 px) on 90.267 as the shoe clears, back to rest: the door hold
    return settle(t, c5, 8.0, 0.0) + settle(t, c6, 4.0, 0.0)
N508 = PATHS['N5-08']; L08 = np.polyfit([r[0] for r in N508 if r[0] <= 2912], [[r[1], r[2], r[3]] for r in N508 if r[0] <= 2912], 1)
def n508_old(n): return tuple(L08[0] * n + L08[1])
A08 = (671.0, 700.0); x0, y0, w0 = n508_old(2884); O08 = ((A08[0] - x0) / w0 * 1080, (A08[1] - y0) / w0 * 1080)
def n508(n):
    t = tf(n); u = sio((t - tf(2884)) / (tf(2921) - tf(2884))) * 0.6 + 0.4 * (t - tf(2884)) / (tf(2921) - tf(2884))   # one continuous push
    w = w0 * (760.0 / w0) ** max(u, 0.0); return A08[0] - O08[0] * w / 1080, A08[1] - O08[1] * w / 1080, w
def dy08(t): return settle(t, c8, 8.0, 0.0)      # walk3: one step after the camcorder (96.173, 8 px); no settle on 96.817 (its sound is removed)
def frame(n, old):
    """old: FINAL5 frames {n: bgr} for the blends out of N5-01"""
    t = tf(n)
    if 2627 <= n <= 2628:                                  # N5-01 -> W2, 2 frame blend
        a = (n - 2626) / 3; im, lg = rnew(w2(t)); im = G(im)
        return a * im + (1 - a) * old[n].astype(np.float64), dict(lg, blend=f'N5-01 {1 - a:.2f}')
    if 2629 <= n <= 2647: im, lg = rnew(w2(t)); return G(im), lg
    if 2648 <= n <= 2649:
        a = (n - 2647) / 3; i3, l3 = rnew(w3(t)); i2, _ = rnew(w2(t))
        return G(a * i3 + (1 - a) * i2), dict(l3, blend=f'W2 {1 - a:.2f}')
    if 2650 <= n <= 2667: im, lg = rnew(w3(t)); return G(im), lg
    if 2668 <= n <= 2669:
        a = (n - 2667) / 3; i4, l4 = rnew(w4(t)); i3, _ = rnew(w3(t))
        return G(a * i4 + (1 - a) * i3), dict(l4, blend=f'W3 {1 - a:.2f}')
    if 2670 <= n <= 2685: im, lg = rnew(w4(t)); return G(im), lg
    if 2686 <= n <= 2736:
        x, y, w = n503_base(n); a = alpha03(n); dy = dy03(t)
        acc = render('N5-03b', x, y, w, dy_out=dy) * (1 - a)
        if a > 0: acc = acc + render('N5-03a', x, y, w, dy_out=dy) * a
        return G(acc), dict(shot='W5 N5-03', crop=[round(x, 2), round(y, 2), round(w, 2)], dx=0.0, dy=round(dy, 2), a03=round(a, 3))
    if n == 2883:
        return G(render('N5-08', *n508_old(n), dy_out=dy08(t))), dict(shot='N5-08', crop=[round(v, 2) for v in n508_old(n)], dx=0.0, dy=round(dy08(t), 2))
    if 2884 <= n <= 2921:
        x, y, w = n508(n); dy = dy08(t)
        return G(render('N5-08', x, y, w, dy_out=dy)), dict(shot='N5-08', crop=[round(x, 2), round(y, 2), round(w, 2)], dx=0.0, dy=round(dy, 2))
def dip_gain():
    fr = read_frames(2900, 22); g = {}
    for i, F in enumerate(fr):
        n = 2900 + i
        if n > 2921: break
        R = G(render('N5-08', *n508_old(n))); g[n] = float(np.clip((F.astype(np.float64) * R).sum() / (R * R).sum(), 0, 1.2))
    base = np.mean([g[n] for n in range(2900, 2906)])
    return {n: (g[n] / base if n >= 2907 else 1.0) for n in g}
RANGES = [(2627, 2736), (2883, 2921)]
def b_frames(new):
    """seamless way into stretch B (as fix-walk): FINAL5's exact pixels carried over, only the settle/push difference added"""
    old = read_frames(2875, 22); F7 = old[0].astype(np.float64)
    for i in range(1, 22):
        n = 2875 + i
        if n < 2883: continue
        Go = G(render('N5-08', *n508_old(n))); Fo = old[i].astype(np.float64)
        if n == 2883:
            d = (Go - F7).ravel(); al = float(np.clip(d @ (Fo - F7).ravel() / (d @ d), 0, 1))
            new[n] = np.clip(np.round(Fo + al * (new[n].astype(np.float64) - Go)), 0, 255).astype(np.uint8)
        else:
            be = 1 - sio((n - 2884) / 12)
            new[n] = np.clip(np.round(new[n].astype(np.float64) + be * (Fo - Go)), 0, 255).astype(np.uint8)
def main(preview_only=False):
    DIP = dip_gain(); old = dict(zip((2627, 2628), read_frames(2627, 2)))
    new, log = {}, {}
    for a, b in RANGES:
        for n in range(a, b + 1):
            im, lg = frame(n, old); im = im * DIP.get(n, 1.0)
            new[n] = np.clip(np.round(im), 0, 255).astype(np.uint8); lg.update(t=round(tf(n), 4), dip=round(DIP.get(n, 1.0), 3)); log[n] = lg
        print('rendered', a, b, flush=True)
    b_frames(new)
    json.dump(dict(footfalls=dict(c2=c2, c3=c3, c4=c4, c5=c5, c6=c6, c8=c8, c9=c9), frames=log), open(os.path.join(HERE2, 'walk4-frames.json'), 'w'), indent=0)
    os.makedirs(os.path.join(HERE2, 'frames4'), exist_ok=True)
    for n in range(2620, 2740):
        if n in new: cv2.imwrite(os.path.join(HERE2, 'frames4', f'{n}.png'), new[n])
    if preview_only: return
    M0, M1 = 2588, 2926; FS = 1080 * 1920 * 3 // 2
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', FINAL5, '-vf', f'select=between(n\\,{M0}\\,{M1})', '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], capture_output=True).stdout
    assert len(raw) == FS * (M1 - M0 + 1)
    ns = sorted(new); cv = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-vf', ENC, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'],
                                         input=b''.join(new[n].tobytes() for n in ns), capture_output=True, check=True).stdout
    yuv_new = {n: cv[i * FS:(i + 1) * FS] for i, n in enumerate(ns)}
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', '1080x1920', '-r', '30', '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', os.path.join(HERE2, 'mid4.mp4')], stdin=subprocess.PIPE)
    for i in range(M1 - M0 + 1): p.stdin.write(yuv_new.get(M0 + i, raw[i * FS:(i + 1) * FS]))
    p.stdin.close(); p.wait()
    print('done')
if __name__ == '__main__': main('--preview' in sys.argv)
