"""N5-03a/b plates. ChatGPT drew him (K5, redrawn further left as K5b) on the K4 door, not the K4c door it was given, so #4 is K4 and K5 is pasted on K4 only on the left (door, room and pool stay K4's: no jump in the crossfade).
Both are then extended 100 px to the right so the pan can bring the door to the centre: 1124x1536 canvas. Wall: rows continued. Floor: rows continued, receding tile lines drawn on straight from where they leave the edge."""
import os, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'board/chatgpt/s5-keys')
a = cv2.imread(os.path.join(D, 'K4-N5-03a.png')); b0 = cv2.resize(cv2.imread(os.path.join(D, 'K5b-N5-03b.png')), (1024, 1536), interpolation=cv2.INTER_CUBIC)
ga, gb = [cv2.cvtColor(i, cv2.COLOR_BGR2GRAY).astype(np.float32) for i in (a, b0)]
best = min(((np.abs(ga[100:170, 200:330] - np.roll(gb, (dy, dx), (0, 1))[100:170, 200:330]).mean(), dy, dx) for dy in range(-5, 6) for dx in range(-3, 4)))
print('wall offset', best); b = np.roll(b0, (best[1], 0), (0, 1))
m = np.zeros((1536, 1024), np.float32); m[:, :330] = 1; m = cv2.GaussianBlur(m, (0, 0), 16)[..., None]; m[:, :290] = 1
b2 = np.clip(a * (1 - m) + b * m + .5, 0, 255).astype(np.uint8)
ADD = 100; FY = 1062
# floor: rows continued (keeps the horizontal tile lines); the receding tile lines leaving the right edge are found and drawn on, straight
g = cv2.GaussianBlur(ga, (0, 0), 7) - ga; band = np.clip(g[FY:, 800:] * 40, 0, 255).astype(np.uint8)
hl = cv2.HoughLinesP(cv2.threshold(band, 60, 255, cv2.THRESH_BINARY)[1], 1, np.pi / 720, 90, minLineLength=110, maxLineGap=14)
L = []
for x1, y1, x2, y2 in hl.reshape(-1, 4):
    if abs(y2 - y1) < 18 or x2 == x1: continue                      # horizontals are carried by the rows
    k = (y2 - y1) / (x2 - x1); ye = y1 + FY + k * (1023 - (x1 + 800))
    if k > 0 and FY < ye < 1536 and not any(abs(ye - q[1]) < 25 for q in L): L.append((k, ye))
print('receding lines at the edge', [(round(k, 2), round(y)) for k, y in L])
def ext(im):
    H, W = im.shape[:2]; o = np.zeros((H, W + ADD, 3), np.uint8); o[:, :W] = im
    row = im[:, W - 24:].astype(np.float32); med = np.median(row, axis=1); o[:, W:] = np.clip(med[:, None, :] + .5, 0, 255).astype(np.uint8)
    ov = o.astype(np.float32); line = np.zeros(o.shape[:2], np.uint8)
    for k, ye in L: cv2.line(line, (W - 1, int(ye)), (W + ADD, int(ye + k * (ADD + 1))), 255, 1, cv2.LINE_AA)
    line[:, :W] = 0; a_ = (line.astype(np.float32) / 255 * .45)[..., None]; ov = ov * (1 - a_) + (ov * .62) * a_ / np.maximum(a_, 1e-3) * a_
    return np.clip(ov + .5, 0, 255).astype(np.uint8)
for n, im in (('K4-N5-03a-plate.png', a), ('K5-N5-03b-plate.png', b2)): cv2.imwrite(os.path.join(D, n), ext(im))
