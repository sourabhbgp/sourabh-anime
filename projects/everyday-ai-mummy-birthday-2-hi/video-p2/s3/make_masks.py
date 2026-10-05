# Painted overlays cut from the S3 art (no warps). Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s3/make_masks.py
# p2s3-torch-noline.png: in the torch panel a door at the far end of the hall had a warm line under it, but her lit door
# is beside the almirah (shot 1). This paints the line out in the surrounding colours: warm pixels are pulled to the
# door's or the floor's own cool colour (panel size RGBA, an img.panel layer over the torch panel).
import numpy as np
from pathlib import Path
from PIL import Image, ImageFilter
ROOT = Path(__file__).resolve().parents[2]
a = np.asarray(Image.open(ROOT / "media/art/p2s3-torch-hd.png").convert("RGB")).astype(np.uint8)
H, W, _ = a.shape
af = a.astype(float); out = np.zeros((H, W, 4), np.uint8)
# only warm pixels change: warmth w = (R - B) / 110, each pulled toward the cool colour of the door (above the seam)
# or of the floor (below it), averaged over clean columns; the door frame, panel lines and his shoulder keep their pixels
X0, X1, Y0, YS, Y1 = 370, 625, 1160, 1250, 1300
door = af[1185:1192, 430:560].reshape(-1, 3).mean(0); floor = af[1292:1300, 430:540].reshape(-1, 3).mean(0)
reg = af[Y0:Y1, X0:X1]; w = np.clip((reg[..., 0] - reg[..., 2] - 15) / 110, 0, 1)
ref = np.where((np.arange(Y0, Y1) < YS)[:, None, None], door, floor)
new = reg * (1 - w[..., None]) + ref * w[..., None]
out[Y0:Y1, X0:X1, :3] = new.astype(np.uint8); out[Y0:Y1, X0:X1, 3] = 255
# feather the box edge so nothing shows a seam
al = np.zeros((H, W), np.uint8); al[Y0 + 6:Y1 - 6, X0 + 6:X1 - 6] = 255
out[..., 3] = np.minimum(out[..., 3], np.asarray(Image.fromarray(al).filter(ImageFilter.GaussianBlur(4))))
Image.fromarray(out, "RGBA").save(ROOT / "video/assets/img/p2/p2s3-torch-noline.png")
print("p2s3-torch-noline.png")
