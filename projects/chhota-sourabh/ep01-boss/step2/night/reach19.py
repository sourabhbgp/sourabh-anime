"""Shot 19 reach (fix round 2): every reach drawing = the alone picture (or the plate for h6) + ONLY the child's arm
(skin, yellow band, sleeve) and, at the touch, her fingers near his hand. The floor and corridor glow never change."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from scipy.spatial import ConvexHull
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import comp  # noqa: E402
D = HERE.parent / "shots/19"
EP = HERE.parent.parent
PL = EP / "board/frames/S1-19.png"


def masks(E, base=None):
    R, G, B = E[..., 0], E[..., 1], E[..., 2]
    skin = (R > 150) & (R > B + 45)
    if base is not None:  # only what is new against the base (the corridor glow is orange too)
        new = ndi.gaussian_filter(np.abs(E - base).max(2), 1.5) > 35
        skin &= new
    yellow = (R > 180) & (G > 130) & (B < 100) & (R > G + 20)
    if base is not None:
        yellow &= new
    m = ndi.binary_closing(skin | yellow, iterations=2)
    lab, n = ndi.label(m)
    H, W = m.shape
    child = np.zeros_like(m)
    mum = np.zeros_like(m)
    for i in range(1, n + 1):
        c = lab == i
        if c.sum() < 200:
            continue
        ys, xs = np.nonzero(c)
        if ys.min() < 520:
            mum |= c
        elif ys.max() >= H - 4 or xs.min() <= 3 or ys.max() > 1300:
            child |= c
    # sleeve: hull of the yellow band + the frame-border pixels of the child's arm
    yb = yellow & ndi.binary_dilation(child, iterations=2)
    pts = list(zip(*np.nonzero(yb)[::-1]))
    border = [(x, y) for y, x in zip(*np.nonzero(child)) if y >= H - 3 or x <= 2]
    pts += border + [(0, H - 1)]
    if len(pts) > 3:
        hull = ConvexHull(np.array(pts, float))
        poly = [tuple(np.array(pts)[k]) for k in hull.vertices]
        im = Image.new("L", (W, H), 0)
        ImageDraw.Draw(im).polygon(poly, fill=1)
        child |= np.asarray(im, bool)
    return ndi.binary_fill_holes(child), mum


def cut(raw, base, out, touch=False, mum_all=False):
    zone = [[0, 470, 941, 1672]]
    comp.patch(base, D / f"raw/{raw}.png", zone, out, grow=6, feather=3, edge=True, full=True)
    q = np.asarray(Image.open(out), np.float32)
    E = q[..., :3]
    Bimg = np.asarray(Image.open(base).convert("RGB"), np.float32)
    child, mum = masks(E, Bimg)
    keep = ndi.binary_dilation(child, iterations=4)
    if touch or mum_all:
        hm = ndi.binary_dilation(mum, iterations=4)
        if touch:
            ys, xs = np.nonzero(child)
            box = np.zeros_like(child)
            top = max(0, ys.min() - 60)
            box[top:ys.min() + 260, max(0, xs.min() - 60):xs.max() + 60] = True
            hm &= box
        keep |= hm
    a = ndi.gaussian_filter(keep.astype(np.float32), 1.5)
    q[..., 3] = a * 255
    Image.fromarray(np.uint8(q), "RGBA").save(out)
    print(out.name, "child px", int(child.sum()), "keep px", int(keep.sum()))


if __name__ == "__main__":
    A = D / "raw/alone-comp.png"
    for n in ("h1", "h12", "h2", "h23"):
        cut(n, A, D / f"p/{n}.png")
    for n in ("h3", "h4"):
        cut(n, A, D / f"p/{n}.png", touch=True)
    cut("h6", PL, D / "p/h6.png", mum_all=True)
