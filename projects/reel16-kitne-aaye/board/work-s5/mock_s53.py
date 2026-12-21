"""mock_s53.py: layout guide for S5-3 try 2, cut from try 1. Him .76, eyes 32,36; her .85, eyes 72,30 (higher than his); the film's own bat 1000 px, top 42 %, running out of the bottom edge; his fist on the low handle.
Why not the plan's 32.5 / 19 % heads: at those sizes her feet and the floor would stand at about 75 to 90 % down, and the plan wants no floor and no feet in this picture."""
import numpy as np, cv2
a = cv2.imread('s53n-1.png').astype(np.float32); H, W = a.shape[:2]; o = cv2.imread('plates/s53-plate.png').astype(np.float32)
def put(poly, k, src, dst, soft=1.5):
    global o
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(poly)], 1); M = np.float32([[k, 0, dst[0]-k*src[0]], [0, k, dst[1]-k*src[1]]])
    g = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); mm = cv2.GaussianBlur(cv2.warpAffine(m, M, (W, H)), (0, 0), soft)[..., None]; o = o*(1-mm)+g*mm
put([(600, 640), (612, 560), (690, 480), (800, 470), (900, 520), (930, 640), (918, 780), (941, 1060), (941, 1190), (890, 1240), (888, 1370), (872, 1520), (862, 1672), (660, 1672), (596, 1420), (600, 1200), (655, 850), (720, 806), (640, 770), (600, 700)], .85, (700, 680), (.72*W, .30*H))
cv2.fillPoly(o, [np.int32([(0, 1335), (285, 1335), (400, 1500), (452, 1672), (0, 1672)])], (46, 38, 36), cv2.LINE_AA)      # his thighs go on to the bottom edge
put([(108, 480), (60, 520), (50, 640), (150, 745), (150, 800), (0, 900), (0, 1672), (430, 1672), (400, 1400), (425, 1230), (425, 1200), (470, 1190), (440, 1130), (400, 1100), (395, 900), (300, 830), (420, 780), (440, 700), (540, 600), (530, 500), (440, 370), (310, 335), (170, 340)], .76, (345, 690), (.32*W, .36*H))
b = cv2.imread('layers/bat-upright.png', -1).astype(np.float32); k = 1000/b.shape[0]; b = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); x, y = int(.52*W-b.shape[1]/2), int(.42*H)
h = min(H-y, b.shape[0]); al = b[:h, :, 3:]/255; o[y:y+h, x:x+b.shape[1]] = o[y:y+h, x:x+b.shape[1]]*(1-al)+b[:h, :, :3]*al
put([(330, 1120), (410, 1140), (470, 1050), (530, 1038), (562, 1070), (560, 1165), (500, 1178), (440, 1205), (380, 1250), (320, 1250)], .76, (505, 1110), (.52*W, .592*H))
cv2.imwrite('mock-s53.png', o.clip(0, 255).astype(np.uint8)); cv2.imwrite('/private/tmp/claude-501/s/148420935558/scratchpad/mk3.png', cv2.resize(o, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA).clip(0, 255).astype(np.uint8))
