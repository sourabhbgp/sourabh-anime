"""Polish r2 (QA 8): the glasses in H-06b keep falling 2.93 to 3.15 instead of stopping mid-air. Cuts them out of
H-06b (gold rims by colour and local brightness inside the glasses area, plus the two lens ovals), paints the wall
back (Telea inpaint), and keeps the sprite's alpha from the difference. Writes work/glass_{crop,clean}.png and
work/glass_alpha.npy (box x 480..860, y 1150..1560 of the 941x1672 plate). Run: ../../../H/py glasses_r1.py"""
import numpy as np, cv2
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
BOX = (480, 1150, 860, 1560)
b = np.asarray(Image.open(HERE.parents[3] / "board/frames/H-06b.png").convert("RGB").resize((941, 1672)))
x0, y0, x1, y1 = BOX
crop = b[y0:y1, x0:x1].copy()
hsv = cv2.cvtColor(crop, cv2.COLOR_RGB2HSV).astype(int)
g = cv2.cvtColor(crop, cv2.COLOR_RGB2GRAY).astype(np.float32)
loc = g - cv2.GaussianBlur(g, (0, 0), 6)
h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
k = (((h >= 12) & (h <= 30) & (s > 110) & (v > 120)) | ((h >= 8) & (h <= 32) & (loc > 7) & (s > 60))).astype(np.uint8)
k[:60, :] = 0; k[:, :55] = 0; k[:, 355:] = 0
n, lab, st, _ = cv2.connectedComponentsWithStats(k)
keep = np.zeros_like(k)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] >= 20:
        keep[lab == i] = 1
keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
cv2.ellipse(keep, (160, 286), (50, 36), -32, 0, 360, 1, -1)     # left lens (crop px)
cv2.ellipse(keep, (265, 210), (40, 30), -45, 0, 360, 1, -1)     # right lens
M = cv2.dilate(keep, np.ones((7, 7), np.uint8))
clean = cv2.inpaint(crop, M * 255, 5, cv2.INPAINT_TELEA)
d = np.abs(crop.astype(int) - clean.astype(int)).max(2)
a = np.clip((d - 4) / 30.0, 0, 1) * M
a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 0.7)
np.save(HERE / "work/glass_alpha.npy", a)
Image.fromarray(clean).save(HERE / "work/glass_clean.png"); Image.fromarray(crop).save(HERE / "work/glass_crop.png")
out = []
for dy in (12, 36):
    sh = np.roll(crop, dy, 0); ash = np.roll(a, dy, 0)[..., None]
    out.append((clean * (1 - ash) + sh * ash).astype(np.uint8))
Image.fromarray(np.hstack([crop, np.dstack([M * 255] * 3), clean] + out)).save(HERE / "_chk/glass_drop.png")
print("ok")
