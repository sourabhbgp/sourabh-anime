"""Reel eight, Scene 4 v6 and Scene 5: its own HyperFrames project video-e6/ (draft E6, from make_hf_e5.py: only the joins, inserts' outs and two dips re-timed per board/CUT-PACE.md section 2; every shot's a/b, move, patch and sound as E5). Scenes 1 and 2 and make_hf_n45 are not touched.

Plans: board/DIRECTOR-S4-v6.md, board/ART-MAP-S4-v6.md, board/DIRECTOR-S5.md rev 3, crops from board/ART-MAP-S5.md. Notes: render/E1-NOTES.md.
Time base: t = film - 49.90. Scene 4 is t 0.00 to 49.10, Scene 5 is t 49.10 to 63.00 (D4's Scene 5 list, shifted only). Audio: audio-s4-s5/mix-S4S5v7.wav.
render/e6-pic.mp4 joins to the first 49.90 s of render/s1-test-C17.mp4: C17 ends on its 0.95 dip, frame 0 here starts at the same dark.

Run from the repo root (make_e1_states.py first, it writes build/e1-states/ from build/up-e1/):
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_hf_e6.py --wav projects/everyday-ai-totli-zabaan-hi/audio-s4-s5/mix-S4S5v7.wav
  cd projects/everyday-ai-totli-zabaan-hi/video-e6 && npx --yes hyperframes@0.8.78 lint
  npx --yes hyperframes@0.8.78 render --quality high --output ../render/e6-pic.mp4

Method as make_hf_n45: every plate sits at its own size inside the shot's kb layer and the kb layer is only ever scaled DOWN, so a zoom never softens. Camera = pixel crops. New here:
- Scene 4 space 'E' = native frame px, plates 2x from Real-ESRGAN (build/up-e1), patches 'pt' = cut pieces of those plates at their true place (identical outside, so the room cannot move).
- MED is ONE shot under the inserts: shots 2, 4, 5, 6, 8, 9 are one camera move, head and hand patches change inside it. Shot 13 stays on the same clock.
- Inserts fade out (out=frames) to reveal MED, still moving underneath.
- cropf: a crop per frame (seek safe) for the tilt and the peak.
"""
import glob, json, math, os, shutil, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE)
UP = os.path.join(HERE, 'up'); UPE = os.path.join(HERE, 'up-e1'); ST = os.path.join(HERE, 'e1-states')
VID = os.path.join(PRJ, 'video-e6'); IMG = os.path.join(VID, 'assets/img'); AUD = os.path.join(VID, 'assets/audio')
S5ONLY = '--s5-only' in sys.argv
SID, FPS, T5, DUR_ALL = 'e6', 30, 49.10, 63.00
OFF = T5 if S5ONLY else 0.0
DUR = DUR_ALL - OFF
f = lambda n: n / FPS
EPS = 0.0005                                       # a per frame set sits just before its frame: rounded to 4 places it can land after the seek, and that frame repeats (a judder every third frame)

# ---------------------------------------------------------------- plates
# scene pixel space. U = plate px per scene px. E = extra factor on export, so the kb scale stays under 1.
SPACE = {'E': (941, 1672, 2.0), 'N4': (468, 832, 3.0), 'N5': (1024, 1536, 2.0), 'N53': (1124, 1536, 2.0), 'N51': (1024, 1672, 2.0)}
FIX = os.path.join(HERE, 'n45-fix')                # Scene 5's D2 fixes, read as they are
BOXES = json.load(open(os.path.join(ST, 'states.json')))
def up_of(p):
    for q in (os.path.join(UPE, p + '.png'), os.path.join(FIX, p + '.png')):
        if os.path.exists(q): return q
    return os.path.join(UP, p + '.png')
def anchored(sp, z, ax, ay):
    """crop at zoom z that keeps the point (ax, ay) of the plate fixed"""
    W, H, _ = SPACE[sp]; w = min(W / z, H * 9 / 16)     # the 941 x 1672 frames are a hair short of 9:16
    return (ax * (W - w), ay * (H - w * 16 / 9), w)
def L(p, *ev):
    """a layer: plate name and opacity events (start, seconds, value)"""
    return dict(p=p, ev=list(ev))
def PT(p, *ev):
    """a patch from build/e1-states; opacity events (start, seconds, value): seconds 0 = a step, start < 0 = on from the first frame"""
    return dict(pt=p, ev=list(ev))
def df(t, frames):
    """a crossfade of so many frames centred on t, to full"""
    return (t - f(frames) / 2, f(frames), 1)
def push(sp, z0, z1, a):
    return [(None, *anchored(sp, z0, *a)), (None, *anchored(sp, z1, *a))]

