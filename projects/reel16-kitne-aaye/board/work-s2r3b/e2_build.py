"""E2 stills: base = E2-master-b. Each still = base with only the named part from its registered Codex edit
(diff-limited, solid, feathered). Papa's head and body, the room and the boy's head are the base's pixels in every
still. Outputs out/E2b-*.png (1x, no rain) and layers/E2-*.png. Prints the max change outside each matte (must be 0)."""
import os
from lib import *
B = load('E2-master-b.png'); H, W = B.shape[:2]
P_MOUTH = [0.16, 0.235, 0.285, 0.305]
P_FACE = [0.12, 0.17, 0.30, 0.31]
ARM = [0.38, 0.30, 0.62, 0.62]
BOYFACE = [0.585, 0.405, 0.72, 0.447]   # his eyes and brows only (the fist may pass in front of his chin)
EYES = [0.585, 0.405, 0.745, 0.465]
cache = {}
def get(name, boxes):
    if name not in cache:
        cache[name] = align(B, load(name + '.png'), boxes)[0]
    return cache[name]
def part(base, name, box, thr=30, close=15, grow=3, exclude=None, raw=False):
    E = get(name, [box])
    m = diffmask(base, E, box, thr)
    if exclude:
        x0, y0, x1, y1 = px(B, exclude); m[y0:y1, x0:x1] = 0
    m = (cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), np.ones((7, 7), np.uint8)) if raw
         else solid(m, close=close, grow=grow))
    if exclude:
        x0, y0, x1, y1 = px(B, exclude); m[y0:y1, x0:x1] = 0
    x0, y0, x1, y1 = px(B, box); keep = np.zeros_like(m); keep[y0:y1, x0:x1] = 1; m = m * keep
    mf = feather(m, 2)
    out = paste(base, E, mf)
    print(f'  {name}: matte px {int(m.sum())}, outside max diff {outside_diff(out, base, mf):.1f}')
    return out, mf
os.makedirs('out', exist_ok=True); os.makedirs('masks', exist_ok=True)
S = {}
S['E2b-base'] = B
S['E2b-papa-talk'], _ = part(B, 'E2-papa-talk', P_MOUTH, thr=26, close=9, grow=3)
for a in ['armA', 'armB', 'armC', 'thumb']:
    if os.path.exists(f'E2-{a}.png'):
        S[f'E2b-{a}'], m = part(B, f'E2-{a}', ARM, thr=30, close=21, grow=4, exclude=BOYFACE)
        cv2.imwrite(f'masks/E2-{a}.png', (m * 255).astype(np.uint8))
if 'E2b-thumb' in S:
    sm, _ = part(S['E2b-thumb'], 'E2-papa-smile', P_FACE, thr=26, close=11, grow=3)
    S['E2b-thumb-smile'] = sm
    S['E2b-blink'], _ = part(sm, 'E2-blink', EYES, thr=26, close=7, grow=2, raw=True)
for k, v in S.items():
    save(v, f'out/{k}.png')
# layers: room without people (registered), people and props as RGBA cut from the base
C = get('E2-clean', [[0, 0, 1, 1]]) if False else align(B, load('E2-clean.png'), [[0.0, 0.1, 0.62, 0.85]])[0]
save(C, 'layers/E2-room.png')
d = (np.abs(B - C).max(axis=2) > 32).astype(np.uint8)
def lay(name, box, close=21):
    x0, y0, x1, y1 = px(B, box); m = np.zeros_like(d); m[y0:y1, x0:x1] = d[y0:y1, x0:x1]
    m = solid(m, close=close, grow=2); m2 = np.zeros_like(m); m2[y0:y1, x0:x1] = m[y0:y1, x0:x1]
    rgba(B, feather(m2, 1), f'layers/E2-{name}.png'); print('  layer', name, int(m2.sum()))
    return m2
lay('papa', [0.0, 0.10, 0.285, 0.80])
lay('umbrella', [0.255, 0.49, 0.36, 0.78], close=7)
lay('boy', [0.40, 0.30, 0.90, 0.62])
lay('plate', [0.36, 0.585, 0.58, 0.71], close=11)
