"""kalign: P2-reg/P3-reg = the homography-registered plate (work/*-regraw.png); only the hanging lamp (redrawn on a
different chain) is P1's own, pasted on the flat ceiling with a wide feather (no line crosses the seam)."""
import cv2, numpy as np
from pathlib import Path
from scipy import ndimage as nd
KF = Path(__file__).resolve().parents[2] / "kitchen" / "frames"; W = Path(__file__).resolve().parent / "work"
P1 = cv2.imread(str(KF / "P1.png")).astype(np.float32); H, Wd = P1.shape[:2]
m = np.zeros((H, Wd), np.float32); m[0:330, 380:720] = 1
a = nd.gaussian_filter(m, 18)[..., None]
for nm in ("P2", "P3"):
    R = cv2.imread(str(W / f"{nm}-regraw.png")).astype(np.float32)
    cv2.imwrite(str(KF / f"{nm}-reg.png"), np.clip(P1 * a + R * (1 - a) + .5, 0, 255).astype(np.uint8))
