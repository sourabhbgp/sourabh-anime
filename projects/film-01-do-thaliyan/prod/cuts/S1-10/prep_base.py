"""FACE-N base: (1) register the edit to the FACE-N master and paint out the pale dots on the cheeks and nose (they
can read as drops: no tears rule), (2) cut the square face crop the patch sheets are drawn from."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T, numpy as np, cv2
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B = T.load('FN-base.png', (1672, 941))
BOX = [(1232, 388, 1272, 432), (955, 420, 972, 440), (1052, 432, 1070, 450)]     # right cheek dots, left cheek dash, nose dot
mk = np.zeros(B.shape[:2], np.uint8)
for x0, y0, x1, y1 in BOX:
    r = B[y0:y1, x0:x1]; l = T.lum(r); sat = (r.max(2) - r.min(2)) / (r.max(2) + 1)
    m = ((l > np.median(l) + 12) & (sat < np.median(sat) - 0.04)).astype(np.uint8)
    mk[y0:y1, x0:x1] = cv2.dilate(m, np.ones((3, 3), np.uint8)); print('box', (x0, y0), int(m.sum()), 'px')
C = cv2.inpaint(np.clip(B, 0, 255).astype(np.uint8), mk, 3, cv2.INPAINT_TELEA)
Image.fromarray(C).save('FN-base-clean.png')
X0, Y0, S = 870, 120, 600
Image.fromarray(C).crop((X0, Y0, X0 + S, Y0 + S)).save('crop-face.png')
json.dump({'crop': [X0, Y0, S]}, open('crop.json', 'w'))
Image.fromarray(C).crop((900, 250, 1400, 650)).resize((1500, 1200), Image.LANCZOS).save('chk-face-clean.png')
