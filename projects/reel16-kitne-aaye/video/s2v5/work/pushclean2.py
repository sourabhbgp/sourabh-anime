"""Round 2 (FIXES-S2V5-V1 A1, A2): video-only cleanup of the old-plate ghost in H-push2-r1 / H-push3-r1.
The still files stay untouched. Changes from round 1 (pushclean.py):
- his arm and hand = a hand-drawn outline per still (2x pixels, traced at 3x), not a colour guess: no finger is touched;
- only pixels that are NOT table wood (grey steel, white rice, ink lines: saturation < 90 or value < 60) inside the old
  plate's place are replaced, so the arm's own shadow on the wood stays;
- the Poisson patch sees bare table under the arm, so no skin colour bleeds into the wood (the round 1 smear);
- push3: the rice streak right of the hand and the old rim stubs either side of the new plate go too.
Run from the reel folder with .venv-parler. Writes video/s2v5/work/clean-r2/H-push{2,3}.png (+ masks, debug crops) and
board/work-s2v5-r2/push3-clean.png. Refuses to overwrite."""
import os, sys, numpy as np, cv2
os.environ['NIGHT'] = '1'
WD = 'board/work-s2v5'; sys.path.insert(0, os.path.abspath(WD)); cwd = os.getcwd(); os.chdir(WD)
import build
from comp import load
os.chdir(cwd)
OUT = 'video/s2v5/work/clean-r2'; os.makedirs(OUT, exist_ok=True); os.makedirs('board/work-s2v5-r2', exist_ok=True)
for p in [f'{OUT}/H-push2.png', f'{OUT}/H-push3.png', 'board/work-s2v5-r2/push3-clean.png']:
    assert not os.path.exists(p), 'never overwrite: ' + p
SH = (3342, 1882)

def ell(cx, cy, a, b, s=2):
    m = np.zeros(SH, np.uint8); cv2.ellipse(m, (int(cx * s), int(cy * s)), (int(a * s), int(b * s)), 0, 0, 360, 255, -1); return m > 0
def poly(pts):
    m = np.zeros(SH, np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 1); return m

# his arm and hand, outer edge of the ink outline, traced on 3x grid crops of each still (2x pixel coordinates)
ARM = {2: [(606, 1900), (820, 1900), (820, 1975), (745, 1985), (712, 2020), (684, 2048), (660, 2072), (656, 2090), (657, 2118),
           (516, 2118), (515, 2095), (519, 2080), (523, 2068), (530, 2058), (542, 2053), (556, 2049), (570, 2045), (584, 2041), (590, 2026), (596, 2000)],
       3: [(626, 1900), (820, 1900), (820, 1935), (747, 1947), (693, 2013), (648, 2087), (640, 2100), (642, 2113), (649, 2153),
           (655, 2180), (657, 2205), (472, 2210), (474, 2196), (487, 2180), (513, 2147), (537, 2120), (570, 2097), (582, 2077), (602, 1997)]}
# the old rim stubs just outside the new plate (left of the dal bowl, right of the rice), above the new rim
# (traced on a class map of the original: the new plate's outer ink runs (648,2190) (673,2200) (688,2210) (703,2218) (712,2226))
STUB = {2: [[(345, 2090), (452, 2090), (452, 2112), (440, 2120), (425, 2129), (410, 2139), (395, 2148), (380, 2159), (368, 2169), (345, 2182)],
            [(650, 2080), (766, 2080), (766, 2150), (752, 2167), (740, 2165), (727, 2157), (712, 2148), (697, 2139), (682, 2129), (667, 2117), (655, 2111)]],
        3: [[(356, 2172), (426, 2172), (424, 2190), (418, 2196), (410, 2203), (404, 2210), (396, 2218), (388, 2226), (380, 2234), (356, 2234)],
            [(640, 2150), (760, 2150), (760, 2250), (722, 2236), (712, 2228), (702, 2221), (689, 2213), (674, 2204), (650, 2194), (640, 2193)]]}

