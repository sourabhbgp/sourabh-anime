"""Paste the no-rain window view of one edited master into every frame of its camera.

Only the glass panes change: inside a per-camera window outline, minus grille bars and frame (dark brown, from the
target AND the shifted edit), minus the curtain (cream + its blue pattern), minus people (anime-seg, dilated).
Each target is registered to its camera master by the grille (integer shift). Output: work/norain/out/<id>.png and
a mask preview. Run with .venv-parler/bin/python from the board folder.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

BOARD = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = lambda p: os.path.join(BOARD, p)

CAMS = {
    # master original, edit, targets, window outline polygon in master coords
    "11": ("S2-11a", "work/norain/S2-11a-nr2.png", ["S2-11a", "S2-11b", "S2-11c"],
           [(28, 268), (110, 300), (210, 345), (212, 792), (45, 814), (28, 814)]),
    "12": ("S2-12b", "work/norain/S2-12b-nr.png", ["S2-12b"],
           [(110, 0), (874, 0), (874, 718), (110, 718)]),
    "14": ("S2-14a", "work/norain/S2-14a-nr.png", ["S2-14a", "S2-14b", "S2-14c"],
           [(290, 0), (928, 0), (928, 537), (290, 537)]),
    "16": ("S2-16a", "work/norain/S2-16-plate.png", ["S2-16a", "S2-16b", "S2-16c"],
           [(285, 0), (936, 0), (936, 584), (285, 584)]),
}


SEG_T, PERSON_D, CUR_D = 110, 2, 2
CLONE = {"12"}  # cameras whose edit-person gap is filled by cloning leaves (grille-aligned)


def load(p):
    im = Image.open(F(p)).convert("RGB")
    if im.size != (941, 1672):
        im = im.resize((941, 1672), Image.LANCZOS)
    return np.asarray(im).astype(np.float32)


def bars(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx = a.max(axis=2)
    return (mx < 135) & (r > g + 4) & (r >= b)


def curtain(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    cream = (r > 175) & (g > 150) & (r > g + 10) & (r > b + 12) & (g > b - 5) & ((r - b) < 90)
    # close over the blue leaf pattern, keep only big blobs
    c = ndi.binary_closing(cream, structure=np.ones((15, 15)))
    lab, n = ndi.label(c)
    if n:
        sizes = ndi.sum(c, lab, range(1, n + 1))
        keep = np.isin(lab, 1 + np.nonzero(sizes > 6000)[0])
        holes = ndi.binary_fill_holes(keep) & ~keep
        hl, hn = ndi.label(holes)
        small = np.zeros_like(keep)
        if hn:
            hs = ndi.sum(holes, hl, range(1, hn + 1))
            small = np.isin(hl, 1 + np.nonzero(hs < 2500)[0])
        c = keep | small
    return c


def polymask(poly, dx=0, dy=0):
    m = Image.new("L", (941, 1672), 0)
    ImageDraw.Draw(m).polygon([(x + dx, y + dy) for x, y in poly], fill=255)
    return np.asarray(m) > 0


def shift(a, dx, dy):
    return ndi.shift(a, (dy, dx) + ((0,) if a.ndim == 3 else ()), order=0, mode="nearest")


def register(ref, tgt, region, rng=14):
    """integer (dx, dy) so that tgt(x+dx, y+dy) ~ ref(x, y) on bar masks inside region"""
    br, bt = bars(ref) & region, bars(tgt)
    best = (1e9, 0, 0)
    ys, xs = np.nonzero(region)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    for dy in range(-rng, rng + 1):
        for dx in range(-rng, rng + 1):
            s = shift(bt, -dx, -dy)
            cost = (s[y0:y1, x0:x1] ^ br[y0:y1, x0:x1])[region[y0:y1, x0:x1]].mean()
            if cost < best[0]:
                best = (cost, dx, dy)
    return best


_sess = None


def seg_of(a, s=1024):
    global _sess
    import onnxruntime as ort
    if _sess is None:
        _sess = ort.InferenceSession(os.path.expanduser("~/.cache/huggingface/hub/models--skytnt--anime-seg/snapshots/"
                                     "493cb60893f47441b26ec4fb9a306bce9e342982/isnetis.onnx"), providers=["CPUExecutionProvider"])
    h, w = a.shape[:2]; r = s / max(h, w); nh, nw = int(h * r), int(w * r)
    im = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((nw, nh), Image.BILINEAR)).astype(np.float32) / 255
    pad = np.zeros((s, s, 3), np.float32); ph, pw = (s - nh) // 2, (s - nw) // 2; pad[ph:ph + nh, pw:pw + nw] = im
    o = _sess.run(None, {_sess.get_inputs()[0].name: pad.transpose(2, 0, 1)[None]})[0][0][0][ph:ph + nh, pw:pw + nw]
    return np.asarray(Image.fromarray((o * 255).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)).astype(np.float32)


def despeckle(a):
    """remove tiny round bright dots (drops on the glass) everywhere; longer leaf glints stay"""
    lum = a.mean(axis=2)
    th = lum - ndi.grey_opening(lum, size=(7, 7))
    cand = th > 22
    lab, n = ndi.label(cand)
    spk = np.zeros_like(cand)
    if n:
        sl = ndi.find_objects(lab)
        for i, s_ in enumerate(sl):
            h, w = s_[0].stop - s_[0].start, s_[1].stop - s_[1].start
            if h <= 6 and w <= 6:
                spk[s_] |= lab[s_] == i + 1
    spk = ndi.binary_dilation(spk, iterations=1)
    med = np.stack([ndi.median_filter(a[..., c], size=9) for c in range(3)], -1)
    out = a.copy(); out[spk] = med[spk]
    return out


def hairlike(a, cam=None):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    if cam == "12":  # only him: blue-black hair, pale lit flyaway strands
        dark = (a.max(axis=2) < 95) & (b >= g - 6)
        rim = (r > 140) & (r - b > 28) & (r > g + 12)
        return dark | rim
    dark = (a.max(axis=2) < 110) & (g <= r + 8)
    rim = (r > 140) & (r - b > 70) & (r > g + 25)
    return dark | rim


def fill(a, holes):
    """fill holes by normalized Gaussian convolution of the known pixels (several scales, coarse to fine)"""
    known = (~holes).astype(np.float32)
    out = a.copy()
    filled = np.zeros(holes.shape, bool)
    for sig in (2, 4, 8, 16, 32):
        num = np.stack([ndi.gaussian_filter(a[..., c] * known, sig) for c in range(3)], -1)
        den = ndi.gaussian_filter(known, sig)[..., None]
        ok = (den[..., 0] > 0.05) & holes & ~filled
        out[ok] = (num / np.maximum(den, 1e-6))[ok]
        filled |= ok
    return out


def clone_fill(out, src, vis, bad, barsT, rmin=40, rmax=260, step=3):
    """fill each visible hole component by copying src from an offset where src is background and its grille
    matches the target grille; feathered paste"""
    lab, n = ndi.label(ndi.binary_dilation(vis, iterations=3))
    barsS = bars(src)
    out = out.copy()
    H, W = vis.shape
    for i in range(1, n + 1):
        comp = lab == i
        if comp.sum() < 30:
            continue
        ys, xs = np.nonzero(comp)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        best = None
        for dy in range(-rmax, rmax + 1, step):
            for dx in range(-rmax, rmax + 1, step):
                if abs(dx) < rmin and abs(dy) < rmin:
                    continue
                sy0, sy1, sx0, sx1 = y0 + dy, y1 + dy, x0 + dx, x1 + dx
                if sy0 < 0 or sx0 < 0 or sy1 > H or sx1 > W:
                    continue
                c = comp[y0:y1, x0:x1]
                badc = (bad[sy0:sy1, sx0:sx1] & c).mean()
                if badc > 0.002:
                    continue
                barc = (barsS[sy0:sy1, sx0:sx1] ^ barsT[y0:y1, x0:x1])[c].mean()
                if best is None or barc < best[0]:
                    best = (barc, dx, dy)
        if best is None:
            continue
        _, dx, dy = best
        a = ndi.gaussian_filter(comp.astype(np.float32), 2)[y0:y1, x0:x1][..., None]
        a = np.maximum(a, comp[y0:y1, x0:x1][..., None])
        patch = src[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
        out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - a) + patch * a
        print("     clone comp", i, int(comp.sum()), "px from offset", dx, dy, "bar mismatch %.3f" % best[0])
    return out


def main(only=None):
    os.makedirs(F("work/norain/out"), exist_ok=True)
    for cam, (master, edit, targets, poly) in CAMS.items():
        if only and cam not in only:
            continue
        M = load("frames/%s.png" % master)
        E = despeckle(load(edit))
        P = polymask(poly)
        ce, ex, ey = register(M, E, P)
        print("cam", cam, "edit->master shift", ex, ey, "cost %.3f" % ce)
        E_m = shift(E, -ex, -ey)  # edit in master coords
        E_m = fill(E_m, ndi.binary_dilation(bars(E_m), iterations=2))  # no grille in the edit: every bar comes from the original
        segE_m = shift(seg_of(E_m), 0, 0)
        for t in targets:
            T = load("frames/%s.png" % t)
            ct, tx, ty = register(M, T, P)
            # target(x+tx, y+ty) ~ master(x, y): move master-coord things by (+tx, +ty)
            E_t = shift(E_m, tx, ty)
            region = polymask(poly, tx, ty)
            segf = np.asarray(Image.open(F("work/norain/seg/%s.png" % t))).astype(np.float32)
            core = ndi.binary_erosion(segf > 200, iterations=10)
            fringe = ndi.binary_dilation(segf > 15, iterations=3) & ~core
            near = ndi.binary_dilation(segf > 15, iterations=40) & ~core
            hairT = hairlike(T, cam) & near
            # the edit's own people filled out of its background, so no ghost strands come in
            segE = shift(segE_m, tx, ty)
            holeE = ndi.binary_dilation(segE > 40, iterations=4)
            Ebg = fill(E_t, holeE)
            if cam in CLONE:
                vis = holeE & region & ~core & ~hairT
                Ebg = clone_fill(Ebg, E_t, vis, holeE | ~region | ndi.binary_dilation(curtain(T) | curtain(E_t), iterations=8), bars(T), rmax=330)
            E_t = Ebg
            bT = bars(T)
            cur = ndi.binary_dilation(curtain(T), iterations=CUR_D) & ~ndi.binary_dilation(segf > 15, iterations=3)
            keepout = bT | cur | core | hairT
            m = region & ~keepout
            alpha = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32)[..., None] / 255
            out = T * (1 - alpha) + E_t * alpha
            Image.fromarray(out.round().clip(0, 255).astype(np.uint8)).save(F("work/norain/out/%s.png" % t))
            prev = T * 0.55 + np.array([255, 0, 255], np.float32) * 0.45 * alpha + T * 0.45 * (1 - alpha)
            Image.fromarray(prev.round().clip(0, 255).astype(np.uint8)).save(F("work/norain/out/%s-mask.png" % t))
            print("  ", t, "shift", tx, ty, "cost %.3f" % ct, "pasted px", int(m.sum()))


if __name__ == "__main__":
    main(sys.argv[1:] or None)