# ---------------------------------------------------------------- Scene 4 (DIRECTOR-S4-v6, t = scene seconds, film = 49.90 + t)
MED_A = (0.10, 0.44)                               # tray, lamp and room stay whole through the chain (his half-frame rule)
ZM = lambda t: 1.00 + 0.00263 * (t - 2.40)         # one camera: 1.00 at 2.40, 1.05 at 21.40, runs on through shot 13 (1.08 at 32.00)
def stepped(frames, last):
    """(frame, patch) pairs: each on until the next, then 'last' stays"""
    o = []
    for i, (fr, p) in enumerate(frames):
        off = frames[i + 1][0] if i + 1 < len(frames) else None
        o.append(PT(p, (f(fr), 0, 1), *([(f(off), 0, 0)] if off else [])))
    return o
# press and release: fades END on the click frame (t 10.00 = frame 300, 12.30 = 369); releases start on theirs (10.40 = 312, 13.05 = 391.5, taken as 392)
MED_LAYERS = [L('M-medium'),
    PT('head4', (6.50, 0, 1), (f(285), 0, 0)),
    PT('head5', (f(279), f(6), 1), (f(341), 0, 0))]
MED_LAYERS += stepped([(341 + 2 * k, f'turn56-{k + 1}') for k in range(7)] + [(355, 'head6'), (450, 'head8'), (565, 'turn89-1'), (567, 'turn89-2'), (569, 'turn89-3'), (571, 'turn89-4'), (573, 'turn89-5'), (575, 'head9')], 'head9')
MED_LAYERS += [PT('hand5', (f(297), f(3), 1), (f(312), f(3), 0)), PT('hand6', (f(366), f(3), 1), (f(392), f(3), 0)), PT('fist', (f(567), f(6), 1))]
def wide_in(t):
    """shot 1: the wide reads, then the camera closes on her until bindi and earring sit where they sit in M-medium, and only then the dissolve (QA M1): one head at every frame"""
    a = anchored('E', 1.00 + .02 * t / 1.30, 0.20, 0.55); b = (0.0, 353.4, 604.0); u = min(max((t - 1.30) / 1.35, 0), 1); u = u * u * u * (u * (6 * u - 15) + 10)
    w = math.exp((1 - u) * math.log(a[2]) + u * math.log(b[2])); k = (a[2] - w) / (a[2] - b[2]) if a[2] != b[2] else 0
    x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
    h = max(t - 2.65, 0) * .0026; return (x + 150 * h, y + 460 * h, w * (1 - h))
def swal(t):
    """shot 13: on the medium's clock, then a slow close that brings her shut eyes toward the peak head (her head stays under 30 %): the 1.65x between the drawings cannot be closed without a fast zoom"""
    a = anchored('E', ZM(t), *MED_A); u = min(max((t - 30.90) / 1.15, 0), 1); u = u * u * (3 - 2 * u); w = a[2] * (1 - u) + 830 * u
    return (a[0] * (1 - u), a[1] * (1 - u) + 64 * u, w)
def tilt(t):
    """shot 7: rail to plug, eases out by 15.95, then only a very slow push: the hold still moves"""
    u = min(max((t - 13.76) / 2.19, 0), 1); e = math.sin(u * math.pi / 2)
    y, x, w = 40 + 352 * e, 60 + 60 * e, 720.0
    h = max(t - 15.95, 0) / 1.1 * .012; return (x + 500 * h * .7, y + 1050 * h * .7, w * (1 - h))       # around the plug
