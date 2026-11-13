"""build4 (round 4, A fixes of round 3: verge removed, feet walk on the lane in view; drawings from r4/dz-<n>.png (r4/fix4.py, then r4/rim4.py: one rear tyre)
(far arm whole in every drawing, look head at the walking head size, see r4/fix4.py); the union mask is widened by
fix4.ARM so each drawing shows its own whole far arm and hand). Round 3 header follows.
build3 (round 3, recommendation A of director/wave2/WALK-RESEARCH.md): camera-follow side-on walk IN PLACE.
The man (drawing scale S constant) stays at one screen place; the camera pans left across a widened plate on ONES
(constant speed, then eases out); a foreground verge layer (faster, parallax) covers his feet to the ankle; the 8
whole-figure cycle drawings are pasted on the base through ONE fixed union mask (r3mask: polygon) and held on even
3 f holds (4 f on the slowing step); he stops on contact drawing 1 and the look drawing (one whole drawing) swaps in.
Wheels turn on ones from the pan distance. MODE C (--mode C): the base drawing only, a smooth bob on ones.
Use: prod/lib/py prod/cuts/S1-34/r4/build4.py [--render]  (mode A only)"""
import sys, json, math, os, numpy as np, cv2
from PIL import Image, ImageDraw
import scipy.ndimage as ndi
sys.path.insert(0, 'prod/lib'); import s1lib as L
C = 'prod/cuts/S1-34/'; R = C + 'r3/'; T_ = '/tmp/s1lib/s34r3/'
MODE = sys.argv[sys.argv.index('--mode') + 1] if '--mode' in sys.argv else 'A'
R4 = C + 'r4/'; A = C + 'assets-r4/'
sys.path.insert(0, R4); from fix4 import ARM
FRAMES, S = 72, 0.55                       # drawing (D px) -> master px, constant
TY = 400 - S * 267                         # far field line (master y 400) at his chest (D y 267)
XW = 1003 - S * 770                        # his torso (D x 770) at 0.6 of the window (0.4 from the right edge)
V0, F_EASE0, F_EASE1 = 13.4, 36, 54       # master px per frame: stride 292 D px per 12 f step = 0.55*292/12; eases to 0 f36..f54 (he stops)
CREEP = 1.025                               # then the camera creeps in (f54..f72) while he looks: the frame never freezes
EXT = 836                                  # master px added to the right of the master by ext-raw.png
WM = 1672 + EXT                            # wide plate width, master px
# cycle: (frame, drawing). 3 f holds for 3 steps, then 4 f holds on the slowing step, stop on contact 1 at f52, look at f58
SCHED = [(3 * i, (i % 8) + 1) for i in range(12)] + [(36 + 4 * i, 5 + i) for i in range(4)] + [(52, 1), (58, 'look')]
POLY = [(600, 0), (790, 0), (805, 150), (850, 165), (915, 300), (922, 420), (930, 520), (950, 600), (975, 700), (1005, 800),
        (1035, 860), (1035, 941), (525, 941), (530, 820), (600, 720), (660, 640), (700, 560), (700, 462), (640, 466), (588, 456),
        (584, 392), (612, 352), (604, 240), (598, 150)]
WHEELS = [dict(c=(452, 735), a=95, b=165, ph=0), dict(c=(990, 706), a=93, b=157, ph=40)]
WSRC = dict(c=(623.5, 633.5), r=514); RWHEEL = 185.0
BOXD = (300, 0, 1140, 941)
STEP = [(0, 684), (252, 708), (261, 722), (262, 941), (0, 941)]   # master px: the verandah step's outline (top face edge, near corner)
VERGE = dict(k=0.9, solid=815, top=728) if MODE == 'A' else dict(k=2.0, solid=815, top=652)   # verge-raw.png: solid grass from file y 815 goes to master y 728 (his ankle; A) or 652 (his dhoti hem; C hides the legs)

def pan():
    """p[f] = master px the camera has moved LEFT by frame f (0 at f0)."""
    p = [0.0]
    for f in range(1, FRAMES + 1):
        u = min(max((f - 0.5 - F_EASE0) / (F_EASE1 - F_EASE0), 0), 1); p.append(p[-1] + V0 * (1 - u * u * (3 - 2 * u)))
    return p

