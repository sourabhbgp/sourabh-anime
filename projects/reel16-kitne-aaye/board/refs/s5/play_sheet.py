"""play_sheet.py: ready = left figure of sis-play-3 (white stub between the fists painted out), after the stroke = right figure of sis-play-2; skin to S1-sister-evening."""
import numpy as np, cv2
from PIL import Image
from skin import weight
L = lambda p: np.array(Image.open(p).convert('RGB')).astype(float)
a, b = L('sis-play-3.png')[:, :836], L('sis-play-2.png')[:, 836:]
bg = lambda q: np.median(q[:40].reshape(-1, 3), 0); b = b*(bg(a)/bg(b)); print('bg', bg(a))
# the stub: near-white pixels between the fists -> plain ground
X, Y, Z = 235, 455, 10; p = cv2.resize(a[Y:Y+160, X:X+140], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); q5 = lambda P: np.int32([[x*Z/5, y*Z/5] for x, y in P])
ground = np.median(a[600:640, 240:300].reshape(-1, 3), 0); skin = np.median(a[560:575, 285:305].reshape(-1, 3), 0)
cv2.fillPoly(p, [q5([(176, 389), (268, 380), (276, 420), (276, 468), (180, 474), (158, 457), (160, 432)])], ground.tolist(), cv2.LINE_AA)          # the stub and its lines
top = [(160, 463), (176, 452), (196, 440), (218, 430), (242, 421), (268, 413), (290, 412)]
cv2.fillPoly(p, [q5(top+[(290, 476), (170, 482)])], skin.tolist(), cv2.LINE_AA); cv2.polylines(p, [q5(top)], False, (12, 10, 12), 21, cv2.LINE_AA)
a[Y:Y+160, X:X+140] = np.where((np.abs(cv2.resize(p, (140, 160), interpolation=cv2.INTER_AREA)-a[Y:Y+160, X:X+140]).max(2) > 6)[..., None], cv2.resize(p, (140, 160), interpolation=cv2.INTER_AREA), a[Y:Y+160, X:X+140])
o = np.hstack([a, b]); v = weight(o, 'x'); q = np.median(o[(v > .95) & (o[..., 0] > 240)], 0); o = o*(1+v[..., None]*(np.array([254, 184, 141])/q-1))
print('skin', q, '->', np.median(o[(v > .95) & (o[..., 0] > 240)], 0)); Image.fromarray(o.clip(0, 255).round().astype('uint8')).save('sis-play-F.png')