# shot 14 is D4's peak: the N4-PEAK drawing and set, unchanged but for one whole-frame gain, on this audio. Space N4 = ekonte px, plate 3x
ROOM = ''                                          # his call 2026-11-05: the old room stays, the viewer watches her face
PK_GAIN = np.float32((1, 1, 1)) if os.path.exists(ROOM) else np.float32((.97, 1.02, 1.07))            # B G R, plate and every patch alike: skin already matches the new frames, the room does not, and more would clip her skin
def pk_prep():
    """D4's patches into build/e1-states as k-<name>, tear tiers as D4's tear_tiers, all through the one gain"""
    d = os.path.join(PRJ, 'video-lip', 'mouths', 'N4-PEAK'); bx, by = json.load(open(os.path.join(d, 'box.json')))['box'][:2]
    g = lambda a: np.clip(a.astype(np.float32) * PK_GAIN, 0, 255).astype(np.uint8)
    def squash(p, s, c0=(660, 1265), c1=(774, 1225)):
        """the lips closed toward the line through their corners: geometry only, so a narrower shape stays one clean drawing"""
        h, w = p.shape[:2]; ym, xm = np.mgrid[0:h, 0:w].astype(np.float32); t = (xm + bx - c0[0]) / (c1[0] - c0[0]); Ln = c0[1] + (c1[1] - c0[1]) * t; dd = ym + by - Ln
        f_ = np.clip(1 - np.abs(dd) / 64, 0, 1); f_ = f_ * f_ * (3 - 2 * f_) * np.minimum(np.clip(1.15 - np.abs(t - .5) * 1.5, 0, 1) * 2, 1)
        return cv2.remap(p, xm, (Ln + dd / (1 - (1 - s) * f_) - by).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    def full(p):
        """the smile drawing at full strength: D4 laid it at 55 % over the closed lips, which left two sets of lips"""
        q = p.copy(); q[..., 3] = np.clip(p[..., 3].astype(np.float32) / p[..., 3].max() * 255, 0, 255).astype(np.uint8); return q
    rd_ = lambda n: cv2.imread(os.path.join(d, n + '.png'), cv2.IMREAD_UNCHANGED)
    for n, p in [(n, rd_(n)) for n in ('press', 'aa', 'ee', 'blink', 'blink-wet', 'squeeze-wet', 'smile-lids')] + [('smile', full(rd_('smile'))), ('half', squash(rd_('ee'), .62)), ('ta', squash(rd_('ee'), .50))]:
        p[..., :3] = g(p[..., :3]); cv2.imwrite(os.path.join(ST, f'k-{n}.png'), p); BOXES[f'k-{n}'] = [bx / 3, by / 3]
    w = cv2.imread(os.path.join(UP, 'N4-11-C-E.png')); m = cv2.imread(os.path.join(UP, 'N4-11-tear-reveal.png'), 0); ys, xs = np.nonzero(m); x0, x1, y0, y1 = xs.min() - 8, xs.max() + 8, ys.min() - 8, ys.max() + 8
    for k in range(1, 9):
        a = ((m > 0) & (m <= 255 * k / 8)).astype(np.float32)[y0:y1, x0:x1]; a = cv2.GaussianBlur(a, (0, 0), 1.1)
        if k == 8: a = cv2.GaussianBlur(((m > 0).astype(np.float32))[y0:y1, x0:x1], (0, 0), 0.8)
        cv2.imwrite(os.path.join(ST, f'k-tear{k}.png'), np.dstack([g(w[y0:y1, x0:x1]), np.clip(a * 255, 0, 255).astype(np.uint8)])); BOXES[f'k-tear{k}'] = [x0 / 3, y0 / 3]
pk_prep()
PK_W0, PK_W1 = 468.0, 390.0                        # zoom 1.00 to 1.20: full plate width, lamp and table in frame to the end
PK_C0, PK_C1 = (0.0, 0.0), (76.0, 55.0)            # toward the lamp side: her head stays whole
def peakcrop(t):
    """shot 14: one constant slow push, no key inside it, running on through the fade"""
    u = min(max((t - 31.90) / 14.60, 0), 1); w = PK_W0 * (PK_W1 / PK_W0) ** u; k = (PK_W0 - w) / (PK_W0 - PK_W1)
    return (PK_C0[0] + (PK_C1[0] - PK_C0[0]) * k, PK_C0[1] + (PK_C1[1] - PK_C0[1]) * k, w)
# lip flap, frames. Spans from the takes' loudness per frame (peak-test-A at 34.00 = frame 1020; mummy-s4-call at 23.70 = frame 711). press before each b, closed in every pause.
def span(base, *parts):
    return {base + k: st for a, b, st in parts for k in range(a, b + 1)}
PEAK_M = {**span(0, (967, 977, 'press'), (985, 990, 'press'), (1002, 1011, 'half')),               # two sobs, the breath in
    **span(1020, (3, 3, 'press'), (4, 11, 'ee'), (31, 31, 'press'), (32, 37, 'ee'), (52, 52, 'press'), (53, 59, 'aa'), (60, 62, 'half'), (77, 77, 'press'), (78, 88, 'aa'), (89, 91, 'half'),      # Be.. be.. bai.. bai..
           (118, 119, 'press'), (120, 122, 'half'), (123, 124, 'press'), (125, 126, 'half'), (127, 128, 'press'), (129, 130, 'half'), (131, 132, 'press'), (133, 143, 'ee'), (144, 149, 'half'), (150, 152, 'press'),   # b.. b.. b.. be
           (165, 165, 'press'), (166, 176, 'ee'), (177, 178, 'press'), (179, 206, 'ee'), (207, 208, 'half'), (228, 239, 'ta'), (240, 243, 'half'))}                                 # the held be, ..ta narrow and open through its end. Everything else: the plate's own closed mouth
CALL_M = span(711, (3, 4, 'slight'), (5, 10, 'open'), (11, 14, 'slight'), (40, 41, 'slight'), (42, 49, 'open'), (50, 54, 'slight'))
def flap(seq, names, a, b, pre):
    """one patch per state, stepped on the frames it is on"""
    out = []
    for n in names:
        ev, on = [], False
        for fr in range(a, b):
            w = seq.get(fr) == n
            if w != on: ev.append((f(fr), 0, 1 if w else 0)); on = w
        out.append(PT(pre + n, *ev))
    return out
PEAK_LAYERS = ([L('N4-PEAK-dry')] + flap(PEAK_M, ('press', 'aa', 'ee', 'half', 'ta'), 950, 1346, 'k-') + [PT(f'k-tear{k + 1}', (32.85 + 1.10 * k / 8, f(4), 1)) for k in range(8)]
    + [PT('k-blink', (-1, 0, 1), (32.80, f(3), 0))]                                         # opens from S13's shut eyes, dry; then the tear
    + [PT('k-' + n, (a, f(d), 1), (b, f(d), 0)) for n, a, b, d in (('blink-wet', 35.45, 35.60, 2), ('squeeze-wet', 36.58, 37.03, 3), ('blink-wet', 37.38, 37.53, 2), ('blink-wet', 42.60, 42.75, 2))]
    + [PT('k-smile', (44.10, f(4), 1)), PT('k-smile-lids', (44.10, f(20), 1))])
SHOTS = [
    dict(n='S01', sp='E', a=0.00, b=2.90, join=0, cropf=wide_in, layers=[L('W-wide')], beat='night wide, rising out of Scene 2: time has passed'),
    dict(n='MED', sp='E', a=2.90, b=21.40, b1=21.40, join=8, ease='none', layers=MED_LAYERS, keys=[(None, *anchored('E', ZM(2.90 - f(7)), *MED_A)), (None, *anchored('E', ZM(21.40 + f(7)), *MED_A))],
         beat='shots 2, 4, 5, 6, 8, 9: one camera, her face changes inside it'),
    dict(n='S03a', sp='E', a=4.40, b=5.43, join=2, out=2, ease='none', layers=[L('I3a-bowl')], keys=push('E', 1.02, 1.07, (0.47, 0.58)), beat='the tablet in the bowl'),
    dict(n='S03b', sp='E', a=5.93, b=7.40, join=2, out=8, ease='none', layers=[L('I3b-glass')], keys=push('E', 1.00, 1.06, (0.5, 0.52)), beat='the glass from above, dry'),
    dict(n='S07', sp='E', a=14.00, b=16.80, join=2, out=12, cropf=tilt, layers=[L('I7-socket')], beat='down the cord to the plug, the empty socket; eases out and holds'),
    dict(n='S10', sp='E', a=21.40, b=23.20, join=0, ease='none', layers=[L('I10-feet-a'), L('I10-feet-b', (f(652), f(5), 1), (22.60, f(8), 0))], keys=push('E', 1.00, 1.03, (0.5, 0.45)), beat='far foot pushes (heel 21.90), settles (22.65)'),
    dict(n='S11', sp='E', a=23.20, b=27.40, join=8, ease='none', layers=[L('C-call-cord')] + flap(CALL_M, ('slight', 'open'), 696, 822, 'cm-'), keys=push('E', 1.00, 1.02, (0.70, 0.40)), beat='Be.. be.. to the dark door, then silence on the same frame'),
    dict(n='S12', sp='E', a=27.40, b=29.10, join=12, ease='none', layers=[L('I12-pick')], keys=push('E', 1.00, 1.05, (0.40, 0.50)), beat='the far hand picks the tablet'),
    dict(n='S13', sp='E', a=29.10, b=32.00, join=2, cropf=swal, layers=[L('S13a'), PT('s13b', (29.83, f(4), 1), (30.40, f(4), 0), (30.54, f(4), 1), (31.30, f(8), 0)), PT('lips-full', (-1, 0, 1), (f(896), f(3), 0))],
         beat='the tablet at her lips, held clean to frame 896, a 3 frame join to the head back, dry swallow; closes toward the peak head'),
    dict(n='S14', sp='N4', a=32.00, b=46.25, join=3, cropf=peakcrop, layers=PEAK_LAYERS, beat='one head, one push: breaks, cry, word, stop, smile'),
    dict(n='S15', sp='E', a=46.25, b=49.10, join=24, ease='none', layers=[L('W15-end')], keys=push('E', 1.00, 1.035, (0.25, 0.50)), beat='much later; she is awake, turned to the dark door'),
]
# ---------------------------------------------------------------- Scene 5 (DIRECTOR-S5 section 6; crops ART-MAP-S5, t = scene seconds)
BEAM = dict(apex=(395, 815), a0=84.0, a1=6.0, t0=8.22, step=2, n=9)     # image px; the lit edge, degrees below the horizontal: it rises from the floor to the bag
S5 = [
    dict(n='N5-01', sp='N51', a=0.00, b=1.80, join=10, ease='none', layers=[L('N5-01a'), L('N5-01b', (0.50, f(10), 1))],
         keys=[(None, 0, 130, 864), (None, 25, 200, 815)], beat='dark hall, pool, bag corner; the front door opens'),
    dict(n='N5-02', sp='N5', a=1.80, b=3.40, join=2, ease='none', layers=[L('N5-02')], keys=[(None, 100, 30, 842), (None, 140, 50, 790)],
         beat='mid-step toward us, on his phone, about to step into her light'),
    dict(n='N5-03', sp='N53', a=3.40, b=7.10, join=0, ease=('sine.out', 'sine.in'), layers=[L('N5-03b'), L('N5-03a', (4.02, f(8), 1))],   # the camera carries all but his front shoe out; the 4.40 crop (door at 50 %) still has it, so only that clears, at the edge, on the move
         keys=[(None, 0, 0, 864), (4.40, 237, 0, 864), (None, 257, 29, 823)], beat='the camera lets him go and settles on her door; hard cut on the impact'),
    dict(n='N5-04', sp='N5', a=7.10, b=8.10, join=0, ease='none', layers=[L('N5-04')], keys=[(None, 80, 0, 864), (None, 89, 15, 847)], beat='THE FALL (the one hard cut)'),
    dict(n='N5-05', sp='N5', a=8.10, b=9.20, join=4, ease='none', layers=[dict(beam=True)], keys=[(None, 10, 0, 864), (None, 22, 22, 840)],
         beat='he sits, the torch beam swings to the bag'),
    dict(n='N5-06', sp='N5', a=9.20, b=10.50, join=2, ease='none', layers=[L('N5-06')], keys=[(None, 80, 0, 864), (None, 105, 45, 815)], beat='the stamped hand takes the lens end'),
    dict(n='N5-07', sp='N5', a=10.50, b=12.40, join=8, ease='sine.out', layers=[L('n45-N5-07-named')],
         keys=[(None, 80, 69, 825), (11.80, 92, 92, 793)], beat='the camcorder: Sourabh, 2 saal; settled for the last 0.6 s'),
    dict(n='N5-08', sp='N5', a=12.40, b=13.90, join=8, ease='none', layers=[L('N5-08')], keys=[(None, 100, 30, 842), (None, 125, 50, 790)],
         beat='same framing as N5-02: no smile, his own door'),
]
for s in S5:
    s['a'] += T5; s['b'] += T5
    s['keys'] = [(k[0] + T5 if k[0] is not None else None, *k[1:]) for k in s['keys']]
    for l in s['layers']:
        if 'ev' in l: l['ev'] = [(e[0] + T5, e[1], e[2]) for e in l['ev']]
SHOTS = (S5 if S5ONLY else SHOTS + S5)
# E6: the moves keep E5's key times (E5's a0 and b1 below), so a shorter join only shows less of the same move and a longer one holds its end key
E5_AB = {'MED': (2.90 - f(7), 21.40 + f(7)), 'S03a': (4.40 - f(7), 5.43 + f(4)), 'S03b': (5.93 - f(4), 7.40 + f(7)), 'S10': (21.40 - f(7), 23.20 + f(7)),
         'S11': (23.20 - f(7), 27.40 + f(7)), 'S12': (27.40 - f(7), 29.10 + f(6)), 'S15': (46.25 - f(3), 49.10), 'N5-01': (T5, T5 + 1.80 + f(2)), 'N5-02': (T5 + 1.80 - f(2), T5 + 3.40 + f(2)),
         'N5-03': (T5 + 3.40 - f(2), T5 + 7.10), 'N5-04': (T5 + 7.10, T5 + 8.10 + f(3)), 'N5-05': (T5 + 8.10 - f(3), T5 + 9.20 + f(3)), 'N5-06': (T5 + 9.20 - f(3), T5 + 10.50 + f(3)),
         'N5-07': (T5 + 10.50 - f(3), T5 + 12.40 + f(4)), 'N5-08': (T5 + 12.40 - f(4), T5 + 13.90)}
for s in SHOTS:
    if 'keys' in s and s['n'] in E5_AB:
        ks = s['keys']; t0, t1 = E5_AB[s['n']]
        if ks[0][0] is None: ks[0] = (t0, *ks[0][1:])
        if ks[-1][0] is None: ks[-1] = (t1, *ks[-1][1:])

# dips on the black layer: (start, seconds, from, to)
DIPS = [(0.00, 1.00, 0.95, 0.0),                                  # up out of C17's last dip, slowly: the time-passing change
        (32.00 - f(1.5), f(1.5), 0.0, 0.82), (32.00, f(1.5), 0.82, 0.0),   # shot 13 to 14: E6 FAST 3, E5's 0.6 s dip shortened to the 3 frame join, same centre
        (45.70, 0.55, 0.0, 0.84), (46.25, 0.45, 0.84, 0.0),       # shot 14 to 15: her light goes down slowly (not to black), the two cross at the dim point, 1.0 s in all
        (48.65, 0.45, 0.0, 1.0), (T5, 0.30, 1.0, 0.0),            # the 0.6 s dip out of Scene 4; the hall comes up in 9 frames
        (T5 + 8.10 - f(2), f(2), 0.0, 0.60), (T5 + 8.10, f(2), 0.60, 0.0),   # E6 FAST 4: E5's 14 frame dip shortened to the 4 frame join, low point still 8.10 (torch click)
        (T5 + 13.30, 0.60, 0.0, 1.0)]                             # into Scene 6, inside the shot

# ---------------------------------------------------------------- exports
def e_of(s):
    """export factor: the tightest crop stays at 1.25 plate px per output px or better"""
    W, H, U = SPACE[s['sp']]
    wmin = min(k[3] for k in s['keys'])
    e = 1.25 * 1080 / (wmin * U)
    return 1.0 if e <= 1.08 else e
def write_plate(im, name, e):
    if e != 1.0: im = cv2.resize(im, None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC if e > 1 else cv2.INTER_AREA)
    cv2.imwrite(os.path.join(IMG, name + '.jpg'), im, [cv2.IMWRITE_JPEG_QUALITY, 95])
    return im.shape[1], im.shape[0]
S5_GAIN, S5_KNEE, S5_SLOPE = np.float32((.97, .87, .79)), 130, .65      # B G R. Scene 5's one grade: the same numbers on every pixel of every plate, no masks: less exposure and warmth, highlights eased
def s5_grade(im):
    a = im.astype(np.float32) * S5_GAIN
    return np.clip(np.where(a > S5_KNEE, S5_KNEE + (a - S5_KNEE) * S5_SLOPE, a), 0, 255).astype(np.uint8)
def plate(p):
    if p == 'N4-PEAK-dry':
        if os.path.exists(ROOM): return cv2.resize(cv2.imread(ROOM), (1404, 2496), interpolation=cv2.INTER_CUBIC)
        return np.clip(plate0(p).astype(np.float32) * PK_GAIN, 0, 255).astype(np.uint8)
    return s5_grade(plate0(p)) if p.startswith(('N5-', 'n45-N5')) else plate0(p)
def plate0(p):
    if p == 'n45-N5-07-named':                                  # lettering baked on the plate: one image, one transform
        a = cv2.imread(os.path.join(UP, 'N5-07.png')).astype(np.float32); o = cv2.imread(os.path.join(UP, 'N5-07-name.png'), cv2.IMREAD_UNCHANGED).astype(np.float32)
        m = o[..., 3:] / 255
        return np.clip(a * (1 - m) + o[..., :3] * m, 0, 255).astype(np.uint8)
    return cv2.imread(up_of(p))
def beam_steps(e):
    """N5-05: the #7 plate under a darkened copy; the lit part follows a soft wedge from the phone. Whole plates stepped on twos, nothing warps"""
    a = s5_grade(cv2.imread(os.path.join(UP, 'N5-05.png'))).astype(np.float32); h, w = a.shape[:2]; U = 2.0
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); ax, ay = BEAM['apex'][0] * U, BEAM['apex'][1] * U
    ang = np.degrees(np.arctan2(y - ay, x - ax)); dist = np.hypot(x - ax, y - ay)
    reg = np.clip((x - 400 * U) / (120 * U), 0, 1) * np.clip((y - 660 * U) / (90 * U), 0, 1) * np.clip(dist / (46 * U), 0, 1) * np.clip((1400 * U - y) / (170 * U), 0, 1)   # right of the phone, above the near floor; his body stays
    dark = a * np.float32((.66, .50, .46))
    out = []
    for k in range(BEAM['n']):
        u = k / (BEAM['n'] - 1); u = u * u * (3 - 2 * u); c = BEAM['a0'] + (BEAM['a1'] - BEAM['a0']) * u
        lit = np.clip((ang - c + 12) / 24, 0, 1); lit = lit * lit * (3 - 2 * lit)                # one sided: what the beam has reached stays lit, so no dark band follows it
        if k == BEAM['n'] - 1: lit = np.ones_like(lit)
        d = (reg * (1 - lit))[..., None]
        im = (a * (1 - d) + dark * d).astype(np.uint8); n = f'e1-beam{k}'
        out.append((n, write_plate(im, n, e)))
    return out
