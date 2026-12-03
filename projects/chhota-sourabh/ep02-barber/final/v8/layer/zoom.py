import sys
from pathlib import Path
import cv2, numpy as np
FIN = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(FIN / "v8")); import hair
E = FIN / "v6/end"
V5C = {"S1-08r2": [160, 730, 760, 1330], "FD-up": [180, 620, 680, 1120], "FA": [120, 560, 500, 940]}
LM = {"FD-up": [(210, 340), (345, 280), (345, 465)], "S1-08r2": [(235, 250), (395, 200), (330, 355)], "FA": [(240, 455), (365, 440), (290, 520)]}
V5C["FA-happy"] = V5C["FA"]; LM["FA-happy"] = LM["FA"]
t = []
for k in ["FD-up", "S1-08r2", "FA-happy"]:
    img = cv2.imread(str(E / f"clean/{k}-clean.png")).astype(np.float32)
    x0, y0, x1, y1 = V5C[k]; S = (x1 - x0) / 600
    A = hair.affine([(x0 + a * S, y0 + b * S) for a, b in LM[k]])
    o = hair.draw(img, A)[y0:y1, x0:x1]
    t.append(cv2.resize(np.clip(o, 0, 255).astype(np.uint8), (600, 600)))
cv2.imwrite(sys.argv[1], np.hstack(t))
