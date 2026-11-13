"""S1-35 WHEEL: the milkman's bicycle rolls right to left across the WHEEL master, his legs walk beside it (camera side).
Layers (plate px = 2x master): plate | bike shadow (multiply) | rear spokes | front spokes | bicycle (tyres, rims, frame,
cans; rim light baked on the left of the tyres) | leg shadow (multiply) | legs (5 whole drawings per step).
- Bicycle: bike-raw.png (Codex, side on, empty wheels), ONE drawing, slides on ones 44 master px/f (card).
- Spokes: S1-34's wheel layer (wheel-raw.png) cut inside the rim, the WHOLE layer turned by rolled distance / radius.
- Legs: legsA-raw cells 1-4 + inb2-raw cell 4 (the in-between), order A1 A2 A3 I A4, holds of 4 f (20 f a step, card),
  (+ pass-raw cell 4, the passing drawing: order A1 A2 A3 P I A4, holds 4 3 3 3 4 3 f sized to each drawing's foot travel),
  each drawing placed so the planted foot stays on ONE ground pixel (heel/toe continuity across every swap); the legs
  never slide while a drawing is held. Scale set so one step = 20 f x 44 px: the hips keep pace with the bicycle.
Run: prod/lib/py prod/cuts/S1-35/build35.py [--render]"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, 'prod/lib'); import s1lib as L
C = 'prod/cuts/S1-35/'; A = C + 'assets/'; os.makedirs(A, exist_ok=True); T = '/tmp/s1lib/s35/'
FR = 48; IW, IH = 3344, 1882
V = 88.0                                    # plate px per frame (44 master px, card)
# ---- bicycle (bike-raw px): front hub, rear hub, rim inner radius, tyre outer radius (measured, /tmp/s1lib/s35/m11.py)
FH, RH, RIN, ROUT = (312.0, 642.0), (1317.4, 645.2), 246.0, 290.0
KB = 1700.0 / (2 * ROUT)                    # wheel 850 master px across (card) -> 2.931 plate px per bike px
HUB0 = (3860.0, 1000.0)                     # front hub at f0, plate px (master x 1930, y 500: card)
BY0 = 340                                   # bike rows above this are never in the window (frame top master 86)
# ---- legs (cell px of the 764x508 sheet cells)
CELLS = {'A1': ('legsA', 0), 'A2': ('legsA', 1), 'A3': ('legsA', 2), 'P': ('pass', 3), 'I': ('inb2', 3), 'A4': ('legsA', 3)}
CXY = [(0, 0), (772, 0), (0, 516), (772, 516)]; CW, CH = 764, 508
SEQ = ['A1', 'A2', 'A3', 'P', 'I', 'A4']
SHIFT = {'A1': 90, 'A2': 67, 'A3': 72, 'P': 64, 'I': 85, 'A4': 71}
HOLDS = {'A1': 4, 'A2': 3, 'A3': 3, 'P': 3, 'I': 4, 'A4': 3}   # 20 f a step, each hold sized to its foot travel   # planted foot travel in the drawing to the NEXT drawing (heel; A4->A1 toe)
KL = 20 * V / sum(SHIFT.values())          # plate px per cell px: one step (6 drawings) = 20 f of bicycle travel
GROUND = 1864                              # feet on the lane, master y 932 (a little nearer the lens than the tyres, 925)
HIP_BEHIND = 0.59 * (RH[0] - FH[0]) * KB   # his hips 0.59 of the wheelbase behind the front hub (as in S1-34's drawing)

def esr4(src, dst):
    if not os.path.exists(dst):
        subprocess.run([L.ESRGAN, '-i', src, '-o', dst, '-m', L.ESRGAN_MODELS, '-n', 'realesrgan-x4plus-anime', '-s', '4'], check=True, capture_output=True)
    return dst

def plate():
    if not os.path.exists(A + 'plate.png'): L.up2('prod/masters/WHEEL.png', A + 'plate.png')

def bike():
    src = Image.open(C + 'bike-raw.png').convert('RGBA'); src.crop((0, BY0, src.width, src.height)).save(T + 'bike-crop.png')
    up = Image.open(esr4(T + 'bike-crop.png', T + 'bike-x4.png'))
    w, h = round(src.width * KB), round((src.height - BY0) * KB); b = np.asarray(up.resize((w, h), Image.LANCZOS), np.float32)
    # rim light: warm, on the picture-left part of both tyres only (sun low at picture left), tyre band ROUT-36..ROUT
    yy, xx = np.mgrid[:h, :w]
    for c in (FH, RH):
        cx, cy = c[0] * KB, (c[1] - BY0) * KB; r = np.hypot(xx - cx, yy - cy) / KB; ang = np.arctan2(yy - cy, xx - cx)
        band = np.clip((r - (ROUT - 22)) / 6, 0, 1) * np.clip((ROUT + 2 - r) / 3, 0, 1)
        side = np.clip(-np.cos(ang), 0, 1) ** 3                     # strongest at picture left
        k = band * side * 0.55 * (b[..., 3] / 255)
        b[..., :3] = b[..., :3] * (1 - k[..., None]) + np.array([236, 170, 112]) * k[..., None]
    Image.fromarray(np.clip(b, 0, 255).astype(np.uint8), 'RGBA').save(A + 'bike.png')
    box = [HUB0[0] - FH[0] * KB, HUB0[1] - (FH[1] - BY0) * KB]
    # soft contact shadow under each tyre (multiply, white = no change)
    sh = Image.new('L', (w, 260), 0); d = ImageDraw.Draw(sh)
    for c in (FH, RH): d.ellipse([c[0] * KB - 330, 110, c[0] * KB + 380, 170], fill=255)
    s = ndi.gaussian_filter(np.asarray(sh, np.float32) / 255, 26) * 0.42
    Image.fromarray(np.repeat(((1 - s) * 255)[..., None], 3, 2).astype(np.uint8)).save(A + 'bike-shadow.png')
    return box, [box[0], 1850 - 140]

def spokes():
    w = np.asarray(Image.open('prod/cuts/S1-34/wheel-raw.png').convert('RGBA'), np.float32); cx, cy = 623.5, 633.5
    yy, xx = np.mgrid[:w.shape[0], :w.shape[1]]; r = np.hypot(xx - cx, yy - cy)
    w[..., 3] *= np.clip((516 - r) / 2, 0, 1)               # spokes, hub, valve only: inside the rim's inner edge (512)
    R = 520; t = w[int(cy - R):int(cy + R), int(cx - R):int(cx + R)]
    k = (RIN + 2) * KB / 512.0; n = round(2 * R * k)
    Image.fromarray(np.clip(t, 0, 255).astype(np.uint8), 'RGBA').resize((n, n), Image.LANCZOS).save(A + 'spokes.png')
    return n

def legs():
    out, meta = {}, {}
    for nm, (sheet, ci) in CELLS.items():
        x, y = CXY[ci]; Image.open(C + sheet + '-raw.png').convert('RGBA').crop((x, y, x + CW, y + CH)).save(T + 'cell-%s.png' % nm)
        up = Image.open(esr4(T + 'cell-%s.png' % nm, T + 'cell-%s-x4.png' % nm))
        a = np.asarray(up.resize((round(CW * KL), round(CH * KL)), Image.LANCZOS), np.float32)
        a[..., 3] = np.where(a[..., 3] < 10, 0, a[..., 3])
        al = np.asarray(Image.open(T + 'cell-%s.png' % nm))[..., 3] > 128; ys = np.where(al.any(1))[0]
        top = np.where(al[ys.min() + 3])[0]
        meta[nm] = dict(low=int(ys.max()), hip=float((top.min() + top.max()) / 2))
        # the sheet cell's straight top edge (mid thigh) is cut away along a soft wave 6..32 px below it, which stays
        # above the frame top (plate y 172) in every frame (lowest drawing A1: top at 135): never seen, no straight edge
        wy = GROUND - meta[nm]['low'] * KL; xs = np.arange(a.shape[1]); t0 = ys.min() * KL
        cut = t0 + 19 + 8 * np.sin(xs / 41.0) + 5 * np.sin(xs / 13.0 + 1.0)
        assert wy + cut.max() < 170, (nm, wy + cut.max())
        rows = np.arange(a.shape[0])[:, None]; a[..., 3] *= np.clip((rows - cut[None, :]) / 2.0, 0, 1)
        out[nm] = a
        Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA').save(A + 'leg-%s.png' % nm)
        # contact shadow under the feet that touch the ground (alpha within 14 cell px of the lowest point), soft, multiply
        aa = a[..., 3] / 255; low = meta[nm]['low'] * KL; yy = np.arange(aa.shape[0])[:, None]
        foot = (aa > 0.5) & (yy > low - 14 * KL)
        fx = foot.any(0); m = np.zeros(aa.shape, np.float32)
        if fx.any():
            cols = np.where(fx)[0]; lab, n = ndi.label(fx)
            for i in range(1, n + 1):
                c = np.where(lab == i)[0]
                if len(c) < 20: continue
                yy2, xx2 = np.ogrid[:aa.shape[0], :aa.shape[1]]
                m += ((((xx2 - (c[0] + c[-1]) / 2) / ((c[-1] - c[0]) / 2 + 30)) ** 2 + ((yy2 - low) / 26.0) ** 2) <= 1).astype(np.float32)
        s = ndi.gaussian_filter(np.clip(m, 0, 1), 14) * 0.38
        Image.fromarray(np.repeat(((1 - s) * 255)[..., None], 3, 2).astype(np.uint8)).save(A + 'legsh-%s.png' % nm)
    return meta

def hub_x(f): return HUB0[0] - V * f

def schedule(meta, phase):
    """per hold: (start frame, drawing, layer x, layer y). The planted foot is pinned across each swap."""
    holds = []; ox = 0.0; f = 0; j = 0
    while f < FR:
        nm = SEQ[(j + phase) % len(SEQ)]
        if j: ox -= SHIFT[holds[-1][1]] * KL
        holds.append([f, nm, ox]); f += HOLDS[nm]; j += 1
    # one constant so his hips ride with the bicycle on average (least squares over the holds)
    dev = [hub_x(f0 + (HOLDS[nm] - 1) / 2) + HIP_BEHIND - (ox + meta[nm]['hip'] * KL) for f0, nm, ox in holds]
    c = float(np.mean(dev)); res = [d - c for d in dev]
    return [(f0, nm, ox + c, GROUND - meta[nm]['low'] * KL) for f0, nm, ox in holds], res

def spec(bbox, shbox, n, meta, holds):
    S = dict(cut='S1-35', frames=FR, iw=IW, ih=IH)
    z = 1.10 / 1.012; X0, X1 = 152, 152 - 84 * FR / 47
    S['cam'] = [dict(f=0, z=z, cx=(X0 + 760) / 1672, cy=(86 + 427.5) / 941, ease='lin'), dict(f=FR, z=z, cx=(X1 + 760) / 1672, cy=(86 + 427.5) / 941, ease='lin')]
    slide = [[0, 0, 0], [FR, -V * FR, 0]]
    lay = [dict(id='plate', src='plate.png')]
    lay.append(dict(id='bikeshadow', src='bike-shadow.png', blend='multiply', box=[shbox[0], shbox[1]], slide=slide))
    rot = [[0, 0.0], [FR, -math.degrees(V * FR / (ROUT * KB))]]       # rolling left = counter-clockwise, no slip
    for nm, hub in (('rearspokes', RH), ('frontspokes', FH)):
        hx, hy = HUB0[0] + (hub[0] - FH[0]) * KB, HUB0[1] + (hub[1] - FH[1]) * KB
        lay.append(dict(id=nm, src='spokes.png', box=[hx - n / 2, hy - n / 2], origin=[hx, hy], rot=rot, slide=slide, rigid=True))
    lay.append(dict(id='bike', src='bike.png', box=[bbox[0], bbox[1]], slide=slide, rigid=True))
    sched = [[f0, nm] for f0, nm, x, y in holds]
    ks = []
    for f0, nm, x, y in holds:
        ks += [[f0, x, y], [min(f0 + HOLDS[nm] - 1, FR), x, y]]
    for nm2, pre, extra in (('legshadow', 'legsh-', dict(blend='multiply')), ('legs', 'leg-', dict(figure=True, free=True))):
        lay.append(dict(id=nm2, states={k: pre + k + '.png' for k in SEQ}, sched=sched, box=[0, 0], slide=ks, **extra))
    S['layers'] = lay
    return S

if __name__ == '__main__':
    plate(); bbox, shbox = bike(); n = spokes(); meta = legs()
    best = min(range(len(SEQ)), key=lambda p: max(abs(r) for r in schedule(meta, p)[1]))
    holds, res = schedule(meta, best)
    print('KL', round(KL, 3), 'phase', best, 'hip vs bicycle per hold (plate px):', [round(r) for r in res])
    for h in holds: print(' f%02d %-2s x %.0f y %.0f' % h)
    S = spec(bbox, shbox, n, meta, holds); json.dump(S, open(C + 'spec.json', 'w'), indent=1)
    if '--render' in sys.argv:
        subprocess.run(['prod/lib/py', 'prod/lib/s1comp.py', C + 'spec.json', 'video/s1-prod/s1-35/', 'render/cuts/S1-35.mp4', A], check=True)
