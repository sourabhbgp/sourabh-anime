#!/usr/bin/env python3
"""Hook v7 mouths: paste ONLY the mouth of each Codex mouth edit (mouths-v7/) onto the locked plates (head locked,
features only). Each edit is aligned to its source plate by translation (ECC on the nose/eyes box above the mouth),
then a feathered ellipse around the mouth is taken. The ringer is pixel-identical in S1-H6a/b/c, so his mouth edits
(made from H6a) are pasted on all three. Writes src7/<plate>-m-<state>.png and work/v7/mouth-check.png."""
from pathlib import Path
import cv2, numpy as np

HERE = Path(__file__).parent
SRC = HERE / "src7"
# edit file: (source plate of the edit, plates to paste on, align box, ellipse (cx, cy, ax, ay), feather)
EDITS = {
    "H1c-m-closed": ("S1-H1c", ["S1-H1c"], (150, 320, 300, 386), (200, 412, 44, 32), 4),
    "H1c-m-parted": ("S1-H1c", ["S1-H1c"], (150, 320, 300, 386), (200, 412, 44, 32), 4),
    "H6a-m-closed": ("S1-H6a", ["S1-H6a", "S1-H6b", "S1-H6c"], (212, 462, 285, 500), (242, 510, 19, 13), 2.5),
    "H6a-m-half":   ("S1-H6a", ["S1-H6a", "S1-H6b", "S1-H6c"], (212, 462, 285, 500), (242, 510, 19, 13), 2.5),
}
checks = []
for e, (src, targets, (x0, y0, x1, y1), (cx, cy, ax, ay), fe) in EDITS.items():
    plate = cv2.imread(str(SRC / f"{src}.png"))
    edit = cv2.imread(str(HERE / "mouths-v7" / f"{e}.png"))
    if edit.shape[:2] != plate.shape[:2]:
        edit = cv2.copyMakeBorder(edit, 0, plate.shape[0] - edit.shape[0], 0, plate.shape[1] - edit.shape[1], cv2.BORDER_REPLICATE)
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
    state = e.split("-m-")[1]
    print(e, "cc %.3f" % cc, "shift", w[:, 2].round(2))
    R = int(max(ax, ay) * 2.2)
    cr = lambda im: cv2.resize(im[cy - R:cy + R, cx - R:cx + R], (240, 240), interpolation=cv2.INTER_CUBIC)
    for t in targets:
        tp = cv2.imread(str(SRC / f"{t}.png"))
        out = (al * alpha + tp * (1 - alpha)).round().astype(np.uint8)
        cv2.imwrite(str(SRC / f"{t}-m-{state}.png"), out)
        checks.append(np.hstack([cr(tp), cr(out), cr(al)]))
cv2.imwrite(str(HERE / "work/v7/mouth-check.png"), np.vstack(checks))
