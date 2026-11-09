"""Fall retry: in F1 ChatGPT had to cut the tray's corner away, because the key's tray runs to the frame border and the box has
nowhere to fall. F2 slides the frame 70 key px right (the framing of S1-07f1: food plate cut at the left) and paints a rough
strip: tray ends about 24 px past the old border, floor beyond. ChatGPT redraws the strip clean."""
import json, numpy as np, cv2
k = cv2.imread('../../chatgpt/fall-fix/cells/S1-07k1.png'); H, W0 = k.shape[:2]; EXT = 70
W = 460                                                       # the key has a pale sliver at its right border: cut it off
k = k[:, :W]
c = np.zeros((H, W + EXT, 3), np.uint8); c[:, :W] = k
c[:, W:] = k[120:160, 2:30].reshape(-1, 3).mean(0)            # floor
ty0, ty1, TE = 478, 772, W + 10
c[ty0:ty1, W:TE] = k[690:730, 430:450].reshape(-1, 3).mean(0) # tray top
c[ty1:ty1 + 16, W:TE] = k[ty1 + 2:ty1 + 14, 420:430].reshape(-1, 3).mean(0)
cv2.line(c, (TE, ty0 + 6), (TE, ty1 + 14), (20, 30, 50), 2, cv2.LINE_AA); cv2.line(c, (W, ty0), (TE - 6, ty0), (20, 30, 50), 2, cv2.LINE_AA)
cv2.imwrite('../../../build/fall/pats/k1-ext.png', c)
cr = c[205:825, EXT:EXT + W]
cell = cv2.resize(cr, (368, 488), interpolation=cv2.INTER_AREA)
s = np.full((1024, 1536, 3), 255, np.uint8)
for i in range(8):
    x, y = 16 + (i % 4) * 384, 16 + (i // 4) * 504
    s[y:y + 488, x:x + 368] = cell
cv2.imwrite('sheet-F2.png', s)
m = json.load(open('sheets.json')); m['F2'] = dict(src='build/fall/pats/k1-ext.png', region=[EXT, 205, EXT + 460, 825], cols=4, cell=[368, 488], gutter=16); json.dump(m, open('sheets.json', 'w'), indent=1)
