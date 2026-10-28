"""side_v4 step 10 (plan parts4) (from 10_pixel_lock.py; plan parts2, camera = plan cam, flat runs read from the plan): foot lock measured on the DELIVERED composite frames. For a flat-stance run, the patch around the
planted sandal (plus the floor beside it) in the last frame must equal the first frame's patch moved left by
the room scroll. Also tracks the sandal's back edge x against the room.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/30_pixel_lock_v4.py side_v4"""
import sys, json
import numpy as np, cv2
VER = sys.argv[1] if len(sys.argv) > 1 else "side_v4"
P = json.load(open("parts4/plan.json"))
FR = {fr["f"]: fr for fr in P["frames"]}
SH, X_C, Y_F, HIP0 = 0.38, 860, 950, 468.0
RUNS = []
for s in ("near", "far"):
    fl = [fr["f"] for fr in P["frames"] if fr[s]["phase"] == "flat"]
    runs, cur = [], [fl[0]]
    for f in fl[1:]:
        if f == cur[-1] + 1:
            cur.append(f)
        else:
            runs.append(cur); cur = [f]
    runs.append(cur)
    RUNS += [(s, r[0], r[-1]) for r in runs[:2] if len(r) >= 3]
for s, f0, f1 in RUNS:
    fr0, fr1 = FR[f0], FR[f1]
    camx = lambda fr: fr["cam"]
    hx = X_C + SH * (fr0[s]["heel"][0] - camx(fr0))
    floor_y = Y_F if s == "near" else Y_F - 28 * SH
    x0, x1, y0, y1 = int(hx - 30), int(hx + 120), int(floor_y - 40), int(floor_y + 12)
    shift = SH * (camx(fr1) - camx(fr0))
    a = cv2.imread(f"render/{VER}/comp/c_{f0:04d}.png").astype(np.float32)
    b = cv2.imread(f"render/{VER}/comp/c_{f1:04d}.png").astype(np.float32)
    M = np.float32([[1, 0, shift], [0, 1, 0]])  # bring frame f1 back by the scroll
    bb = cv2.warpAffine(b, M, (b.shape[1], b.shape[0]), flags=cv2.INTER_LINEAR)
    d = np.abs(a[y0:y1, x0:x1] - bb[y0:y1, x0:x1]).mean()
    # sole back edge: first column from the left with white sole pixels in the sole rows
    def edge(img):
        band = img[int(floor_y - 8):int(floor_y + 2), x0:x1]
        white = (band.min(-1) > 215).any(0)
        return x0 + int(np.argmax(white)) if white.any() else None
    e0, e1 = edge(a), edge(bb)
    print(f"{s} frames {f0}->{f1}: scroll {shift:.2f} px, patch mean abs diff {d:.2f}/255, sole back edge {e0} -> {e1}")
