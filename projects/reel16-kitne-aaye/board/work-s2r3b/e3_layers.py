"""E3: Papa's layer and the empty arch. base = E3-master-f. Papa matte = where the aligned no-Papa edit differs, inside
the arch box, minus the boy (his fist, thumb and forearm: a hand-checked polygon). Empty = base outside the matte,
no-Papa inside. Writes layers/E3-papa-neutral.png (RGBA) and E3-empty.png."""
from lib import *
B = load('E3-master-f.png'); H, W = B.shape[:2]
ARCH = [0.0, 0.0, 0.47, 0.62]
N, wN = align(B, load('E3-nopapa.png'), [ARCH]); print('nopapa warp', np.round(wN, 4).tolist())
m = diffmask(B, N, ARCH, thr=34)
d = np.abs(B - N).max(axis=2)
hair = np.zeros((H, W), np.uint8); hair[:, int(0.40 * W):] = 1
top = np.zeros((H, W), np.uint8); top[:148, :] = 1                 # the bat and the almirah top stay the master's
m = solid(m * (1 - hair) * (1 - top), close=25, grow=3)
# near the boy's fist use the raw difference only: the fist is the same in both drawings, so it drops out
FB = (slice(520, 1045), slice(300, 425))
raw = ((d > 30).astype(np.uint8))[FB]
raw = cv2.morphologyEx(raw, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
raw = cv2.dilate(raw, np.ones((5, 5), np.uint8))
m[FB] = m[FB] & raw
m = m * (1 - hair) * (1 - top)
mf = feather(m, 2)
E = paste(B, N, mf)
save(E, 'E3-empty.png'); rgba(B, mf, 'layers/E3-papa-neutral.png')
cv2.imwrite('masks-E3-papa.png', (mf * 255).astype(np.uint8))
print('outside matte max diff', outside_diff(E, B, mf))
ov = B.copy(); ov[m > 0] = ov[m > 0] * 0.5 + np.array([255, 0, 0]) * 0.5
save(ov, '/private/tmp/claude-501/s/020320484263/scratchpad/e3mask.png')
