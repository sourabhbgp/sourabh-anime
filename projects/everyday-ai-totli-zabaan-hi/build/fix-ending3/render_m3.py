"""ENDING3 picture (2026-11-09): render_m.py (unchanged copy below) with the end extended for the longer CTA narrator: the camera clock is the
approved one up to s78n frame K=1200, then its speed blends (60 frames, smoothstep) into floor + (speed_K - floor) * (1 - u)^q over K..NL, floor 0.04 % zoom
per frame (a very slow drift, never a stop), q solved so v reaches exactly 1 (the approved end framing, house plate filling the frame) on the last, black frame NL.
No fade here (build/fix-ending3/assemble3.py composites the CTA icons, then fades). Usage: <python> render_m3.py RIG.json NL --frames a-b --out DIR

From render_m.py: Ending re-render v2 (s78n frames 1093..1409 = FINAL5 frames 4662..4978): one camera pulling back out of the room, through the
window, to the house. Layers, never a blend of the room: the room is ONE plate (S8-10c wide) seen through the glass holes (analytic
pane rectangles, alpha) of the exterior plate (S9-window with the bars repaired, W_rep.png), which hands over to the S9-house plate
registered on the same window grid (HW.png) while the window still fills the frame. Camera: rigM.py (mother's face held in pane 1).
Near-wall defocus grows with the wall's distance from the focus (dof in rigM). Colour: colfit.json (raw RGB -> FINAL5 decoded RGB).
Run: lab/draw-test/.venv/bin/python <this> RIG.json [--frames a-b[,c..]] [--out DIR]"""
import json, os, sys, numpy as np, cv2
HERE = os.path.abspath(f'{os.path.dirname(os.path.abspath(__file__))}/../fix-ending'); P = os.path.abspath(f'{HERE}/../..'); sys.path.insert(0, HERE)
from rigM import *
cv2.setNumThreads(4)
F_FIRST, N = 1093, 1410
FADE0 = int(round(45.8 * 30))                             # make_s78n2: fade to black 45.8 .. 47.0, black on the last frame
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))
RIG = json.load(open(sys.argv[1])); R = RigM(RIG); v_old = make_clock(R, RIG.get('pex', 1.5)); v_of = v_old
NL = int(sys.argv[2]); K = 1200; FLOOR = 0.0004 / R.Lw; BW = 60
def _make_v3():
    ff = np.arange(K, NL + 1e-9, 0.01); so = np.array([v_old(f + 0.005) - v_old(f - 0.005) for f in ff]) / 0.01
    so[ff > F_LAST - 0.5] = 0; s0 = so[0]; u = (ff - K) / (NL - K); w = sm((ff - K) / BW); Rm = 1 - v_old(K)
    def integ(q): s = so * (1 - w) + (FLOOR + (s0 - FLOOR) * (1 - u) ** q) * w; return s, np.concatenate([[0], np.cumsum((s[1:] + s[:-1]) / 2 * 0.01)])
    lo, hi = 0.01, 60.0
    for _ in range(80):
        q = (lo + hi) / 2; _, I = integ(q)
        if I[-1] > Rm: lo = q
        else: hi = q
    s, I = integ(q); I *= Rm / I[-1]; global Q3; Q3 = q
    return lambda fr: v_old(fr) if fr <= K else float(v_old(K) + np.interp(fr, ff, I))
v_of = _make_v3()
COL = np.array(json.load(open(f'{HERE}/colfit.json'))['M_rgb'], np.float32)
# ---------------- layers
class Pyr:
    def __init__(s, img, r0):
        """img float32 HxWxC, r0 = level-0 px per unit"""
        s.r0 = r0; s.L = [img]
        while min(s.L[-1].shape[:2]) > 300:
            a = s.L[-1]; s.L.append(cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA))
    def draw(s, sc, o, border=cv2.BORDER_REFLECT):
        """screen = sc * unit + o"""
        lv = np.log2(s.r0 / sc) - 0.5; lv = float(np.clip(lv, 0, len(s.L) - 1)); k0 = int(np.floor(lv)); w1 = lv - k0
        out = None
        for k, wk in ((k0, 1 - w1), (min(k0 + 1, len(s.L) - 1), w1)):
            if wk < 1e-4: continue
            a = s.L[k]; r = s.r0 * a.shape[1] / s.L[0].shape[1]           # px per unit at this level
            m = sc / r                                                     # screen px per level px
            M = np.float32([[m, 0, o[0] + 0.5 * m - 0.5], [0, m, o[1] + 0.5 * m - 0.5]])   # px centres
            img = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=border)
            out = img * wk if out is None else out + img * wk
        return out
