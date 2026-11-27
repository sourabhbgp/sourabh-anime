"""Shot 16 arrival (fix round 2): 4 Codex walking poses (mum-a1, a15, a3, p23), each pasted in place (Mummy zone only)
and then the PLATE's own head (hair, face, clip) pasted on top at the pose's head position (bindi offset), so one face
drawing is carried through and lands exactly on the plate."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import comp  # noqa: E402

EP = HERE.parent.parent
D = EP / "step2/shots/16"
PL = EP / "board/frames/S1-16.png"
P = np.asarray(Image.open(PL).convert("RGB"), np.float32)
HB = (520, 270, 941, 660)  # head box in the plate
lum = lambda a: a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11


def head_mask():
    """the plate's head = where the plate differs from the Codex clean background (Mummy removed), in the head box."""
    Ei = Image.open(D / "raw/clean.png").convert("RGB").resize((941, 1672), Image.LANCZOS)
    Z = comp.zone_mask(P.shape, [[480, 250, 941, 1672]])
    err, s, dx, dy = comp.register(P, np.asarray(Ei, np.float32), Z)
    C = np.asarray(comp.warp(Ei, s, dx, dy, (941, 1672)), np.float32)
    d = ndi.gaussian_filter(np.abs(P - C).max(2), 1.0)
    x0, y0, x1, y1 = HB
    m = np.zeros(P.shape[:2], bool)
    m[y0:y1, x0:x1] = d[y0:y1, x0:x1] > 28
    # inside the framed picture only hair/clip pixels count (dark, unsaturated); the frame itself never moves
    L = lum(P)
    hairish = (L < 75) & (np.abs(P[..., 0] - P[..., 2]) < 28)
    fb = np.zeros_like(m)
    fb[235:495, 800:] = True
    m &= ~fb | ndi.binary_dilation(hairish, iterations=1)
    m = ndi.binary_closing(m, iterations=2)
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m)
    sizes = ndi.sum(m, lab, range(1, n + 1))
    m = lab == 1 + int(np.argmax(sizes))
    m = ndi.binary_fill_holes(m)
    m &= ~fb | ndi.binary_dilation(hairish & (L < 55), iterations=1)
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m)
    m = lab == 1 + int(np.argmax(ndi.sum(m, lab, range(1, n + 1))))
    return m


def bindi(img):
    A = img
    r = (A[..., 0] > 140) & (A[..., 1] < 80) & (A[..., 2] < 90)
    r[:250] = False
    r[700:] = False
    r[:, :480] = False
    lab, n = ndi.label(r)
    best = None
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if 20 < len(xs) < 200:
            w, h = np.ptp(xs) + 1, np.ptp(ys) + 1
            if 0.6 < w / h < 1.6 and (best is None or ys.mean() < best[2]):
                best = (len(xs), xs.mean(), ys.mean())
    return best


def head_patch(pose_name, dx, dy, out):
    M0 = head_mask()
    M = ndi.shift(M0.astype(np.float32), (dy, dx), order=0) > 0.5
    fb = np.zeros_like(M0)
    fb[235:495, 808:] = True
    hole = ndi.binary_dilation(M0, iterations=2) & ~M & fb
    if hole.any() and dx < 0:
        Ei = Image.open(D / "raw/clean.png").convert("RGB").resize((941, 1672), Image.LANCZOS)
        Z = comp.zone_mask(P.shape, [[480, 250, 941, 1672]])
        err, s, cx, cy = comp.register(P, np.asarray(Ei, np.float32), Z)
        C = np.asarray(comp.warp(Ei, s, cx, cy, (941, 1672)), np.float32)
        # local fit on the picture frame (outside her head): Codex moved the frame a little in the clean plate
        ok = fb & ~ndi.binary_dilation(M0, iterations=4)
        ok[:, 935:] = False
        best = (1e9, 0, 0)
        for ty in range(-30, 31):
            for tx in range(-30, 31):
                Cs = np.roll(C, (ty, tx), (0, 1))
                e = float(np.abs(Cs - P)[ok].mean())
                if e < best[0]:
                    best = (e, ty, tx)
        print(pose_name, "frame fit err %.1f shift" % best[0], best[1:])
        C = np.roll(C, best[1:], (0, 1))
        ha = ndi.gaussian_filter(hole.astype(np.float32), 1.2)
        Image.fromarray(np.uint8(np.dstack([np.clip(C, 0, 255), ha * 255])), "RGBA").save(str(out).replace("-head", "-fill"))
        print(pose_name, "fill px", int(hole.sum()))
    a = ndi.gaussian_filter(M.astype(np.float32), 1.2)
    sh = np.stack([ndi.shift(P[..., c], (dy, dx), order=1) for c in range(3)], -1)
    Image.fromarray(np.uint8(np.dstack([np.clip(sh, 0, 255), a * 255])), "RGBA").save(out)


if __name__ == "__main__":
    pb = bindi(P)
    print("plate bindi", pb)
    for n in sys.argv[1:]:
        src = D / "raw" / f"{n}.png"
        comp.patch(PL, src, [[480, 250, 941, 1672]], D / "p" / f"{n}.png", grow=10, feather=5, edge=True)
        q = np.asarray(Image.open(D / "p" / f"{n}.png"), np.float32)
        # the framed picture (top right) stays plate pixels; Codex shifted it in some poses
        keep = np.ones(q.shape[:2], np.float32)
        keep[235:495, 808:] = 0
        q[..., 3] *= ndi.gaussian_filter(keep, 2)
        Image.fromarray(np.uint8(q), "RGBA").save(D / "p" / f"{n}.png")
        b = bindi(q[..., :3] * (q[..., 3:] > 0) + 0)
        if b is None:
            print(n, "no bindi found")
            continue
        dx, dy = round(b[1] - pb[1]), round(b[2] - pb[2])
        print(n, "bindi offset", dx, dy)
        head_patch(n, dx, dy, D / "p" / f"{n}-head.png")
