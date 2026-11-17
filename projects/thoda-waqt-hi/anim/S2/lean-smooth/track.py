"""Head path of the lean: centroid + tilt of his hair (blue-black) per picture.  track.py IMG... -> prints x y angle area"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi


def hair(im):
    a = np.asarray(im.convert("RGB"), np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    # his hair: neutral/purple black (52,46,49). Her hair is brown black (r-b > 10), his shirt navy (b-r > 14).
    m = (np.maximum(np.maximum(r, g), b) < 100) & (b - r < 9) & (r - b < 8)
    m[int(a.shape[0] * 0.50):] = False                                   # heads are in the upper half
    m[:, int(a.shape[1] * 0.72):] = False                                # her own head side
    m = ndi.binary_opening(m, iterations=2)
    m = ndi.binary_closing(m, iterations=5)
    m = ndi.binary_fill_holes(m)
    lab, n = ndi.label(m)
    if not n:
        return None
    k = 1 + int(np.argmax(ndi.sum(m, lab, range(1, n + 1))))
    return lab == k


def measure(im):
    m = hair(im)
    ys, xs = np.nonzero(m)
    cx, cy = xs.mean(), ys.mean()
    cov = np.cov(np.vstack([xs - cx, ys - cy]))
    w, v = np.linalg.eigh(cov)
    ang = float(np.degrees(np.arctan2(v[1, 1], v[0, 1])))
    return dict(x=round(float(cx), 1), y=round(float(cy), 1), top=int(ys.min()), left=int(xs.min()), right=int(xs.max()),
                bottom=int(ys.max()), area=int(m.sum()), ang=round(ang, 1))


if __name__ == "__main__":
    for p in [q for q in sys.argv[1:] if not q.startswith('--')]:
        im = Image.open(p)
        print(p.split("/")[-1], measure(im))
        if "--mask" in sys.argv:
            m = hair(im)
            a = np.asarray(im.convert("RGB")).copy()
            a[m] = (a[m] * 0.4 + np.array([255, 0, 255]) * 0.6).astype(np.uint8)
            Image.fromarray(a).crop((0, 400, 941, 1000)).resize((470, 300)).save(p.replace(".png", "-hairmask.jpg"))
