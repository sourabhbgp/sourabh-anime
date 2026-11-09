"""Ending camera v2 (2026-11-09): one clock, the mother's face held on the glass of ONE pane for the whole move.
Units: wall = S9-window native px ('Wn'), room = S8-10c wide native px, house = S9-house native px (house = KH * Wn + TH, geom.json).
Clock v (0 -> 1) = wall log-zoom progress, s_w = s_w0 * exp(-v * Lw) screen px per Wn (s_w0 at s78n frame 1092, s_we = old end).
Room/wall ratio rho = s_r / s_w: the room starts exactly on the old builder's wide pose (frame 1092) and ends at rho_e; its log zoom
runs at g(v) times the wall's (see ramp below).
Layout: the mother's face FM sits on the window plane at m(v) (inside pane 1, never under wood) and on screen at M(v).
  room:  screen = s_r * (q - FM) + M
  wall:  screen = s_w * (p - m) + M        (so p = m lands on M)
M(v), m(v): cubic Hermite eases, start slopes matched to the old wide's motion at the join."""
import json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(f'{HERE}/geom.json'))
W, H = 1080, 1920; C = np.array([W / 2, H / 2])
KH = G['k_house_per_Wn']; TH = np.array(G['T_house'])
PAN = np.array(G['panes_Wn'])
FM = np.array([165., 862.]); FS = np.array([488., 868.]); HD = np.array([395., 1072.])     # wide px: mother face, son face, hands
S_WE = W / 941 * KH                                   # wall scale at the end (house plate at z = 1, as the old ending)
CAM_E = (np.array([470.5, 836.]) - TH) / KH           # Wn point at screen centre at the end

def old_G(fr):
    def trap(u, ei, eo):
        u = float(np.clip(u, 0, 1)); vm = 1.0 / (1 - ei / 2 - eo / 2)
        if ei > 0 and u < ei: return vm * u * u / (2 * ei)
        if eo > 0 and u > 1 - eo: return 1 - vm * (1 - u) ** 2 / (2 * eo)
        return vm * (u - ei / 2)
    return 0.76 * trap((fr - 1080) / (1410 - 1080), .08, .6)
def old_wide(fr):
    """make_s78n2 wide pose: zoom z, centre c (wide px); screen = z*W/941 * (q - c) + C"""
    z = 1.45 * np.exp(-old_G(fr)); c = np.array([470.5, 835.]) + (np.array([418., 1035.]) - np.array([470.5, 835.])) * (z - 1) / 0.45
    return z, c

def hermite(v, a, b):
    """h(0)=0, h(1)=1, h'(0)=a, h'(1)=b"""
    v = np.clip(v, 0, 1); v2 = v * v; v3 = v2 * v
    return (-2 * v3 + 3 * v2) + a * (v3 - 2 * v2 + v) + b * (v3 - v2)

class RigM:
    def __init__(s, P):
        s.P = P
        s.s_w0 = P['s_w0']; s.rho_e = P['rho_e']; s.Lw = np.log(s.s_w0 / S_WE)
        z0, c0 = old_wide(1092); s.s_r0 = z0 * W / 941; s.c0 = c0
        rho0 = s.s_r0 / s.s_w0
        # room log-zoom speed = g(v) * wall log-zoom speed, g = g0 + (g1 - g0) * smootherstep((v - v0) / (v1 - v0)), g1 solved so the
        # room ends at rho_e (2.5D, like the opening's rig): near the glass the window rushes in while the room barely recedes, then the
        # room recedes with the wall. g <= 1 keeps rho rising (the room never grows against the window).
        s.g0, s.v0, s.v1 = P['ramp']; s.Lr = np.log(s.s_r0 / (S_WE * s.rho_e))
        vv = np.linspace(0, 1, 8001); t = np.clip((vv - s.v0) / (s.v1 - s.v0), 0, 1); S = t * t * t * (t * (6 * t - 15) + 10)
        IS = np.concatenate([[0], np.cumsum((S[1:] + S[:-1]) / 2 * np.diff(vv))])
        s.g1 = s.g0 + (s.Lr / s.Lw - s.g0) / IS[-1]
        g = s.g0 + (s.g1 - s.g0) * S; s._vv = vv; s._g = g
        s._LR = np.concatenate([[0], np.cumsum((g[1:] + g[:-1]) / 2 * np.diff(vv))]) * s.Lw     # room log zoom done at v
        s.M0 = C + s.s_r0 * (FM - c0)                       # mother on screen at the join
        s.m0 = np.array(P['aw0']) + (s.M0 - C) / s.s_w0     # aw0 = Wn point at screen centre at the join (inside pane 4)
        s.me = np.array(P['me']); s.Me = C + S_WE * (s.me - CAM_E)
        s.aM = np.array(P.get('aM', [1, 1])); s.bM = np.array(P.get('bM', [1, 1]))
        s.am = np.array(P.get('am', [1, 1])); s.bm = np.array(P.get('bm', [1, 1]))
    def maps(s, v):
        sw = s.s_w0 * np.exp(-v * s.Lw); sr = s.s_r0 * np.exp(-float(np.interp(v, s._vv, s._LR))); rho = sr / sw
        M = s.M0 + (s.Me - s.M0) * np.array([hermite(v, s.aM[i], s.bM[i]) for i in (0, 1)])
        m = s.m0 + (s.me - s.m0) * np.array([hermite(v, s.am[i], s.bm[i]) for i in (0, 1)])
        wall = (sw, M - sw * m)                             # screen = sw * p + o
        room = (sr, M - sr * FM)
        house = (sw / KH, M - sw * m - sw / KH * TH)
        return dict(sw=sw, rho=rho, sr=sr, M=M, m=m, wall=wall, room=room, house=house,
                    dof=float(np.clip(s.P.get('dofK', 0.6) * sw * (1 - rho / s.rho_e), 0, s.P.get('dofMax', 8.0))))

# ---------------- clock: s78n frame -> v. Wall log speed (VS0 + beta*tau) * (1 - tau)^PEX over frames 1092..1409, VS0 chosen so
# the ROOM's log-zoom speed at the join equals the old wide's (the room is what is on screen at the join).
F_JOIN, F_LAST = 1092, 1409
def make_clock(R, pex=1.5):
    room_speed = old_G(F_JOIN + 0.5) - old_G(F_JOIN - 0.5)
    vs0 = room_speed / R.g0                                      # wall log speed per frame (room = g0 x wall at the join)
    NF = F_LAST - F_JOIN; tt = np.linspace(0, 1, 20001)
    beta = (R.Lw / NF - vs0 / (pex + 1)) * (pex + 1) * (pex + 2)
    sp = (vs0 + beta * tt) * (1 - tt) ** pex
    L = np.concatenate([[0], np.cumsum((sp[1:] + sp[:-1]) / 2 * np.diff(tt))]) * NF
    assert abs(L[-1] - R.Lw) < 1e-6 * R.Lw and beta > -vs0, (L[-1], R.Lw, beta)
    return lambda fr: float(np.interp((fr - F_JOIN) / NF, tt, L)) / R.Lw
