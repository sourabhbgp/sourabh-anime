"""Fix 2, S3-04 mouths that read closed at phone size (VISUAL #4, TECH #2, #4). Head locked: only the mouth zone
changes, every new drawing is an existing drawing with its mouth zone replaced or rescaled.
- "-hi" of "nahi": the sad open 'slight' mouth on the t088 / t092 tear states (was a thin 'ee' slit and the closed plate)
- "Mu-": the 'o' 1.5x bigger (was a 12 px dot)
- "-ein" of "mein": the forced-smile 'fs-aa' at 60 % height (was the thin 'fs-ee' line)
Writes shots/04/a-t088-b1-open-slight.png, a-t092-b1-open-slight.png, a-t100-b1-open-o2.png, a-t100-b1-tear-fs-aa60.png"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

SH = Path(__file__).parent.parent / "shots/04"


def rd(n):
    return np.asarray(Image.open(SH / f"a-{n}.png").convert("RGB"), np.float32)


def save(a, n):
    Image.fromarray(np.uint8(np.clip(a + 0.5, 0, 255))).save(SH / f"a-{n}.png")


plate = rd("t100-b1-open-plate")
H, W = plate.shape[:2]
# the mouth zone: every pixel any mouth drawing changes against the plate, grown and feathered
zone = np.zeros((H, W), bool)
for n in ("t100-b1-open-slight", "t100-b1-open-ee", "t080-b1-open-aa", "t100-b1-open-o", "t100-b1-open-fs-aa",
          "t100-b1-open-fs-ee", "t100-b1-open-fs-slight", "t100-b1-open-fs-closed"):
    d = np.abs(rd(n) - plate).max(2) > 6
    d[:1000] = False                                    # below the eyes only
    zone |= d
ys, xs = np.nonzero(zone)
print("mouth zone bbox", xs.min(), xs.max(), ys.min(), ys.max())
Z = ndi.gaussian_filter(ndi.binary_dilation(zone, iterations=5).astype(np.float32), 2)[..., None]


def swap(base, mouth):
    """base drawing with the mouth zone of another drawing (same locked head)"""
    return base * (1 - Z) + mouth * Z


slight = rd("t100-b1-open-slight")
save(swap(rd("t088-b1-open-ee"), slight), "t088-b1-open-slight")
save(swap(rd("t092-b1-open-plate"), slight), "t092-b1-open-slight")
for n, base in (("t088-b1-open-slight", "t088-b1-open-ee"), ("t092-b1-open-slight", "t092-b1-open-plate")):
    d = np.abs(rd(n) - rd(base)).max(2) > 2
    yy, xx = np.nonzero(d)
    assert yy.min() >= 1000, n                          # nothing above the mouth changed
    print(n, "changed bbox", xx.min(), xx.max(), yy.min(), yy.max())


def rescale(img, cx, cy, sx, sy, rx, ry, y_min=None):
    """img rescaled by (sx, sy) about (cx, cy) inside a soft ellipse of radii (rx, ry)"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    srcx = cx + (xx - cx) / sx
    srcy = cy + (yy - cy) / sy
    out = np.stack([ndi.map_coordinates(img[..., c], [srcy, srcx], order=3, mode="nearest") for c in range(3)], 2)
    e = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    m = np.clip((1.0 - e) / 0.35, 0, 1)
    if y_min is not None:                               # nothing above the upper lip moves
        m *= np.clip((yy - y_min) / 6, 0, 1)
    m = m[..., None]
    return img * (1 - m) + out * m


o = rd("t100-b1-open-o")
d = np.abs(o - plate).max(2) > 25
d[:1000] = False
d = ndi.binary_opening(d)
lab, nl = ndi.label(d)
big = lab == (1 + int(np.argmax(ndi.sum(d, lab, range(1, nl + 1)))))
oy, ox = np.nonzero(big & (o.mean(2) < 110))          # the dark opening of the o
cx, cy = ox.mean(), oy.mean()
print("o centre", round(cx), round(cy), "size", ox.max() - ox.min() + 1, oy.max() - oy.min() + 1)
o2 = rescale(o, cx, cy, 1.5, 1.5, 40, 30)
save(o2, "t100-b1-open-o2")

fa = rd("t100-b1-tear-fs-aa")
dk = (fa.mean(2) < 110) & (np.abs(fa - rd("t100-b1-tear-fs-closed")).max(2) > 25)
dk[:1000] = False
my, mx = np.nonzero(dk)
top = my.min()
print("fs-aa opening", mx.min(), mx.max(), my.min(), my.max())
fa60 = rescale(fa, mx.mean(), top, 1.0, 0.6, (mx.max() - mx.min()) / 2 + 30, (my.max() - my.min()) + 25, y_min=top - 8)
save(fa60, "t100-b1-tear-fs-aa60")
for n, base in (("t100-b1-open-o2", "t100-b1-open-o"), ("t100-b1-tear-fs-aa60", "t100-b1-tear-fs-aa")):
    d = np.abs(rd(n) - rd(base)).max(2) > 2
    yy, xx = np.nonzero(d)
    assert yy.min() >= 1000, n
    print(n, "changed bbox", xx.min(), xx.max(), yy.min(), yy.max())
