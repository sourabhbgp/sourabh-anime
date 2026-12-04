"""Sun-patch layer for the r3 time-lapse. Per hall plate: patch mask = floor pixels brighter than their local 40th percentile
(floor right of the door only), the patch-free floor by inpainting (OpenCV Telea at half size), the sun layer = plate
minus that floor. Writes src/<plate>-nosun-hd.png and work/<plate>-sun.npy (float16, the layer to add back)."""
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd
from pathlib import Path
H = Path(__file__).resolve().parents[1]
def run(path, out, thr):
    im = np.asarray(Image.open(path).convert("RGB"), np.float32)
    hh, ww = im.shape[:2]
    lum = im.mean(2)
    y0, x0 = int(0.84 * hh), int(0.085 * ww)
    m = np.zeros((hh, ww), bool)
    sub = lum[y0:, x0:][::4, ::4]
    loc = nd.percentile_filter(sub, 35, size=(5, 301), mode='nearest')  # wide local floor level (handles the light gradient)
    loc = cv2.resize(loc, (ww - x0, hh - y0), interpolation=cv2.INTER_LINEAR)
    m[y0:, x0:] = lum[y0:, x0:] > loc + thr
    m = nd.binary_opening(m, iterations=2)
    m = nd.binary_dilation(m, iterations=5)
    sm = cv2.resize(im.astype(np.uint8), (ww // 2, hh // 2), interpolation=cv2.INTER_AREA)
    mm = cv2.resize(m.astype(np.uint8) * 255, (ww // 2, hh // 2), interpolation=cv2.INTER_NEAREST)
    fill = cv2.inpaint(cv2.cvtColor(sm, cv2.COLOR_RGB2BGR), mm, 9, cv2.INPAINT_TELEA)
    fill = cv2.resize(cv2.cvtColor(fill, cv2.COLOR_BGR2RGB), (ww, hh), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    a = nd.gaussian_filter(m.astype(np.float32), 3)[..., None]
    nos = im * (1 - a) + fill * a
    Image.fromarray(np.clip(nos, 0, 255).astype(np.uint8)).save(H / "src" / f"{out}-nosun-hd.png")
    np.save(H / "work" / f"{out}-sun.npy", (im - nos).astype(np.float16))
    print(out, "mask frac", round(float(m.mean()), 3))
run(H.parent / "s2/src/S2-00-plate-up-hd.png", "S2-00-plate-up", 12)
run(H / "src/S2-00-plate-up-48-hd.png", "S2-00-plate-up-48", 8)