def f32(p): return cv2.imread(p).astype(np.float32) / 255
# room: exactly as make_s78n2.load for the wide (pw = round(W * zmax * 1.2) = 1879, INTER_AREA) so the join frame matches
_w = cv2.imread(f'{P}/build/up-s78/S8-10c-wide.png'); _pw = 1879
ROOM = Pyr(cv2.resize(_w, (_pw, round(_w.shape[0] * _pw / _w.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, _pw / 941)
_wp = f32(f'{HERE}/W_rep.png')
GAIN = np.clip(cv2.resize(np.load(f'{HERE}/gain.npy'), (_wp.shape[1], _wp.shape[0]), interpolation=cv2.INTER_LINEAR), 0.9, 1.15)
WALL = Pyr(_wp * GAIN, 2.0)
HOUSE = Pyr(f32(f'{HERE}/HW.png'), 2.0)
DIL = 0.9                                                  # Wn px the glass hole reaches into the wood (no drawn room pixel survives at an edge)
def hole(sw, ow):
    """antialiased coverage of the glass panes on screen (box filter, exact for axis-aligned rects)"""
    a = np.zeros((H, W), np.float32); xs = np.arange(W, dtype=np.float32); ys = np.arange(H, dtype=np.float32)
    for p in PAN:
        x0, y0 = sw * (p[0] - DIL) + ow[0], sw * (p[1] - DIL) + ow[1]; x1, y1 = sw * (p[2] + DIL) + ow[0], sw * (p[3] + DIL) + ow[1]
        if x1 <= 0 or y1 <= 0 or x0 >= W or y0 >= H: continue
        cx = np.clip(np.minimum(xs + 1, x1) - np.maximum(xs, x0), 0, 1); cy = np.clip(np.minimum(ys + 1, y1) - np.maximum(ys, y0), 0, 1)
        a += cy[:, None] * cx[None, :]
    return np.clip(a, 0, 1)
# spatial handover (RIG 'mask'): the S9-window plate is kept only inside a fixed region of the wall around the window (feathered),
# the registered S9-house plate everywhere else, so the two exterior drawings never dissolve over time; the seam moves with the wall.
MASK = None
if 'mask' in RIG:
    mk = RIG['mask']; mm = np.zeros((3344, 1882), np.float32)
    x0, y0, x1, y1 = [int(round(2 * t)) for t in mk['rect']]; mm[y0:y1, x0:x1] = 1
    for cx0, cy0, cx1, cy1 in mk.get('cut', []):
        mm[max(int(2 * cy0), 0):int(2 * cy1), max(int(2 * cx0), 0):int(2 * cx1)] = 0
    mm = cv2.GaussianBlur(mm, (0, 0), 2 * mk.get('feather', 25))
    MASK = Pyr(mm, 2.0)
HO_FR = RIG.get('handover_frames', 14)
def _wall_cover(fr):
    sw, o = R.maps(v_of(fr))['wall']; lo = -o / sw; hi = (np.array([W, H]) - o) / sw
    return min(lo[0], lo[1], 941 - hi[0], 1672 - hi[1]) * sw
_last_ok = next(fr for fr in range(F_JOIN, F_LAST + 1) if _wall_cover(fr + 1) < 3)
HO0 = RIG.get('handover_start', _last_ok - HO_FR - 1)    # window -> house over HO0 .. HO0 + HO_FR - 1, done before the plate edge shows
def handover(fr): return float(sm((fr - HO0 + 0.5) / HO_FR))
def frame(fr, dbg=None):
    v = v_of(fr); m = R.maps(v); sw, ow = m['wall']
    room = ROOM.draw(*m['room'])
    if MASK is not None:
        a = 0.0; mk = np.clip(MASK.draw(sw, ow, cv2.BORDER_CONSTANT), 0, 1)[..., None]
        wall = WALL.draw(sw, ow) * mk
        if mk.min() < 0.999: wall = wall + HOUSE.draw(*m['house']) * (1 - mk)
    else:
        a = handover(fr); wall = None
        if a < 1: wall = WALL.draw(sw, ow) * (1 - a)
        if a > 0: hs = HOUSE.draw(*m['house']); wall = hs * a if wall is None else wall + hs * a
    al = 1 - hole(sw, ow)                                  # wall opacity
    pre = wall * al[..., None]; sg = m['dof']
    if sg > 0.05: pre = cv2.GaussianBlur(pre, (0, 0), sg); al = cv2.GaussianBlur(al, (0, 0), sg)
    out = pre + room * (1 - al[..., None])
    rgb = np.clip(out[..., ::-1] * 255, 0, 255)
    rgb = rgb.reshape(-1, 3) @ COL[:3] + COL[3]
    if dbg is not None: dbg.update(v=v, sw=sw, rho=m['rho'], a=a, dof=sg)
    return np.clip(rgb.reshape(H, W, 3) + 0.5, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    out = sys.argv[sys.argv.index('--out') + 1]
    os.makedirs(out, exist_ok=True)
    if '--frames' in sys.argv:
        FR = []
        for part in sys.argv[sys.argv.index('--frames') + 1].split(','):
            q = [int(x) for x in part.split('-')]; FR += list(range(q[0], q[1] + 1, q[2] if len(q) > 2 else 1)) if len(q) > 1 else q
    else: FR = list(range(F_FIRST, F_LAST + 1))
    print('q', Q3, 'v at', {f: round(v_of(f), 6) for f in (K, K + 30, 1409, NL - 36, NL)}, 'zoom %/frame', {f: round((v_of(f + .5) - v_of(f - .5)) * R.Lw * 100, 4) for f in (K, K + 15, K + 30, 1373, 1409, NL - 37, NL - 1)}); print('spatial seam' if MASK is not None else 'handover frames %d..%d (wall plate last covers %d)' % (HO0, HO0 + HO_FR - 1, _last_ok), flush=True)
    for fr in FR:
        d = {}; img = frame(fr, d)
        cv2.imwrite(f'{out}/f{fr:04d}.png', img[..., ::-1])
        if fr % 20 == 0 or len(FR) < 40: print(fr, {k: round(float(x), 3) for k, x in d.items()}, flush=True)
