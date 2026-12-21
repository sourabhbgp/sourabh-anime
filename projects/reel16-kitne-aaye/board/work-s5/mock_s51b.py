"""mock_s51b.py: layout guide for S5-1b from the finished S5-1a: him 1.45 x with eyes at 31, 30; the doorway behind grows less (camera moved closer to HIM): 1.05 x, her eyes at 72, 42."""
import numpy as np, cv2
a = cv2.imread('s51a-2.png').astype(np.float32); H, W = a.shape[:2]; o = np.zeros_like(a)
def put(poly, k, src, dst, soft=1.2):
    global o
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(poly)], 1); M = np.float32([[k, 0, dst[0]-k*src[0]], [0, k, dst[1]-k*src[1]]])
    g = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); mm = cv2.GaussianBlur(cv2.warpAffine(m, M, (W, H)), (0, 0), soft)[..., None]; o = o*(1-mm)+g*mm
o[:] = a[60, 100]; put([(470, 0), (941, 0), (941, 1672), (470, 1672)], 1.05, (710, 590), (.72*W, .42*H))
him = [(0, 752), (110, 756), (190, 700), (196, 620), (225, 560), (235, 450), (200, 400), (205, 330), (270, 250), (400, 236), (480, 300), (502, 380), (455, 470), (442, 505), (480, 520), (560, 520), (565, 600), (575, 700), (565, 782), (562, 860), (240, 1672), (0, 1672)]
put(him, 1.45, (339, 468), (.31*W, .30*H))
cv2.imwrite('mock-s51b.png', o.clip(0, 255).astype(np.uint8)); cv2.imwrite('/private/tmp/claude-501/s/148420935558/scratchpad/mk1b.png', cv2.resize(o, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA).clip(0, 255).astype(np.uint8))
