"""S1L-v2 crane: crane.py with the room around S-M1 taken from an outpaint of S-M1 itself
(board/chatgpt/s1-light/v2/outM.png: S-M1 at 0.569 in the middle of a 2:3 canvas = room px -430..1370 x -514..2186),
so everything seen through the window during the dive is one consistent image (v1 used the old K-03t1 outpaint: a
blue-sky window met S-M1's sunny one at about 1.3 s). The outpaint is shifted per column onto S-M1 (see _d3), scaled
up to room px with Lanczos, colour matched, and S-M1 itself is pasted over it with a 20 px edge ramp."""
import os, sys, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../.."); sys.path.insert(0, H)
import crane, reg
from crane import *   # frame, B, T_LAND ...
OX, OY, CW, CH = 430, 514, 1800, 2700
def _d3():
    if crane._D3 is None:
        o = cv2.imread(f"{P}/board/chatgpt/s1-light/v2/outM.png")
        m1 = cv2.imread(f"{H}/prep/plates/M1.png")
        s = CW / o.shape[1]
        big = cv2.resize(o, (CW, int(round(o.shape[0] * s))), interpolation=cv2.INTER_LANCZOS4)
        big = cv2.copyMakeBorder(big, 0, max(0, CH - big.shape[0]), 0, 0, cv2.BORDER_REPLICATE)[:CH]
        # Codex redrew the middle in two parts: the left half (and the bottom right) sit 55 px right of S-M1, the upper right
        # sits on it (SIFT per tile). The outpaint continues each edge from its own part, so the canvas is shifted per
        # column: 55 px on the left, 0 on the right, a smooth ramp across the middle (hidden under S-M1 except plain
        # ceiling and floor). Measured shifts per tile are in the S1L-v2 report.
        xr = np.arange(CW, dtype=np.float32) - OX
        u = np.clip((xr - 380) / 240, 0, 1); dx = 55.0 * (1 - u * u * (3 - 2 * u))
        mx = np.tile(np.arange(CW, dtype=np.float32) - dx, (CH, 1)); my = np.tile((np.arange(CH, dtype=np.float32) - 1.3)[:, None], (1, CW))
        big = cv2.remap(big, mx, my, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        # then the seam band: optical flow (DIS) and a low-frequency colour ratio measured on S-M1's edge band, carried
        # outward from the nearest edge point with a 250 px decay, so lines and light continue across S-M1's border
        g = lambda x: cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
        R_ = big[OY:OY + 1672, OX:OX + 941]
        fl = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(g(m1), g(R_), None)     # m1(p) ~ R_(p + fl)
        lr = np.log(np.maximum(cv2.GaussianBlur(m1.astype(np.float32), (0, 0), 60), 1) / np.maximum(cv2.GaussianBlur(R_, (0, 0), 60), 1)).mean(2, keepdims=True)   # brightness only, no tint
        yy, xx = np.mgrid[:CH, :CW].astype(np.float32)
        cx = np.clip(xx - OX, 12, 928).astype(int); cy = np.clip(yy - OY, 12, 1659).astype(int)          # nearest point of the band
        dist = np.hypot(np.maximum(np.maximum(OX - xx, xx - (OX + 940)), 0), np.maximum(np.maximum(OY - yy, yy - (OY + 1671)), 0))
        dec = np.exp(-dist / 250)[..., None]
        F_ = cv2.GaussianBlur(fl, (0, 0), 20)[cy, cx] * dec; G_ = cv2.GaussianBlur(lr, (0, 0), 20)[..., None][cy, cx] * np.exp(-dist / 150)[..., None]
        big = cv2.remap(big, xx + F_[..., 0], yy + F_[..., 1], cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE) * np.exp(np.clip(G_, -0.15, 0.15))
        ni, med, M = 0, float(np.median(np.linalg.norm(fl[:24], axis=-1))), np.eye(2, 3)
        crane._D3 = (np.clip(big, 0, 255), OX, OY, dict(inliers=ni, med=med, M=M.tolist()))
        print("crane2 outpaint: column shift 55 -> 0 px")
    return crane._D3
crane._d3 = _d3
