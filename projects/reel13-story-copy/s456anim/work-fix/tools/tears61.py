"""61: brighten the tear tracks so they read at phone size (no red, nothing else changes).
A pixel is tear water if, in the zone under the eyes, it is light and grey-blue in the drawing while S6-01a (dry, the
same head locked) has skin there. Deterministic per pixel, so identical tears in different drawings stay identical
(no boil). Usage: tears61.py mask <img> | apply (all shots/61 PNGs, originals kept in work-fix/orig61/)."""
import shutil
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).resolve().parents[2]
SH = HERE / "shots/61"
ORIG = HERE / "work-fix/orig61"
DRY = np.asarray(Image.open(HERE.parent / "board/frames/S6-01a.png").convert("RGB"), np.float32)
Y0, Y1, X0, X1 = 795, 905, 330, 600


def tearmask(a):
    """tear-ness 0..1: how far the pixel's blue rises over the dry skin under it (the water's light core)"""
    z = a[Y0:Y1, X0:X1]
    d = DRY[Y0:Y1, X0:X1]
    skin = (np.abs(d - np.array([247, 151, 84], np.float32)).max(2) < 28)   # dry plate has plain skin here (not eye, line)
    t = np.clip((z[..., 2] - d[..., 2] - 14) / 55, 0, 1) * skin * (z.mean(2) > 110) * ((z[..., 0] - z[..., 2]) > 45)
    full = np.zeros(a.shape[:2], np.float32)
    full[Y0:Y1, X0:X1] = t
    return full


def fix(a):
    m = tearmask(a)[..., None]
    hi = np.array([252, 253, 255], np.float32)
    return np.clip(a + (hi - a) * 0.6 * m, 0, 255)

if __name__ == "__main__":
    if sys.argv[1] == "mask":
        a = np.asarray(Image.open(sys.argv[2]).convert("RGB"), np.float32)
        b = fix(a)
        m = tearmask(a)
        crop = lambda x: Image.fromarray(x[Y0 - 20:Y1 + 20, X0:X1].astype(np.uint8)).resize(((X1 - X0) * 3, (Y1 - Y0 + 40) * 3), Image.NEAREST)
        out = Image.new("RGB", ((X1 - X0) * 3, (Y1 - Y0 + 40) * 9))
        out.paste(crop(a), (0, 0)); out.paste(crop(b), (0, (Y1 - Y0 + 40) * 3))
        out.paste(crop(np.dstack([m * 255] * 3)), (0, (Y1 - Y0 + 40) * 6))
        out.save(HERE / "work-fix/chk/tearmask.png")
        print("tear px", int((m > 0.5).sum()))
    elif sys.argv[1] == "apply":
        ORIG.mkdir(exist_ok=True)
        for p in sorted(SH.glob("*.png")):
            o = ORIG / p.name
            if not o.exists():
                shutil.copy2(p, o)
            a = np.asarray(Image.open(o).convert("RGB"), np.float32)
            b = fix(a).round()
            if np.abs(b - a).max() < 1:
                continue                         # no tear water in this drawing: file untouched (no re-upscale)
            Image.fromarray(b.astype(np.uint8)).save(p)
            print(p.name, int((tearmask(a) > 0.5).sum()), float(np.abs(b - a).max()))