def wide_plate():
    """master + the ext painting registered on its left half, cross-faded over x 1500..1672; ESRGAN x2 -> plate px."""
    out = T_ + 'plate-wide.png'
    if os.path.exists(out): return out
    M = L.load('prod/masters/ARRIVE.png', (1672, 941)); X = L.load(R + 'ext-raw.png', (1672, 941))
    B = np.zeros_like(M); B[:, :836] = M[:, 836:]
    Xr, info = L.register(X, B, [[800, 0, 1672, 941]], scales=np.arange(0.97, 1.0301, 0.0025)); print('ext reg', {k: v for k, v in info.items() if k != 'M'})
    Xt = L.tone(Xr, B, [[800, 0, 1672, 941]])
    Wd = np.zeros((941, WM, 3), np.float32); Wd[:, :1672] = M
    Wd[:, 1672:] = Xt[:, 836:]
    xs = np.arange(1500, 1672); u = ((xs - 1500) / 172.0)[None, :, None]; u = u * u * (3 - 2 * u)
    Wd[:, 1500:1672] = M[:, 1500:1672] * (1 - u) + Xt[:, 664:836] * u
    L.save(Wd, T_ + 'master-wide.png'); L.up2(T_ + 'master-wide.png', out); return out

def rgba(p, size=(1670, 941)):
    a = np.asarray(Image.open(p).convert('RGBA').resize(size, Image.LANCZOS), np.float32); return a[..., :3], a[..., 3] / 255

def union_mask():
    im = Image.new('L', (1670, 941), 0); ImageDraw.Draw(im).polygon(POLY, fill=255)
    ImageDraw.Draw(im).polygon(ARM, fill=255)
    m = np.asarray(im, np.float32) / 255; return np.clip(ndi.gaussian_filter(m, 2.5), 0, 1)

def save2x(r, a, p):
    x0, y0, x1, y1 = BOXD; im = Image.fromarray(np.dstack([np.clip(r[y0:y1, x0:x1], 0, 255), np.clip(a[y0:y1, x0:x1], 0, 1) * 255]).astype(np.uint8), 'RGBA')
    im.resize((im.width * 2, im.height * 2), Image.LANCZOS).save(p)

