"""Move a pose frame onto a new base: the pixels where the pose differs from its OLD base (grown and feathered) are
carried onto the NEW base; everything else comes from the new base, so pose frames never disagree with the still.
Usage: rebase_pose.py <old_base> <pose> <new_base> <out>"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
ob, po, nb = [np.asarray(Image.open(p).convert("RGB")).astype(float) for p in sys.argv[1:4]]
d = np.abs(po - ob).max(-1) > 3
m = nd.gaussian_filter(nd.binary_dilation(d, iterations=6).astype(float), 2)[..., None]
Image.fromarray((po * m + nb * (1 - m)).round().astype(np.uint8)).save(sys.argv[4]); print(sys.argv[4], int(d.sum()))
