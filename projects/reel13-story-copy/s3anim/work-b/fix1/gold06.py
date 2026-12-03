#!/usr/bin/env python3
"""S3-06: the boy faces picture RIGHT in profile, so his visible eye is his RIGHT eye = GOLD (S0-boy, S3-05).
Recolours the iris of that eye in the plate board/frames/S3-06a.png and in every shots/06/*.png (and any file given)
with a fixed luminance -> colour table taken from the gold iris in S3-05a (same scene, same light). Only pixels
inside the iris ellipse that are iris-coloured change (not sclera, highlight, lid lines, skin). Works on the CURRENT file
(keeps anyone else's edits), skips an eye already gold or closed; backups in art/s3/edits/pre-gold06/.
  python gold06.py            # plate + all shots/06 drawings
  python gold06.py a.png ...  # only these files (e.g. new reach drawings made from an old plate)"""
import sys, shutil, numpy as np
from pathlib import Path
from PIL import Image
S3 = Path(__file__).resolve().parents[2]; PRJ = S3.parent
BK = PRJ / "art/s3/edits/pre-gold06"; BK.mkdir(parents=True, exist_ok=True)
H, W = 1672, 941
YY, XX = np.mgrid[:H, :W]
IRIS06 = (((XX - 299.5) / 10.5) ** 2 + ((YY - 787) / 17) ** 2) <= 1      # the iris of the profile eye in S3-06a
IRIS05 = (((XX - 211) / 11) ** 2 + ((YY - 786) / 13) ** 2) <= 1          # the gold iris (picture left) in S3-05a


def lum(A):
    return A[..., 0] * .299 + A[..., 1] * .587 + A[..., 2] * .114


def sel(A, zone):
    """iris pixels: inside the zone, not sclera/highlight (bright, low saturation), not skin (bright orange)"""
    mx, mn = A.max(2), A.min(2); sat = (mx - mn) / (mx + 1); L = lum(A)
    sclera = (L > 165) & (sat < 0.35)
    skin = (A[..., 0] > 205) & (L > 140)
    return zone & ~sclera & ~skin & (L < 175)


P5 = np.asarray(Image.open(PRJ / "board/frames/S3-05a.png").convert("RGB")).astype(np.float32)
g = sel(P5, IRIS05); L5, C5 = lum(P5)[g], P5[g]
order = np.argsort(L5); L5, C5 = L5[order], C5[order]
# smooth table: for luminance bins, the mean gold colour of the 05 iris pixels near that luminance
BINS = np.arange(0, 256)
TAB = np.zeros((256, 3), np.float32)
for b in BINS:
    w = np.exp(-((L5 - b) / 10.0) ** 2)
    TAB[b] = (C5 * w[:, None]).sum(0) / (w.sum() + 1e-6) if w.sum() > 1e-3 else 0
# the brown iris spans a darker luminance range than the gold one: map its quantiles onto the gold's
P6 = np.asarray(Image.open(PRJ / "art/s3/edits/pre-gold06/S3-06a.png" if (BK / "S3-06a.png").exists()
                           else PRJ / "board/frames/S3-06a.png").convert("RGB")).astype(np.float32)
L6 = np.sort(lum(P6)[sel(P6, IRIS06)])
QS = np.linspace(0, 1, 21)
GAMMA = 0.8
Q6, Q5 = np.quantile(L6, QS), np.quantile(L5, QS)


def recolour(A, state="open"):
    if state == "closed":                            # no iris visible: nothing to recolour (lid lines stay)
        return A.copy(), 0
    m = sel(A, IRIS06 & (YY >= 789)) if state == "half" else sel(A, IRIS06)
    L = lum(A)[m]
    Lm = np.interp(L, Q6, Q5)                       # brown luminance -> gold luminance (quantile map)
    Lm = 255 * (Lm / 255) ** GAMMA                  # the profile iris is mostly the shaded top: lift it to read gold
    dark = L < Q6[1]                                 # lid line / pupil rim: keep their own darkness
    new = TAB[np.clip(Lm, 0, 255).astype(int)]
    out = A.copy()
    v = A[m].copy(); v[~dark] = new[~dark]
    out[m] = v
    return out, int(m.sum())


def is_gold(A):
    """the visible iris already gold? (gold: green well above blue; the brown iris is reddish with low green)"""
    m = sel(A, IRIS06 & (YY >= 789))
    if m.sum() < 20:
        return True                                   # no iris visible (closed eye): nothing to do
    c = A[m].mean(0)
    return (c[1] - c[2]) > 0.43 * (c[0] - c[2] + 1)        # gold 0.50, brown 0.33-0.35 (measured)


def run(path):
    """recolour the CURRENT file in place (so a plate or drawing redrawn by someone else keeps their work);
    skip when the eye is already gold or closed; back up what was there first (timestamped)"""
    import time
    path = Path(path)
    src = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    st = path.stem.rsplit("-", 1)[-1]
    st = st if st in ("open", "half", "closed") else "open"
    if st == "closed" or is_gold(src):
        print(f"{path.name}: already gold or closed, unchanged"); return
    bk = BK / f"{path.stem}-{time.strftime('%H%M%S')}.png"
    shutil.copy2(path, bk)
    out, n = recolour(src, st)
    Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(path)
    d = np.abs(out - src).max(2) > 0
    assert not (d & ~IRIS06).any()
    print(f"{path.name}: {n} iris px, changed {int(d.sum())} (was in {bk.name})")


if __name__ == "__main__":
    files = sys.argv[1:] or [PRJ / "board/frames/S3-06a.png"] + sorted((S3 / "shots/06").glob("*.png"))
    for f in files:
        run(f)
