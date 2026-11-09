"""A per-frame numpy/PIL port of make_hf_e6.py's Scene 4 (shots S01 to S15), in e6 scene time te (film-FINAL3 Scene 4 = te with the
edl.py cuts). Same plates (build/up-e1, build/up), same patches (build/e1-states), same opacity events and crops.
make_s4old.py imports this, keeps every pose event in te and changes only cameras, joins, the smile, the hands and the upscale.
The port itself (PORT=True everywhere) reproduces e6's Scene 4 so the two can be diffed."""
import json, math, os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
UPE = f'{PRJ}/build/up-e1'; UP = f'{PRJ}/build/up'; ST = f'{PRJ}/build/e1-states'
FPS = 30
f = lambda n: n / FPS
SPACE = {'E': (941, 1672, 2.0), 'N4': (468, 832, 3.0)}
BOXES = json.load(open(f'{ST}/states.json'))
for n in ('press', 'aa', 'ee', 'blink', 'blink-wet', 'squeeze-wet', 'smile-lids', 'smile', 'half', 'ta', 'closed'):
    BOXES[f'k-{n}'] = [488 / 3, 952 / 3]
for k in range(1, 9):
    BOXES[f'k-tear{k}'] = [535 / 3, 1102 / 3]
PK_GAIN = np.float32((1.07, 1.02, .97))            # R G B (e6: B G R .97 1.02 1.07)

def anchored(sp, z, ax, ay):
    W, H, _ = SPACE[sp]; w = min(W / z, H * 9 / 16)
    return (ax * (W - w), ay * (H - w * 16 / 9), w)
def L(p, *ev): return dict(p=p, ev=list(ev))
def PT(p, *ev): return dict(pt=p, ev=list(ev))
def push(sp, z0, z1, a): return [(None, *anchored(sp, z0, *a)), (None, *anchored(sp, z1, *a))]

MED_A = (0.10, 0.44)
ZM = lambda t: 1.00 + 0.00263 * (t - 2.40)
def stepped(frames, last):
    o = []
    for i, (fr, p) in enumerate(frames):
        off = frames[i + 1][0] if i + 1 < len(frames) else None
        o.append(PT(p, (f(fr), 0, 1), *([(f(off), 0, 0)] if off else [])))
    return o
MED_LAYERS = [L('M-medium'), PT('head4', (6.50, 0, 1), (f(285), 0, 0)), PT('head5', (f(279), f(6), 1), (f(341), 0, 0))]
MED_LAYERS += stepped([(341 + 2 * k, f'turn56-{k + 1}') for k in range(7)] + [(355, 'head6'), (450, 'head8'), (565, 'turn89-1'), (567, 'turn89-2'), (569, 'turn89-3'), (571, 'turn89-4'), (573, 'turn89-5'), (575, 'head9')], 'head9')
MED_LAYERS += [PT('hand5', (f(297), f(3), 1), (f(312), f(3), 0)), PT('hand6', (f(366), f(3), 1), (f(392), f(3), 0)), PT('fist', (f(567), f(6), 1))]
def wide_in(t):
    a = anchored('E', 1.00 + .02 * t / 1.30, 0.20, 0.55); b = (0.0, 353.4, 604.0); u = min(max((t - 1.30) / 1.35, 0), 1); u = u * u * u * (u * (6 * u - 15) + 10)
    w = math.exp((1 - u) * math.log(a[2]) + u * math.log(b[2])); k = (a[2] - w) / (a[2] - b[2]) if a[2] != b[2] else 0
    x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
    h = max(t - 2.65, 0) * .0026; return (x + 150 * h, y + 460 * h, w * (1 - h))
def swal(t):
    a = anchored('E', ZM(t), *MED_A); u = min(max((t - 30.90) / 1.15, 0), 1); u = u * u * (3 - 2 * u); w = a[2] * (1 - u) + 830 * u
    return (a[0] * (1 - u), a[1] * (1 - u) + 64 * u, w)
def tilt(t):
    u = min(max((t - 13.76) / 2.19, 0), 1); e = math.sin(u * math.pi / 2)
    y, x, w = 40 + 352 * e, 60 + 60 * e, 720.0
    h = max(t - 15.95, 0) / 1.1 * .012; return (x + 500 * h * .7, y + 1050 * h * .7, w * (1 - h))
