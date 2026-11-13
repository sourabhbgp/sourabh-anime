"""S1-29-B round 6 step 2e: G14 (arm coming down) drew the leaf wider than G13 (a backswing). Its leaf area (x >= 495 local,
inside the opening) takes OUR open room (refR4-open) except on her: figure = rembg matte OR cream saree / skin by colour,
grown 2 px; wood-blue pixels on the edge of her (fringe) also take the room. The door has reached the wall after she let go,
as in the open state from f45. Writes reg-G14b.png. Run after r6b.py, then r6d.py."""
import numpy as np
from scipy import ndimage as ndi
from PIL import Image
D = 'prod/cuts/S1-29-B/'; T = '/tmp/s1lib/s29b/r6/'
g = np.asarray(Image.open(T + 'reg-G14.png').convert('RGB'), np.float32)
r = np.asarray(Image.open(D + 'refR4-open.png').convert('RGB'), np.float32)
R, G, B = g[..., 0], g[..., 1], g[..., 2]
warm = (R > B + 25) & (R > 120)                     # saree, skin, bangle-free warm parts; wood is blue-grey, room is dark
rb = np.asarray(Image.open(T + 'm-G14.png')) > 100
fig = rb | (warm & ndi.binary_dilation(rb, iterations=14))   # colour only next to the matte (the leaf's orange light is not her)
fig = ndi.binary_opening(fig, iterations=1); fig = ndi.binary_fill_holes(fig)
fig = ndi.binary_dilation(fig, iterations=2)
blue = (B > R - 8) & (B > 55)
fig &= ~(blue & ~ndi.binary_erosion(fig, iterations=4))   # wood-blue fringe on her outline goes
area = np.zeros(fig.shape, bool); area[20:1018, 495:640] = True
w = ndi.gaussian_filter((area & ~fig).astype(np.float32), 1.2); w[:, :488] = 0
out = g * (1 - w[..., None]) + r * w[..., None]
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(T + 'reg-G14b.png'); print('G14b written')
