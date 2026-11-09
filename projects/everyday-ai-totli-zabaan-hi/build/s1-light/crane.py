"""S1L-v1 crane (shot 1) and master (shot 2): the FINAL5 opening rig (build/s1redo/opening/rig.py, used unchanged
by import) with three things swapped in:
1. the room plate: the outpainted room D3 is re-mapped into S-M1 pixels (S-M1 -> K-03t1 similarity measured by SIFT,
   scale ~0.998) and colour matched to S-M1, then S-M1 (or its closed-mouth plate M2) is pasted over it unchanged,
   with a 16 px ramp at its edges; the master's own push never shows that ramp.
2. timing: the rig ran 0 -> 2.90 s; here it runs 0 -> 1.80 s (tau = t * 2.90 / 1.80), so the dive lands on the audio's
   "dive lands" event (1.80).
3. framing: the rig lands on the master's push B(t) (zoom 1.05 -> 1.11 eased over 1.2 .. 2.6 s, drifting toward her),
   so shot 2 is the same camera continuing; no cut at the landing.
frame(t, mouth) works for 0 <= t <= 2.6 ("M1" open / "M2" closed)."""
import os, sys, json, numpy as np, cv2
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../..")
sys.path.insert(0, f"{P}/build/s1redo/opening"); import rig
sys.path.insert(0, H); import reg
T_LAND = 1.80; K = rig.T_LAND / T_LAND
SW, SH = 941, 1672
def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
MARG = 20
def B(t):
    """master framing at real time t: (x0, y0, cw, ch) in S-M px"""
    u = ease((t - 1.2) / 1.4); z = 1.05 + 0.06 * u
    cx, cy = (0.5 - 0.035 * u) * SW, (0.5 + 0.02 * u) * SH
    cw, ch = SW / z, SH / z
    x0 = min(max(cx - cw / 2, MARG), SW - MARG - cw); y0 = min(max(cy - ch / 2, MARG), SH - MARG - ch)
    return x0, y0, cw, ch
# re-seat the rig on the new framing (same formulas as rig.py's module setup)
rig.K_SRC = (SW, SH)
rig.shot0_box = lambda tau: B(tau / K)
_b = B(T_LAND)
rig.S_LAND = rig.W / _b[2]
rig.P_ROOM = np.array([_b[0] + _b[2] / 2, _b[1] + _b[3] / 2])
rig.LR = np.log(rig.S_LAND / rig.S_R0)
rig.PR0 = rig.PW0 + (rig.P_ROOM - rig.FACES) * rig.S_R0
rig._tb = None

_D3 = None; _PL = {}
def _d3():
    global _D3
    if _D3 is None:
        d3 = cv2.imread(f"{P}/build/s1redo/opening/D3.png"); k = cv2.imread(f"{P}/board/chatgpt/s1-polish/K-03t1__closed.png")
        m1 = cv2.imread(f"{H}/prep/plates/M1.png")
        M, ni, med = reg.sift_sim(m1, k)                       # S-M px -> K px
        ox, oy = rig.G["D3_K_offset"]; o = np.array([ox, oy], float)
        A = np.zeros((2, 3)); A[:, :2] = M[:, :2]; A[:, 2] = M[:, 2] + o - M[:, :2] @ o
        d = cv2.warpAffine(d3, A, (d3.shape[1], d3.shape[0]), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        reg_ = d[oy:oy + SH, ox:ox + SW]
        msk = np.full((SH, SW), 255, np.uint8)
        d = d.astype(np.float32)
        for c in range(3):                                      # colour match the outpaint to the new master
            s_ = reg_[..., c][msk > 0].astype(np.float32); t_ = m1[..., c][msk > 0].astype(np.float32)
            g = float(np.clip(t_.std() / max(s_.std(), 1e-3), 0.85, 1.15)); d[..., c] = d[..., c] * g + (t_.mean() - g * s_.mean())
        _D3 = (np.clip(d, 0, 255), ox, oy, dict(inliers=ni, med=med, M=M.tolist()))
    return _D3

def room_plate(name):
    if name not in _PL:
        d, ox, oy, _ = _d3(); d = d.copy()
        pl = cv2.imread(f"{H}/prep/plates/{name}.png").astype(np.float32)
        r = np.arange(SW, dtype=np.float32); rx = np.clip((np.minimum(r, SW - 1 - r)) / 16, 0, 1)
        r = np.arange(SH, dtype=np.float32); ry = np.clip((np.minimum(r, SH - 1 - r)) / 16, 0, 1)
        w = (ry[:, None] * rx[None, :])[..., None]
        d[oy:oy + SH, ox:ox + SW] = d[oy:oy + SH, ox:ox + SW] * (1 - w) + pl * w
        rgb = Image.fromarray(cv2.cvtColor(np.clip(d + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB))
        _PL[name] = rig.Pyr(rgb, 1.0, origin=(-ox, -oy), levels=3)
    return _PL[name]
rig.room_plate = room_plate

def frame(t, mouth):
    """RGB float32 1080x1920"""
    return rig.frame(t * K, mouth)
