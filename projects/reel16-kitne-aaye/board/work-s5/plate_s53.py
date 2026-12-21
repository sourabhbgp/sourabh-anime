"""plate_s53.py: S5-3 backdrop from the approved passage (place-passage-2L): right jamb of his door at 6 to 13 %, his dark room left of it, plain lit wall to the right edge. No floor, no skirting, no lintel."""
import numpy as np, cv2
s = cv2.imread('../refs/s5/place-passage-2L.png').astype(np.float32); Z, W, H = 2.05, 941, 1672; x0 = 828-122/Z; y0 = 322
c = s[y0:y0+int(np.ceil(H/Z))+1, int(x0):941]; a = cv2.resize(c, None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC)[:H]; o = np.zeros((H, W, 3), np.float32); w = a.shape[1]; o[:, :w] = a
wall = np.median(a[:, w-70:w-8], axis=1); wall = cv2.GaussianBlur(wall[:, None], (1, 0), 0, sigmaY=40) if 0 else cv2.blur(wall[:, None], (1, 121))
x = np.arange(W, dtype=np.float32); g = np.clip((x-150)/(W-150), 0, 1)[None, :, None]; fill = wall*(1+.07*np.sin(g*np.pi*.8)); t = np.clip((x-190)/110, 0, 1)[None, :, None]
o = o*(1-t)+fill*t; o += np.random.default_rng(2).normal(0, .5, (H, W, 1))*t; cv2.imwrite('plates/s53-plate.png', o.clip(0, 255).astype(np.uint8)); print(w, y0+H/Z)