def main():
    if os.path.isdir(IMG): shutil.rmtree(IMG)
    for d in (IMG, AUD, os.path.join(VID, 'compositions')): os.makedirs(d, exist_ok=True)
    html, tl, log, missing = [], [], [], []
    T = lambda t: t - OFF
    for k, s in enumerate(SHOTS):
        sid = f'{SID}-{s["n"].lower()}'; sp = s['sp']; W, H, U = SPACE[sp]
        nxt = SHOTS[k + 1] if k + 1 < len(SHOTS) else None
        if s.get('out') or 'b1' in s: nxt = None
        a0 = s['a'] - (f(s['join']) / 2 if s['join'] else 0)
        b1 = s.get('b1') or s['b'] + (f(s['out']) / 2 if s.get('out') else f(nxt['join']) / 2 if nxt and nxt['join'] else 0)
        if 'cropf' in s:
            s['keys'] = [(None, *s['cropf'](fr / FPS)) for fr in range(round(a0 * FPS), round(b1 * FPS) + 1)]
        e = e_of(s); sc = U * e
        cw, ch = int(round(W * sc)), int(round(H * sc))           # the kb layer's own size
        kx = lambda key: (1080 / (key[3] * sc), key[1], key[2])
        def xf(key):
            z, x, y = kx(key); return dict(scale=round(z, 5), x=round(-x * sc * z, 2), y=round(-y * sc * z, 2))
        for key in s['keys']:
            assert key[1] > -0.51 and key[2] > -0.51 and key[1] + key[3] <= W + .51 and key[2] + key[3] * 16 / 9 <= H + .51, (s['n'], key)
            assert 1080 / (key[3] * sc) < 1.0, (s['n'], 'kb scale over 1')
        layers = []
        for i, l in enumerate(s['layers']):
            lid = f'{sid}-l{i}'
            if l.get('beam'):
                for j, (n, (pw, ph)) in enumerate(beam_steps(e)):
                    layers.append(f'<img class="pl" id="{sid}-b{j}" src="assets/img/{n}.jpg" alt="" style="width:{cw}px;height:{ch}px" />')
                    if j: tl.append(f'init(P("{sid}-b{j}"), {{ opacity: 0 }});')
                    if j:
                        tl.append(f'tl.set(P("{sid}-b{j}"), {{ opacity: 1 }}, {T(T5 + BEAM["t0"] + f(BEAM["step"] * j)):.4f});')
                continue
            if 'pt' in l:                                         # a patch: cut piece of the plate at its true place
                nm = l['pt']; pim = cv2.imread(os.path.join(ST, nm + '.png'), cv2.IMREAD_UNCHANGED); bx, by = BOXES[nm]
                pim = cv2.resize(pim, None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC if e > 1 else cv2.INTER_AREA) if e != 1.0 else pim
                fn = f'{s["n"]}-{nm}'; cv2.imwrite(os.path.join(IMG, fn + '.png'), pim); idn = f'{lid}-p'
                layers.append(f'<img class="tt" id="{idn}" src="assets/img/{fn}.png" alt="" style="left:{bx * sc:.1f}px;top:{by * sc:.1f}px;width:{pim.shape[1]}px;height:{pim.shape[0]}px" />')
                prev = 1 if l['ev'] and l['ev'][0][0] < 0 else 0
                tl.append(f'init(P("{idn}"), {{ opacity: {prev} }});')
                for t, d, v in l['ev']:
                    if t < 0: continue
                    if d == 0: tl.append(f'tl.set(P("{idn}"), {{ opacity: {v} }}, {max(T(t) - EPS, 0):.4f});')
                    else: tl.append(f'tl.fromTo(P("{idn}"), {{ opacity: {prev} }}, {{ opacity: {v}, duration: {d:.4f}, ease: "sine.inOut", immediateRender: false }}, {T(t):.4f});')
                    prev = v
                continue
            p = l['p']
            im = plate(p); assert im is not None, p
            write_plate(im, f'{s["n"]}-{i}-{p}', e)
            mh = ''
            layers.append(f'<div class="pl" id="{lid}" style="width:{cw}px;height:{ch}px"><img src="assets/img/{s["n"]}-{i}-{p}.jpg" alt="" style="width:{cw}px;height:{ch}px;display:block" />{mh}</div>')
            if i:
                tl.append(f'init(P("{lid}"), {{ opacity: 0 }});')
                prev = 0
                for t, d, v in l['ev']:
                    tl.append(f'tl.fromTo(P("{lid}"), {{ opacity: {prev} }}, {{ opacity: {v}, duration: {d:.4f}, ease: "sine.inOut", immediateRender: false }}, {T(t):.4f});'); prev = v
        html.append(f'<div class="shot" id="{sid}"><div class="kb" id="{sid}-kb" style="width:{cw}px;height:{ch}px">{"".join(layers)}</div></div>')
        tl.append(f'// {s["n"]}: {s["beat"]}')
        if T(s['a']) <= 0:
            tl.append(f'init(P("{sid}"), {{ opacity: 1 }});')
        else:
            tl.append(f'init(P("{sid}"), {{ opacity: 0 }});')
            if s['join']:
                tl.append(f'tl.to(P("{sid}"), {{ opacity: 1, duration: {f(s["join"]):.4f}, ease: "none" }}, {T(a0):.4f});')
            else:
                tl.append(f'tl.set(P("{sid}"), {{ opacity: 1 }}, {T(s["a"]):.4f});')
        if s.get('out'):
            tl.append(f'tl.fromTo(P("{sid}"), {{ opacity: 1 }}, {{ opacity: 0, duration: {f(s["out"]):.4f}, ease: "none", immediateRender: false }}, {T(s["b"] - f(s["out"]) / 2):.4f});')
        elif k + 1 < len(SHOTS): tl.append(f'tl.set(P("{sid}"), {{ opacity: 0 }}, {T(b1) + 0.04:.4f});')
        if 'cropf' in s:                                          # a crop per frame (seek safe)
            v = xf((None, *s['cropf'](a0))); tl.append(f'init(P("{sid}-kb"), {json.dumps(v)});')
            for fr in range(round(a0 * FPS), round(b1 * FPS) + 1):
                v = xf((None, *s['cropf'](fr / FPS))); tl.append(f'tl.set(P("{sid}-kb"), {json.dumps(v)}, {max(T(fr / FPS) - EPS, 0):.4f});')
        else:
            ks = s['keys']; times = [k_[0] if k_[0] is not None else (a0 if i == 0 else (b1 if i == len(ks) - 1 else None)) for i, k_ in enumerate(ks)]
            eases = s['ease'] if isinstance(s['ease'], tuple) else (s['ease'],) * (len(ks) - 1)
            v0 = xf(ks[0]); tl.append(f'init(P("{sid}-kb"), {json.dumps(v0)});')
            for i in range(len(ks) - 1):
                va, vb = xf(ks[i]), xf(ks[i + 1])
                tl.append(f'tl.fromTo(P("{sid}-kb"), {json.dumps(va)}, {{ ...{json.dumps(vb)}, duration: {times[i + 1] - times[i]:.4f}, ease: "{eases[i]}", immediateRender: false }}, {T(times[i]):.4f});')
        log.append(dict(n=s['n'], a=round(s['a'], 3), b=round(s['b'], 3), a0=round(a0, 3), b1=round(b1, 3), e=round(e, 3), join_frames=s['join'], beat=s['beat'],
                        panels=[l.get('p') or l.get('pt') or next(k_ for k_ in l if k_ != 'ev') for l in s['layers']], peak=round(s['keys'][0][3] / s['keys'][-1][3], 3)))
    dips = sorted(d for d in DIPS if d[0] >= OFF - 1e-6)
    first = dips[0][2] if abs(T(dips[0][0])) < 1e-6 else 0
    tl.append(f'init(P("{SID}-dip"), {{ opacity: {first} }});')
    for t, d, u, v in dips:
        tl.append(f'tl.fromTo(P("{SID}-dip"), {{ opacity: {u} }}, {{ opacity: {v}, duration: {d:.4f}, ease: "sine.inOut", immediateRender: false }}, {T(t):.4f});')
    NL = '\n          '
    comp = f'''<!doctype html>
<html>
  <head>
    <meta charset="UTF-8" />
  </head>
  <body>
    <template>
      <style>
        [id="{SID}-root"] {{ position: absolute; inset: 0; background: #000; }}
        .stage {{ position: absolute; inset: 0; overflow: hidden; }}
        .shot {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }}
        .kb {{ position: absolute; left: 0; top: 0; transform-origin: 0 0; }}
        .pl {{ position: absolute; left: 0; top: 0; display: block; }}
        .tt {{ position: absolute; display: block; }}
        .gr {{ position: absolute; inset: 0; pointer-events: none; }}
      </style>
      <div id="{SID}-root" data-composition-id="{SID}" data-width="1080" data-height="1920">
        <div class="stage">
{chr(10).join(html)}
        </div>
        <div class="gr" style="background:#000" id="{SID}-dip"></div>
      </div>
      <script>
        window.__timelines = window.__timelines || {{}};
        (function () {{
          const P = (id) => document.querySelector('[id="' + id + '"]');
          const tl = gsap.timeline({{ paused: true }});
          const init = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};
          {NL.join(tl)}
          tl.set({{}}, {{}}, {DUR:.3f});
          window.__timelines["{SID}"] = tl;
        }})();
      </script>
    </template>
  </body>
</html>
'''
    open(os.path.join(VID, 'compositions', f'{SID}.html'), 'w').write(comp)
    index = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>everyday-ai-totli-zabaan-hi Scenes 4 and 5 E6</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.3f}" data-width="1080" data-height="1920">
