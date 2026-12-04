"""Make an edit input with the wrong limb erased (never upload the mistake): pixels of MASKSRC inside the erase test
are replaced with the clean PLATE, then a crop at X0,Y0 of CW x CH is upscaled S x.
usage: prep_erase.py FRAME PLATE OUT X0,Y0,CW,CH,S MODE   MODE = h7a | h7b | h9"""
import cv2, numpy as np, sys
F = cv2.imread(sys.argv[1]); P = cv2.imread(sys.argv[2]); out = sys.argv[3]
X0, Y0, CW, CH, S = (int(v) for v in sys.argv[4].split(",")); mode = sys.argv[5]
H, W = F.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
if mode in ("h7a", "h7b"):
    m = cv2.imread(f"art/hook-v2/frames2/{mode.upper().replace('H7','H7')}-comp-mask.png".replace("H7A", "H7a").replace("H7B", "H7b"), 0) > 0
    m &= (xx > (290 if mode == "h7a" else 268)) & (yy < (955 if mode == "h7a" else 1015))
    sh = np.abs(F.astype(int) - P.astype(int)).max(2) > 0      # the soft hand shadow on the wall goes too
    sh &= (xx > 372) & (yy < (1000 if mode == "h7a" else 1060))
    m |= sh
else:
    rb = F[..., 2].astype(int) - F[..., 0].astype(int); Lc = cv2.cvtColor(F, cv2.COLOR_BGR2LAB)[..., 0]
    m = (rb > 25) & (Lc > 95) & (xx >= 108) & (xx < 162) & (yy >= 905) & (yy < 966)
    m = cv2.dilate(m.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    m &= (xx >= 100) & (xx < 162) & (yy >= 900) & (yy < 966)
    m |= (np.abs(F.astype(int) - P.astype(int)).max(2) > 0) & (xx >= 100) & (xx < 150) & (yy >= 900) & (yy < 940)
m = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
E = F.copy(); E[m] = P[m]
cv2.imwrite(out, cv2.resize(E[Y0:Y0 + CH, X0:X0 + CW], (CW * S, CH * S), interpolation=cv2.INTER_LANCZOS4))
cv2.imwrite(out.replace(".png", "-erased-full.png"), E)
print(mode, "erased px", int(m.sum()))
