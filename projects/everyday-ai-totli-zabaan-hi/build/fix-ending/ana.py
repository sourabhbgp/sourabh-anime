"""Per-frame numbers for a rigM json: wall scale, dof, faces/hands under wood, coverage margins. Usage: ana.py RIG.json [step]"""
import sys, json, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from rigM import *
P = json.load(open(sys.argv[1])); R = RigM(P); V = make_clock(R, P.get('pex', 1.5)); step = int(sys.argv[2]) if len(sys.argv) > 2 else 4
def in_glass(p):
    return ((PAN[:, 0] <= p[..., 0, None]) & (p[..., 0, None] <= PAN[:, 2]) & (PAN[:, 1] <= p[..., 1, None]) & (p[..., 1, None] <= PAN[:, 3])).any(-1)
ang = np.linspace(0, 2 * np.pi, 24, endpoint=False); DISC = np.concatenate([[[0, 0]], np.stack([np.cos(ang), np.sin(ang)], 1) * 28, np.stack([np.cos(ang), np.sin(ang)], 1) * 14])
GB = np.array(G['glass_bbox_Wn'])
def occl(m, pt):
    """fraction of a 32 px (wide) disc around pt that is on screen, inside the window bbox and on wood"""
    sw, ow = m['wall']; sr, orr = m['room']
    q = pt + DISC; scr = sr * q + orr; on = (scr[:, 0] > 0) & (scr[:, 0] < W) & (scr[:, 1] > 0) & (scr[:, 1] < H)
    p = (scr - ow) / sw
    inbb = (p[:, 0] > GB[0] - 30) & (p[:, 0] < GB[2] + 30) & (p[:, 1] > GB[1] - 30) & (p[:, 1] < GB[3] + 30)
    wood = on & inbb & ~in_glass(p)
    return wood.mean()
def cover(s, o, n):
    lo = -o / s; hi = (np.array([W, H]) - o) / s
    return min(lo[0], lo[1], n[0] - hi[0], n[1] - hi[1]) * s
def room_margin(m):
    """min over visible glass (corners of each pane clipped to screen) of the distance (screen px) to the room plate's edge"""
    sw, ow = m['wall']; sr, orr = m['room']; worst = 1e9
    for p in PAN:
        a = np.maximum(sw * p[:2] + ow, 0); b = np.minimum(sw * p[2:] + ow, [W, H])
        if (b <= a).any(): continue
        for scr in (a, b, np.array([a[0], b[1]]), np.array([b[0], a[1]])):
            q = (scr - orr) / sr; worst = min(worst, min(q[0], 941 - q[0], q[1], 1670 - q[1]) * sr)
    return worst
rows = []
for fr in range(F_JOIN, F_LAST + 1):
    v = V(fr); m = R.maps(v)
    rows.append((fr, v, m['sw'], m['rho'], m['dof'], occl(m, FM), occl(m, FS), occl(m, HD), room_margin(m), cover(*m['wall'], (941, 1672)), cover(*m['house'], (941, 1672)), *m['M']))
A = np.array(rows)
if __name__ == '__main__':
    print('g1 %.3f rho0 %.4f M0 %s m0 %s me %s Me %s' % (R.g1, R.s_r0 / R.s_w0, R.M0.round(1), R.m0.round(1), R.me, R.Me.round(1)))
    print(' fr     v     sw    rho   dof  occM  occS  occH  roomM  wallCov houseCov   Mx    My')
    for r in A[::step]: print('%4d %.3f %6.2f %.3f %5.2f  %.2f  %.2f  %.2f %7.1f %7.1f %7.1f %6.1f %6.1f' % tuple(r))
    for k, nm in ((5, 'mother'), (6, 'son'), (7, 'hands')):
        fs = A[A[:, k] > 0.05]; print(nm, 'frames under wood:', len(fs), 'sharp (dof<1.5):', int(((A[:, k] > 0.05) & (A[:, 4] < 1.5)).sum()),
                                     (int(fs[0, 0]), int(fs[-1, 0])) if len(fs) else '')
    print('room margin min', A[:, 8].min().round(1), 'at', int(A[A[:, 8].argmin(), 0]))
    ok = A[:, 9] >= 0; print('wall plate covers until frame', int(A[ok, 0].max()) if ok.all() is False else 'end', 'last ok', int(A[np.where(ok)[0][-1] if ok[-1] else np.where(~ok)[0][0] - 1, 0]))
