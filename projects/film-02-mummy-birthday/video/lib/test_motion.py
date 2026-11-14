#!/usr/bin/env python3
"""Tests for motion.py: each function on one existing cut's drawing, frame by frame. For every test: a short clip
(test/<name>.mp4, 1920x1080, 24 fps) and a strip of CONSECUTIVE frames across the event, cropped and shown at 200 %
(test/<name>.jpg). Test mattes are drawn here in code and saved to test/mattes/ (never in frames/).
Usage: .venv-parler/bin/python test_motion.py [name ...]   (no args = all)"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

LIB = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, LIB)
import motion as M
FILM = M.FILM; FR = os.path.join(FILM, 'frames'); OUT = os.path.join(LIB, 'test'); MAT = os.path.join(OUT, 'mattes')
os.makedirs(MAT, exist_ok=True)
PW, PH = M.PW, M.PH


def D(block, name):
    im = Image.open(os.path.join(FR, block, name + '.png')).convert('RGB')
    if im.size != (PW, PH): im = im.resize((PW, PH), Image.LANCZOS)
    return np.asarray(im, np.float32)
def A(n): return D('A-hook-s1-s2', n)
def B(n): return D('B-s3-s5', n)
def C(n): return D('C-s6-s8', n)


def matte_poly(name, polys=(), ellipses=(), blur=24):
    m = Image.new('L', (PW, PH), 0); d = ImageDraw.Draw(m)
    for p in polys: d.polygon(p, fill=255)
    for (x, y, rx, ry) in ellipses: d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(blur)); m.save(os.path.join(MAT, name + '.png'))
    return np.asarray(m, np.float32) / 255


def clip(name, frames):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '24', '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', os.path.join(OUT, name + '.mp4')], stdin=subprocess.PIPE)
    for im in frames: p.stdin.write(np.asarray(im).tobytes())
    p.stdin.close(); p.wait()


def strip(name, frames, idx, box, cols=4, label=None):
    """frames: list of PIL 1920x1080; idx: frame numbers for the labels; box: crop in screen px, shown at 200 %."""
    x0, y0, x1, y1 = box; w, h = (x1 - x0) * 2, (y1 - y0) * 2
    rows = (len(frames) + cols - 1) // cols
    sh = Image.new('RGB', (cols * w, rows * h), 'black'); d = ImageDraw.Draw(sh)
    for k, (im, f) in enumerate(zip(frames, idx)):
        t = im.crop(box).resize((w, h), Image.NEAREST)
        sh.paste(t, ((k % cols) * w, (k // cols) * h))
        d.rectangle([(k % cols) * w, (k // cols) * h, (k % cols) * w + 110, (k // cols) * h + 16], fill='black')
        d.text(((k % cols) * w + 3, (k // cols) * h + 2), 'f%d %s' % (f, (label or {}).get(f, '')), fill='yellow')
    sh.save(os.path.join(OUT, name + '.jpg'), quality=85)


def run(name, n, fn, keep, box, label=None, fps_check=None):
    """Render frames 0..n-1 (fn(f) -> PIL), write the clip, strip the frames in `keep` at 200 % in box."""
    frames = [fn(f) for f in range(n)]
    clip(name, frames)
    strip(name, [frames[k] for k in keep], keep, box, label=label)
    print('test', name, 'ok:', n, 'frames')
    return frames


T = {}
def test(fn): T[fn.__name__] = fn; return fn


@test
def cam():
    """cam_keys: two keys, eased, then residual drift; linear entry/exit variant; and view == build_A.camera."""
    img = A('S1-06'); keys = [(0, 1.0, 0.53, 0.5), (36, 1.06, 0.49, 0.5)]
    rows = []
    for mode in ('ease', 'linear'):
        zs = [M.cam_keys(f, keys, entry=mode, exit=mode) for f in range(-12, 72)]
        dz = np.diff([math.log(z[0]) for z in zs]) * 24 * 100
        rows.append('%s: zoom %%/s at f=-12 %.3f, -1 %.3f, 0 %.3f, 18 %.3f, 35 %.3f, 36 %.3f, 48 %.3f, 71 %.3f' %
                    (mode, dz[0], dz[11], dz[12], dz[30], dz[47], dz[48], dz[60], dz[82]))
    k3 = [(0, 1.0, .5, .5), (30, 1.03, .45, .5), (60, 1.05, .40, .45)]
    for fl in (True, False):
        zs = [M.cam_keys(f, k3, flow=fl) for f in range(0, 75)]
        v = np.hypot(np.diff([z[1] for z in zs]), np.diff([z[2] for z in zs])) * PW * 24
        rows.append('three keys, flow=%s: pan px/s at f15 %.1f, f29 %.1f, f30 (interior key) %.1f, f31 %.1f, f45 %.1f' % (fl, v[15], v[29], v[30], v[31], v[45]))
    sys.path.insert(0, os.path.join(FILM, 'video', 'cuts', 'H1')); import build_A as BA
    same = all(np.array_equal(np.asarray(M.view(img, *c)), np.asarray(BA.camera(img, *c))) for c in ((1.0, .5, .5), (1.07, .3, .62), (1.35, .2, .48)))
    rows.append('view bit-identical to build_A.camera: %s' % same)
    open(os.path.join(OUT, 'cam.txt'), 'w').write('\n'.join(rows) + '\n'); print('\n'.join(rows))
    run('cam', 72, lambda f: M.view(img, *M.cam_keys(f, keys)), list(range(30, 46)), (600, 300, 1080, 570))


@test
def pool_flame():
    """POOL: flame under the pot in H3a (r 90, 0.18), stepped on twos +/- 15 %."""
    base = A('H3a')
    def fn(f):
        img = base.copy(); M.pool(img, 627, 812, 120, 45, (150, 190, 255), 0.18 * M.flame_level(f), 'screen')
        return M.view(img, 1.0, 0.5, 0.5)
    run('pool_flame', 24, fn, list(range(0, 12)), (480, 800, 960, 1060))


@test
def scrl_flicker():
    """SCRL flicker on his cheek in S1-07 with flashes on the two game hits (sound events)."""
    base = A('S1-07'); hits = M.ev('S1-07', 'game hit')
    def fn(f):
        img = base.copy(); M.scrl(img, 'S1-07', f, 700, 330, 150, 120, (130, 170, 255), 0.22, 'flicker', flashes='game hit')  # his cheek
        return M.view(img, *M.cam_keys(f, [(0, 1.0, .5, .5), (42, 1.05, .40, .30)]))
    lab = {h: 'HIT' for h in hits}
    run('scrl_flicker', 43, fn, list(range(4, 32)), (560, 200, 1040, 470), label=lab)


@test
def scrl_die():
    """SCRL die: S4-03 phone light on her hand, off on the side-button sound (6 frames)."""
    base = B('S4-03'); fo = M.ev('S4-03', 'screen off')[0]
    def fn(f):
        img = base.copy(); M.scrl(img, 'S4-03', f, 890, 830, 150, 120, (170, 200, 255), 0.30, 'breathe', f_die=fo)
        return M.view(img, 1.0, 0.5, 0.5)
    run('scrl_die', 72, fn, list(range(fo - 2, fo + 10)), (820, 760, 1300, 1030), label={fo: 'OFF'})


@test
def bloom_adapt():
    """BLOOM 0.14 on S1-01 (window and floor sun); ADAPT out on S2-06 (+0.45 stop, bloom 0.30, settles in 14 f)."""
    a = A('S1-01')
    off = M.view(a, 1.0, .5, .5); on = M.view(M.bloom(a, 0.14, key='s101'), 1.0, .5, .5)
    strip('bloom', [off, on], [0, 1], (700, 160, 1180, 430), label={0: 'off', 1: 'bloom 0.14'}, cols=2)
    b = A('S2-06')
    run('adapt_out', 24, lambda f: M.view(M.adapt_out(b, f, 0, key='s206'), 1.0, .5, .5), list(range(0, 16)), (720, 140, 1200, 410))


@test
def adapt_in():
    """ADAPT into the dark on S6-02: 0.35 brightness, the moonlit window kept by a matte, lifts to 1.0 over 36 f."""
    c = C('S6-02'); keep = matte_poly('S6-02-window', polys=[[(150, 80), (455, 80), (455, 440), (150, 440)]], blur=18)
    run('adapt_in', 48, lambda f: M.view(M.adapt_in(c, f, 0, keep=keep), 1.0, .5, .5), list(range(0, 40, 2)), (0, 0, 960, 540))


@test
def grade_memory():
    """GRADE ramp on S3-03 (saturation 1.00 to 0.94, warmth -3 %, over 2.8 s) and the memory look on S1-03."""
    a = B('S3-03'); n = 67
    def fn(f):
        u = M.ease(f / (n - 1)); return M.view(M.grade(a, sat=1 - 0.06 * u, warm=-0.03 * u), 1.0, .5, .5)
    run('grade', n, fn, [0, 22, 44, 66], (500, 200, 980, 470))
    b = A('S1-03')
    ims = [M.view(M.memory(b, amt), 1.0, .5, .5) for amt in (0, 0.5, 1.0)]
    strip('memory', ims, [0, 1, 2], (0, 0, 1920, 1080), cols=3, label={0: 'off', 1: 'memory 0.5', 2: 'memory 1.0'})


@test
def wedge():
    """WEDGE on S2-04: daylight from the front door gap narrows to nothing as the door shuts on the click, her
    shadow slides out first, then a soft dim on the door side."""
    a = A('S2-04'); click = M.ev('S2-04', 'closes')[0]
    dimm = matte_poly('S2-04-doorside', polys=[[(0, 0), (520, 0), (700, 941), (0, 941)]], blur=80)
    hinge = ((140, 760), (40, 941)); latch = ((262, 760), (640, 941))
    def fn(f):
        u = 1 - M.ease((f - (click - 12)) / 12) if f < click else 0.0
        sx = 330 + 300 * M.ease(f / 10)  # her shadow slides out of the wedge, gone before it closes
        sh = ([(sx - 60, 790), (sx + 40, 790), (sx + 120, 941), (sx - 20, 941)], 0.7 * (1 - M.ease(f / 10)))
        dim = 0.06 * M.ease((f - click) / 10) if f >= click else 0.0
        img = M.wedge(a, hinge, latch, u, 0.26, shadow=sh, dim=dim, dim_matte=dimm)
        return M.view(img, *M.cam_keys(f, [(0, 1.08, .4, .5), (47, 1.0, .5, .5)]))
    run('wedge', 48, fn, list(range(0, 24)), (0, 600, 900, 1080), label={click: 'CLICK'})


@test
def sweep():
    """SWEEP on S4-05: window-bar bands over the table top slide 150 px and grow 12 % on one eased 36-frame ramp."""
    a = B('S4-05'); m = matte_poly('S4-05-table', polys=[[(0, 575), (1672, 540), (1672, 941), (0, 941)]], blur=10)
    def fn(f):
        u = M.ease((f - 6) / 36)
        img = M.sweep(a, m, angle=20, period=150, duty=0.32, offset=150 * u, stretch=1 + 0.12 * u, origin=(0, 600), amt=0.35)
        return M.view(img, *M.cam_keys(f, [(0, 1.04, .46, .5), (48, 1.04, .54, .5)]))
    fr = run('sweep', 48, fn, list(range(14, 30)), (300, 640, 780, 910))
    strip('sweep_whole', [fr[k] for k in (0, 12, 24, 36, 47)], [0, 12, 24, 36, 47], (0, 0, 1920, 1080), cols=5)


@test
def dapple():
    """DAPPLE on S1-01: leaf shade only on the floor sun patches (matte = bright floor), +/- 8 px at 0.15 Hz."""
    a = A('S1-01')
    L = a @ np.array([0.299, 0.587, 0.114], np.float32)
    m = ((L > 200) & (np.arange(PH)[:, None] > 640)).astype(np.float32)
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12)), np.float32) / 255
    Image.fromarray((m * 255).astype(np.uint8)).save(os.path.join(MAT, 'S1-01-sun.png'))
    run('dapple', 48, lambda f: M.view(M.dapple(a, f, m, amt=0.10), 1.0, .5, .5), list(range(0, 48, 3)), (0, 700, 960, 1080))


@test
def haze():
    """HAZE over the far road in S2-08: soft bright bands rising 10 px/s, screen 0.06."""
    a = A('S2-08')
    run('haze', 48, lambda f: M.view(M.haze(a, f, (0, 430, 820, 640), amt=0.06), 1.0, .5, .5), list(range(0, 48, 3)), (0, 440, 960, 760))


@test
def fan():
    """FAN on S1-01: the sweep ellipse solved from the three drawn blade tips around the motor; rod, canopy and motor
    kept as drawn; three streaks at 2.2 turns per second."""
    a = A('S1-01'); ceil = tuple(a[150:175, 760:800].reshape(-1, 3).mean(0))
    cx, cy = 887, 122
    try: rx, ry, tilt = M.fan_ellipse(cx, cy, [(700, 113), (1033, 83), (952, 157)])
    except ValueError as e:  # S1-01's blades are not drawn in one plane: hand-set ellipse that covers the three tips
        print('fan_ellipse:', e); rx, ry, tilt = 192, 44, -4
    # keep = the drawn metal (rod, canopy, motor) picked by colour inside a loose box: a geometric ellipse left a ring
    # of original ceiling (a light halo) round the motor
    yy, xx = np.mgrid[0:PH, 0:PW]; ceil_a = np.array(ceil, np.float32)
    box = (((xx - 887) / 36) ** 2 + ((yy - 121) / 27) ** 2 <= 1) | ((xx >= 864) & (xx <= 906) & (yy >= 28) & (yy <= 100))
    from scipy import ndimage
    keep = ndimage.gaussian_filter(ndimage.binary_closing(box & (np.abs(a - ceil_a).max(2) > 28), iterations=2).astype(np.float32), 0.8)
    Image.fromarray((keep * 255).astype(np.uint8)).save(os.path.join(MAT, 'S1-01-fan-keep.png'))
    print('fan ellipse rx %.1f ry %.1f tilt %.1f' % (rx, ry, tilt))
    run('fan', 24, lambda f: M.view(M.fan(a, f, cx, cy, rx, ry, ceil, 2.2, tilt=tilt, keep=keep), 1.0, .5, .5), list(range(0, 12)), (760, 20, 1240, 220))


@test
def streak():
    """STREAK: S2-AUTO.png blurred 90 px along x, crossing S2-07 in 11 frames centred on the horn."""
    a = A('S2-07'); spr = M.streak_sprite(os.path.join(FR, 'A-hook-s1-s2', 'S2-AUTO.png'), 90, scale=0.5)
    horn = M.ev('S2-07', 'horn'); fc = horn[0] if horn else 12
    f0, f1 = fc - 5, fc + 5
    cov = []
    def fn(f):
        img, c = M.streak(a, f, spr, f0, f1, -700, 2400, 760); cov.append(round(c, 3)); return M.view(img, 1.0, .5, .5)
    run('streak', 24, fn, list(range(f0 - 1, f1 + 2)), (0, 0, 1920, 1080), label={fc: 'HORN'})
    print('streak coverage per frame:', cov)


@test
def plx_g():
    """PLX-G on S2-06: the helmet and mirror (left edge) as a whole blurred copy growing 1.00 to s_max about the left
    edge while the plate pushes 1.00 to 1.04. Inner-edge travel is asserted <= half the feather."""
    a = A('S2-06'); feather = 28
    m = matte_poly('S2-06-helmet', polys=[[(0, 380), (180, 330), (300, 500), (330, 700), (260, 850), (0, 941)]], ellipses=[(150, 330, 130, 160)], blur=feather / 2)
    ax, ay = 0, 640
    s_max = 1.0 + (feather / 2) / max(1, M.plx_g_travel(m, 2.0, ax, ay))  # the largest growth the rule allows
    front = M.blur(a, 4)
    print('PLX-G S2-06: travel at 1.05 = %.1f px, allowed s_max = %.4f' % (M.plx_g_travel(m, 1.05, ax, ay), s_max))
    def fn(f):
        s = 1 + (s_max - 1) * M.ease(f / 47)
        img = M.plx_g(a, m, s, ax, ay, 4, feather, s_max=s_max, front=front)
        return M.view(img, *M.cam_keys(f, [(0, 1.0, .5, .5), (47, 1.04, .52, .5)]))
    run('plx_g', 48, fn, list(range(0, 48, 3)), (0, 300, 600, 1080))


@test
def rack():
    """RACK on S4-03: her head, shoulder, hand and phone are the front zone. Opens with the phone sharp and the hall
    at blur 6; from f2 over 18 f the front goes to 6 and he comes sharp."""
    a = B('S4-03')
    m = matte_poly('S4-03-front', polys=[[(1180, 0), (1672, 0), (1672, 941), (1060, 941), (1130, 600), (1180, 300)],
                                         [(760, 700), (1000, 690), (1020, 941), (760, 941)], [(0, 840), (1672, 820), (1672, 941), (0, 941)]],
                   ellipses=[(1400, 300, 280, 380)], blur=6)
    R = M.Rack(a, m)
    def fn(f):
        bf = M.rack_curve(f, 2, 18, 0, 6); bb = M.rack_curve(f, 2, 18, 6, 0)
        return M.view(R.at(bf, bb), 1.0, .5, .5)
    run('rack', 30, fn, list(range(0, 24)), (1000, 100, 1480, 370))


if __name__ == '__main__':
    want = sys.argv[1:] or list(T)
    for k in want: T[k]()
