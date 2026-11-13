"""build: S1-34 layers + spec. The figure is ONE cut-out drawing (D px, d1-raw.png) with 8 leg drawings; a similarity
master = T + s * D places it per hold: the planted foot's ground point is pinned to one master pixel, the size comes
from that foot's ground y (horizon y 401 stays on drawing y 267 = his chest). Everything changes only at a drawing
change (no slide while a drawing is held).  Use: prod/lib/py prod/cuts/S1-34/build.py [--render]"""
import sys, json, math, os, numpy as np, cv2
from PIL import Image, ImageDraw
import scipy.ndimage as ndi
T_ = '/tmp/s1lib/s34/'; C = 'prod/cuts/S1-34/'; A = C + 'assets/'
HOR_M, HOR_D = 401.0, 267.0
# planted sole centre x per drawing (measured on chk/feet-grid-*.jpg, D px); y from the ground track so the body never bobs
TRACK = lambda x: 908 - 15 * (x - 653) / 292.0
NEAR = dict(draw=[1, 'N2', 3, 'N4'], x=[653, 727, 802, 884], rear=965)     # near (left) foot planted; rear = that foot's place in the next contact drawing
FAR = dict(draw=[5, 'F2', 'F3a', 'N8'], x=[622, 706, 794, 870], rear=953)   # round 1: quarter-stride drawings from the walk-past sheets (a6, a7)
FR = [[0, 3, 6, 9], [12, 15, 18, 21], [24, 27, 30, 33], [36, 40, 44, 48], [52, 56, 60, 64], [68]]      # even holds, 3 to 5 f
CAN = dict(poly=[(567, 487), (631, 487), (633, 515), (650, 543), (651, 628), (645, 641), (634, 647), (566, 647), (554, 641), (549, 628), (549, 543), (566, 515)], pivot=(600, 437), deg=2.0)
# round 2: even holds inside a step (3 f, then 4 f after he has seen the verandah), steps 12, 12, 12, 16, 16 f + the next contact
STEPS = [(NEAR, 0, 12), (FAR, 12, 12), (NEAR, 24, 12), (FAR, 36, 16), (NEAR, 52, 16), (FAR, 68, 4)]; FRAMES = 72; HEAD_F = 33
P0 = (1398.0, 735.0)                                                # master px: where the first planted foot stands
BOXD = (300, 20, 1140, 1000)                                        # D px window of every figure layer file (padded below for the shadow)
WHEELS = [dict(c=(452, 735), a=95, b=165, ph=0), dict(c=(990, 706), a=93, b=157, ph=40)]   # rim inside ovals in the drawing (+3 px under the rim)
WSRC = dict(c=(623.5, 633.5), r=514); RWHEEL = 185.0               # wheel-raw.png: centre, radius of the spoke disc; wheel radius in D px (vertical half axis)

def schedule():
    """holds: [(frame, drawing, s, Tx, Ty, advance in D px since the previous hold, step index)]"""
    H = []; P = np.array(P0); prev = None
    for k, (S, f0, N) in enumerate(STEPS):
        xs = S['x']; ph = [(x - xs[0]) / (S['rear'] - xs[0]) for x in xs]; b = [0] + [(ph[i - 1] + ph[i]) / 2 for i in range(1, 4)]
        fr = FR[k]
        if prev is not None:                                        # contact: the old planted foot (now the rear foot, on its toes) still on its pin
            g = np.array([prev['rear'], TRACK(prev['rear'])]); s = (P[1] - HOR_M) / (g[1] - HOR_D); T = P - s * g
            P = T + s * np.array([xs[0], TRACK(xs[0])])
        for i in range(len(fr)):
            g = np.array([xs[i], TRACK(xs[i])]); s = (P[1] - HOR_M) / (g[1] - HOR_D); T = P - s * g
            adv = (xs[i] - xs[i - 1]) if i else (0 if prev is None else prev['rear'] - prev['x'][3])
            H.append(dict(f=fr[i], d=S['draw'][i], s=float(s), T=[float(T[0]), float(T[1])], adv=adv, step=k, pin=[float(P[0]), float(P[1])], phase=ph[i]))
        prev = S
    return H

