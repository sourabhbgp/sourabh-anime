#!/usr/bin/env python3
"""Paste ONLY the mouth of each Codex mouth edit onto the approved plate (head locked, features only).
Each edit is aligned to the plate by translation on the nose/eyes area above the mouth (ECC), then a feathered fixed
ellipse around the mouth is taken from the aligned edit. Writes drawings/<name>.png (941x1672) and work/mouth-check.png
(rows: plate | pasted | raw edit, 3x crops)."""
from pathlib import Path
import cv2, numpy as np

HERE = Path(__file__).parent
BOARD = HERE.parents[1] / "board/frames"
OUT = HERE / "drawings"; OUT.mkdir(exist_ok=True)
# edit: plate, align box (x0,y0,x1,y1: nose/eyes, no mouth), ellipse (cx, cy, ax, ay), feather
EDITS = {
    "H1-m-closed": ("S1-H1", (360, 470, 560, 610), (440, 660, 62, 52), 5),
    "H1-m-aa":     ("S1-H1", (360, 470, 560, 610), (436, 668, 74, 62), 6),
    "H1-m-oo":     ("S1-H1", (360, 470, 560, 610), (436, 662, 62, 52), 5),
    "H6-m-closed": ("S1-H6", (220, 480, 320, 545), (268, 566, 34, 24), 3),
    "H6-m-half":   ("S1-H6", (220, 480, 320, 545), (268, 566, 34, 24), 3),
}

checks = []
for e, (pn, (x0, y0, x1, y1), (cx, cy, ax, ay), fe) in EDITS.items():
    plate = cv2.imread(str(BOARD / f"{pn}.png")); edit = cv2.imread(str(HERE / "mouths" / f"{e}.png"))
    a = cv2.cvtColor(plate[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
    b = cv2.cvtColor(edit[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
    w = np.eye(2, 3, dtype=np.float32)
    cc, w = cv2.findTransformECC(a, b, w, cv2.MOTION_TRANSLATION,
                                 (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), None, 5)
    al = cv2.warpAffine(edit, w, (plate.shape[1], plate.shape[0]), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP,
                        borderMode=cv2.BORDER_REPLICATE)
    ell = np.zeros(plate.shape[:2], np.float32)
    cv2.ellipse(ell, (cx, cy), (ax, ay), 0, 0, 360, 1.0, -1)
    alpha = cv2.GaussianBlur(ell, (0, 0), fe)[..., None]
    out = (al * alpha + plate * (1 - alpha)).round().astype(np.uint8)
    cv2.imwrite(str(OUT / f"{e}.png"), out)
    print(e, "cc %.3f" % cc, "shift", w[:, 2].round(2))
    R = int(max(ax, ay) * 2.0)
    cr = lambda im: cv2.resize(im[cy - R:cy + R, cx - R:cx + R], (300, 300), interpolation=cv2.INTER_CUBIC)
    checks.append(np.hstack([cr(plate), cr(out), cr(al)]))
cv2.imwrite(str(HERE / "work/mouth-check.png"), np.vstack(checks))
