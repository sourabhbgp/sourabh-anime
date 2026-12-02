"""Fix round 2 code-only steps.
post04(img): the foreground boy in shot 04 softened like a focus blur (head and shirt sigma 3.2, hand and tiffin
sigma 1.4, feathered), applied to every composed drawing so all drawings get the same blur.
warm07(): warm the cold tube light in shots/07/base.png to the warm tube of 02/04/05 (core + a soft glow)."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HEAD04 = [(0, 400), (240, 433), (333, 520), (407, 627), (416, 787), (400, 893), (313, 960), (287, 1027), (287, 1120),
          (320, 1200), (327, 1320), (0, 1320)]
LOW04 = [(0, 1200), (320, 1200), (333, 1320), (493, 1333), (613, 1547), (613, 1672), (0, 1672)]


def poly(shape, pts, feather):
    m = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return ndi.gaussian_filter(np.asarray(m, np.float32) / 255, feather)


_M = {}


def post04(im):
    a = np.asarray(im.convert("RGB"), np.float32)
    if "m" not in _M:
        _M["m"] = (poly(a.shape, HEAD04, 10), poly(a.shape, LOW04, 10))
    mh, ml = _M["m"]
    ml = ml * (1 - mh)
    b1 = np.stack([ndi.gaussian_filter(a[..., c], 1.4) for c in range(3)], 2)
    b3 = np.stack([ndi.gaussian_filter(a[..., c], 3.2) for c in range(3)], 2)
    o = a * (1 - mh - ml)[..., None] + b3 * mh[..., None] + b1 * ml[..., None]
    return Image.fromarray(np.uint8(np.clip(o + 0.5, 0, 255)))


def warm07(src, out):
    a = np.asarray(Image.open(src).convert("RGB"), np.float32)
    box = np.zeros(a.shape[:2], bool)
    box[300:380, 520:800] = True
    lum = a.mean(2)
    core = box & (lum > 150)
    core = ndi.binary_opening(core, iterations=1)
    cs = ndi.gaussian_filter(core.astype(np.float32), 1.0)
    warm = a.copy()
    warm[..., 0] = np.clip(a[..., 0] * 1.03 + 8, 0, 255)
    warm[..., 1] = a[..., 1] * 0.93
    warm[..., 2] = a[..., 2] * 0.78
    o = a * (1 - cs[..., None]) + warm * cs[..., None]
    # soft warm glow on the ceiling around the tube; the housing's cold blue cast pulled warm too
    g = ndi.gaussian_filter(core.astype(np.float32), 22)
    g = g / g.max()
    o += g[..., None] * np.array([26, 14, -6], np.float32)
    near = ndi.gaussian_filter(ndi.binary_dilation(core, iterations=10).astype(np.float32), 3) * (1 - cs)
    o[..., 2] -= near * 10
    o[..., 0] += near * 6
    Image.fromarray(np.uint8(np.clip(o + 0.5, 0, 255))).save(out)
    print("tube core px", int(core.sum()))