PK_W0, PK_W1 = 468.0, 390.0
PK_C0, PK_C1 = (0.0, 0.0), (76.0, 55.0)
def peakcrop(t):
    u = min(max((t - 31.90) / 14.60, 0), 1); w = PK_W0 * (PK_W1 / PK_W0) ** u; k = (PK_W0 - w) / (PK_W0 - PK_W1)
    return (PK_C0[0] + (PK_C1[0] - PK_C0[0]) * k, PK_C0[1] + (PK_C1[1] - PK_C0[1]) * k, w)
def span(base, *parts): return {base + k: st for a, b, st in parts for k in range(a, b + 1)}
PEAK_M = {**span(0, (967, 977, 'press'), (985, 990, 'press'), (1002, 1011, 'half')),
    **span(1020, (3, 3, 'press'), (4, 11, 'ee'), (31, 31, 'press'), (32, 37, 'ee'), (52, 52, 'press'), (53, 59, 'aa'), (60, 62, 'half'), (77, 77, 'press'), (78, 88, 'aa'), (89, 91, 'half'),
           (118, 119, 'press'), (120, 122, 'half'), (123, 124, 'press'), (125, 126, 'half'), (127, 128, 'press'), (129, 130, 'half'), (131, 132, 'press'), (133, 143, 'ee'), (144, 149, 'half'), (150, 152, 'press'),
           (165, 165, 'press'), (166, 176, 'ee'), (177, 178, 'press'), (179, 206, 'ee'), (207, 208, 'half'), (228, 239, 'ta'), (240, 243, 'half'))}
CALL_M = span(711, (3, 4, 'slight'), (5, 10, 'open'), (11, 14, 'slight'), (40, 41, 'slight'), (42, 49, 'open'), (50, 54, 'slight'))
def flap(seq, names, a, b, pre):
    out = []
    for n in names:
        ev, on = [], False
        for fr in range(a, b):
            w = seq.get(fr) == n
            if w != on: ev.append((f(fr), 0, 1 if w else 0)); on = w
        out.append(PT(pre + n, *ev))
    return out
PEAK_LAYERS = ([L('N4-PEAK-dry')] + flap(PEAK_M, ('press', 'aa', 'ee', 'half', 'ta'), 950, 1346, 'k-') + [PT(f'k-tear{k + 1}', (32.85 + 1.10 * k / 8, f(4), 1)) for k in range(8)]
    + [PT('k-blink', (-1, 0, 1), (32.80, f(3), 0))]
    + [PT('k-' + n, (a, f(d), 1), (b, f(d), 0)) for n, a, b, d in (('blink-wet', 35.45, 35.60, 2), ('squeeze-wet', 36.58, 37.03, 3), ('blink-wet', 37.38, 37.53, 2), ('blink-wet', 42.60, 42.75, 2))]
    + [PT('k-smile', (44.10, f(4), 1)), PT('k-smile-lids', (44.10, f(20), 1))])
