"""51: the two arms' matte on S5-01a (diff vs 01b, knob disk excluded except skin)."""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import sys
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-d/tools")
from crops import FR, WD
a = np.asarray(Image.open(FR("01a")).convert("RGB"), np.float32)
b = np.asarray(Image.open(FR("01b")).convert("RGB"), np.float32)
d = ndi.gaussian_filter(np.abs(a - b).max(2), 1.0)
m = d > 10
skin = (a[..., 0] > a[..., 2] + 15) & (a[..., 1] > 0.5 * a[..., 0])
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
knob = ((xx - 775) / 80) ** 2 + ((yy - 1065) / 95) ** 2 < 1
warm = skin | (a[..., 1] > a[..., 2] + 8)
warm = ndi.binary_fill_holes(ndi.binary_closing(warm, iterations=4))
m = m & ~(knob & ~ndi.binary_dilation(skin, iterations=4)) & ndi.binary_dilation(warm, iterations=3)
m = ndi.binary_closing(m, iterations=3)
m = ndi.binary_fill_holes(m)
lab, n = ndi.label(m)
sizes = ndi.sum(m, lab, range(1, n + 1))
m = np.isin(lab, 1 + np.where(sizes > 2000)[0])
np.save(f"{WD}/arm01a.npy", m)
v = a * 0.5
v[m, 0] = 255
Image.fromarray(np.uint8(v)).resize((470, 836)).save(f"{WD}/armmask.png")
print(m.sum(), n)