def state(h, head=None):
    return 'd%s%s%s' % (h['d'], 'h' if (h['f'] >= HEAD_F if head is None else head) else '', 'B' if h['step'] % 2 else '')
def nextf(H, h): i = H.index(h); return H[i + 1]['f'] if i + 1 < len(H) else FRAMES
def rgba(p): a = np.asarray(Image.open(p).convert('RGBA'), np.float32); return a[..., :3], a[..., 3] / 255
def window(r, a):
    x0, y0, x1, y1 = BOXD; h, w = a.shape; R = np.zeros((y1 - y0, x1 - x0, 3), np.float32); M = np.zeros((y1 - y0, x1 - x0), np.float32)
    R[:h - y0] = r[y0:, x0:x1]; M[:h - y0] = a[y0:, x0:x1]; return R, M
def save2x(r, a, p):
    im = Image.fromarray(np.dstack([np.clip(r, 0, 255), np.clip(a, 0, 1) * 255]).astype(np.uint8), 'RGBA'); im.resize((im.width * 2, im.height * 2), Image.LANCZOS).save(p)

def assets(H):
    os.makedirs(A, exist_ok=True)
    if not os.path.exists(A + 'plate.png'): import shutil; shutil.copy(T_ + 'plate.png', A + 'plate.png')
    hm = np.load(T_ + 'headmask.npy'); hr, ha = rgba(T_ + 'head2.png')
    cm = Image.new('L', (1670, 941), 0); ImageDraw.Draw(cm).polygon(CAN['poly'], fill=255); cm = ndi.gaussian_filter(np.asarray(cm, np.float32) / 255, 0.7)
    R = cv2.getRotationMatrix2D(CAN['pivot'], CAN['deg'], 1.0)
    def swing(r, a):       # the small can as a WHOLE layer turned about its hanging point; the sliver it leaves is filled from 10 px beside it
        cr = cv2.warpAffine(r, R, (1670, 941), flags=cv2.INTER_CUBIC); ca = cv2.warpAffine(a * cm, R, (1670, 941), flags=cv2.INTER_LINEAR)
        br = np.roll(r, 10, axis=1) * cm[..., None] + r * (1 - cm[..., None]); ba = np.roll(a, 10, axis=1) * cm + a * (1 - cm)
        return br * (1 - ca[..., None]) + cr * ca[..., None], np.maximum(ba * (1 - ca), ca)
    for st in sorted({state(h) for h in H} | {state(h, True) for h in H if h['f'] <= HEAD_F < nextf(H, h)}):
        n = st[1:].rstrip('hB') if not st[1:].startswith('F3a') else 'F3a'; r, a = rgba(T_ + 'cyc2-%s.png' % n)
        if 'h' in st[1 + len(n):]: r, a = r * (1 - hm[..., None]) + hr * hm[..., None], a * (1 - hm) + ha * hm
        if st.endswith('B'): r, a = swing(r, a)
        save2x(*window(r, a), A + 'mk-%s.png' % st[1:])
    # spokes: the WHOLE wheel layer turned, then the whole layer squashed to the oval; only the disc inside the rim is used here
    w = np.asarray(Image.open(C + 'wheel-raw.png').convert('RGBA'), np.float32); cx, cy = WSRC['c']; rr = WSRC['r']
    wi = Image.fromarray(w.astype(np.uint8), 'RGBA'); dw = ImageDraw.Draw(wi)            # round 2: make the turn readable: 2 heavier spokes and a valve
    for deg in (20, 165): dw.line([(cx + 40 * math.cos(math.radians(deg)), cy + 40 * math.sin(math.radians(deg))), (cx + (rr - 4) * math.cos(math.radians(deg)), cy + (rr - 4) * math.sin(math.radians(deg)))], fill=(70, 66, 66, 255), width=9)
    vx, vy = cx + (rr - 30) * math.cos(math.radians(250)), cy + (rr - 30) * math.sin(math.radians(250)); dw.ellipse([vx - 17, vy - 17, vx + 17, vy + 17], fill=(52, 46, 44, 255)); dw.line([(vx, vy), (cx + rr * math.cos(math.radians(250)), cy + rr * math.sin(math.radians(250)))], fill=(52, 46, 44, 255), width=16)
    w = np.asarray(wi, np.float32)
    yy, xx = np.ogrid[:w.shape[0], :w.shape[1]]; disc = ((xx - cx) ** 2 + (yy - cy) ** 2 <= rr * rr)
    ang = 0.0; x0, y0, x1, y1 = BOXD
    for i, h in enumerate(H):
        ang += math.degrees(h['adv'] / RWHEEL); can = Image.new('RGBA', ((x1 - x0) * 2, (y1 - y0) * 2), (0, 0, 0, 0))
        for W in WHEELS:
            M = cv2.getRotationMatrix2D((cx, cy), ang + W['ph'], 1.0); t = cv2.warpAffine(w, M, w.shape[1::-1], flags=cv2.INTER_CUBIC); t[..., 3] *= disc
            t = t[int(cy - rr):int(cy + rr) + 1, int(cx - rr):int(cx + rr) + 1]
            im = Image.fromarray(np.clip(t, 0, 255).astype(np.uint8), 'RGBA').resize((W['a'] * 4, W['b'] * 4), Image.LANCZOS)
            can.alpha_composite(im, (int((W['c'][0] - W['a'] - x0) * 2), int((W['c'][1] - W['b'] - y0) * 2)))
        can.save(A + 'sp-%02d.png' % i)
    # soft contact shadow (multiply), one file, rides with the figure
    sh = Image.new('L', (x1 - x0, y1 - y0), 0); d = ImageDraw.Draw(sh)
    d.line([(425 - x0, 930 - y0), (1000 - x0, 890 - y0)], fill=255, width=34)
    for fx in (653, 945): d.ellipse([fx - 80 - x0, TRACK(fx) - 6 - y0, fx + 80 - x0, TRACK(fx) + 26 - y0], fill=255)
    s = ndi.gaussian_filter(np.asarray(sh, np.float32) / 255, 13) * 0.42
    Image.fromarray(np.repeat(((1 - s) * 255)[..., None], 3, 2).astype(np.uint8)).resize(((x1 - x0) * 2, (y1 - y0) * 2), Image.LANCZOS).save(A + 'shadow.png')

