"""Round 2 (FIXES-S2V5-V1 A3): video-only fix of Papa's exit drawings E3-exit1-r1 / exit2-r1 (still files untouched).
The almirah's bottom rail and dark plinth (2x rows about 1574 to 1642) are drawn OVER his trouser legs. Here each leg is
rebuilt through those rows: its edges are measured as dark runs (max channel < 80) on the clean rows just above (ya) and
below (yb), and every row between is filled along the leg (same fraction across the leg above and below, cross-faded),
so the legs pass in front of the almirah. Only pixels inside the rebuilt legs change.
Run from the reel folder with .venv-parler. Writes video/s2v5/work/clean-r2/E3-exit{1,2}.png and leg-dbg.jpg."""
import os, numpy as np, cv2
OUT = 'video/s2v5/work/clean-r2'
# per still: (ya, yb, [(La, Ra, Lb, Rb) per leg]) in 2x pixels, from the dark-run table of rows 1569 and 1649
LEGS = {1: (1569, 1649, [(173, 266, 153, 233), (311, 428, 362, 463)]),
        2: (1569, 1649, [(138, 254, 191, 300)])}
dbg = []
for k, (ya, yb, legs) in LEGS.items():
    p = f'{OUT}/E3-exit{k}.png'; assert not os.path.exists(p), 'never overwrite: ' + p
    A = cv2.imread(f'board/frames/S2-E3-exit{k}-r1.png').astype(np.float32); R = A.copy(); M = np.zeros(A.shape[:2], np.float32)
    for (La, Ra, Lb, Rb) in legs:
        for y in range(ya + 1, yb):
            t = (y - ya) / (yb - ya); w = t * t * (3 - 2 * t)
            xL = (1 - t) * La + t * Lb; xR = (1 - t) * Ra + t * Rb
            for x in range(int(np.floor(xL)), int(np.ceil(xR)) + 1):
                u = min(max((x - xL) / (xR - xL), 0), 1)
                xa = La + u * (Ra - La); xb = Lb + u * (Rb - Lb)
                pa = A[ya, int(xa)] * (1 - xa % 1) + A[ya, int(xa) + 1] * (xa % 1)
                pb = A[yb, int(xb)] * (1 - xb % 1) + A[yb, int(xb) + 1] * (xb % 1)
                cov = min(x - xL + 1, xR - x + 1, 1.0)            # 1 px soft edge
                if cov <= 0: continue
                R[y, x] = R[y, x] * (1 - cov) + ((1 - w) * pa + w * pb) * cov; M[y, x] = max(M[y, x], cov)
    ch = np.abs(R - A).max(2) > 0.5
    print(k, 'changed px', int(ch.sum()), 'changed outside the legs', int((ch & (M == 0)).sum()))
    cv2.imwrite(p, np.clip(R, 0, 255).round().astype(np.uint8))
    x0 = max(min(l[0] for l in legs) - 60, 0); x1 = max(l[3] for l in legs) + 60
    dbg.append(np.hstack([cv2.resize(A[1480:1720, x0:x1].astype(np.uint8), None, fx=2, fy=2), cv2.resize(np.clip(R, 0, 255)[1480:1720, x0:x1].astype(np.uint8), None, fx=2, fy=2)]))
cv2.imwrite(f'{OUT}/leg-dbg.jpg', np.vstack([np.hstack([d, np.zeros((d.shape[0], max(x.shape[1] for x in dbg) - d.shape[1], 3), np.uint8)]) for d in dbg]))
