# Repaint the keyhole birthmark so it turns with the hand: remove the old mark (inpaint), redraw the same shape
# rotated to the hand axis. Usage: python rotate_mark.py N CX CY ANGLE   (ANGLE = degrees clockwise from straight up)
import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
n, cx, cy, ang = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
src = f"data-v2-orig/{n}.png"
img = cv2.imread(src); H, W = img.shape[:2]
R = int(sys.argv[5]) if len(sys.argv) > 5 else 70
x0, y0, x1, y1 = max(cx-R,0), max(cy-R,0), min(cx+R,W), min(cy+R,H)
box = img[y0:y1, x0:x1].astype(int); b, g, r = box[...,0], box[...,1], box[...,2]
lum = 0.3*r + 0.59*g + 0.11*b
skin = np.median(lum[(r-g>25)&(lum>np.percentile(lum,60))])
m = ((r-g>30)&(r>80)&(lum<skin-28)&(lum>55)).astype(np.uint8)
k, lab, st, cen = cv2.connectedComponentsWithStats(m)
i = 1 + int(np.argmax(np.abs(cen[1:,0]-(cx-x0)) + np.abs(cen[1:,1]-(cy-y0)) - st[1:,4]/40.0)) if False else 1 + int(np.argmax(st[1:,4]))
mark = (lab==i).astype(np.uint8); ys, xs = np.nonzero(mark); h = ys.max()-ys.min()+1
col = np.median(box[mark==1], axis=0)  # BGR
full = np.zeros((H,W), np.uint8); full[y0:y1, x0:x1] = cv2.dilate(mark, np.ones((5,5),np.uint8))
clean = cv2.inpaint(img, full, 5, cv2.INPAINT_TELEA)
# draw the keyhole (proportions of birthmark-shape.png: height 252, circle r 62 at top, stem 60->104 wide)
s = h/252.0; S = int(300*s)+8; sh = Image.new('L', (S, S), 0); d = ImageDraw.Draw(sh); ox, oy = S/2, S/2 - 126*s + 62*s
d.ellipse((ox-62*s, oy-62*s, ox+62*s, oy+62*s), fill=255)
d.polygon([(ox-30*s, oy+30*s), (ox+30*s, oy+30*s), (ox+52*s, oy+190*s), (ox-52*s, oy+190*s)], fill=255)
sh = sh.rotate(-ang, resample=Image.BICUBIC, center=(S/2, S/2)).filter(ImageFilter.GaussianBlur(0.8))
mcx, mcy = x0 + xs.mean(), y0 + ys.mean()
pil = Image.fromarray(cv2.cvtColor(clean, cv2.COLOR_BGR2RGB))
pil.paste(Image.new('RGB', (S,S), (int(col[2]),int(col[1]),int(col[0]))), (int(mcx-S/2), int(mcy-S/2)), sh)
pil.save(f"data-v2/{n}.png"); print(n, "h", h, "col", col.astype(int))