def kit(H):
    """mist (thins as he comes out of it), a dust puff at each new planted foot, one far bird (code-drawn, 2 wing states)"""
    rng = np.random.default_rng(34); w, h = 836, 470; yy, xx = np.mgrid[:h, :w]; X, Y = xx * 2.0, yy * 2.0      # master px
    n = ndi.gaussian_filter(rng.random((h, w)), 28); n = (n - n.min()) / (n.max() - n.min())
    env = np.clip((X - 650) / 800, 0, 1) ** 1.2 * np.exp(-((Y - 640) / 120.0) ** 2) * (0.55 + 0.45 * n)
    m = np.dstack([np.full((h, w), 224), np.full((h, w), 216), np.full((h, w), 228), np.clip(env, 0, 1) * 150]).astype(np.uint8); Image.fromarray(m, 'RGBA').save(A + 'mist.png')
    L = [dict(id='mist', src='mist.png', box=[0, 0, 3344, 1882], op=[[0, 1.0], [FRAMES, 0.35]], slide=[[0, 0, 0], [FRAMES, 70, 0]])]
    p = np.zeros((70, 160), np.float32); p[35, 80] = 1; p = ndi.gaussian_filter(p, (11, 26)); p /= p.max()
    Image.fromarray(np.dstack([np.full(p.shape, 196), np.full(p.shape, 168), np.full(p.shape, 134), p * 120]).astype(np.uint8), 'RGBA').save(A + 'puff.png')
    for k, hh in enumerate([x for x in H if x['phase'] == 0 and x['f'] > 0]):
        f = hh['f']; px, py = 2 * hh['pin'][0] + 40, 2 * hh['pin'][1] - 22
        L.append(dict(id='puff%d' % k, src='puff.png', box=[px - 80, py - 35, 160, 70], origin=[px, py], op=[[f - 1, 0], [f, 0.0], [f + 2, 1.0], [f + 9, 0.0]], scale=[[f, 0.7], [f + 9, 1.6]], slide=[[f, 0, 0], [f + 9, 16, -10]]))
    for i, pts in enumerate(([(2, 4), (14, 12), (20, 9), (26, 12), (38, 3)], [(2, 13), (14, 9), (20, 11), (26, 9), (38, 14)])):
        b = Image.new('RGBA', (40, 18), (0, 0, 0, 0)); ImageDraw.Draw(b).line(pts, fill=(84, 82, 104, 185), width=3, joint='curve'); b.save(A + 'bird-%d.png' % i)
    L.append(dict(id='bird', states={'u': 'bird-0.png', 'd': 'bird-1.png'}, sched=[[f, 'ud'[(f // 5) % 2]] for f in range(0, FRAMES, 5)], box=[860, 470, 40, 18],
                  slide=[[f, 6.2 * f, -1.0 * f + 7 * math.sin(f / 9.0)] for f in range(0, FRAMES + 1, 6)]))
    return L

def spec(H):
    x0, y0, x1, y1 = BOXD; box = [x0 * 2, y0 * 2, (x1 - x0) * 2, (y1 - y0) * 2]
    def keys(vals):          # stepped keys: held until the frame before the next hold
        out = []
        for i, h in enumerate(H):
            end = (H[i + 1]['f'] if i + 1 < len(H) else FRAMES) - 1
            out.append([h['f']] + vals(h)); 
            if end > h['f']: out.append([end] + vals(h))
        return out
    slide = keys(lambda h: [2 * h['T'][0], 2 * h['T'][1]]); scale = keys(lambda h: [h['s']])
    fig_sched = []
    for i, h in enumerate(H):
        end = H[i + 1]['f'] if i + 1 < len(H) else FRAMES
        fig_sched.append([h['f'], state(h)])
        if h['f'] < HEAD_F < end: fig_sched.append([HEAD_F, state(h, True)])
    st = {n: 'mk-%s.png' % n[1:] for _, n in fig_sched}
    tf = dict(box=box, origin=[0, 0], slide=slide, scale=scale)
    S = {"cut": "S1-34", "frames": FRAMES, "iw": 3344, "ih": 1882,
         "cam": [{"f": 0, "z": 1.0, "cx": 0.5, "cy": 0.5}, {"f": FRAMES, "z": 1.02, "cx": 0.5, "cy": 0.5, "ease": "lin"}],
         "layers": [{"id": "plate", "src": "plate.png"},
                    dict(id="shadow", src="shadow.png", blend="multiply", **tf),
                    dict(id="spokes", states={'s%02d' % i: 'sp-%02d.png' % i for i in range(len(H))}, sched=[[h['f'], 's%02d' % i] for i, h in enumerate(H)], **tf),
                    dict(id="milkman", figure=True, free=True, states=st, sched=fig_sched, **tf)] + kit(H)}
    json.dump(S, open(C + 'spec.json', 'w'), indent=1); return S

if __name__ == '__main__':
    H = schedule()
    for h in H: print('f%02d D%-3s s %.3f  tall %3d  pin (%6.1f, %5.1f)  phase %.2f  body advance %3d D px = %4.1f master px' % (h['f'], h['d'], h['s'], 879 * h['s'], *h['pin'], h['phase'], h['adv'], h['adv'] * h['s']))
    h0, h1 = H[0], H[-1]
    for nm, h in (('start', h0), ('end', h1)): print(nm, 'figure x %d to %d, head top y %d, feet y %d' % (h['T'][0] + h['s'] * 332, h['T'][0] + h['s'] * 1111, h['T'][1] + h['s'] * 44, h['T'][1] + h['s'] * 912))
    json.dump(H, open(C + 'holds.json', 'w'), indent=1)
    if '--plan' in sys.argv: sys.exit()
    assets(H); spec(H)
    if '--render' in sys.argv:
        sys.path.insert(0, 'prod/lib'); import s1comp
        s1comp.render(s1comp.build(C + 'spec.json', 'video/s1-prod/s1-34', A), 'render/cuts/S1-34.mp4')
