"""N5-01b: the ChatGPT edit K2 pasted on the master K1b only around the front door and its street light, so nothing else moves in the crossfade (bag and cupboard drifted a little in K2)."""
import os, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'board/chatgpt/s5-keys')
a = cv2.imread(os.path.join(D, 'K1b-N5-01a.png')).astype(np.float32); b = cv2.resize(cv2.imread(os.path.join(D, 'K2-N5-01b.png')), (1024, 1536), interpolation=cv2.INTER_CUBIC).astype(np.float32)
m = np.zeros((1536, 1024), np.float32); cv2.fillPoly(m, [np.int32([[556, 355], [800, 355], [800, 800], [760, 830], [760, 1010], [480, 1010], [556, 780]])], 1); m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]
cv2.imwrite(os.path.join(D, 'K2-N5-01b-plate.png'), np.clip(a * (1 - m) + b * m + .5, 0, 255).astype(np.uint8))
