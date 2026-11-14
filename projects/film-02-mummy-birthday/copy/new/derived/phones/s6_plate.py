"""S6 shot 4 plate = approved s6a-thumb with ONLY the thumb/hand region of the edit phone-s6 pasted back (same phone, same
corners within 0.6 px). Writes new/derived/phones/s6-nothumb.png (full-size plate) and s6-thumb-hand.png (RGBA: the
s6a-thumb hand region with the same soft mask, crossfaded in for shot 5)."""
import os, numpy as np
from PIL import Image
from scipy import ndimage as ndi
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, "../../w")
a = np.asarray(Image.open(os.path.join(W, "s6a-thumb.png")).convert("RGB")).astype(float)
b = np.asarray(Image.open(os.path.join(W, "phone-s6.png")).convert("RGB")).astype(float)
d = ndi.gaussian_filter(np.abs(a - b).mean(2), 3)
m = d > 18; lab, n = ndi.label(m); sz = ndi.sum(m, lab, range(1, n + 1)); m = lab == (np.argmax(sz) + 1)
m = ndi.binary_fill_holes(ndi.binary_dilation(m, iterations=10))
M = ndi.gaussian_filter(m.astype(float), 6)[..., None]
out = a * (1 - M) + b * M
Image.fromarray(out.round().astype(np.uint8)).save(os.path.join(H, "s6-nothumb.png"))
rgba = np.dstack([a, M[..., 0] * 255]).round().astype(np.uint8)
Image.fromarray(rgba, "RGBA").save(os.path.join(H, "s6-thumb-hand.png"))
print("mask px", int(m.sum()))
