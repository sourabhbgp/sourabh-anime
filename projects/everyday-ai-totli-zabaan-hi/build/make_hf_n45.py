"""Reel eight, Scenes 4 and 5: its own HyperFrames project video-n45/ (2026-11-05). Scenes 1 and 2 are not touched.

Plans: board/DIRECTOR-S4.md v5, board/DIRECTOR-S5.md rev 3, crops from board/ART-MAP-S5.md. Notes: render/N45-NOTES.md.
Time base: t = film - 49.90. Scene 4 is t 0.00 to 46.40, Scene 5 is t 46.40 to 60.30 (Scene 5 plan time + 46.40, as audio-s4-s5/ D4).
render/n45-pic.mp4 joins to the first 49.90 s of render/s1-test-C17.mp4: C17 ends on its 0.95 dip, frame 0 here starts at the same dark.

Run from the repo root:
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_hf_n45.py [--s5-only] [--wav path]
  cd projects/everyday-ai-totli-zabaan-hi/video-n45 && npx --yes hyperframes@0.8.78 lint
  npx --yes hyperframes@0.8.78 render --quality high --output ../render/n45-pic.mp4
--s5-only: Scene 5 alone at t 0 (draft, render/n45-s5-draft.mp4). --wav: the mix, else audio-s4-s5/*final*.wav, else silence.

Method: every plate sits at its own size inside the shot's kb layer and the kb layer is only ever scaled DOWN (a layer with an
opacity tween is rastered at layout size), so a zoom never softens. Camera = pixel crops in the scene's ekonte pixels; a shot's
panels share one plate, so there is no registration and nothing but the whole plate moves. All joins are centred on the cut time.
"""
import glob, json, math, os, shutil, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE)
UP = os.path.join(HERE, 'up'); LIP = os.environ.get('N45_LIP') or os.path.join(PRJ, 'video-lip', 'mouths')
VID = os.path.join(PRJ, 'video-n45'); IMG = os.path.join(VID, 'assets/img'); AUD = os.path.join(VID, 'assets/audio')
S5ONLY = '--s5-only' in sys.argv
SID, FPS, T5, DUR_ALL = 'n45', 30, 46.40, 60.30
OFF = T5 if S5ONLY else 0.0
DUR = DUR_ALL - OFF
f = lambda n: n / FPS

# ---------------------------------------------------------------- plates
# scene pixel space: ekonte px. U = build/up px per ekonte px. E = extra factor on export, so the kb scale stays under 1.
SPACE = {'N4': (468, 832, 3.0), 'N5': (1024, 1536, 2.0), 'N53': (1124, 1536, 2.0), 'N51': (1024, 1672, 2.0)}
FIX = os.path.join(HERE, 'n45-fix')                # D2 local fixes (make_n45_fix.py): read first
def up_of(p):
    q = os.path.join(FIX, p + '.png')
    return q if os.path.exists(q) else os.path.join(UP, p + '.png')
def has(p):
    return os.path.exists(os.path.join(UP, p + '.png'))
def anchored(sp, z, ax, ay):
    """crop at zoom z that keeps the point (ax, ay) of the plate fixed"""
    W, H, _ = SPACE[sp]; w = W / z
    return (ax * (W - w), ay * (H - w * 16 / 9), w)
def L(p, *ev):
    """a layer: plate name and opacity events (start, seconds, value)"""
    return dict(p=p, ev=list(ev))
def df(t, frames):
    """a crossfade of so many frames centred on t, to full"""
    return (t - f(frames) / 2, f(frames), 1)

# ---------------------------------------------------------------- Scene 4 (DIRECTOR-S4 v5 section 6, t = scene seconds, film = 49.90 + t)
MED = (0.10, 0.95)                                 # HOME anchor: her face stays whole
def push(sp, z0, z1, a):
    return [(None, *anchored(sp, z0, *a)), (None, *anchored(sp, z1, *a))]
def home(a, b):
    """HOME: one push on the scene clock across all visits, 1.00 at 5.70 to 1.08 at 19.50"""
    z = lambda t: 1 + .08 * (t - 5.70) / 13.80
    return push('N4', z(a), z(b), MED)
C_ANCHOR = (0.436, 0.51)                           # the fixed point of the boxes in board/ekonte/N4-C-windows.png (measured)
C_ZOOM = [(21.30, 1.10), (22.70, 1.15), (24.50, 1.21), (25.70, 1.30), (30.30, 1.48), (30.90, 1.50), (34.60, 1.65), (35.40, 1.68),
          (37.80, 1.80), (39.10, 1.81), (42.30, 1.82)]