def assets(p):
    os.makedirs(A, exist_ok=True)
    pl = wide_plate(); Image.open(pl).convert('RGB').save(A + 'plate.png')
    r1, a1 = rgba(R4 + 'dz-1.png'); M = union_mask(); np.save(T_ + 'umask-poly4.npy', M)   # r4: base = rear tyre mended (rim4)
    names = sorted({str(d) for _, d in SCHED}) if MODE == 'A' else ['1', 'look']
    for n in names:
        r, a = rgba(R4 + 'dz-%s.png' % n)            # r4/rim4: one rear tyre, each drawing's legs over it (1 = the base with its tyre mended)
        R2 = r1 * (1 - M[..., None]) + r * M[..., None]; A2 = a1 * (1 - M) + a * M
        save2x(R2, np.where(A2 < 0.04, 0, A2), A + 'mk-%s.png' % n)
    # spokes: the WHOLE wheel layer turned by the rolled distance (pan / S / wheel radius), then squashed to the oval; one state per frame
    w = np.asarray(Image.open(C + 'wheel-raw.png').convert('RGBA'), np.float32); cx, cy = WSRC['c']; rr = WSRC['r']
    wi = Image.fromarray(w.astype(np.uint8), 'RGBA'); dw = ImageDraw.Draw(wi)
    for deg in (20, 165): dw.line([(cx + 40 * math.cos(math.radians(deg)), cy + 40 * math.sin(math.radians(deg))), (cx + (rr - 4) * math.cos(math.radians(deg)), cy + (rr - 4) * math.sin(math.radians(deg)))], fill=(70, 66, 66, 255), width=9)
    vx, vy = cx + (rr - 30) * math.cos(math.radians(250)), cy + (rr - 30) * math.sin(math.radians(250)); dw.ellipse([vx - 17, vy - 17, vx + 17, vy + 17], fill=(52, 46, 44, 255))
    w = np.asarray(wi, np.float32); yy, xx = np.ogrid[:w.shape[0], :w.shape[1]]; disc = ((xx - cx) ** 2 + (yy - cy) ** 2 <= rr * rr)
    x0, y0, x1, y1 = BOXD; last = None
    for f in range(FRAMES):
        ang = -math.degrees(p[f] / S / RWHEEL)          # rolling to picture left = counter-clockwise on screen
        key = round(ang, 2)
        if key == last: continue
        last = key; can = Image.new('RGBA', ((x1 - x0) * 2, (y1 - y0) * 2), (0, 0, 0, 0))
        for Wl in WHEELS:
            Mr = cv2.getRotationMatrix2D((cx, cy), -(ang + Wl['ph']), 1.0); t = cv2.warpAffine(w, Mr, w.shape[1::-1], flags=cv2.INTER_CUBIC); t[..., 3] *= disc
            t = t[int(cy - rr):int(cy + rr) + 1, int(cx - rr):int(cx + rr) + 1]
            im = Image.fromarray(np.clip(t, 0, 255).astype(np.uint8), 'RGBA').resize((Wl['a'] * 4, Wl['b'] * 4), Image.LANCZOS)
            can.alpha_composite(im, (int((Wl['c'][0] - Wl['a'] - x0) * 2), int((Wl['c'][1] - Wl['b'] - y0) * 2)))
        can.save(A + 'sp-%02d.png' % f)
    # soft contact shadow (multiply) under the wheels and feet, rides with him
    sh = Image.new('L', (x1 - x0, y1 - y0), 0); d = ImageDraw.Draw(sh)
    d.line([(425 - x0, 930 - y0), (1010 - x0, 905 - y0)], fill=255, width=34)
    s = ndi.gaussian_filter(np.asarray(sh, np.float32) / 255, 13) * 0.40
    Image.fromarray(np.repeat(((1 - s) * 255)[..., None], 3, 2).astype(np.uint8)).resize(((x1 - x0) * 2, (y1 - y0) * 2), Image.LANCZOS).save(A + 'shadow.png')
    # verge strip: verge-raw tiled twice with a 260 px cross-fade, scaled k
    v = np.asarray(Image.open(R + 'verge-raw.png').convert('RGBA'), np.float32)[742:941]; h, wv = v.shape[:2]; ov = 260
    st = np.zeros((h, 2 * wv - ov, 4), np.float32); st[:, :wv] = v
    u = np.linspace(0, 1, ov)[None, :, None]; st[:, wv - ov:wv] = v[:, wv - ov:] * (1 - u) + v[:, :ov] * u; st[:, wv:] = v[:, ov:]
    k = VERGE['k'] * 2; Image.fromarray(np.clip(st, 0, 255).astype(np.uint8), 'RGBA').resize((int(st.shape[1] * k), int(h * k)), Image.LANCZOS).save(A + 'verge.png')
    # the verandah step (nearest thing, bottom left of the master) cut from the plate itself, laid OVER the verge: the grass passes behind it
    Pl = Image.open(A + 'plate.png').convert('RGB').crop((0, 1360, 540, 1882)); mk = Image.new('L', (540, 522), 0)
    ImageDraw.Draw(mk).polygon([(x * 2, y * 2 - 1360) for x, y in STEP], fill=255); mk = Image.fromarray(ndi.gaussian_filter(np.asarray(mk, np.float32), 1.2).astype(np.uint8))
    Pl.putalpha(mk); Pl.save(A + 'step.png')
    # mist: one soft world layer over the far lane, thinning, drifting slowly right
    rng = np.random.default_rng(34); mw, mh = WM // 2, 470; yy, xx = np.mgrid[:mh, :mw]; X, Y = xx * 4.0, yy * 2.0
    nz = ndi.gaussian_filter(rng.random((mh, mw)), 28); nz = (nz - nz.min()) / (nz.max() - nz.min())
    env = np.exp(-((Y - 560) / 110.0) ** 2) * (0.5 + 0.5 * nz)
    Image.fromarray(np.dstack([np.full((mh, mw), 224), np.full((mh, mw), 216), np.full((mh, mw), 228), np.clip(env, 0, 1) * 120]).astype(np.uint8), 'RGBA').save(A + 'mist.png')

