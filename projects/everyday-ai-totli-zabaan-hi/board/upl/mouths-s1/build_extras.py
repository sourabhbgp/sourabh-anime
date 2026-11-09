"""Extras for Scene 1 (in-place edit sheets from our own plates, one shot per row).
E1 finger release 10c -> 10d -> 10e, E2 press 10a -> 10b -> 10c (4x2 of the same hand crop, 1536x1024, cells 368x488);
E3 pats 04c / 12b (2x2 portrait 1024x1536, cells 488x744); E4 blinks (2 cols x 4 rows portrait, cells 488x364, eye crops)."""
import json
from PIL import Image
from faces import plate, factor
G = 16
def eye_region(cx, cy, w, aspect=488 / 364):
    return (cx - w / 2, cy - w / aspect / 2, cx + w / 2, cy + w / aspect / 2)
HAND = (0, 30, 428, 598)            # 428 x 568 = 368:488
PAT = (0, 100, 428, 752)            # 428 x 652 ~ 488:744
EX = {
 'E1': ((1536, 1024, 4, 368, 488), [('S1-10c', HAND, 'key start'), ('S1-10c', HAND, 'inb'), ('S1-10c', HAND, 'inb'), ('S1-10d', HAND, 'key mid'),
        ('S1-10d', HAND, 'inb'), ('S1-10d', HAND, 'inb'), ('S1-10e', HAND, 'inb'), ('S1-10e', HAND, 'key end')]),
 'E2': ((1536, 1024, 4, 368, 488), [('S1-10a', HAND, 'key start'), ('S1-10a', HAND, 'inb'), ('S1-10a', HAND, 'inb'), ('S1-10b', HAND, 'inb'),
        ('S1-10b', HAND, 'inb'), ('S1-10b', HAND, 'key mid'), ('S1-10c', HAND, 'inb'), ('S1-10c', HAND, 'key end')]),
 'E3': ((1024, 1536, 2, 488, 744), [('S1-04c', PAT, 'up'), ('S1-04c', PAT, 'down'), ('S1-12b', PAT, 'up'), ('S1-12b', PAT, 'down')]),
 'E4': ((1024, 1536, 2, 488, 364), [('S1-06Ra', eye_region(120, 316, 120), 'half'), ('S1-06Ra', eye_region(120, 316, 120), 'closed'),
        ('S1-08a', eye_region(113, 409, 120), 'half'), ('S1-08a', eye_region(113, 409, 120), 'closed'),
        ('S1-13b', eye_region(338, 272, 150), 'half'), ('S1-13b', eye_region(338, 272, 150), 'closed'),
        ('S1-05b', eye_region(95, 364, 120), 'half'), ('S1-05b', eye_region(95, 364, 120), 'closed')]),
}
meta = {}
for name, ((Wd, Ht, ncol, CW, CH), cells) in EX.items():
    sh = Image.new('RGB', (Wd, Ht), 'white'); m = []
    for i, (p, r, what) in enumerate(cells):
        f = factor(p); R = [round(v * f) for v in r]
        sh.paste(Image.open(plate(p)).convert('RGB').crop(R).resize((CW, CH), Image.LANCZOS), (G + (i % ncol) * (CW + G), G + (i // ncol) * (CH + G)))
        m.append({'cell': i + 1, 'panel': p, 'what': what, 'region_plate_px': R})
    sh.save(f'sheet-{name}.png'); meta[name] = m
json.dump(meta, open('extras.json', 'w'), indent=1)
