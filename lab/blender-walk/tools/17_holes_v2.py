"""side_v2 joint-gap check: every enclosed transparent hole > 40 px in each rendered hero frame, with its bbox in
SOURCE px (window x - (750 - cam offset) is not needed: we print window px and source y = window y - 110).
Negative space between the legs (below the shorts hem, src y > 1060) is reported separately from holes higher up
(the body above the hem must have none).
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/17_holes_v2.py side_v2"""
import sys, glob
import numpy as np, cv2
VER = sys.argv[1] if len(sys.argv) > 1 else "side_v2"
legs, body = 0, []
for p in sorted(glob.glob(f"render/{VER}/hero/h_*.png")):
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED)[..., 3]
    inv = (a <= 128).astype(np.uint8)
    k, lab, st, cen = cv2.connectedComponentsWithStats(inv, connectivity=4)
    bg = lab[0, 0]
    for i in range(1, k):
        if i == bg or st[i][4] <= 40:
            continue
        x, y, w, h, n = st[i]
        top_src = y - 110
        if top_src > 1030:
            legs += 1
        else:
            body.append((p[-8:-4], int(n), (int(x), int(top_src), int(w), int(h))))
print("holes between the legs (below the hem):", legs)
print("holes above the hem (look at each; side_v2: only the hand-to-shorts gap at f13, 626 px):", len(body), body[:12])
