"""Camera model for the ending pull-back (one camera, true dolly parallax).
World = the S9-window plate's native px ('Wn'). The wall (window, later the registered house) sits at distance x from the camera, the
room card (the S8-10c wide) at x + D. Screen scale of the wall s_w = f / x; the room, seen on the window plane, has scale
rho(x) = rho_c * x / (x + D) (Wn px per wide px), so its screen scale is s_w * rho. x runs from x0 (camera at the glass of one pane:
that pane fills the frame, so no wall shows) to 1 (the house framing of the old ending, z = 1). Progress v = log(x / x0) / log(1 / x0).
Lateral layout: the glass centre P_W sits on screen at S(v); the room sits on the window plane at offset tau(v) (p = rho q + tau).
Both glide with monotone eases e1, e2 (PCHIP through 2 inner knots), chosen by opt.py for containment margin.
Maps (screen = s * p + o): wall Wn -> screen, room wide -> screen, house native -> screen."""
import json, os, numpy as np
from scipy.interpolate import PchipInterpolator
HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(f'{HERE}/geom.json'))
W, H = 1080, 1920; C = np.array([W / 2, H / 2])
KH = G['k_house_per_Wn']; TH = np.array(G['T_house'])              # house native = KH * Wn + TH
f = W / 941 * KH                                                   # wall screen scale at x = 1 (house at z = 1)
CAM_E = (np.array([470.5, 836.]) - TH) / KH                        # Wn point at screen centre at the end (house plate centre)
PAN = np.array(G['panes_Wn']); BB = G['glass_bbox_Wn']
P_W = np.array([(BB[0] + BB[2]) / 2, (BB[1] + BB[3]) / 2])
S_E = C + f * (P_W - CAM_E)
# start: the old builder's wide pose at s78n frame 1092 (make_s78n2.cam_wide): z = 1.45 exp(-G(1092)), centre linear in z
def old_G(fr):
    def trap(u, ei, eo):
        u = float(np.clip(u, 0, 1)); vm = 1.0 / (1 - ei / 2 - eo / 2)
        if ei > 0 and u < ei: return vm * u * u / (2 * ei)
        if eo > 0 and u > 1 - eo: return 1 - vm * (1 - u) ** 2 / (2 * eo)
        return vm * (u - ei / 2)
    return 0.76 * trap((fr - 1080) / (1410 - 1080), .08, .6)
def old_wide(fr):
    z = 1.45 * np.exp(-old_G(fr)); c = np.array([470.5, 835.]) + (np.array([418., 1035.]) - np.array([470.5, 835.])) * (z - 1) / 0.45
    return z, c
WIDE_N = (941, 1670)

class Rig:
    def __init__(s, P):
        """P: rho_e, t_e (2), s_w0, pc0 (2: Wn point at screen centre at the start), e1 (2 knots), e2 (2 knots), z_join"""
        s.P = P
        s.rho_e = P['rho_e']; s.t_e = np.array(P['t_e']); s.s_w0 = P['s_w0']
        z0, c0 = old_wide(P.get('join', 1092)); s.s_r0 = z0 * W / 941; s.c0 = c0
        s.x0 = f / s.s_w0
        s.D = (f * s.rho_e - s.s_r0 * s.x0) / (s.s_r0 - f * s.rho_e)
        s.rho_c = s.rho_e * (1 + s.D)
        s.pc0 = np.array(P['pc0']); s.S0 = C + s.s_w0 * (P_W - s.pc0)
        s.rho0 = s.s_r0 / s.s_w0; s.tau0 = s.pc0 - s.rho0 * s.c0
        k1 = P['e1']; k2 = P['e2']
        s.e1 = PchipInterpolator([0, k1[0], k1[1], 1], [0, k1[2], k1[3], 1])
        s.e2 = PchipInterpolator([0, k2[0], k2[1], 1], [0, k2[2], k2[3], 1])
    def x(s, v): return s.x0 ** (1 - v)
    def v_of_sw(s, sw): return np.log(f / sw / s.x0) / np.log(1 / s.x0)
    def maps(s, v):
        x = s.x(v); sw = f / x; rho = s.rho_c * x / (x + s.D)
        S = s.S0 + (S_E - s.S0) * float(s.e1(v)); tau = s.tau0 + (s.t_e - s.tau0) * float(s.e2(v))
        wall = (sw, S - sw * P_W)                              # screen = sw * Wn + o
        room = (sw * rho, sw * tau + S - sw * P_W)             # screen = sw*rho * q + o
        house = (sw / KH, S - sw * P_W - sw / KH * TH)         # Wn = (h - TH)/KH
        return dict(x=x, sw=sw, rho=rho, wall=wall, room=room, house=house)

