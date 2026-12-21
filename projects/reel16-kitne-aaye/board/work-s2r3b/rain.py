"""E2 rain: the window glass mask (from E2-master-b) and a vertically tileable rain layer (RGBA, 1x, 941 x 1672).
The builder scrolls the tile down (about 1.1 tile heights a second, so a streak crosses the window in ~0.4 s) and
multiplies its alpha by the glass mask. Rain is soft light-blue streaks outside the glass plus a few slow runnels on it
(no drips, no drops falling in the room). A still with tile phase 0 is baked into the review stills."""
from lib import *
B = load('E2-master-b.png'); H, W = B.shape[:2]
x0, y0, x1, y1 = px(B, [0.60, 0.0, 1.0, 0.42])
r, g, b = B[..., 0], B[..., 1], B[..., 2]
glass = (b > r + 18) & (b > g + 5) & (B.mean(axis=2) < 120)          # dark blue night through the glass
m = np.zeros((H, W), np.uint8); m[y0:y1, x0:x1] = glass[y0:y1, x0:x1]
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
# keep only big blue pieces (the panes), not the blue wall
n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
keep = np.zeros_like(m)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] > 1500: keep[lab == i] = 1
gm = feather(keep, 1)
cv2.imwrite('layers/E2-glass-mask.png', (gm * 255).astype(np.uint8))
print('glass px', int(keep.sum()), 'bbox', cv2.boundingRect(keep))
rng = np.random.default_rng(16)
T = np.zeros((H, W), np.float32)
for k in range(1400):                                   # far rain: thin slanted streaks, wrap vertically
    x = rng.uniform(0, W); y = rng.uniform(0, H); L = rng.uniform(30, 70); a = rng.uniform(0.25, 0.55)
    dx = L * 0.12
    for yy in (y - H, y, y + H):
        cv2.line(T, (int(x), int(yy)), (int(x + dx), int(yy + L)), a, 1, cv2.LINE_AA)
T = np.clip(T, 0, 1)
R = np.zeros((H, W), np.float32)
for k in range(40):                                    # runnels on the glass: longer, slightly wavy, faint
    x = rng.uniform(0, W); y = rng.uniform(0, H); L = rng.uniform(80, 200); a = rng.uniform(0.15, 0.3)
    pts = [(x + 2 * np.sin(t / 15 + k), y + t) for t in np.arange(0, L, 4)]
    for off in (-H, 0, H):
        p = np.array([[int(px_), int(py + off)] for px_, py in pts], np.int32)
        cv2.polylines(R, [p], False, a, 2, cv2.LINE_AA)
A = np.clip(T + np.clip(R, 0, 1), 0, 0.6)
col = np.zeros((H, W, 3), np.float32); col[:] = (190, 210, 240)
rgba(col, A, 'layers/E2-rain-tile.png')
def bake(img, phase=0):
    sh = np.roll(A, int(phase * H), axis=0) * gm
    return img * (1 - sh[..., None]) + col * sh[..., None]
if __name__ == '__main__':
    save(bake(B), 'out/_rain-test.png')
