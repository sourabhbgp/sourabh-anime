"""side_v6 (plan parts6) side_v5 foot lock on the RENDERED hero frames (the v5 grade and shadows make the old composite patch test
unreliable). Frames where the other, swinging sole passes over the measuring window are skipped. For each flat run, the planted sole's back edge (first sole column in the sole rows of the hero
render) is converted to world x with the frame's camera x; drift = max - min, in source px and screen px.
The composite places the room at exactly SH x camera travel, so world-locked = floor-locked on screen.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/50_pixel_lock_v6.py side_v6"""
import sys, json
import numpy as np, cv2
VER = sys.argv[1] if len(sys.argv) > 1 else "side_v6"
P = json.load(open("parts6/plan.json")); FR = {fr["f"]: fr for fr in P["frames"]}
SH, WIN_W, WIN_TOP = 0.448, 1500, 110
for s, floor_src in (("near", 1484), ("far", 1456)):
    fl = [f for f in sorted(FR) if FR[f][s]["phase"] == "flat"]
    runs, cur = [], [fl[0]]
    for f in fl[1:]:
        (cur.append(f) if f == cur[-1] + 1 else (runs.append(cur), cur := [f]))
    runs.append(cur)
    for run in runs[:3]:
        xs = []
        for f in run:
            fr = FR[f]
            o = "far" if s == "near" else "near"
            if fr[o]["phase"] == "swing" and abs(fr[o]["heel"][0] - fr[s]["heel"][0]) < 260:
                continue                                   # the other (swing) sole passes over this window
            h = cv2.imread(f"render/{VER}/hero/h_{f:04d}.png", cv2.IMREAD_UNCHANGED)
            hx = int(WIN_W / 2 + fr[s]["heel"][0] - fr["cam"])
            y = floor_src + WIN_TOP - 20                   # a row through the sole slab near the heel
            row = h[y, hx - 40:hx + 60]
            a = row[:, 3].astype(float) / 255
            i0 = int(np.argmax(a > 0.5))
            sub = i0 - (a[i0] - 0.5) / max(a[i0] - a[i0 - 1], 1e-3) if i0 > 0 else i0   # sub-pixel alpha edge
            xs.append(hx - 40 + sub - WIN_W / 2 + fr["cam"] if (a > 0.5).any() else None)
        ok = [x for x in xs if x is not None]
        print(f"{s} flat frames {run[0]}-{run[-1]}: sole back edge world x {['%.1f' % x for x in ok]}, drift {max(ok) - min(ok):.2f} src px = {SH * (max(ok) - min(ok)):.2f} screen px")
