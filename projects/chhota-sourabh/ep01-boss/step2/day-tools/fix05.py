#!/usr/bin/env python3
"""Fix 2 for shot 05: one room for the whole shot (S1-05's room: clean2 = S1-05 outside its boy, the clean empty
chair inside), the boy only pasted per drawing, and every slide drawing wears the S1-05 plate's own head (pixels,
scale 0.92 to 1.0, chin on the old chin), with a small 'oof' mouth while sliding and landing."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
EP = sys.argv[1]; OUTDIR = f"{EP}/step2/shots/05/"; WK = f"{EP}/step2/day-work/"
L = lambda p: np.asarray(Image.open(p).convert("RGB").resize((941, 1672))).astype(np.float32)
clean = L(WK + "05/clean-plate.png"); P05 = L(f"{EP}/board/frames/S1-05.png"); P05a = L(f"{EP}/board/frames/S1-05a.png")
H, W = clean.shape[:2]
YY, XX = np.mgrid[:H, :W]


def best_shift(A, B, box, search=12):
    x0, y0, x1, y1 = box; a = A[y0:y1, x0:x1]; best = (1e9, 0, 0)
    for dy in range(-search, search + 1):
        for dx in range(-search, search + 1):
            e = np.abs(a - B[y0 + dy:y1 + dy, x0 + dx:x1 + dx]).mean()
            if e < best[0]: best = (e, dx, dy)
    return best


def shift(a, dx, dy):
    yy = np.clip(np.arange(H) - dy, 0, H - 1); xx = np.clip(np.arange(W) - dx, 0, W - 1)
    return a[yy][:, xx]


def boymask(X, ref, thr=30, minarea=4000):
    d = np.abs(X - ref).max(2) > thr
    d = ndi.binary_opening(d, iterations=2)
    d = ndi.binary_closing(d, iterations=4)
    d = ndi.binary_fill_holes(d)
    lab, n = ndi.label(d); sz = ndi.sum(d, lab, range(1, n + 1))
    return np.isin(lab, 1 + np.nonzero(sz > minarea)[0])


def hairmask(X):
    r, g, b = X[..., 0], X[..., 1], X[..., 2]
    return ndi.binary_opening((X.max(2) < 120) & ((b - r) < 38) & ((b - g) < 38), iterations=1)


def feather(m, s=1.5):
    return np.clip(ndi.gaussian_filter(m.astype(np.float32), s), 0, 1)[..., None]


def save(a, name):
    Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8)).save(OUTDIR + name)


# the one room
M05 = boymask(P05, clean, thr=14)
ys, xs = np.nonzero(M05 & (YY > 900))
LEGBOX = (XX > xs.min() - 30) & (XX < xs.max() + 30) & (YY > 900) & (YY < ys.max() + 80)
M05d = ndi.binary_dilation(M05, iterations=6) | LEGBOX
clean2 = clean  # the clean chair is the room of every drawing (its slats sit a few px off S1-05's)
# the plate head (above the collar), with and without the oof mouth
oof = np.asarray(Image.open(WK + "fix2/p-05-oof.png").convert("RGBA")).astype(np.float32)
P05oof = P05 * (1 - oof[..., 3:] / 255) + oof[..., :3] * (oof[..., 3:] / 255)
HEADM = boymask(P05, clean) & (YY < 724) & ~((YY > 655) & (abs(XX - 482) > 100) & ~hairmask(P05))
_cush = (YY > 640) & ((P05[..., 0] - P05[..., 2]) < 75) & ~hairmask(P05) & (P05.max(2) > 120)
HEADM &= ~ndi.binary_dilation(_cush, iterations=2)
HEADM &= ~((YY > 690) & (np.abs(P05 - clean).max(2) < 22) & ~hairmask(P05)) & (YY < 721)
HEADM &= ~((YY > 700) & ((XX < 464) | (XX > 546)) & ~hairmask(P05))
_skin05 = ((P05[..., 0] - P05[..., 2]) > 60) & (P05[..., 0] > 180) & (XX > 360) & (XX < 620) & (YY > 440)
_hairtop = ndi.binary_dilation(hairmask(P05) | ndi.binary_opening(_skin05, iterations=2), iterations=3) | ((XX > 330) & (XX < 640) & (YY > 375) & (YY < 470))
HEADM &= ~((YY < 520) & ~_hairtop)
HEADM = ndi.binary_opening(HEADM, iterations=1)
_l, _n = ndi.label(HEADM); _sz = ndi.sum(HEADM, _l, range(1, _n + 1)); HEADM = _l == (1 + int(np.argmax(_sz)))
CHIN05 = (482, 712)


def head_layer(src, s, chin):
    """the plate head scaled by s about its chin, chin moved to `chin`: returns (rgb, alpha) full frame."""
    a = np.dstack([src, HEADM.astype(np.float32) * 255])
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    if s != 1:
        im = im.resize((round(W * s), round(H * s)), Image.LANCZOS)
    big = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ox, oy = round(chin[0] - CHIN05[0] * s), round(chin[1] - CHIN05[1] * s)
    big.paste(im, (ox, oy))
    arr = np.asarray(big).astype(np.float32)
    al = ndi.gaussian_filter(arr[..., 3] / 255, 1.0)
    return arr[..., :3], al[..., None]


def slide(name, raw, chin, s, mouth_oof=True, head_top=None):
    X = L(WK + "05/" + raw)
    e, dx, dy = best_shift(clean, X, (20, 20, 921, 320))
    X = shift(X, -dx, -dy)
    M = boymask(X, clean, thr=30) | (boymask(X, clean, thr=16) & (YY > chin[1] + 160))
    _l, _n = ndi.label(M); _sz = ndi.sum(M, _l, range(1, _n + 1)); M = ndi.binary_fill_holes(_l == (1 + int(np.argmax(_sz))))
    old_head = M & hairmask(X) & (YY < chin[1] + 10)
    # face: everything of the boy above the chin inside the hair's columns
    lab, n = ndi.label(old_head); sz = ndi.sum(old_head, lab, range(1, n + 1))
    old_head = lab == (1 + int(np.argmax(sz)))
    r, g, bb = X[..., 0], X[..., 1], X[..., 2]
    skin = M & ((r - bb) > 60) & (r > 150) & ~hairmask(X) & (YY < chin[1] + 8)
    lab2, n2 = ndi.label(skin)
    face = lab2 == lab2[chin[1] - 40, chin[0]] if lab2[chin[1] - 40, chin[0]] else np.zeros_like(skin)
    face = ndi.binary_fill_holes(ndi.binary_closing(face | old_head, iterations=4)) & ~(M & ~face & ~old_head & (YY > chin[1] - 20))
    old_head = ndi.binary_dilation(old_head | face, iterations=3)
    body = ndi.binary_opening(M & ~old_head, iterations=2)
    lab3, n3 = ndi.label(body); sz3 = ndi.sum(body, lab3, range(1, n3 + 1))
    body = np.isin(lab3, 1 + np.nonzero(sz3 > 0.02 * sz3.max())[0]) & (YY > chin[1] - 140)
    out = clean2 * (1 - feather(body)) + X * feather(body)
    hr, ha = head_layer(P05oof if mouth_oof else P05, s, chin)
    # neck: what neither the old body nor the new head covers under the chin is shadowed neck skin
    gap = (feather(body)[..., 0] < 0.5) & (ha[..., 0] < 0.5) & (abs(XX - chin[0]) < 46 * s) & (YY > chin[1] - 30) & (YY < chin[1] + 70)
    below = ndi.binary_dilation(body, iterations=3)
    gap &= np.cumsum(below[::-1], 0)[::-1] > 0  # only above some body pixel (the collar)
    neck = P05[716:721, 465:500].reshape(-1, 3).mean(0)
    gm = feather(gap, 1.2)
    out = out * (1 - gm) + neck * gm
    out = out * (1 - ha) + hr * ha
    save(out, name)
    print(name, "align", (dx, dy), "boy px", int(M.sum()), "old head px", int(old_head.sum()))
    return out


slide("05_slide-s03.png", "05-rs03.png", (500, 802), 0.92)
slide("05_slide-s04.png", "05-rs04.png", (482, 834), 0.95)
slide("05_slide-s08.png", "05-rs08.png", (475, 1052), 1.0)
slide("05_slide-s10.png", "05-rs10.png", (486, 1022), 1.0)
slide("05_slide-s11.png", "05-rs11.png", (485, 912), 1.0, mouth_oof=False)
# the opening sit: the 05a boy (with his cushion) on the one room
Ma = boymask(P05a, clean, thr=16)
save(clean2 * (1 - feather(Ma)) + P05a * feather(Ma), "05_sit-05a.png")
# the end pose: the S1-05 boy on the same room
_m = boymask(P05, clean, 30) | (boymask(P05, clean, 14) & (YY > 1000))
_l, _n = ndi.label(_m); _sz = ndi.sum(_m, _l, range(1, _n + 1)); _m = ndi.binary_fill_holes(_l == (1 + int(np.argmax(_sz))))
_m &= ~((YY < 520) & ~_hairtop)
_m |= (YY > 655) & (YY < 815) & (XX > 185) & (XX < 775)  # S1-05's cushion comes with him (no seam)
stand = clean * (1 - feather(_m)) + P05 * feather(_m)
save(stand, "05_stand.png")
# blink: the old blink patch (eyes only) on the stand
bl = np.asarray(Image.open(WK + "05/p-05-blink.png").convert("RGBA")).astype(np.float32)
save(stand * (1 - bl[..., 3:] / 255) + bl[..., :3] * (bl[..., 3:] / 255), "05_stand-blink.png")
# torso fills for the two leaning drawings (Codex, patched in the gap under the chin only)
for k in ("s03", "s04"):
    t = np.asarray(Image.open(WK + f"fix2/p-05-{k}t.png").convert("RGBA")).astype(np.float32)
    a = L(OUTDIR + f"05_slide-{k}.png")
    save(a * (1 - t[..., 3:] / 255) + t[..., :3] * (t[..., 3:] / 255), f"05_slide-{k}.png")
