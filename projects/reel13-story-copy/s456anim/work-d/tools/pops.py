"""frame-to-frame change per shot dump: the changed area's bounding box per frame (spots pops outside the moves)."""
import sys, glob
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
d = sys.argv[1]
fs = sorted(glob.glob(f"{d}/f*.png"))
prev = None
for f in fs:
    a = np.asarray(Image.open(f), np.int16)
    if prev is not None:
        m = np.abs(a - prev).max(2) > 12
        m = ndi.binary_opening(m)
        if m.any():
            ys, xs = np.nonzero(m)
            print(f[-9:-4], int(m.sum()), (xs.min(), ys.min(), xs.max(), ys.max()))
    prev = a