<div id="sc-{SID}" data-composition-id="{SID}" data-composition-src="compositions/{SID}.html" data-start="0" data-duration="{DUR:.3f}" data-track-index="2" data-width="1080" data-height="1920"></div>
<audio id="mix" src="assets/audio/mix.wav" data-start="0" data-duration="{DUR:.3f}" data-track-index="20" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''
    open(os.path.join(VID, 'index.html'), 'w').write(index)
    wav = next((sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == '--wav'), None) or next(iter(sorted(glob.glob(os.path.join(PRJ, 'audio-s4-s5', 'mix-S4S5v6.wav')))), None)
    if wav and not S5ONLY:
        shutil.copyfile(wav, os.path.join(AUD, 'mix.wav'))
    else:
        wav = None
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f'{DUR:.3f}', '-c:a', 'pcm_s16le', os.path.join(AUD, 'mix.wav')], check=True)
    for fn in ('hyperframes.json', 'package.json'):
        shutil.copyfile(os.path.join(PRJ, 'video', fn), os.path.join(VID, fn))
    json.dump(dict(id='video-e6', name='video-e6', createdAt='2026-11-05T00:00:00.000Z'), open(os.path.join(VID, 'meta.json'), 'w'))
    json.dump(log, open(os.path.join(HERE, 'e6-shots.json'), 'w'), indent=1)
    for l in log: print(l['n'], l['a'], round(l['b'] - l['a'], 2), 'E', l['e'], 'push', l['peak'], l['panels'])
    print('audio:', wav or 'silence')

if __name__ == '__main__':
    main()
