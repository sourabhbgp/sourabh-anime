"""R5 M-glass raw: ChatGPT put the tablet at the foot of the glass and an inner line that reads as water. Tablet moved to her palm, glass foot and inside repainted from its own wall. Output R5f-M-glass.png (raw size)."""
import os
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); K = os.path.join(PRJ, 'board/chatgpt/s4-keys')
a = cv2.imread(os.path.join(K, 'R5-M-glass.png')); o = a.astype(np.float32)
# foot of the glass: columns copied from just above the tablet
for x in range(520, 562):
    col = o[1425:1445, x].mean(0)
    for y in range(1450, 1478):
        t = (y - 1450) / 28; o[y, x] = col * (1 - .22 * t)
m = np.zeros(a.shape[:2], np.float32); cv2.ellipse(m, (540, 1465), (22, 15), 0, 0, 360, 1, -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]
o = a * (1 - m) + o * m
# inside of the glass: the wall above the line carries down to the rim
ins = np.zeros(a.shape[:2], np.float32); cv2.ellipse(ins, (537, 1300), (58, 22), 0, 0, 360, 1, -1, cv2.LINE_AA); ins[:1290] = 0
w = o.copy()
for x in range(476, 600):
    col = o[1283:1289, x].mean(0)
    for y in range(1290, 1325): w[y, x] = col * (1 - .3 * (y - 1290) / 35)
ins = cv2.GaussianBlur(ins, (0, 0), 1.5)[..., None]; o = o * (1 - ins) + w * ins
# tablet in the cup of the palm
L = o.copy(); c = (676, 1186); cv2.ellipse(L, (c[0] + 2, c[1] + 4), (17, 11), -14, 0, 360, (78, 110, 170), -1, cv2.LINE_AA)
cv2.ellipse(L, c, (16, 10), -14, 0, 360, (246, 248, 250), -1, cv2.LINE_AA); cv2.ellipse(L, c, (16, 10), -14, 0, 360, (40, 35, 45), 2, cv2.LINE_AA)
cv2.ellipse(L, (c[0], c[1] + 2), (10, 5), -14, 20, 160, (205, 205, 215), 1, cv2.LINE_AA)
L = o * (1 - (tm := cv2.GaussianBlur(cv2.ellipse(np.zeros(a.shape[:2], np.float32), c, (24, 18), -14, 0, 360, 1, -1), (0, 0), 2)[..., None])) + cv2.GaussianBlur(L, (0, 0), .8) * tm; b = np.clip(L + .5, 0, 255).astype(np.uint8); cv2.imwrite(os.path.join(K, 'R5f-M-glass.png'), b)
