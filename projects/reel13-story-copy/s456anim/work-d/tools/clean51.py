"""51 clean background (no arms) in 01a's geometry: 01b's pixels under the arms, but 01b draws the stove's left edge
31 px further left than 01a: that strip of 01b (wall + stove edge, x 560-700) is moved right whole by DX (rigid, no
warp), feathered into 01b at both ends. Then 01a everywhere outside the (grown) arm matte."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-d/tools")
from crops import FR, WD
DX = int(sys.argv[1]) if len(sys.argv) > 1 else 31
a = np.asarray(Image.open(FR("01a")).convert("RGB"), np.float32)
b = np.asarray(Image.open(FR("01b")).convert("RGB"), np.float32)
H, W = b.shape[:2]
fix = b.copy()
y0, y1, x0, x1 = 880, 1330, 540, 720
fix[y0:y1, x0 + DX:x1 + DX] = b[y0:y1, x0:x1]
w = np.ones(W, np.float32) * 0
w[x0 + DX:x1 + DX] = 1
w = ndi.uniform_filter1d(w, 40)
wy = np.zeros(H, np.float32)
wy[y0:y1] = 1
wy = ndi.uniform_filter1d(wy, 24)
al = (wy[:, None] * w[None, :])[..., None]
fix = b * (1 - al) + fix * al
m = np.load(f"{WD}/arm01a.npy")
mm = ndi.gaussian_filter(ndi.binary_dilation(m, iterations=18).astype(np.float32), 5)[..., None]
clean = a * (1 - mm) + fix * mm
Image.fromarray(np.uint8(np.clip(clean + 0.5, 0, 255))).save(f"{WD}/clean51.png")
from PIL import ImageEnhance
c = Image.open(f"{WD}/clean51.png").crop((460, 820, 941, 1340))
o = Image.fromarray(np.uint8(a)).crop((460, 820, 941, 1340))
s = Image.new("RGB", (962, 520)); s.paste(o, (0, 0)); s.paste(c, (481, 0))
ImageEnhance.Brightness(s).enhance(2.2).save(f"{WD}/chk-clean51.png")
