"""Inputs for the Codex in-place edits (in-betweens and the no-smile face): 9:16 crops of the composed old states, at plate px."""
import json, numpy as np
from PIL import Image
import e6port as E
CX = E.HERE + '/cx'
def st(shot, te, extra=()):
    s = [x for x in E._SH if x['n'] == shot][0]; a = E.compose(s, te).copy()
    for n in extra:
        pa = E.patch_arr(n); U = E.SPACE[s['sp']][2]; bx, by = E.BOXES[n]; x0, y0 = int(round(bx * U)), int(round(by * U)); h, w = pa.shape[:2]
        al = pa[..., 3:] / 255; a[y0:y0 + h, x0:x0 + w] = a[y0:y0 + h, x0:x0 + w] * (1 - al) + pa[..., :3] * al
    return a
CROPS = {'med': (760, 1700, 760), 's13': (480, 1250, 760), 'peak': (346, 640, 760), 'pick': (0, 0, 1882)}
def crop(a, c):
    x, y, w = c; h = round(w * 16 / 9); return Image.fromarray(np.clip(a[y:y + h, x:x + w] + .5, 0, 255).astype(np.uint8))
items = {'med-open': ('MED', 9.5, 'med'), 'med-press5': ('MED', 10.2, 'med'), 'med-open6': ('MED', 12.0, 'med'), 'med-press6': ('MED', 12.6, 'med'),
         'med-open8': ('MED', 18.9, 'med'), 'med-fist': ('MED', 19.6, 'med'), 's13-lips': ('S13', 29.2, 's13'), 's13-down': ('S13', 30.2, 's13'),
         'pick': ('S12', 28.0, 'pick')}
for k, (sh, te, c) in items.items():
    crop(st(sh, te), CROPS[c]).save(f'{CX}/in-{k}.png')
crop(st('S14', 44.0, ('k-tear8',)), CROPS['peak']).save(f'{CX}/in-peak.png')
json.dump(CROPS, open(f'{CX}/crops.json', 'w'))
