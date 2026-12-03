"""v11 Codex inputs: crops of approved plates (V11-BRIEF). Run from ep02-barber with uv (opencv, numpy, scipy)."""
import json, sys
from pathlib import Path
import cv2, numpy as np
ROOT = Path(".").resolve(); D = ROOT / "final/v11/draw/in"
CL6 = ROOT / "final/v6/end/clean"
crops = {}
def save(k, src, box):
    im = cv2.imread(str(src)); x0, y0, x1, y1 = box
    cv2.imwrite(str(D / f"{k}.png"), im[y0:y1, x0:x1]); crops[k] = [str(Path(src).relative_to(ROOT)), box]
save("L-sneeze", CL6 / "S1-08r2-clean.png", [150, 720, 770, 1340])
save("S03-fix", CL6 / "S1-03r1-clean.png", [200, 690, 760, 1250])
save("C-up2", CL6 / "S1-03r1-clean.png", [200, 690, 760, 1250])
save("BUL", CL6 / "S1-03r1-clean.png", [0, 700, 942, 1642])
save("FA-sniff", CL6 / "FA-clean.png", [120, 560, 500, 940])
save("BCU", ROOT / "final/v6/B/reg/key.png", [600, 150, 1080, 1003])
save("ARM", CL6 / "S1-08r2-clean.png", [560, 560, 942, 1239])
# opening: the base face with the side-look features (pre-hair), so the brows can be changed in place
sys.path.insert(0, str(ROOT / "final/v10/open")); sys.argv = ["x"]
import os; os.chdir(ROOT / "final/v10/open")
import build_open_v10 as O
os.chdir(ROOT)
img = O.face(O.T.SLIDE + 4, O.base.copy())
cv2.imwrite(str(ROOT / "final/v11/draw/open-side-full.png"), np.clip(img, 0, 255).astype(np.uint8))
x0, y0, x1, y1 = 170, 650, 770, 1250
cv2.imwrite(str(D / "F-need.png"), np.clip(img[y0:y1, x0:x1], 0, 255).astype(np.uint8))
crops["F-need"] = ["final/v11/draw/open-side-full.png", [x0, y0, x1, y1]]
json.dump(crops, open(ROOT / "final/v11/draw/crops.json", "w"), indent=1)
print(crops)
