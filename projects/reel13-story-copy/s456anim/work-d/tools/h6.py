"""53: the hand + chimta cut-out of c6 (its difference from 03c), the component joined to the left edge, x < 430."""
import sys
sys.path.insert(0, 'projects/reel13-story-copy/s456anim/work-d/tools')
from d import compose, FR, WD
import numpy as np
from PIL import Image, ImageEnhance
from scipy import ndimage as ndi
c6 = np.asarray(compose(FR('03c'), [f'{WD}/p53/c6.png']), np.float32)
b = np.asarray(Image.open(FR('03c')).convert('RGB'), np.float32)
d = ndi.gaussian_filter(np.abs(c6 - b).max(2), 1.0)
m = d > 16
m[:, 430:] = False
core = ndi.binary_opening(m, iterations=3)
lab, n = ndi.label(core)
keep = set(lab[:, 0][lab[:, 0] > 0])
core = np.isin(lab, list(keep))
m = m & ndi.binary_dilation(core, iterations=4)
# the lower tong arm (dark metal on the dark pan): a lower threshold near the found tongs
near = ndi.binary_dilation(core, iterations=22)
m |= (d > 5) & near
m[:, 430:] = False
# never the paratha's golden pixels at the tips
gold = (c6[..., 0] - c6[..., 2] > 45) & (c6[..., 1] > c6[..., 2] + 15)
yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
m &= ~(gold & (xx > 300))
m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=2))
a = ndi.gaussian_filter(ndi.binary_dilation(m, iterations=1).astype(np.float32), 0.8)
np.save(f'{WD}/h6a.npy', a)
Image.fromarray(np.uint8(np.dstack([c6, a * 255])), 'RGBA').save(f'{WD}/h6.png')
v = c6 * 0.5
v[..., 0] = np.maximum(v[..., 0], a * 255)
ImageEnhance.Brightness(Image.fromarray(np.uint8(v)).crop((0, 700, 700, 1150))).enhance(1.5).save(f'{WD}/h6chk.png')
