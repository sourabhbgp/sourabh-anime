#!/usr/bin/env python3
"""Fix 3 for shot 03 (lip sync): one mouth set painted on the approved plate board/frames/S1-03.png, head locked.
The plate's own grin is erased (harmonic skin fill), then six mouths are painted at the plate grin's scale in its
colours (dark brown line, dark red inside, coral tongue, white teeth): closed (smug smile), mb (lips pressed),
small, aa (the plate grin without the fang), ee (wide, both teeth rows), o (round). Only the mouth area changes.
Run with .venv-parler/bin/python (numpy, scipy, PIL):  python fix03b.py <episode dir>"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

EP = sys.argv[1]
D = f"{EP}/step2/shots/03/"
plate = np.asarray(Image.open(f"{EP}/board/frames/S1-03.png").convert("RGB")).astype(np.float32)
H, W = plate.shape[:2]
SS = 8                                      # supersampling for the painted shapes
X0, Y0, X1, Y1 = 455, 630, 560, 725         # work box (plate px); everything outside stays the plate
LINE = np.array([44, 21, 11.])              # plate mouth line
INNER = np.array([124, 44, 29.])
TONGUE = np.array([243, 116, 88.])
TEETH = np.array([251, 250, 247.])
TSHADE = np.array([214, 196, 196.])
LIP = np.array([226, 136, 86.])             # soft lip/crease tone (darker skin)

# 1. erase the plate grin: mask = non-skin pixels around the mouth, filled by Laplace relaxation from the border
box = plate[Y0:Y1, X0:X1]
skin = np.array([253, 167, 104.])
far = np.abs(box - skin).max(2) > 22
mz = np.zeros_like(far); mz[643 - Y0:708 - Y0, 468 - X0:546 - X0] = True
hole = ndi.binary_dilation(far & mz, iterations=3)
clean = box.copy()
clean[hole] = skin
for _ in range(1500):
    avg = (np.roll(clean, 1, 0) + np.roll(clean, -1, 0) + np.roll(clean, 1, 1) + np.roll(clean, -1, 1)) / 4
    clean[hole] = avg[hole]

# 2. shapes (plate px), drawn at SS x in box-local coordinates
bh, bw = (Y1 - Y0) * SS, (X1 - X0) * SS
yy, xx = np.mgrid[0:bh, 0:bw]
px = lambda x: (x - X0) * SS
py = lambda y: (y - Y0) * SS


def bez(p0, p1, p2, n=80):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * np.array(p0) + 2 * (1 - t) * t * np.array(p1) + t ** 2 * np.array(p2)


def poly_mask(pts):
    from PIL import ImageDraw
    im = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(im).polygon([(px(x), py(y)) for x, y in pts], fill=1)
    return np.asarray(im).astype(bool)


def mouth(left, right, top_ctrl, depth, p=0.8):
    """The plate's "D" mouth: an arched top (quadratic) and a round bowl below (half ellipse) meeting at the corners."""
    top = bez(left, top_ctrl, right)
    th = np.linspace(0, np.pi, 120)
    u = (1 + np.cos(th)) / 2                              # 1 at the right corner, 0 at the left
    bx = left[0] + (right[0] - left[0]) * u
    by = left[1] + (right[1] - left[1]) * u + depth * np.sin(th) ** p
    return poly_mask(np.vstack([top, np.stack([bx, by], 1)]))


