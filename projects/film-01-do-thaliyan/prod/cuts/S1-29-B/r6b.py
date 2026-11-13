"""S1-29-B round 6 step 2b: register each Codex edit on our doorway (jambs + lintel + sill outside the opening) in plate px,
then measure: leaf free edge x, her head top / feet. Writes /tmp/s1lib/s29b/r6/reg-GNN.png (DR-size, plate px).
Run: prod/lib/py prod/cuts/S1-29-B/r6b.py [ids...]"""
import sys, json; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import numpy as np, cv2
from PIL import Image
from r1a import DR
from b1 import DOOR
D = 'prod/cuts/S1-29-B/'; T = '/tmp/s1lib/s29b/r6/'
W, H = DR[2] - DR[0], DR[3] - DR[1]
ref = np.asarray(Image.open(D + 'refR4-open.png').convert('RGB'), np.float32)
ox0, oy0 = DOOR[0] - DR[0], DOOR[1] - DR[1]; ox1, oy1 = ox0 + DOOR[2], oy0 + DOOR[3]
jm = np.ones((H, W), np.uint8); jm[oy0 - 6:oy1 + 4, ox0 - 6:ox1 + 6] = 0
def reg(img):
    a = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
    g1 = cv2.GaussianBlur(cv2.cvtColor(ref.astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.5).astype(np.float32)
    g2 = cv2.GaussianBlur(cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.5).astype(np.float32)
    M = np.eye(2, 3, dtype=np.float32)
    try: _, M = cv2.findTransformECC(g1, g2, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), jm, 5)
    except cv2.error as e: print('ecc fail', e)
    out = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    return out, M
ids = sys.argv[1:] or ['G%02d' % k for k in range(2, 15)]
res = {}
for i in ids:
    img = np.asarray(Image.open(D + 'r6/%s-edit.png' % i).convert('RGB'), np.float32)
    out, M = reg(img)
    d = np.abs(out - ref).mean(2)[jm > 0].mean()
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(T + 'reg-%s.png' % i)
    res[i] = {'M': M.round(4).tolist(), 'jamb_diff': round(float(d), 1)}
    print(i, 'scale %.4f %.4f shift %.1f %.1f jamb diff %.1f' % (M[0, 0], M[1, 1], M[0, 2], M[1, 2], d))
old = json.load(open(T + 'reg.json')) if __import__('os').path.exists(T + 'reg.json') else {}; old.update(res); json.dump(old, open(T + 'reg.json', 'w'), indent=1)
