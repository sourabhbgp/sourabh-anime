"""Step 9: joint-gap check on the rendered hero frames: transparent holes enclosed by his silhouette.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/09_holes.py side_v1
Prints the largest hole per frame (px at render scale 1:1 source px) and where it is."""
import sys, glob
import numpy as np, cv2
VER = sys.argv[1] if len(sys.argv) > 1 else "side_v1"
worst = []
for p in sorted(glob.glob(f"render/{VER}/hero/h_*.png")):
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED)[..., 3]
    solid = (a > 128).astype(np.uint8)
    inv = 1 - solid
    k, lab, st, cen = cv2.connectedComponentsWithStats(inv, connectivity=4)
    bg = lab[0, 0]
    holes = [(st[i][4], tuple(int(c) for c in cen[i])) for i in range(1, k) if i != bg]
    big = max(holes) if holes else (0, None)
    worst.append((big[0], p[-8:-4], big[1]))
worst.sort(reverse=True)
print("largest enclosed holes (px, frame, centre in window px):", worst[:6])
print("frames with a hole > 40 px:", sum(1 for w in worst if w[0] > 40), "of", len(worst))