def stroke(pts, w0, w1):
    """Thick curve, width w1 in the middle tapering to w0 at the ends (plate px)."""
    pts = np.asarray(pts, float)
    d = np.gradient(pts, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    t = np.linspace(0, 1, len(pts))
    w = (w0 + (w1 - w0) * np.sin(np.pi * t))[:, None] / 2
    return poly_mask(np.vstack([pts + nrm * w, (pts - nrm * w)[::-1]]))


def disk(c, r):
    return (xx - px(c[0])) ** 2 + (yy - py(c[1])) ** 2 <= (r * SS) ** 2


def colband(inner, k0, from_top=True):
    """Per column: the first k(x) px of the inner region from its top (or bottom) edge, tapering to 0 at the sides."""
    cols = np.where(inner.any(0))[0]
    out = np.zeros_like(inner)
    if not len(cols):
        return out
    c0, c1 = cols[0], cols[-1]
    for c in cols:
        ys = np.where(inner[:, c])[0]
        u = (c - (c0 + c1) / 2) / ((c1 - c0) / 2 + 1e-6)
        k = int(k0 * SS * max(0, 1 - u * u) ** 0.5)
        if from_top:
            out[ys[0]:ys[0] + k, c] = True
        else:
            out[max(0, ys[-1] - k + 1):ys[-1] + 1, c] = True
    return out & inner


def open_mouth(left, right, top_ctrl, bot_ctrl, teeth_up=0, teeth_dn=0, tongue=0, ellipse=None):
    if ellipse:                                           # (cx, cy, rx, ry): round mouth, no corners
        cx, cy, rx, ry = ellipse
        outer = ((xx - px(cx)) / (rx * SS)) ** 2 + ((yy - py(cy)) / (ry * SS)) ** 2 <= 1
    else:
        outer = mouth(left, right, top_ctrl, bot_ctrl)
    inner = ndi.binary_erosion(outer, iterations=int(2.4 * SS))
    inner = np.roll(inner, int(0.6 * SS), 0) & outer       # heavier line on top, lighter at the bottom
    layers = [(LINE, outer), (INNER, inner)]
    if tongue:                                            # (top y at the centre, drop at the sides): an arched tongue
        ty, sag = tongue
        cols = np.where(inner.any(0))[0]
        u = (xx - (cols[0] + cols[-1]) / 2) / ((cols[-1] - cols[0]) / 2)
        layers.append((TONGUE, inner & (yy >= py(ty + sag * u * u))))
    for k, top in ((teeth_up, True), (teeth_dn, False)):
        if k:
            tb = colband(inner, k, from_top=top)
            edge = tb & ~(np.roll(tb, -SS, 0) if top else np.roll(tb, SS, 0))
            layers += [(TEETH, tb), (TSHADE, edge & tb)]
    return layers


def aa(m):
    return m / (SS * SS)


def down(mask):
    return mask.reshape(bh // SS, SS, bw // SS, SS).mean((1, 3))[..., None]


def paint(layers):
    img = clean.copy()
    for col, m in layers:
        a = down(m)
        img = img * (1 - a) + col * a
    return img


CX = 506
SHAPES = {
    # smug closed smile: U curve, right corner a bit higher (smirk), soft lower-lip crease under it
    "closed": [(LIP, stroke(bez((CX - 13, 690), (CX, 694), (CX + 13, 689)), 0.8, 2.2)),
               (LINE, stroke(bez((CX - 27, 670), (CX - 2, 688), (CX + 27, 666)), 1.4, 3.6)),
               (LINE, stroke(bez((CX - 30, 667), (CX - 28, 669), (CX - 25, 672)), 1.2, 2.2)),
               (LINE, stroke(bez((CX + 30, 663), (CX + 28, 665), (CX + 25, 668)), 1.2, 2.2))],
    # lips pressed (M/B): flat line, shorter, rolled-in lower lip under it
    "mb": [(LIP, stroke(bez((CX - 14, 685), (CX, 691), (CX + 14, 685)), 1.0, 3.0)),
           (LINE, stroke(bez((CX - 23, 677), (CX, 679), (CX + 23, 676)), 1.8, 4.4))],
    "small": open_mouth((CX - 21, 672), (CX + 21, 671), (CX, 661), 13, tongue=(679, 3)),
    "aa": open_mouth((CX - 31, 668), (CX + 30, 667), (CX, 634), 33, teeth_up=6, tongue=(676, 9)),
    "ee": open_mouth((CX - 34, 667), (CX + 33, 665), (CX, 650), 21, teeth_up=6.5, teeth_dn=4),
    "o": open_mouth(None, None, None, None, tongue=(684, 6), ellipse=(CX, 677, 16.5, 20.5)),
}
# feathered paste: the painted box only where the old grin or a new mouth is
union = hole.copy()
for name, layers in SHAPES.items():
    m = np.zeros((bh, bw), bool)
    for _, l in layers:
        m |= l
    union |= down(m)[..., 0] > 0
feather = ndi.gaussian_filter(ndi.binary_dilation(union, iterations=6).astype(np.float32), 2.5)[..., None]
for name, layers in SHAPES.items():
    out = plate.copy()
    out[Y0:Y1, X0:X1] = box * (1 - feather) + paint(layers) * feather
    Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(D + f"03_m-{name}.png")
print("ok", list(SHAPES))