def SHOTS():
    return [
    dict(n='S01', sp='E', a=0.00, b=2.90, join=0, cropf=wide_in, layers=[L('W-wide')]),
    dict(n='MED', sp='E', a=2.90, b=21.40, b1=21.40, join=8, layers=MED_LAYERS, keys=[(2.90 - f(7), *anchored('E', ZM(2.90 - f(7)), *MED_A)), (21.40 + f(7), *anchored('E', ZM(21.40 + f(7)), *MED_A))]),
    dict(n='S03a', sp='E', a=4.40, b=5.43, join=2, out=2, layers=[L('I3a-bowl')], keys=push('E', 1.02, 1.07, (0.47, 0.58)), kt=(4.40 - f(7), 5.43 + f(4))),
    dict(n='S03b', sp='E', a=5.93, b=7.40, join=2, out=8, layers=[L('I3b-glass')], keys=push('E', 1.00, 1.06, (0.5, 0.52)), kt=(5.93 - f(4), 7.40 + f(7))),
    dict(n='S07', sp='E', a=14.00, b=16.80, join=2, out=12, cropf=tilt, layers=[L('I7-socket')]),
    dict(n='S10', sp='E', a=21.40, b=23.20, join=0, layers=[L('I10-feet-a'), L('I10-feet-b', (f(652), f(5), 1), (22.60, f(8), 0))], keys=push('E', 1.00, 1.03, (0.5, 0.45)), kt=(21.40 - f(7), 23.20 + f(7))),
    dict(n='S11', sp='E', a=23.20, b=27.40, join=8, layers=[L('C-call-cord')] + flap(CALL_M, ('slight', 'open'), 696, 822, 'cm-'), keys=push('E', 1.00, 1.02, (0.70, 0.40)), kt=(23.20 - f(7), 27.40 + f(7))),
    dict(n='S12', sp='E', a=27.40, b=29.10, join=12, layers=[L('I12-pick')], keys=push('E', 1.00, 1.05, (0.40, 0.50)), kt=(27.40 - f(7), 29.10 + f(6))),
    dict(n='S13', sp='E', a=29.10, b=32.00, join=2, cropf=swal, layers=[L('S13a'), PT('s13b', (29.83, f(4), 1), (30.40, f(4), 0), (30.54, f(4), 1), (31.30, f(8), 0)), PT('lips-full', (-1, 0, 1), (f(896), f(3), 0))]),
    dict(n='S14', sp='N4', a=32.00, b=46.25, join=3, cropf=peakcrop, layers=PEAK_LAYERS),
    dict(n='S15', sp='E', a=46.25, b=49.10, join=24, layers=[L('W15-end')], keys=push('E', 1.00, 1.035, (0.25, 0.50)), kt=(46.25 - f(3), 49.10)),
    ]
DIPS = [(0.00, 1.00, 0.95, 0.0), (32.00 - f(1.5), f(1.5), 0.0, 0.82), (32.00, f(1.5), 0.82, 0.0), (45.70, 0.55, 0.0, 0.84), (46.25, 0.45, 0.84, 0.0), (48.65, 0.45, 0.0, 1.0)]

sine_io = lambda u: -(math.cos(math.pi * u) - 1) / 2
EPS = 0.0005
def ev_value(evs, t, first=None):
    """GSAP opacity: events (start, seconds, value); seconds 0 = set (just before its frame); first = value before the first event"""
    v = first if first is not None else (1 if evs and evs[0][0] < 0 else 0)
    for t0, d, val in evs:
        if t0 < 0: continue
        if d == 0:
            if t >= t0 - EPS: v = val
            else: break
        else:
            if t >= t0 + d: v = val
            elif t >= t0: v = v + (val - v) * sine_io((t - t0) / d)
            else: break
    return v
def dip_value(dips, t):
    v = dips[0][2] if abs(dips[0][0]) < 1e-6 else 0
    for t0, d, a, b in sorted(dips):
        if t >= t0 + d: v = b
        elif t >= t0: v = a + (b - a) * sine_io((t - t0) / d)
        else: break
    return v
def shot_alpha(s, nxt, t):
    a0 = s['a'] - (f(s['join']) / 2 if s['join'] else 0)
    if s['a'] <= 0: v = 1.0
    elif s['join']: v = min(max((t - a0) / f(s['join']), 0), 1)
    else: v = 1.0 if t >= s['a'] - EPS else 0.0
    if s.get('out'):
        o0 = s['b'] - f(s['out']) / 2; v = v * (1 - min(max((t - o0) / f(s['out']), 0), 1))
    else:
        nx = None if 'b1' in s else nxt
        b1 = s.get('b1') or s['b'] + (f(nx['join']) / 2 if nx and nx['join'] else 0)
        if t >= b1 + 0.04 - EPS and nxt is not None: v = 0.0
    return v
def shot_span(s, nxt):
    a0 = s['a'] - (f(s['join']) / 2 if s['join'] else 0)
    nx = None if ('b1' in s or s.get('out')) else nxt
    b1 = s.get('b1') or s['b'] + (f(s['out']) / 2 if s.get('out') else f(nx['join']) / 2 if nx and nx['join'] else 0)
    return a0, b1
