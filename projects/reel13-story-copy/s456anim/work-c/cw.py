"""Agent C (shots 41, 43) helpers: crop boxes, crops for Codex, crop edits registered back into full frames."""
import sys, numpy as np
from pathlib import Path
from PIL import Image
from scipy import ndimage as ndi
P = Path("projects/reel13-story-copy")
sys.path.insert(0, str(P / "s3anim/work-a/tools"))
import comp  # noqa
WC = P / "s456anim/work-c"
FR = lambda n: P / f"board/frames/S4-{n}.png"
H, W = 1672, 941
YY, XX = np.mgrid[:H, :W]
OUTSZ = {"1:1": (1254, 1254), "3:2": (1536, 1024)}
BOX = {  # key: (box, aspect)
    "bf": ((440, 620, 700, 880), "1:1"),     # bully face 41 (talking 01a face on 01b head, and 01b face)
    "by": ((190, 660, 430, 900), "1:1"),     # boy face 41 (01b head)
    "bh": ((130, 870, 490, 1110), "3:2"),    # boy hands + lid 41
    "bf3": ((420, 720, 680, 980), "1:1"),    # bully face 03a
    "bf3b": ((590, 600, 850, 860), "1:1"),   # bully face 03b
    "by3": ((190, 700, 430, 940), "1:1"),    # boy face 43
    "bh3": ((110, 840, 410, 1040), "3:2"),   # boy pinch hand 43
    "sit": ((380, 560, 941, 1121), "1:1"),   # bully sit-back 43
}


def load(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(np.float32)


def save(p, A):
    Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8)).save(p)


def ell(cx, cy, rx, ry):
    return (((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2) <= 1


def boxm(x0, y0, x1, y1):
    z = np.zeros((H, W), bool); z[y0:y1, x0:x1] = True; return z


def crop(src, key, out):
    b, a = BOX[key]
    im = Image.open(src).convert("RGB") if not isinstance(src, np.ndarray) else Image.fromarray(np.clip(src + .5, 0, 255).astype(np.uint8))
    im.crop(b).resize(OUTSZ[a], Image.LANCZOS).save(out)


def uncrop(base, edit, key, ring=None, search=10):
    """Codex crop edit -> full frame (copy of base), aligned on ring (default: crop border band minus centre)"""
    b = BOX[key][0]
    E = Image.open(edit).convert("RGB").resize((b[2] - b[0], b[3] - b[1]), Image.LANCZOS)
    F = base.copy(); F[b[1]:b[3], b[0]:b[2]] = np.asarray(E).astype(np.float32)
    if ring is None:
        ring = boxm(b[0] + 8, b[1] + 8, b[2] - 8, b[3] - 8) & ~boxm(b[0] + 50, b[1] + 50, b[2] - 50, b[3] - 50)
    r = ring.copy(); r[::2] = False
    d, dx, dy = comp.best_shift(base, F, r, search)
    F2 = comp.shift(F, dx, dy)
    F2 = F2 + (base[ring] - F2[ring]).mean(0)
    # outside the crop keep base exactly
    inside = boxm(*b)
    F2[~inside] = base[~inside]
    return F2, (dx, dy, round(float(d), 1))


def blend(base, top, mask, feather=2.0):
    m = ndi.gaussian_filter(mask.astype(np.float32), feather)[..., None] if feather else mask.astype(np.float32)[..., None]
    return base * (1 - m) + top * m


def diffm(A, B, zone, thr=20, grow=4, close=3, minsz=60):
    df = (np.abs(A - B).max(2) > thr) & zone
    df = ndi.binary_opening(df, iterations=1); df = ndi.binary_closing(df, iterations=close); df = ndi.binary_fill_holes(df)
    lab, n = ndi.label(df)
    if n:
        sz = ndi.sum(df, lab, range(1, n + 1)); df = np.isin(lab, 1 + np.where(sz > minsz)[0])
    return ndi.binary_dilation(df, iterations=grow) & zone


def have(name):
    p = WC / "raw" / f"{name}.png"
    return p.exists() and p.stat().st_size > 10000


def uncrop_fit(base, edit, key, excl=None, srange=0.12, step=0.004):
    """Like uncrop, for an edit whose aspect/framing differs from the crop (ChatGPT in Chrome returns its own size):
    search uniform scale (+-2% x/y difference) and offset so the edit matches base on the crop minus excl."""
    b = BOX[key][0]; cw_, ch_ = b[2] - b[0], b[3] - b[1]
    T = base[b[1]:b[3], b[0]:b[2]]
    E0 = Image.open(edit).convert("RGB")
    ok = np.ones((ch_, cw_), bool)
    if excl is not None:
        ok &= ~ndi.binary_dilation(excl, iterations=10)[b[1]:b[3], b[0]:b[2]]
    ok[::2] = False; ok[:, ::2] = False
    s0 = max(cw_ / E0.width, ch_ / E0.height)   # fills the crop
    best = (1e9,)
    def score(sx, sy):
        w, h = round(E0.width * sx), round(E0.height * sy)
        if w < cw_ or h < ch_: return (1e9,)
        E = np.asarray(E0.resize((w, h), Image.BILINEAR)).astype(np.float32)
        bb = (1e9,)
        for oy in range(0, h - ch_ + 1, 2):
            for ox in range(0, w - cw_ + 1, 2):
                d = np.abs(E[oy:oy + ch_, ox:ox + cw_][ok] - T[ok]).mean()
                if d < bb[0]: bb = (d, sx, sy, ox, oy)
        return bb
    for s in np.arange(s0, s0 * (1 + srange), s0 * step):
        r = score(s, s)
        if r[0] < best[0]: best = r
    for fx in (0.98, 0.99, 1.01, 1.02):
        r = score(best[1] * fx, best[2]); best = r if r[0] < best[0] else best
        r = score(best[1], best[2] * fx); best = r if r[0] < best[0] else best
    d, sx, sy, ox, oy = best
    w, h = round(E0.width * sx), round(E0.height * sy)
    E = np.asarray(E0.resize((w, h), Image.LANCZOS)).astype(np.float32)
    bb = (1e9,)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            yy, xx = oy + dy, ox + dx
            if 0 <= yy <= h - ch_ and 0 <= xx <= w - cw_:
                dd = np.abs(E[yy:yy + ch_, xx:xx + cw_][ok] - T[ok]).mean()
                if dd < bb[0]: bb = (dd, xx, yy)
    _, ox, oy = bb
    C = E[oy:oy + ch_, ox:ox + cw_]
    okf = ok | True if excl is None else ~ndi.binary_dilation(excl, iterations=10)[b[1]:b[3], b[0]:b[2]]
    C = C + (T[okf] - C[okf]).mean(0)
    F = base.copy(); F[b[1]:b[3], b[0]:b[2]] = C
    return F, (round(sx, 4), round(sy, 4), ox, oy, round(float(bb[0]), 1))


def uncrop_any(base, edit, key, excl=None):
    """Codex outputs come at the crop's own aspect (plain uncrop); Chrome/ChatGPT outputs need the scale search."""
    if Image.open(edit).size == OUTSZ[BOX[key][1]]:
        return uncrop(base, edit, key)
    return uncrop_fit(base, edit, key, excl)