TEAR = (25.40, 26.60, 8)
# the one face: PEAK drawing, mouth set video-lip/mouths/N4-PEAK (lips above the jaw only). None = the plate's own tremble mouth. (t0, t1, state)
CRY1, CRY2, WORD = 25.70, 30.90, 35.40            # takes start at film 75.60, 80.80, 85.30
def said(at, parts):
    return [(at + a, at + b, st) for a, b, st in parts]
PEAK_MOUTH = (
    [(24.50 + k * .34, 24.50 + k * .34 + .17, 'closed') for k in range(3)]                 # chin trembles: closed and the plate's own mouth
    + said(CRY1, [(-.03, 0, 'press'), (0, .28, 'aa'), (1.30, 1.33, 'press'), (1.33, 1.83, 'aa'), (2.30, 2.33, 'press'), (2.33, 2.73, 'aa'), (3.47, 3.50, 'press'), (3.50, 3.93, 'ee'), (4.20, 4.23, 'press'), (4.23, 4.60, 'ee')])
    + said(CRY2, [(.10, .13, 'press'), (.13, .43, 'ee'), (1.00, 1.03, 'press'), (1.03, 1.27, 'ee'), (1.77, 1.80, 'press'), (1.80, 2.00, 'aa'), (2.00, 2.13, 'ee'), (2.54, 2.57, 'press'), (2.57, 2.90, 'aa'), (2.90, 3.07, 'ee')])
    + said(WORD, [(.50, .53, 'press'), (.53, .63, 'ee'), (.69, .78, 'ee'), (1.12, 1.15, 'press'), (1.15, 1.28, 'ee'), (1.36, 1.69, 'aa')])
    + [(37.80, 42.80, 'closed')])
