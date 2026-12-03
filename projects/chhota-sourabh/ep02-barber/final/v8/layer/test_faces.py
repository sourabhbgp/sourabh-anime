# quick test: B coat on every face file through its A (faces6 landmarks), clean inputs; writes test sheet
import sys, json
from pathlib import Path
import cv2, numpy as np
FIN = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(FIN / "v8")); import hair
E = FIN / "v6/end"
V5C = {"S1-03Wr1": [290, 760, 630, 1100], "S1-03r1": [200, 690, 760, 1250], "S1-08r2": [160, 730, 760, 1330],
       "FA": [120, 560, 500, 940], "FC-down": [70, 630, 390, 950], "FD-up": [180, 620, 680, 1120]}
LM = {"S1-03Wr1": [(225, 405), (385, 395), (310, 495)], "S1-03r1": [(195, 370), (355, 365), (275, 468)],
      "FA": [(240, 455), (365, 440), (290, 520)], "FC-down": [(240, 415), (360, 415), (300, 470)],
      "FD-up": [(210, 340), (345, 280), (345, 465)], "S1-08r2": [(235, 250), (395, 200), (330, 355)]}
V5C["FA-happy"] = V5C["FA-sad"] = V5C["FA"]; LM["FA-happy"] = LM["FA-sad"] = LM["FA"]
tiles = []
for k in ["S1-03r1", "S1-03Wr1", "FA", "FA-happy", "FA-sad", "FC-down", "FD-up", "S1-08r2"]:
    img = cv2.imread(str(E / f"clean/{k}-clean.png")).astype(np.float32)
    x0, y0, x1, y1 = V5C[k]; S = (x1 - x0) / 600
    A = hair.affine([(x0 + a * S, y0 + b * S) for a, b in LM[k]])
    out = hair.draw(img, A)
    pad = int(0.15 * (x1 - x0))
    c = out[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad]
    c = cv2.resize(c, (420, int(420 * c.shape[0] / c.shape[1])))[:470]
    t = np.full((470, 420, 3), 255, np.uint8); t[:c.shape[0]] = np.clip(c, 0, 255).astype(np.uint8)
    cv2.putText(t, k, (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2); tiles.append(t)
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:])]).astype(np.uint8))
