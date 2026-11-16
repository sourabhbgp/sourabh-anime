import numpy as np
from PIL import Image
from scipy import ndimage as nd
from pathlib import Path
S2 = Path(__file__).resolve().parents[2]
FR = S2.parents[1] / "board" / "frames"
OUTDIR = S2 / "plates" / "win"
OUTDIR.mkdir(parents=True, exist_ok=True)


def load(name):
    return np.asarray(Image.open(FR / f"{name}.png").convert("RGB"), np.float32)


def outside(a):
    """Pixels that are the view outside (leaf greens, sky blues/whites), not bars, frame, curtain, skin, hair, saree."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = 0.3 * r + 0.59 * g + 0.11 * b
    leaf = (g > r * 0.98) & (g > b * 1.05) & (lum > 45)
    sky = (b > r + 6) & (b > g - 4) & (lum > 120)
    return leaf | sky


def bars(a):
    """The window grille and frame: dark brown (not green, not sky)."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = 0.3 * r + 0.59 * g + 0.11 * b
    return (r >= g * 0.97) & (lum < 115) & (b < g * 1.05 + 10)


def poly(shape, pts):
    from PIL import ImageDraw
    im = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(im).polygon(pts, fill=255)
    return np.asarray(im) > 0
