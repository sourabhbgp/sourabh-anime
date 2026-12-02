"""Shot 05 fix round 2: the bully's turn from ONE body key (raw/Ta.png: a natural partial turn, hips, knees and feet
swing to the aisle with the chest and head) plus in-betweens raw/i1x..i3x, composited with a TIGHT figure matte:
 - Cb = raw/cleanbg.png (Codex: 05a without the bully, his legs too) registered to the plate
 - Mo = the plate's own bully (plate vs Cb); revealed background comes from Cb only inside Mo
 - Fd = each drawing's bully (drawing vs Cb), largest piece, filled; the figure's colours fitted to the plate on the
   background around it, then the white shirt gain-matched to the plate's shirt
 - the tiffin stack is always the plate's pixels (it stands in front of him)
So outside Mo and Fd every pixel is the plate (no background jump).
i0 (head comes down level) is a plain head patch against the plate. Td3 = T with the figure 3 px lower (shoulders
shake with the class laugh)."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402

D = "projects/reel13-story-copy/s1anim/shots/05"
pl = "projects/reel13-story-copy/board/frames/S1-05a.png"
ZONE = [[405, 470, 941, 1520]]
HEAD = [[540, 470, 941, 780]]   # hair against the dark board: lower threshold
P = np.asarray(Image.open(pl).convert("RGB"), np.float32)
Z = comp.zone_mask(P.shape, ZONE)


def reg(path):
    Ei = Image.open(path).convert("RGB")
    err, s, dx, dy = comp.register(P, np.asarray(Ei, np.float32), Z)
    E = np.asarray(comp.warp(Ei, s, dx, dy, (941, 1672)), np.float32)
    ring = ndi.binary_dilation(Z, iterations=30) & ~Z
    for c in range(3):
        x, y = E[..., c][ring], P[..., c][ring]
        g = float(np.clip(np.std(y) / (np.std(x) + 1e-6), 0.9, 1.1))
        E[..., c] = (E[..., c] - x.mean()) * g + y.mean()
    print(f"  {path.split('/')[-1]}: err {err:.2f} s {s:.4f} d ({dx:+.1f},{dy:+.1f})")
    return np.clip(E, 0, 255)


def biggest(m, close=6, minpx=None):
    m = ndi.binary_closing(m, iterations=close)
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m)
    if not n:
        return m
    sz = ndi.sum(m, lab, range(1, n + 1))
    if minpx:                      # every big piece (the legs under the desk are a separate piece)
        return np.isin(lab, 1 + np.where(sz >= minpx)[0])
    return lab == 1 + int(np.argmax(sz))


def figure(E, C, thr=30):
    d = ndi.gaussian_filter(np.abs(E - C).max(2), 1.5)
    H = comp.zone_mask(E.shape, HEAD)
    m = ((d > thr) | ((d > 12) & H & (E.mean(2) < 70))) & Z
    return biggest(m, 8, minpx=1500) & Z


# the tiffin stack (saturated red / yellow / blue) always stays the plate's
st = comp.zone_mask(P.shape, [[650, 850, 880, 1015]]) & ((P.max(2) - P.min(2)) > 60)
st = biggest(st, 4)
st = ndi.binary_erosion(st, iterations=1)       # no plate shirt rim around the stack
KEEP = 1 - ndi.gaussian_filter(st.astype(np.float32), 0.7).clip(0, 1)

C = reg(f"{D}/raw/cleanbg.png")
Mo = ndi.binary_dilation(figure(P, C), iterations=3) & Z
SHIRT_P = (P.max(2) - P.min(2) < 30) & (P.mean(2) > 165) & Mo
print("old bully px", int(Mo.sum()), "plate shirt", P[SHIRT_P].mean(0).round(1))


def save(rgb, region, out, keep=True):
    a = ndi.gaussian_filter(region.astype(np.float32), 1.2)
    a = np.where(region, np.maximum(a, 0.5), a)
    a[~Z] = 0
    if keep:
        a = a * KEEP
    Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8), "RGBA").save(out)


def turn_patch(name, src, shift=0):
    E = reg(src)
    F = figure(E, C)
    sh = (E.max(2) - E.min(2) < 30) & (E.mean(2) > 165) & F
    gain = P[SHIRT_P].mean(0) / (E[sh].mean(0) + 1e-6)
    E = E * np.clip(gain, 0.9, 1.1)[None, None, :] * F[..., None] + E * (~F)[..., None]
    if shift:
        E = np.roll(E, shift, 0)
        F = np.roll(F, shift, 0)
    F = ndi.binary_dilation(F, iterations=2) & Z
    rgb = np.where(F[..., None], E, C)
    save(rgb, F | Mo, f"{D}/p/{name}.png")
    print(f"{name}: figure px {int(F.sum())} shirt gain {np.round(gain, 3)}")
    return F


if __name__ == "__main__":
    which = sys.argv[1:] or ["T", "i1", "i2", "i3", "i0"]
    src = {"T": "Ta", "i1": "i1a", "i2": "i2a", "i3": "i3a", "i0": "i0a"}
    for a in which:
        k, _, v = a.partition("=")
        if v:
            src[k] = v
        if k == "i0":
            comp.patch(pl, f"{D}/raw/{src['i0']}.png", [[560, 470, 860, 800]], f"{D}/p/i0.png", thr=18, grow=6,
                       feather=3)
        else:
            turn_patch(k, f"{D}/raw/{src[k]}.png")
            if k == "T":
                turn_patch("Td3", f"{D}/raw/{src[k]}.png", shift=3)
