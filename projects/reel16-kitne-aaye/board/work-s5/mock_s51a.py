"""mock_s51a.py: layout guide for S5-1a try 2, cut from try 1 (never a picture to use): him .775 with eyes at 36, 28; door 58-87 x 17-64 with her figure 34-64; plate 0-31 x 67-82."""
import numpy as np, cv2
a = cv2.imread('s51a-1.png').astype(np.float32); H, W = a.shape[:2]; G = lambda m, s=1.5: cv2.GaussianBlur(m, (0, 0), s)[..., None]
o = np.zeros_like(a); o[:] = a[40, 200]; o[1080:] = a[1300, 800]
def put(poly, k, src, dst, img=a):
    global o
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(poly)], 1); M = np.float32([[k, 0, dst[0]-k*src[0]], [0, k, dst[1]-k*src[1]]])
    g = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); mm = G(cv2.warpAffine(m, M, (W, H))); o = o*(1-mm)+g*mm
k = .47*H/(944-80)                                                   # the doorway with her in it
put([(516, 0), (941, 0), (941, 1672), (610, 1672), (600, 1090), (600, 870), (592, 770), (516, 760)], k, (516, 80), (.58*W, .17*H))
put([(392, 0), (528, 90), (528, 762), (392, 700)], k, (516, 80), (.58*W, .17*H))
q = lambda P: np.int32([[x*W/100, y*H/100] for x, y in P])           # the desk as one plain plane: far edge at his chest, near corner bottom left
cv2.fillPoly(o, [q([(0, 45.5), (55, 48.5), (56, 51), (24, 100), (0, 100)])], a[1100, 480].tolist(), cv2.LINE_AA)
him = [(60, 340), (460, 340), (460, 560), (430, 690), (520, 740), (560, 940), (545, 1062), (398, 1090), (322, 1195), (110, 1168), (0, 1150), (0, 880), (60, 700)]
put(him, .775, (243, 650), (.36*W, .28*H))
put([(0, 1186), (60, 1186), (200, 1200), (290, 1290), (250, 1390), (120, 1410), (0, 1395)], 1.02, (0, 1186), (0, .67*H))
cv2.imwrite('mock-s51a.png', o.clip(0, 255).astype(np.uint8)); cv2.imwrite('/private/tmp/claude-501/s/148420935558/scratchpad/mk.png', cv2.resize(o, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA).clip(0, 255).astype(np.uint8))