def margins(R, v):
    """containment margin (screen px, min over visible pane corners) of the room card; wall-plate and house-plate cover margins"""
    m = R.maps(v); sw, ow = m['wall']; sr, orr = m['room']; sh, oh = m['house']
    worst = 1e9
    for p in PAN:
        a = np.maximum(sw * p[:2] + ow, 0); b = np.minimum(sw * p[2:] + ow, [W, H])
        if (b <= a).any(): continue
        for scr in (a, b):
            q = (scr - orr) / sr
            worst = min(worst, min(q[0], WIDE_N[0] - q[0], q[1], WIDE_N[1] - q[1]) * sr)
    def cover(s, o, n):
        lo = (np.array([0, 0]) - o) / s; hi = (np.array([W, H]) - o) / s
        return min(lo[0], lo[1], n[0] - hi[0], n[1] - hi[1]) * s
    return worst, cover(sw, ow, (941, 1672)), cover(sh, oh, (941, 1672))

class Rig2(Rig):
    """2.5D version (like the opening's rig): the room's log zoom follows the wall's with a smoothly rising ratio
    g'(v) = a + c * smoothstep((v - u0) / (u1 - u0)) (room log zoom per unit of wall log zoom): near the window the frame rushes past
    while the room hardly moves; once the whole window is in view the room recedes almost with the wall. P adds 'a', 'u0', 'u1'."""
    def __init__(s, P):
        s.P = P; s.rho_e = P['rho_e']; s.t_e = np.array(P['t_e']); s.s_w0 = P['s_w0']
        z0, c0 = old_wide(P.get('join', 1092)); s.s_r0 = z0 * W / 941; s.c0 = c0
        s.x0 = f / s.s_w0; s.Lw = np.log(s.s_w0 / f); s.Lr = np.log(s.s_r0 / (f * s.rho_e))
        s.a = P['a']; s.u0 = P['u0']; s.u1 = P['u1']
        uu = np.linspace(0, 1, 4001); s._uu = uu; b = s._ramp(uu)
        B = np.concatenate([[0], np.cumsum((b[1:] + b[:-1]) / 2 * np.diff(uu))])
        s.c = (s.Lr / s.Lw - s.a) / B[-1]; s._G = s.a * uu + s.c * B          # integral of g'
        s.D = float('nan')
        s.pc0 = np.array(P['pc0']); s.S0 = C + s.s_w0 * (P_W - s.pc0)
        s.rho0 = s.s_r0 / s.s_w0; s.tau0 = s.pc0 - s.rho0 * s.c0
        k1 = P['e1']; k2 = P['e2']
        s.e1 = PchipInterpolator([0, k1[0], k1[1], 1], [0, k1[2], k1[3], 1])
        s.e2 = PchipInterpolator([0, k2[0], k2[1], 1], [0, k2[2], k2[3], 1])
    def _ramp(s, u):
        t = np.clip((u - s.u0) / max(s.u1 - s.u0, 1e-6), 0, 1); return t * t * t * (t * (6 * t - 15) + 10)   # smootherstep
    def x(s, v): return f / (s.s_w0 * np.exp(-v * s.Lw))
    def v_of_sw(s, sw): return np.log(s.s_w0 / sw) / s.Lw
    def maps(s, v):
        sw = s.s_w0 * np.exp(-v * s.Lw); sr = s.s_r0 * np.exp(-s.Lw * float(np.interp(v, s._uu, s._G))); rho = sr / sw
        S = s.S0 + (S_E - s.S0) * float(s.e1(v)); tau = s.tau0 + (s.t_e - s.tau0) * float(s.e2(v))
        return dict(x=f / sw, sw=sw, rho=rho, wall=(sw, S - sw * P_W), room=(sr, sw * tau + S - sw * P_W), house=(sw / KH, S - sw * P_W - sw / KH * TH))
