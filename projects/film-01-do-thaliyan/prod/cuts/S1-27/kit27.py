"""small kit the library lacks (S1-27 and S1-28 use it): a soft mist band and tiny far birds, drawn by code. No image."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
def mist(path, w, h, rgb=(226, 222, 238), op=0.16, seed=3):
    """a soft horizontal mist band (RGBA), denser in the middle row, uneven along x; slides slowly as a layer."""
    r = np.random.default_rng(seed); x = np.linspace(0, 1, w); y = np.linspace(-1, 1, h)[:, None]
    n = sum(np.sin(2 * np.pi * (f * x + r.random())) * a for f, a in ((1.3, .5), (2.7, .3), (5.1, .2)))
    a = np.exp(-(y / 0.55) ** 2) * (0.75 + 0.25 * n[None, :]) * op
    edge = np.clip(np.minimum(x, 1 - x) / 0.12, 0, 1)[None, :]; a = a * edge
    A = np.dstack([np.full((h, w), c, np.float32) for c in rgb] + [np.clip(a, 0, 1) * 255]).astype(np.uint8)
    Image.fromarray(A, 'RGBA').save(path)
def bird(path, span, up, col=(70, 70, 92, 230)):
    """one tiny far bird: a soft dark V (wings up) or a flat curved line (wings down), plate px."""
    W, H = span + 8, span // 2 + 8; im = Image.new('RGBA', (W * 4, H * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (W * 2, H * 2 + (0 if up else -span // 2))
    s = span * 2; lw = max(4, span // 3)
    if up: d.line([(c[0] - s, c[1] - s * 0.55), (c[0] - s * 0.4, c[1] - s * 0.1), c, (c[0] + s * 0.4, c[1] - s * 0.1), (c[0] + s, c[1] - s * 0.55)], fill=col, width=lw, joint='curve')
    else: d.line([(c[0] - s, c[1] + s * 0.25), (c[0] - s * 0.45, c[1] - s * 0.05), c, (c[0] + s * 0.45, c[1] - s * 0.05), (c[0] + s, c[1] + s * 0.25)], fill=col, width=lw, joint='curve')
    im.filter(ImageFilter.GaussianBlur(2)).resize((W, H), Image.LANCZOS).save(path)
