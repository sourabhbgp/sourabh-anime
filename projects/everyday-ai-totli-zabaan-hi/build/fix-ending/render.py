"""Ending re-render (s78n frames 1093..1409 = FINAL5 frames 4662..4978): one camera pulling back out of the room, through the window,
to the house. Layers, never a blend of the room: the room is ONE plate (S8-10c wide) seen through the glass holes (analytic pane
rectangles, alpha) of the exterior plate (S9-window, handing over to the registered S9-house on the same holes).
Camera: model.py (rig json). Colour: colfit.json maps the builder's raw RGB to FINAL5's decoded RGB (the film's colour chain).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fix-ending/render.py RIG.json [--frames a-b[,c..]] [--out DIR] [--video]"""
import json, os, sys, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f'{HERE}/../..'); sys.path.insert(0, HERE)
from model import *
cv2.setNumThreads(4)
F_FIRST, F_LAST, N = 1093, 1409, 1410                     # s78n frames rendered (FINAL5 = s78n + 3569)
OFF = 3569
FADE0 = int(round(45.8 * 30))                             # make_s78n2: fade to black 45.8 .. 47.0
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))
RIG = json.load(open(sys.argv[1])); R = Rig(RIG)
COL = np.array(json.load(open(f'{HERE}/colfit.json'))['M_rgb'], np.float32)

# ---------------- timing: s78n frame -> progress v (wall log zoom), speed eases from the old room speed to 0 at the last frame
LNX = -np.log(R.x0)                                      # total wall log zoom
def _room_speed_old(fr): return old_G(fr + 0.5) - old_G(fr - 0.5)
VS0 = _room_speed_old(1092) * (R.x0 + R.D) / R.x0        # wall log speed that keeps the room's speed at the join
NF = F_LAST - 1092
PEX = RIG.get('ease_out_power', 1.5)
def _speed(tau, beta): return (VS0 + beta * tau) * (1 - tau) ** PEX
_tt = np.linspace(0, 1, 20001)
def _int(beta): s = _speed(_tt, beta); return np.concatenate([[0], np.cumsum((s[1:] + s[:-1]) / 2 * np.diff(_tt))]) * NF
_b = (LNX / NF - VS0 / (PEX + 1)) * (PEX + 1) * (PEX + 2); _LN = _int(_b)
assert abs(_LN[-1] - LNX) < 1e-6 * LNX + 1e-9, (_LN[-1], LNX)
def v_of(fr): return float(np.interp((fr - 1092) / NF, _tt, _LN)) / LNX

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
SW_H = RIG.get('sw_handover', 1.35); HO_FR = RIG.get('handover_frames', 14)
_fr_all = np.arange(1092, F_LAST + 1); _sw_all = np.array([f / R.x(v_of(fr)) for fr in _fr_all])
HO0 = int(_fr_all[np.argmax(_sw_all <= SW_H)]) - HO_FR // 2      # handover window -> house: HO0 .. HO0 + HO_FR - 1
def handover(fr): return float(sm((fr - HO0 + 0.5) / HO_FR))
def dof(sw): return float(np.clip(0.45 * (sw - 2.5), 0, 4.0))   # near-frame softness (screen px sigma) while the frame is close
def frame(fr, dbg=None):
    v = v_of(fr); m = R.maps(v); sw, ow = m['wall']
    room = ROOM.draw(*m['room'])
    a = handover(fr)
    wall = None
    if a < 1: wall = WALL.draw(sw, ow) * (1 - a)
    if a > 0: hs = HOUSE.draw(*m['house']); wall = hs * a if wall is None else wall + hs * a
    al = 1 - hole(sw, ow)                                  # wall opacity
    sg = dof(sw)
    pre = wall * al[..., None]
    if sg > 0.05:
        pre = cv2.GaussianBlur(pre, (0, 0), sg); al = cv2.GaussianBlur(al, (0, 0), sg)
    out = pre + room * (1 - al[..., None])
    if fr >= FADE0: out = out * (1 - sm((fr - FADE0 + 1) / (N - FADE0)))
    rgb = np.clip(out[..., ::-1] * 255, 0, 255)            # BGR -> RGB, 0..255 (the builder's raw values)
    rgb = rgb.reshape(-1, 3) @ COL[:3] + COL[3]            # FINAL5 colour chain
    if dbg is not None: dbg.update(v=v, sw=sw, rho=m['rho'], a=a, dof=sg)
    return np.clip(rgb.reshape(H, W, 3) + 0.5, 0, 255).astype(np.uint8)   # RGB uint8

if __name__ == '__main__':
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else f'{HERE}/frames'
    os.makedirs(out, exist_ok=True)
    if '--frames' in sys.argv:
        FR = []
        for part in sys.argv[sys.argv.index('--frames') + 1].split(','):
            q = [int(x) for x in part.split('-')]; FR += list(range(q[0], q[1] + 1, q[2] if len(q) > 2 else 1)) if len(q) > 1 else q
    else: FR = list(range(F_FIRST, F_LAST + 1))
    print('D %.3f x0 %.4f s_w0 %.2f handover frames %d..%d' % (R.D, R.x0, R.s_w0, HO0, HO0 + HO_FR - 1), flush=True)
    for fr in FR:
        d = {}; img = frame(fr, d)
        cv2.imwrite(f'{out}/f{fr:04d}.png', img[..., ::-1])
        if fr % 20 == 0 or len(FR) < 40: print(fr, {k: round(float(x), 3) for k, x in d.items()}, flush=True)
