"""Fix 1 (VISUAL #13): Maa's S3-03 mouths matte like the plate's closed lips: inside one mouth zone, the lip pixels
get the closed lips' colour statistics (mean and spread: no glossy red), the white lip highlights are filled with the
lip colour (teeth, which touch the dark mouth inside, stay). Nothing outside the zone changes. Originals kept in
fix1/orig03/. Usage (repo root): .venv-parler/bin/python .../s3anim/fix1/matte03.py"""
import shutil
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).parent
SH = HERE.parent / "shots/03"
ORIG = HERE / "orig03"
Z = (335, 755, 485, 895)            # x0, y0, x1, y1 (board size 941x1672)
REF = "03a-closed-open-plate.png"   # the matte closed lips


def lipmask(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (g / np.maximum(r, 1) < 0.53) & (r > 110)        # skin is about g/r 0.57, lips 0.40 to 0.50


def stats(a, m):
    return a[m].mean(0), a[m].std(0)


def main():
    ORIG.mkdir(exist_ok=True)
    for p in SH.glob("*.png"):
        if not (ORIG / p.name).exists():
            shutil.copy(p, ORIG / p.name)
    ref = np.asarray(Image.open(ORIG / REF).convert("RGB"), np.float32)[Z[1]:Z[3], Z[0]:Z[2]]
    rm, rs = stats(ref, lipmask(ref))
    skin = None
    for p in sorted(ORIG.glob("*.png")):
        if "-closed-" in p.name:             # the closed lips are the matte reference: unchanged
            shutil.copy(p, SH / p.name)
            continue
        im = np.asarray(Image.open(p).convert("RGB"), np.float32)
        z = im[Z[1]:Z[3], Z[0]:Z[2]].copy()
        lum = z @ np.array([0.299, 0.587, 0.114], np.float32)
        lip = lipmask(z)
        lipreg = ndi.binary_fill_holes(ndi.binary_closing(lip, iterations=3))
        dark = lum < 70
        bright = (lum > 150) & lipreg & ~lip
        # teeth: bright pixels touching the dark inside of the mouth; the rest are gloss highlights
        lab, n = ndi.label(bright)
        near_dark = ndi.binary_dilation(dark, iterations=2)
        teeth = np.isin(lab, [k for k in range(1, n + 1) if (near_dark & (lab == k)).any()])
        gloss = bright & ~teeth
        gloss = ndi.binary_dilation(gloss, iterations=1) & lipreg & ~dark & ~teeth
        m, s = stats(z, lip)
        out = z.copy()
        k = np.clip(rs / np.maximum(s, 1), 0.3, 1.0)
        out[lip] = rm + (z[lip] - m) * k
        # fill gloss with the local matte lip colour (normalized blur of the corrected lip pixels)
        w = (lip & ~gloss).astype(np.float32)
        for c in range(3):
            num = ndi.gaussian_filter(out[..., c] * w, 3)
            den = ndi.gaussian_filter(w, 3) + 1e-6
            out[..., c] = np.where(gloss, num / den, out[..., c])
        # soft edge so the lip outline does not step
        a = ndi.gaussian_filter((lip | gloss).astype(np.float32), 0.7)[..., None]
        z2 = z * (1 - a) + out * a
        im[Z[1]:Z[3], Z[0]:Z[2]] = z2
        Image.fromarray(np.clip(im + 0.5, 0, 255).astype(np.uint8)).save(SH / p.name)
        print(p.name, "lip px", int(lip.sum()), "gloss px", int(gloss.sum()), "teeth px", int(teeth.sum()))


if __name__ == "__main__":
    main()