def e6_crop(s, nxt, t):
    """the e6 camera (x, y, w) in scene px: cropf per frame, or keys tweened linearly in GSAP's (scale, x, y)"""
    if 'cropf' in s:
        a0, b1 = shot_span(s, nxt); tq = min(max(round(t * FPS) / FPS, a0), b1); return s['cropf'](tq)
    (_, *k0), (_, *k1) = s['keys']
    if 'kt' in s: t0, t1 = s['kt']
    else: t0, t1 = s['keys'][0][0], s['keys'][1][0]
    u = min(max((t - t0) / (t1 - t0), 0), 1)
    z0, z1 = 1 / k0[2], 1 / k1[2]; z = z0 + (z1 - z0) * u
    x = (k0[0] * z0 + (k1[0] * z1 - k0[0] * z0) * u) / z; y = (k0[1] * z0 + (k1[1] * z1 - k0[1] * z0) * u) / z
    return (x, y, 1 / z)

# ---------------------------------------------------------------- images
_IMG = {}
def _load(path, mode):
    key = (path, mode)
    if key not in _IMG:
        if len(_IMG) > 40: _IMG.pop(next(iter(_IMG)))
        _IMG[key] = np.asarray(Image.open(path).convert(mode), np.float32)
    return _IMG[key]
def plate_path(p, root=None):
    if p == 'N4-PEAK-dry': return f'{UP}/N4-PEAK-dry.png'
    return f'{UPE}/{p}.png'
def plate_arr(p):
    a = _load(plate_path(p), 'RGB')
    if p == 'N4-PEAK-dry':
        key = ('gain', p)
        if key not in _IMG: _IMG[key] = np.clip(a * PK_GAIN, 0, 255)
        return _IMG[key]
    return a
def patch_arr(n): return _load(f'{ST}/{n}.png', 'RGBA')

_STATE = {}
def compose(s, t, layer_vals=None):
    """the plate with every patch at its opacity at time t (plate px), cached by state"""
    sp = s['sp']; U = SPACE[sp][2]
    ops = []
    base = None
    for i, l in enumerate(s['layers']):
        v = ev_value(l['ev'], t, first=None if 'pt' in l else (1 if i == 0 else 0))
        if i == 0: base = l['p']; continue
        if v > 1e-4: ops.append((l.get('pt') or l.get('p'), 'pt' in l, round(v, 3)))
    key = (base, tuple(ops))
    if key in _STATE: return _STATE[key]
    out = plate_arr(base).copy()
    for n, is_pt, v in ops:
        if is_pt:
            pa = patch_arr(n); bx, by = BOXES[n]; x0, y0 = int(round(bx * U)), int(round(by * U)); h, w = pa.shape[:2]
            h = min(h, out.shape[0] - y0); w = min(w, out.shape[1] - x0)
            al = pa[:h, :w, 3:] / 255 * v; reg = out[y0:y0 + h, x0:x0 + w]
            out[y0:y0 + h, x0:x0 + w] = reg * (1 - al) + pa[:h, :w, :3] * al
        else:
            out = out * (1 - v) + plate_arr(n) * v
    if len(_STATE) > 6: _STATE.pop(next(iter(_STATE)))
    _STATE[key] = out
    return out
def crop_out(arr, U, x, y, w, W=1080, H=1920):
    """scene px crop (x, y, w) to W x H, Lanczos from the plate"""
    im = Image.fromarray(np.clip(arr + .5, 0, 255).astype(np.uint8))
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x * U, y * U, (x + w) * U, (y + w * 16 / 9) * U)), np.float32)

def frame(te, shots=None):
    shots = shots or _SH
    acc = np.zeros((1920, 1080, 3), np.float32)
    for k, s in enumerate(shots):
        nxt = shots[k + 1] if k + 1 < len(shots) else None
        a0, b1 = shot_span(s, nxt)
        if te < a0 - 0.05 or te > b1 + 0.06: continue
        al = shot_alpha(s, nxt, te)
        if al <= 1e-4: continue
        x, y, w = e6_crop(s, nxt, te)
        img = crop_out(compose(s, te), SPACE[s['sp']][2], x, y, w)
        acc = img if al >= 1 else acc * (1 - al) + img * al
    d = dip_value(DIPS, te)
    return acc * (1 - d)
_SH = SHOTS()