for k, (dx, dy) in {2: (-4, 38), 3: (-8, 75)}.items():
    st = cv2.cvtColor(cv2.imread(f'board/frames/S2-H-push{k}-r1.png'), cv2.COLOR_BGR2RGB).astype(np.float32)
    up = cv2.resize(build.grade(load(f'{WD}/tablebare-clean.png'), 3), (1882, 3342), interpolation=cv2.INTER_LANCZOS4)
    hsv = cv2.cvtColor(st.astype(np.uint8), cv2.COLOR_RGB2HSV)
    notwood = (hsv[..., 1] < 145) | (hsv[..., 2] < 60) | (hsv[..., 0] < 3) | (hsv[..., 0] > 15)   # wood hue 5 to 13; dal yellow is not wood                    # wood and the arm's shadow on it: saturation 147 to 170
    # the book: its green cover's left edge runs (790,2000) to (750,2245); it and everything right of it is never touched
    yy, xx = np.mgrid[0:SH[0], 0:SH[1]]
    book = xx > (790 - (yy - 2000) * 40 / 245 + 1)
    old = cv2.dilate(ell(282, 1072, 112, 72).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    new = ell(282 + dx, 1072 + dy, 106, 66)
    arm = cv2.dilate(poly(ARM[k]), np.ones((7, 7), np.uint8)) > 0          # outline + 3 px
    stub = np.zeros(SH, bool)
    for pp in STUB.get(k, []): stub |= poly(pp) > 0
    seed = ((old & ~new) | stub) & ~arm & ~book & notwood
    seed = cv2.dilate(seed.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0   # the soft halo round each piece of steel / rice
    m = (((seed & old & ~new) | stub) & ~arm & ~book).astype(np.float32)   # the stub zones (between the two plates) go whole
    m = cv2.GaussianBlur(m, (7, 7), 1.5) * (~arm) * (~book)                          # never inside the arm
    # colour match on clean wood round the old place
    box = np.zeros(SH, bool); box[1700:2400, 250:950] = True
    ring = (cv2.dilate(old.astype(np.uint8), np.ones((41, 41), np.uint8)) > 0) & ~old & ~new & ~arm & box & ~notwood
    gain = np.median(st[ring] / np.maximum(up[ring], 1), 0)
    src = np.clip(up * gain, 0, 255)
    # no Poisson (it pulled light from the book edge and skin into the wood): the bare wood times a smooth shading field
    # = the still / bare-wood ratio measured on real wood nearby (shadows of the arm included), spread by normalized blur
    valid = (~notwood & ~arm & ~book & box & ~(cv2.dilate((m > 0).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)).astype(np.float32)
    ratio = st / np.maximum(src, 1)
    def nblur(sig):
        w = cv2.GaussianBlur(valid, (0, 0), sig); r = cv2.GaussianBlur(ratio * valid[..., None], (0, 0), sig)
        return r / np.maximum(w, 1e-6)[..., None], w
    r1, w1 = nblur(8); r2, w2 = nblur(30); r3, w3 = nblur(90)
    t1 = np.clip(w1 / 0.15, 0, 1)[..., None]; t2 = np.clip(w2 / 0.15, 0, 1)[..., None]
    field = t1 * r1 + (1 - t1) * (t2 * r2 + (1 - t2) * r3)
    pc = np.clip(src * field, 0, 255)
    res = st * (1 - m[..., None]) + pc * m[..., None]
    ch = (np.abs(res - st).max(2) > 0.5)
    print(k, 'gain', gain.round(3), 'patch px', int((m > 0.5).sum()), 'changed outside patch', int((ch & (m == 0)).sum()),
          'changed inside arm outline', int((ch & arm).sum()), 'changed in book', int((ch & book).sum()))
    o = cv2.cvtColor(np.clip(res, 0, 255).round().astype(np.uint8), cv2.COLOR_RGB2BGR)
    cv2.imwrite(f'{OUT}/H-push{k}.png', o); cv2.imwrite(f'{OUT}/mask-push{k}.png', (m * 255).astype(np.uint8))
    if k == 3: cv2.imwrite('board/work-s2v5-r2/push3-clean.png', o)
    dbg = cv2.cvtColor(st.astype(np.uint8), cv2.COLOR_RGB2BGR).astype(np.float32)
    dbg[arm] = dbg[arm] * 0.6 + np.array([0, 255, 0]) * 0.4; dbg[m > 0.5] = dbg[m > 0.5] * 0.5 + np.array([0, 0, 255]) * 0.5
    y0, y1, x0, x1 = 1850, 2400, 250, 1000
    cv2.imwrite(f'{OUT}/dbg-push{k}.jpg', np.hstack([cv2.imread(f'board/frames/S2-H-push{k}-r1.png')[y0:y1, x0:x1], dbg[y0:y1, x0:x1].astype(np.uint8), o[y0:y1, x0:x1]]))
