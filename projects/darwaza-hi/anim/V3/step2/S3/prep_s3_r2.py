"""Polish r2 (QA 3, 4): S3-A3 door ajar to shut, the box sliding in on the scrape. From drawer2's
edits/S3-A3-door-ajar.png and Codex box removals (r2/ajar-nobox.png, r2/b-nobox.png, registered to r2/*-r.png):
the box sprite (S3-A3b's box and its shadow, alpha from the difference to b-nobox) and its start placement on the
ajar frame (bottom centre and width from the ajar box). Writes r2/box.npz. Run: ../../../H/py prep_s3_r2.py"""
import sys
from pathlib import Path
import numpy as np, cv2
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "H"))
import seglib as L
B = L.frame_img("S3-A3b"); BN = L.img(HERE / "r2/b-nobox-r.png")
A = L.img(HERE / "r2/ajar-r.png"); AN = L.img(HERE / "r2/ajar-nobox-r.png")


def box_mask(full, empty):
    d = np.abs(full - empty).max(2)
    m = (d > 20).astype(np.uint8)
    m[:900] = 0; m[1500:] = 0; m[:, 660:] = 0           # the box area only (left of the door's light)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    i = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = (lab == i).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    x, y, w, h = cv2.boundingRect(m)
    return m, (x, y, w, h)


mb, bb = box_mask(B, BN)
ma, ab = box_mask(A, AN)
print("b box", bb, "ajar box", ab)
alpha = cv2.GaussianBlur(cv2.dilate(mb, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.5)
scale = ab[2] / bb[2]
start = (ab[0] + ab[2] / 2 - (bb[0] + bb[2] / 2), ab[1] + ab[3] - (bb[1] + bb[3]))     # bottom centre shift
np.savez(HERE / "r2/box.npz", rgb=B, alpha=alpha, anchor=np.float32([bb[0] + bb[2] / 2, bb[1] + bb[3]]),
         start=np.float32(start), scale=np.float32(scale))
print("start shift", start, "scale", scale)
