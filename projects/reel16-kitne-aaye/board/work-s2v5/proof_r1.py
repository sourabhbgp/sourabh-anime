"""Fix round 1 proof: every new still against its reference; pixels changed OUTSIDE the named fix boxes must be 0."""
import os, numpy as np
from comp import load
CLEAN = (196, 905, 356, 1026)          # the table-edge patch (mask-cleanpatch bbox + feather)
EYE_T, EYE_H = (466, 642, 486, 672), (477, 665, 496, 690)
BELT = (193, 546, 314, 596)
EXIT = (0, 200, 377, 970)              # EXITBOX
BLINK = (421, 642, 598, 744)
PUSH = (94, 752, 527, 1300)
FACEH = (428, 642, 589, 795)           # the hold's eyes paste (BFACE)
rows = []
def chk(name, ref, boxes):
    a, b = load(f'out-r1/{name}.png'), load(ref)
    d = np.abs(a - b).max(axis=2) > 0
    inside = np.zeros_like(d)
    for x0, y0, x1, y1 in boxes:
        inside[y0:y1, x0:x1] = True
    out = int((d & ~inside).sum()); ins = int((d & inside).sum())
    rows.append(f'{name:16s} vs {ref:22s} changed inside boxes {ins:6d}  OUTSIDE {out}')
for n in ['E1-turnhalf', 'E1-back']: chk(n, f'out/{n}.png', [CLEAN, EYE_H])
for n in ['E1-turn', 'E1-badhiya']: chk(n, f'out/{n}.png', [CLEAN, EYE_T])
for n in ['E1-pick', 'E1-bitemid', 'E1-bite', 'E1-master', 'E1-chew', 'E1-papa-talk', 'E2-base', 'E2-papa-talk']: chk(n, f'out/{n}.png', [])
for n in ['E2-armlow', 'E2-armmid1', 'E2-armmid2', 'E2-thumb', 'E2-blink']: chk(n, f'out/{n}.png', [CLEAN])
for n in ['E3-base', 'E3-papa-chin', 'E3-papa-smile']: chk(n, f'out-A/{n}.png', [CLEAN, BELT])
for n in ['E3-exit1', 'E3-exit2']: chk(n, f'out-A/{n}.png', [CLEAN, EXIT])
for n in ['H-thumb-up', 'H-down1', 'H-down2', 'H-down3', 'H-down4', 'H-eyes-plate']: chk(n, f'out-A/{n}.png', [CLEAN])
chk('H-blink', 'out-r1/H-down4.png', [BLINK, CLEAN])
for n in ['H-push1', 'H-push2', 'H-push3']: chk(n, 'out-r1/H-eyes-plate.png', [PUSH, FACEH, CLEAN])
# night grade: mean colour of the room (wall above the table, outside the lamp pool)
def mean(p, box=(560, 120, 860, 560)):
    x0, y0, x1, y1 = box; return load(p)[y0:y1, x0:x1].reshape(-1, 3).mean(0).round(1)
rows.append(f'wall mean RGB  E2 {mean("out-r1/E2-base.png")}  E3 old {mean("out/E3-base.png")}  E3 new {mean("out-r1/E3-base.png")}')
rows.append(f'whole mean     E2 {load("out-r1/E2-base.png").mean().round(1)}  E3 old {load("out/E3-base.png").mean().round(1)}  E3 new {load("out-r1/E3-base.png").mean().round(1)}')
open('PROOF-R1.txt', 'w').write('\n'.join(rows) + '\n'); print('\n'.join(rows))