PEAK_EYES = [('blink', 22.70, 24.50, 3), ('blink-wet', 28.30, 28.50, 2), ('squeeze-wet', 33.50, 33.95, 3), ('blink-wet', 35.10, 35.30, 2), ('blink-wet', 38.40, 38.60, 2)]   # patch, shut, open, fade frames
SMILE = (39.10, 20)                                # smile and lids fade in over 20 frames, no blink after
SHOTS = [
    dict(n='N4-01', sp='N4', a=0.00, b=2.40, join=0, ease='none', layers=[L('N4-01-day'), dict(eyes='N4-01-closed-day', base='N4-01-day', ev=[(1.40, 0.40, 1)])],
         tint=True, keys=push('N4', 1.00, 1.015, (0.25, 0.35)), beat='where we left her; the light goes down; her eyes close at 1.4'),
    dict(n='N4-02', sp='N4', a=2.40, b=4.40, join=8, ease='none', layers=[L('N4-02-adapter'), L('N4-02-out', df(2.90, 6)), L('N4-02-charger', df(3.60, 6))],
         keys=push('N4', 1.00, 1.03, (0.6, 0.6)), beat='dusk: the plug out, the charger in'),
    dict(n='N4-03', sp='N4', a=4.40, b=5.70, join=8, ease='none', layers=[L('N4-01-night'), dict(eyes='N4-01-closed-night', base='N4-01-night', ev=[(-1, 0, 1), (4.82, f(6), 0)])],
         keys=push('N4', 1.015, 1.03, (0.25, 0.35)), beat='night; her eyes open at 4.90'),
    dict(n='N4-04', sp='N4', a=5.70, b=6.70, join=6, ease='none', layers=[L('N4-H-glass')], keys=home(5.70, 6.70), beat='HOME: head rolled down, eyes on the glass'),
    dict(n='N4-05', sp='N4', a=6.70, b=7.90, join=3, ease='none', layers=[L('N4-G-view')], keys=push('N4', 1.00, 1.03, (0.6, 0.55)), beat='her view: the steel glass, dry'),
    dict(n='N4-06', sp='N4', a=7.90, b=8.80, join=3, ease='none', layers=[L('N4-02-M-glass')], keys=home(7.90, 8.80), beat='HOME: her lids sink'),
    dict(n='N4-07', sp='N4', a=8.80, b=11.50, join=6, ease='none', layers=[
        L('N4-04-O-night'), L('N4-04-O-press1', (9.37, f(3), 1)),
        L('N4-04-O-press2', (9.50, f(3), 1), (10.00, f(3), 0), (10.25, f(3), 1), (11.10, f(3), 0))],
        keys=push('N4', 1.00, 1.04, (0.75, 0.68)), beat='fist; press 9.60, release 10.00, harder 10.35, release 11.10'),
    dict(n='N4-08', sp='N4', a=11.50, b=12.40, join=6, ease='none', layers=[L('N4-H-start'), L('N4-H-rail', (11.75, f(3), 1))], keys=home(11.50, 12.40), beat='HOME: her head turns to the rail'),
    dict(n='N4-09', sp='N4', a=12.40, b=14.00, join=3, ease=('sine.inOut', 'none'), layers=[L('N4-06-Plate-night')],
         keys=[(None, 30, 60, 354), (13.30, 63, 202, 354), (None, 66, 208, 348)], beat='down the cord to the plug and the charger'),
    dict(n='N4-10', sp='N4', a=14.00, b=14.90, join=3, ease='none', layers=[L('N4-H-rail')], railblink=14.35, keys=home(14.00, 14.90), beat='HOME: still turned, one blink'),
    dict(n='N4-11', sp='N4', a=14.90, b=16.10, join=6, ease='none', layers=[L('N4-07-F-rest'), L('N4-07-F-push', (15.20, f(6), 1))], keys=push('N4', 1.00, 1.03, (0.5, 0.55)), beat='feet: good foot pushes'),
    dict(n='N4-12', sp='N4', a=16.10, b=17.00, join=6, ease='none', layers=[L('N4-08-M-strain')], keys=home(16.10, 17.00), beat='HOME: her face strains'),
    dict(n='N4-13', sp='N4', a=17.00, b=17.80, join=6, ease='none', layers=[L('N4-07-F-rest')], keys=push('N4', 1.00, 1.03, (0.5, 0.55)), beat='feet: not moved'),
    dict(n='N4-14', sp='N4', a=17.80, b=19.50, join=6, ease='none', layers=[L('N4-04-O-press1')], keys=push('N4', 1.00, 1.08, (0.80, 0.30)),
         beat='coordinator: not H-door (face). Over her shoulder, the back of her head toward the door: Be.. 18.50 to 19.44; push toward the door. Fist plate, the same frame as O-night: her hand has been a fist since the press'),
    dict(n='N4-15', sp='N4', a=19.50, b=21.30, join=3, ease='none', layers=[L('N4-15-door')], keys=push('N4', 1.00, 1.03, (0.6, 0.45)), beat='the empty door; second be.. 19.74 to 20.36, then room tone'),
    dict(n='N4-16', sp='N4', a=21.30, b=42.30, join=6, zoom=(C_ZOOM, C_ANCHOR), layers=[
        L('N4-PEAK-tablet'), L('N4-PEAK-dry', df(22.70, 6)), dict(peakmouth=True), dict(tear=True), dict(peakfx=True)], beat='one face, one drawing, the push'),
    dict(n='N4-17', sp='N4', a=42.30, b=46.40, join=6, ease='power1.out', layers=[L('N4-12-wide')],
         keys=[(None, *anchored('N4', 1.05, 0.3, 0.45)), (45.00, *anchored('N4', 1.00, 0.3, 0.45))], beat='small in her lamp light; nobody heard; room tone only'),
]
# ---------------------------------------------------------------- Scene 5 (DIRECTOR-S5 section 6; crops ART-MAP-S5, t = scene seconds)
BEAM = dict(apex=(395, 815), a0=84.0, a1=6.0, t0=8.22, step=2, n=9)     # image px; the lit edge, degrees below the horizontal: it rises from the floor to the bag
S5 = [
    dict(n='N5-01', sp='N51', a=0.00, b=1.80, join=0, ease='none', layers=[L('N5-01a'), L('N5-01b', (0.50, f(10), 1))],
         keys=[(None, 0, 130, 864), (None, 25, 200, 815)], beat='dark hall, pool, bag corner; the front door opens'),
    dict(n='N5-02', sp='N5', a=1.80, b=3.40, join=4, ease='none', layers=[L('N5-02')], keys=[(None, 100, 30, 842), (None, 140, 50, 790)],
         beat='mid-step toward us, on his phone, about to step into her light'),
    dict(n='N5-03', sp='N53', a=3.40, b=7.10, join=4, ease=('sine.out', 'sine.in'), layers=[L('N5-03b'), L('N5-03a', (4.02, f(8), 1))],   # the camera carries all but his front shoe out; the 4.40 crop (door at 50 %) still has it, so only that clears, at the edge, on the move
         keys=[(None, 0, 0, 864), (4.40, 237, 0, 864), (None, 257, 29, 823)], beat='the camera lets him go and settles on her door; hard cut on the impact'),
    dict(n='N5-04', sp='N5', a=7.10, b=8.10, join=0, ease='none', layers=[L('N5-04')], keys=[(None, 80, 0, 864), (None, 89, 15, 847)], beat='THE FALL (the one hard cut)'),
    dict(n='N5-05', sp='N5', a=8.10, b=9.20, join=6, ease='none', layers=[dict(beam=True)], keys=[(None, 10, 0, 864), (None, 22, 22, 840)],
         beat='he sits, the torch beam swings to the bag'),
    dict(n='N5-06', sp='N5', a=9.20, b=10.50, join=6, ease='none', layers=[L('N5-06')], keys=[(None, 80, 0, 864), (None, 105, 45, 815)], beat='the stamped hand takes the lens end'),
    dict(n='N5-07', sp='N5', a=10.50, b=12.40, join=6, ease='sine.out', layers=[L('n45-N5-07-named')],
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

# dips on the black layer: (start, seconds, from, to)
DIPS = [(0.00, 0.40, 0.95, 0.0),                                  # up out of C17's last dip (12 frames, depth 0.95)
        (45.80, 0.60, 0.0, 1.0), (T5, 0.30, 1.0, 0.0),            # the 0.6 s dip out of Scene 4; the hall comes up in 9 frames
        (T5 + 8.10 - f(7), f(7), 0.0, 0.60), (T5 + 8.10, f(7), 0.60, 0.0),   # 14 frames to about 40 %; a 6 frame crossfade at its low point (14 showed two of him)
        (T5 + 13.30, 0.60, 0.0, 1.0)]                             # into Scene 6, inside the shot

# ---------------------------------------------------------------- lip flap hook. Comes last, after the mouth sheets. Nothing here runs until
# all of these exist: video-lip/mouths/<panel>/{closed,slight,round,open}.png (RGBA; the same box for all), box.json {"box": [x, y, size]} in build/up px,
# video-lip/mouths/states/<states>.json {"states": [0..3 per frame]} or {"names": [state name per frame]}, frame 0 = t `at`. Mouths sit in the panel's layer,
# on the plate before the zoom, and the shot's opacity and camera carry them. A panel that runs under a crossfade loses its mouth with it.
STATE_NAMES = {0: 'closed', 1: 'slight', 2: 'round', 3: 'open'}
MOUTH_LINES = {}
EYE_BLINK = {}
ALL_STATES = ('closed', 'slight', 'round', 'open', 'press', 'aa', 'ee', 'tremble', 'ai', 'oo')
def mouth_set(panel):
    if panel not in MOUTH_LINES: return None
    at, st, sub = MOUTH_LINES[panel]; d = os.path.join(FIX, 'mouths', sub) if os.path.isdir(os.path.join(FIX, 'mouths', sub)) else os.path.join(LIP, sub); sf = os.path.join(LIP, 'states', st + '.json')
    names = [n for n in ALL_STATES if os.path.exists(os.path.join(d, n + '.png'))]
    if len(names) < 4 or 'closed' not in names or not os.path.exists(sf) or not os.path.exists(os.path.join(d, 'box.json')): return None
    j = json.load(open(sf)); seq = j['names'] if 'names' in j else [STATE_NAMES[x] for x in j['states']]
    assert set(seq) <= set(names), (panel, set(seq) - set(names))
    return dict(dir=d, names=names, at=at, seq=seq, box=json.load(open(os.path.join(d, 'box.json')))['box'])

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
def plate(p):
    if p == 'n45-night-prelamp':                                # the night plate before the lamp pool rises (plan: "the lamp pool rises last")
        a = cv2.imread(up_of('N4-01-night')).astype(np.float32); h, w = a.shape[:2]
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        m = np.exp(-(((x - .29 * w) / (.30 * w)) ** 2 + ((y - .40 * h) / (.13 * h)) ** 2))
        return np.clip(a * (1 - .34 * m[..., None]), 0, 255).astype(np.uint8)
    if p == 'n45-N5-07-named':                                  # lettering baked on the plate: one image, one transform
        a = cv2.imread(os.path.join(UP, 'N5-07.png')).astype(np.float32); o = cv2.imread(os.path.join(UP, 'N5-07-name.png'), cv2.IMREAD_UNCHANGED).astype(np.float32)
        m = o[..., 3:] / 255
        return np.clip(a * (1 - m) + o[..., :3] * m, 0, 255).astype(np.uint8)
    return cv2.imread(up_of(p))
def beam_steps(e):
    """N5-05: the #7 plate under a darkened copy; the lit part follows a soft wedge from the phone. Whole plates stepped on twos, nothing warps"""
    a = cv2.imread(os.path.join(UP, 'N5-05.png')).astype(np.float32); h, w = a.shape[:2]; U = 2.0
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
        im = (a * (1 - d) + dark * d).astype(np.uint8); n = f'n45-beam{k}'
        out.append((n, write_plate(im, n, e)))
    return out
def tear_tiers(e):
    """the tear reveals down its line: cumulative soft RGBA boxes of the wet C-E on the dry C-E"""
    t0, t1, n = TEAR
    w = cv2.imread(os.path.join(UP, 'N4-11-C-E.png')); m = cv2.imread(os.path.join(UP, 'N4-11-tear-reveal.png'), 0)
    ys, xs = np.nonzero(m); x0, x1, y0, y1 = xs.min() - 8, xs.max() + 8, ys.min() - 8, ys.max() + 8
    out = []
    for k in range(1, n + 1):
        a = ((m > 0) & (m <= 255 * k / n)).astype(np.float32)[y0:y1, x0:x1]; a = cv2.GaussianBlur(a, (0, 0), 1.1)
        if k == n: a = cv2.GaussianBlur(((m > 0).astype(np.float32))[y0:y1, x0:x1], (0, 0), 0.8)
        im = np.dstack([w[y0:y1, x0:x1], np.clip(a * 255, 0, 255).astype(np.uint8)])
        if e != 1.0: im = cv2.resize(im, None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC)
        nm = f'n45-tear{k}'; cv2.imwrite(os.path.join(IMG, nm + '.png'), im)
        out.append((nm, x0 * e, y0 * e, im.shape[1], im.shape[0], t0 + (t1 - t0) * (k - 1) / n))
    return out
def eye_patch(p, base, e):
    """her head only from a closed-eye plate, soft edge: the rest of the plate (glass, pocket) stays the corrected one"""
    x0, x1, y0, y1 = 40, 480, 1090, 1505
    a = cv2.imread(os.path.join(UP, p + '.png')); b = cv2.imread(os.path.join(UP, base + '.png'))
    d = np.zeros(a.shape[:2], np.uint8); d[y0:y1, x0:x1] = (np.abs(a[y0:y1, x0:x1].astype(int) - b[y0:y1, x0:x1]).sum(2) > 12)
    d = cv2.dilate(d, np.ones((15, 15), np.uint8)); al = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 6)[y0:y1, x0:x1]
    im = np.dstack([a[y0:y1, x0:x1], np.clip(al * 255, 0, 255).astype(np.uint8)])
    if e != 1.0: im = cv2.resize(im, None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(os.path.join(IMG, f'n45-{p}.png'), im); return f'n45-{p}', x0 * e, y0 * e, im.shape[1], im.shape[0]
def set_patch(name, e, sub='N4-PEAK'):
    d = os.path.join(LIP, sub); bx, by = json.load(open(os.path.join(d, 'box.json')))['box'][:2]
    pt = cv2.imread(os.path.join(d, name + '.png'), cv2.IMREAD_UNCHANGED)
    if e != 1.0: pt = cv2.resize(pt, None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC)
    nm = f'n45-{sub}-{name}'; cv2.imwrite(os.path.join(IMG, nm + '.png'), pt); return nm, bx * e, by * e, pt.shape[1], pt.shape[0]
def pchip(xs, ys, x):
    """monotone curve through the plan's zoom points: no speed step at a point"""
    xs, ys = np.array(xs, float), np.array(ys, float); h = np.diff(xs); d = np.diff(ys) / h; m = np.zeros(len(xs)); m[0], m[-1] = d[0], d[-1]
    for i in range(1, len(xs) - 1):
        m[i] = 0 if d[i - 1] * d[i] <= 0 else (3 * (h[i - 1] + h[i])) / ((2 * h[i] + h[i - 1]) / d[i - 1] + (h[i] + 2 * h[i - 1]) / d[i])
    if x <= xs[0]: return float(ys[0] + m[0] * (x - xs[0]))
    if x >= xs[-1]: return float(ys[-1] + m[-1] * (x - xs[-1]))
    i = int(np.searchsorted(xs, x) - 1); u = (x - xs[i]) / h[i]
    return float((2*u**3 - 3*u**2 + 1) * ys[i] + (u**3 - 2*u**2 + u) * h[i] * m[i] + (-2*u**3 + 3*u**2) * ys[i+1] + (u**3 - u**2) * h[i] * m[i+1])

def main():
    if os.path.isdir(IMG): shutil.rmtree(IMG)
    for d in (IMG, AUD, os.path.join(VID, 'compositions')): os.makedirs(d, exist_ok=True)
    html, tl, log, missing = [], [], [], []
    T = lambda t: t - OFF
    for k, s in enumerate(SHOTS):
        sid = f'{SID}-{s["n"].lower()}'; sp = s['sp']; W, H, U = SPACE[sp]
        nxt = SHOTS[k + 1] if k + 1 < len(SHOTS) else None
        a0 = s['a'] - (f(s['join']) / 2 if s['join'] else 0)
        b1 = s['b'] + (f(nxt['join']) / 2 if nxt and nxt['join'] else 0)
        if 'zoom' in s:
            s['keys'] = [(None, *anchored(sp, s['zoom'][0][0][1], *s['zoom'][1])), (None, *anchored(sp, s['zoom'][0][-1][1], *s['zoom'][1]))]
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
            def tt(nm, x, y, w_, h_, idn):
                layers.append(f'<img class="tt" id="{idn}" src="assets/img/{nm}.png" alt="" style="left:{x:.1f}px;top:{y:.1f}px;width:{w_}px;height:{h_}px" />')
                tl.append(f'init(P("{idn}"), {{ opacity: 0 }});')
            if l.get('eyes'):
                idn = f'{lid}-e'; tt(*eye_patch(l['eyes'], l['base'], e), idn); prev = 0
                for t, d, v in l['ev']:
                    if t < 0: tl.append(f'init(P("{idn}"), {{ opacity: {v} }});'); prev = v; continue
                    tl.append(f'tl.fromTo(P("{idn}"), {{ opacity: {prev} }}, {{ opacity: {v}, duration: {d:.4f}, ease: "sine.inOut", immediateRender: false }}, {T(t):.4f});'); prev = v
                continue
            if l.get('peakmouth'):
                for st in ('closed', 'press', 'aa', 'ee'): tt(*set_patch(st, e), f'{sid}-m-{st}')
                seq = {}
                for t0, t1, st in PEAK_MOUTH:
                    for fr in range(round(t0 * FPS), round(t1 * FPS)): seq[fr] = st
                cur = None
                for fr in range(round(s['a'] * FPS), round(s['b'] * FPS) + 20):
                    n = seq.get(fr)
                    if n != cur:
                        if cur: tl.append(f'tl.set(P("{sid}-m-{cur}"), {{ opacity: 0 }}, {T(fr / FPS):.4f});')
                        if n: tl.append(f'tl.set(P("{sid}-m-{n}"), {{ opacity: 1 }}, {T(fr / FPS):.4f});')
                        cur = n
                continue
            if l.get('peakfx'):
                for k_, (st, t0, t1, fd) in enumerate(PEAK_EYES):
                    idn = f'{sid}-eye{k_}'; tt(*set_patch(st, e), idn)
                    tl.append(f'tl.fromTo(P("{idn}"), {{ opacity: 0 }}, {{ opacity: 1, duration: {f(fd):.4f}, ease: "none", immediateRender: false }}, {T(t0):.4f});')
                    tl.append(f'tl.fromTo(P("{idn}"), {{ opacity: 1 }}, {{ opacity: 0, duration: {f(fd):.4f}, ease: "none", immediateRender: false }}, {T(t1):.4f});')
                for st in ('smile', 'smile-lids'):
                    idn = f'{sid}-{st}'; tt(*set_patch(st, e), idn)
                    tl.append(f'tl.fromTo(P("{idn}"), {{ opacity: 0 }}, {{ opacity: 1, duration: {f(SMILE[1]):.4f}, ease: "sine.inOut", immediateRender: false }}, {T(SMILE[0]):.4f});')
                continue
            if l.get('tear'):
                for n, x, y, w_, h_, t in tear_tiers(e):
                    layers.append(f'<img class="tt" id="{sid}-{n}" src="assets/img/{n}.png" alt="" style="left:{x:.1f}px;top:{y:.1f}px;width:{w_}px;height:{h_}px" />')
                    tl.append(f'init(P("{sid}-{n}"), {{ opacity: 0 }});')
                    tl.append(f'tl.to(P("{sid}-{n}"), {{ opacity: 1, duration: {f(4):.4f}, ease: "none" }}, {T(t):.4f});')
                continue
            p = l['p']
            im = plate(p); assert im is not None, p
            write_plate(im, f'{s["n"]}-{i}-{p}', e)
            mo = mouth_set(p); mh = ''
            if mo:
                bx, by, bs = mo['box']
                for n in mo['names']:
                    pt = cv2.imread(os.path.join(mo['dir'], n + '.png'), cv2.IMREAD_UNCHANGED)
                    if e != 1.0: pt = cv2.resize(pt, None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC)
                    cv2.imwrite(os.path.join(IMG, f'{s["n"]}-{p}-m-{n}.png'), pt)
                    mh += f'<img class="tt" id="{lid}-m-{n}" src="assets/img/{s["n"]}-{p}-m-{n}.png" alt="" style="left:{bx * e:.1f}px;top:{by * e:.1f}px;width:{pt.shape[1]}px;height:{pt.shape[0]}px" />'
                    tl.append(f'init(P("{lid}-m-{n}"), {{ opacity: 0 }});')
                cur = None
                for fr in range(round(s['a'] * FPS), round(s['b'] * FPS)):
                    j = fr - round(mo['at'] * FPS); n = mo['seq'][j] if 0 <= j < len(mo['seq']) else 'closed'
                    if n not in mo['names']: n = 'closed'
                    if n != cur:
                        if cur: tl.append(f'tl.set(P("{lid}-m-{cur}"), {{ opacity: 0 }}, {T(fr / FPS):.4f});')
                        tl.append(f'tl.set(P("{lid}-m-{n}"), {{ opacity: 1 }}, {T(fr / FPS):.4f});'); cur = n
                if p in EYE_BLINK:
                    pt = cv2.imread(os.path.join(mo['dir'], 'blink.png'), cv2.IMREAD_UNCHANGED)
                    if e != 1.0: pt = cv2.resize(pt, None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC)
                    cv2.imwrite(os.path.join(IMG, f'{s["n"]}-{p}-eyes.png'), pt)
                    mh += f'<img class="tt" id="{lid}-eyes" src="assets/img/{s["n"]}-{p}-eyes.png" alt="" style="left:{bx * e:.1f}px;top:{by * e:.1f}px;width:{pt.shape[1]}px;height:{pt.shape[0]}px" />'
                    tl.append(f'init(P("{lid}-eyes"), {{ opacity: 0 }});')
                    tb = EYE_BLINK[p]
                    tl.append(f'tl.fromTo(P("{lid}-eyes"), {{ opacity: 0 }}, {{ opacity: 1, duration: {f(2):.4f}, ease: "none", immediateRender: false }}, {T(tb):.4f});')
                    tl.append(f'tl.fromTo(P("{lid}-eyes"), {{ opacity: 1 }}, {{ opacity: 0, duration: {f(2):.4f}, ease: "none", immediateRender: false }}, {T(tb + f(6)):.4f});')
            elif p in MOUTH_LINES:
                missing.append(f'{s["n"]} {p}: no mouth set yet')
            layers.append(f'<div class="pl" id="{lid}" style="width:{cw}px;height:{ch}px"><img src="assets/img/{s["n"]}-{i}-{p}.jpg" alt="" style="width:{cw}px;height:{ch}px;display:block" />{mh}</div>')
            if i:
                tl.append(f'init(P("{lid}"), {{ opacity: 0 }});')
                prev = 0
                for t, d, v in l['ev']:
                    tl.append(f'tl.fromTo(P("{lid}"), {{ opacity: {prev} }}, {{ opacity: {v}, duration: {d:.4f}, ease: "sine.inOut", immediateRender: false }}, {T(t):.4f});'); prev = v
        if s.get('railblink'):                                    # one blink: closed patch, 6 frames with 2 frame edges
            d_ = os.path.join(PRJ, 'video-lip', 'blinks', 'N4-H-rail'); bx, by = json.load(open(os.path.join(d_, 'box.json')))['box'][:2]
            pt = cv2.imread(os.path.join(d_, 'closed.png'), cv2.IMREAD_UNCHANGED); cv2.imwrite(os.path.join(IMG, 'n45-rail-blink.png'), pt); idn = f'{sid}-rb'
            layers.append(f'<img class="tt" id="{idn}" src="assets/img/n45-rail-blink.png" alt="" style="left:{bx * e:.1f}px;top:{by * e:.1f}px;width:{pt.shape[1] * e:.1f}px;height:{pt.shape[0] * e:.1f}px" />')
            tl.append(f'init(P("{idn}"), {{ opacity: 0 }});')
            tl.append(f'tl.fromTo(P("{idn}"), {{ opacity: 0 }}, {{ opacity: 1, duration: {f(2):.4f}, ease: "none", immediateRender: false }}, {s["railblink"]:.4f});')
            tl.append(f'tl.fromTo(P("{idn}"), {{ opacity: 1 }}, {{ opacity: 0, duration: {f(2):.4f}, ease: "none", immediateRender: false }}, {s["railblink"] + f(6):.4f});')
        tint = f'<div class="gr warm" id="n45-warm"></div><div class="gr dusk" id="n45-dusk"></div>' if s.get('tint') else ''
        html.append(f'<div class="shot" id="{sid}"><div class="kb" id="{sid}-kb" style="width:{cw}px;height:{ch}px">{"".join(layers)}</div>{tint}</div>')
        tl.append(f'// {s["n"]}: {s["beat"]}')
        if T(s['a']) <= 0:
            tl.append(f'init(P("{sid}"), {{ opacity: 1 }});')
        else:
            tl.append(f'init(P("{sid}"), {{ opacity: 0 }});')
            if s['join']:
                tl.append(f'tl.to(P("{sid}"), {{ opacity: 1, duration: {f(s["join"]):.4f}, ease: "none" }}, {T(a0):.4f});')
            else:
                tl.append(f'tl.set(P("{sid}"), {{ opacity: 1 }}, {T(s["a"]):.4f});')
        if nxt: tl.append(f'tl.set(P("{sid}"), {{ opacity: 0 }}, {T(b1) + 0.04:.4f});')
        if 'zoom' in s:                                           # the peak: one zoom through the plan's points, set frame by frame (seek safe)
            pts, anc = s['zoom']; zx, zy = [p_[0] for p_ in pts], [p_[1] for p_ in pts]
            tr = lambda z: xf((None, *anchored(sp, z, *anc)))
            v = tr(pchip(zx, zy, a0)); tl.append(f'init(P("{sid}-kb"), {json.dumps(v)});')
            for fr in range(round(a0 * FPS), round(b1 * FPS) + 1):
                v = tr(pchip(zx, zy, fr / FPS)); tl.append(f'tl.set(P("{sid}-kb"), {json.dumps(v)}, {T(fr / FPS):.4f});')
            s['zlog'] = [round(pchip(zx, zy, t), 3) for t in zx]
        else:
            ks = s['keys']; times = [k_[0] if k_[0] is not None else (a0 if i == 0 else (b1 if i == len(ks) - 1 else None)) for i, k_ in enumerate(ks)]
            eases = s['ease'] if isinstance(s['ease'], tuple) else (s['ease'],) * (len(ks) - 1)
            v0 = xf(ks[0]); tl.append(f'init(P("{sid}-kb"), {json.dumps(v0)});')
            for i in range(len(ks) - 1):
                va, vb = xf(ks[i]), xf(ks[i + 1])
                tl.append(f'tl.fromTo(P("{sid}-kb"), {json.dumps(va)}, {{ ...{json.dumps(vb)}, duration: {times[i + 1] - times[i]:.4f}, ease: "{eases[i]}", immediateRender: false }}, {T(times[i]):.4f});')
        log.append(dict(n=s['n'], a=round(s['a'], 3), b=round(s['b'], 3), a0=round(a0, 3), b1=round(b1, 3), e=round(e, 3), join_frames=s['join'], beat=s['beat'],
                        panels=[l.get('p') or next(k_ for k_ in l if k_ != 'ev') for l in s['layers']], peak=round(s['keys'][0][3] / s['keys'][-1][3], 3)))
    # the day's light on the way to night: opacity-only overlays (a CSS filter tween rendered grey frames)
    over = ''
    if not S5ONLY:                                               # the day's light goes down inside N4-01 (opacity-only overlays: a CSS filter tween rendered grey frames)
        for g, t0, t1 in (('warm', 0.40, 1.80), ('dusk', 1.20, 2.50)):
            tl.append(f'init(P("n45-{g}"), {{ opacity: 0 }});')
            tl.append(f'tl.fromTo(P("n45-{g}"), {{ opacity: 0 }}, {{ opacity: 1, duration: {t1 - t0:.3f}, ease: "sine.inOut", immediateRender: false }}, {t0:.3f});')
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
        .warm {{ background: rgba(255, 176, 96, 0.42); mix-blend-mode: multiply; }}
        .dusk {{ background: rgba(92, 104, 196, 0.42); mix-blend-mode: multiply; }}
      </style>
      <div id="{SID}-root" data-composition-id="{SID}" data-width="1080" data-height="1920">
        <div class="stage">
{chr(10).join(html)}
        </div>
        {over}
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
<title>everyday-ai-totli-zabaan-hi Scenes 4 and 5</title>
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
    wav = next((sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == '--wav'), None) or next(iter(sorted(glob.glob(os.path.join(PRJ, 'audio-s4-s5', '*final*.wav')))), None)
    if wav and not S5ONLY:
        shutil.copyfile(wav, os.path.join(AUD, 'mix.wav'))
    else:
        wav = None
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f'{DUR:.3f}', '-c:a', 'pcm_s16le', os.path.join(AUD, 'mix.wav')], check=True)
    for fn in ('hyperframes.json', 'package.json'):
        shutil.copyfile(os.path.join(PRJ, 'video', fn), os.path.join(VID, fn))
    json.dump(dict(id='video-n45', name='video-n45', createdAt='2026-11-05T00:00:00.000Z'), open(os.path.join(VID, 'meta.json'), 'w'))
    json.dump(log, open(os.path.join(HERE, 'n45-shots.json'), 'w'), indent=1)
    for l in log: print(l['n'], l['a'], round(l['b'] - l['a'], 2), 'E', l['e'], 'push', l['peak'], l['panels'])
    print('audio:', wav or 'silence')

if __name__ == '__main__':
    main()