def spec(p):
    x0, y0, x1, y1 = BOXD; box = [x0 * 2, y0 * 2, (x1 - x0) * 2, (y1 - y0) * 2]
    camL = [p[-1] + 22 - p[f] for f in range(FRAMES + 1)]            # window left edge, master px: ends at the master's left edge (+ safe margin)
    win = 1672.0
    def zc(f):
        u = min(max((f - F_EASE1 + 8) / float(FRAMES - F_EASE1 + 8), 0), 1); return 1 + (CREEP - 1) * u * u * (3 - 2 * u)
    cam = [{"f": f, "z": zc(f), "cx": (camL[f] + win / 2) / WM, "cy": 0.5 - 0.012 * (zc(f) - 1) / (CREEP - 1), "ease": "lin"} for f in range(FRAMES + 1)]
    tx = lambda f: 2 * (camL[f] + XW)
    fig_slide = [[f, tx(f), 2 * TY] for f in range(FRAMES + 1)]
    tf = dict(box=box, origin=[0, 0], scale=[[0, S]], slide=fig_slide)
    if MODE == 'A':
        sched = [[f, 'd%s' % d] for f, d in SCHED]; st = {'d%s' % d: 'mk-%s.png' % d for _, d in SCHED}
        fig = dict(id="milkman", figure=True, free=True, states=st, sched=sched, **tf)
    else:   # C: the base drawing, a smooth bob on ones: 2 dips per stride (24 f), 1.5% of his height, fading with the stop
        amp = 0.012 * 880 * S
        def bob(f):
            g = min(max((F_EASE1 - 4 - f) / 12.0, 0), 1)
            return amp * g * 0.5 * (1 - math.cos(2 * math.pi * f / 12.0))
        fig = dict(id="milkman", figure=True, free=True, states={'d1': 'mk-1.png', 'dlook': 'mk-look.png'}, sched=[[0, 'd1'], [58, 'dlook']], box=box, origin=[0, 0], scale=[[0, S]],
                   slide=[[f, tx(f), 2 * (TY + bob(f))] for f in range(FRAMES + 1)])
    sp = sorted(int(n[3:5]) for n in os.listdir(A) if n.startswith('sp-'))
    spokes = dict(id="spokes", states={'s%02d' % i: 'sp-%02d.png' % i for i in sp}, sched=[[i, 's%02d' % i] for i in sp], **tf)
    vw = Image.open(A + 'verge.png').size
    vy = 2 * VERGE['top'] - (VERGE['solid'] - 742) * VERGE['k'] * 2
    verge = dict(id="verge", src="verge.png", box=[2 * (camL[0] - 1.25 * p[-1] - 80), vy, vw[0], vw[1]], slide=[[f, 2 * 0.25 * p[f], 0] for f in range(FRAMES + 1)])
    mist = dict(id='mist', src='mist.png', box=[0, 0, WM * 2, 1882], op=[[0, 1.0], [FRAMES, 0.6]], slide=[[0, 0, 0], [FRAMES, 40, 0]])
    Sp = {"cut": "S1-34", "frames": FRAMES, "iw": WM * 2, "ih": 1882, "cam": cam,
          "layers": [{"id": "plate", "src": "plate.png"}, mist, dict(id="shadow", src="shadow.png", blend="multiply", **tf), spokes, fig]}
    out = R4 + 'spec-A4.json'; json.dump(Sp, open(out, 'w'), indent=1); return out

if __name__ == '__main__':
    p = pan(); print('pan total %.0f master px; speed f0 %.1f, f40 %.1f, f52 %.1f px/f' % (p[-1], p[1] - p[0], p[41] - p[40], p[53] - p[52]))
    assets(p); sp = spec(p)
    if '--render' in sys.argv:
        import s1comp
        # round 4: the A fixes are the delivered cut (S1-34.mp4); round 3 A kept as S1-34-A-r3.mp4, C as S1-34-C.mp4
        s1comp.render(s1comp.build(sp, 'video/s1-prod/s1-34-a4', A), 'render/cuts/S1-34.mp4')
