"""a0: the FACE-LOW plate = CU-M crop (420, 20, 836, 470), 2x Lanczos, blur 4.5 (as the pilot's BG-FF), 2x again.
Card: the towel and the shelf must be hidden behind her or lost in the blur. Her loose strands are thin, so the towel
showed through them as grey smoke: both are painted out of the soft room here (inpaint + blur, no image)."""
from f4 import *
import cv2
from PIL import ImageFilter
c = Image.open('prod/pilots/s1-38-40/CU-M.png').convert('RGB').crop((420, 20, 1256, 490))
u = c.resize((1672, 941), Image.LANCZOS).filter(ImageFilter.GaussianBlur(4.5)); u.save(D + 'BG-LOW-1672.png')
P = np.asarray(u.resize((3344, 1882), Image.LANCZOS)).copy()
M = np.zeros(P.shape[:2], np.uint8)
M[640:1882, 1600:2140] = 255          # towel and its hook
M[700:1500, 2560:3344] = 255          # shelf, bracket and pot
small = cv2.resize(P, (836, 470), interpolation=cv2.INTER_AREA); ms = cv2.resize(M, (836, 470), interpolation=cv2.INTER_NEAREST)
f = cv2.inpaint(small, ms, 25, cv2.INPAINT_TELEA); f = cv2.GaussianBlur(f, (0, 0), 6)
F = cv2.resize(f, (3344, 1882), interpolation=cv2.INTER_CUBIC).astype(np.float32)
w = ndi.gaussian_filter((M > 0).astype(np.float32), 30)[..., None]
out = P * (1 - w) + F * w
L.save(out, A + 'BG-LOW.png'); L.save(out[::2, ::2], T + 'plate-check.png'); print('plate ok')
