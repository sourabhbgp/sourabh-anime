"""item 4: the Codex wrist edits (w-*.png: watch out, bare wrist, mustard cuff) back into the insert drawings, wrist only.
Each edit is ECC-registered (translation+scale) on its crop outside the wrist, then pasted inside its difference from the
original crop (wrist box only, feathered). Writes video/r14o/art/n10raw/ins13-*.png (the n10 raws with the fix)."""
import numpy as np, cv2, scipy.ndimage as nd
from PIL import Image
A = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/"
RAW = A + "video/r14n/parts/n10/art/raw/"; OUT = A + "video/r14o/art/n10raw/"; W = A + "video/r14o/art/"
C = {'new': (360, 1010, 780, 1430), 's1': (355, 1140, 780, 1565), 's1b': (355, 1247, 780, 1672), 's2': (430, 1252, 840, 1662)}
# wrist box inside each crop (crop px): watch, strap and cuff; nothing of the fingers, scarf or coat body beyond the cuff
WB = {'new': (80, 80, 310, 310), 's1': (50, 100, 310, 330), 's1b': (50, 140, 310, 360), 's2': (60, 300, 270, 410)}
for n, (x0, y0, x1, y1) in C.items():
    full = np.asarray(Image.open(RAW + f"ins13-{n}.png").convert("RGB"), np.float32)
    org = full[y0:y1, x0:x1].copy(); h, w = org.shape[:2]
    ed = np.asarray(Image.open(W + f"raw/w-{n}.png").convert("RGB").resize((w, h), Image.LANCZOS), np.float32)
    g0 = cv2.cvtColor(org.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    g1 = cv2.cvtColor(ed.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    m = np.ones((h, w), np.uint8); bx = WB[n]; m[bx[1]:bx[3], bx[0]:bx[2]] = 0
    wm = np.eye(2, 3, dtype=np.float32)
    cc, wm = cv2.findTransformECC(g0, g1, wm, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), m, 5)
    edr = cv2.warpAffine(ed, wm, (w, h), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    d = cv2.GaussianBlur(np.abs(edr - org).max(2), (0, 0), 1.5) > 22
    box = np.zeros((h, w), bool); box[bx[1]:bx[3], bx[0]:bx[2]] = True
    d &= box; d = nd.binary_closing(d, iterations=4); d = nd.binary_fill_holes(d)
    lab, k = nd.label(d)
    if k:
        sz = nd.sum(d, lab, range(1, k + 1)); d = np.isin(lab, 1 + np.where(sz >= 80)[0])
    d = nd.binary_dilation(d, iterations=4) & box
    f = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 2.0)[..., None]
    out = full.copy(); out[y0:y1, x0:x1] = org * (1 - f) + edr * f
    Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(OUT + f"ins13-{n}.png")
    print(n, "cc %.4f" % cc, "shift", np.round(wm[:, 2], 1).tolist(), "px", int(d.sum()))
# s2: the watch also shows in the last 10 rows under the Codex crop (raw y 1662-1672): inpaint its grey/black pixels
im = np.asarray(Image.open(OUT + "ins13-s2.png").convert("RGB"))
hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV)
reg = np.zeros(im.shape[:2], bool); reg[1640:1672, 470:760] = True
bad = reg & ((hsv[..., 1] < 90) | (hsv[..., 2] < 90))
bad = nd.binary_dilation(bad, iterations=3) & reg
fix = cv2.inpaint(im, bad.astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA)
Image.fromarray(fix).save(OUT + "ins13-s2.png"); print("s2 edge inpaint px", int(bad.sum()))
