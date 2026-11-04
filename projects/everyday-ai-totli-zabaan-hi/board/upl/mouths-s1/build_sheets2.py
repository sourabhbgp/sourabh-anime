"""Round 2 sheets: ONE face per row (M2 showed ChatGPT unifies different faces inside a row).
3x3 square sheets (1024, cells 320, 16 px gutters) for 3-mouth listening rows; 4x2 (1536x1024, cells 368x488) for 4-mouth rows."""
import json
from PIL import Image
from faces import FACES, plate, factor
SHEETS = {
 'M3': ('3x3', [('S1-06Ra', m) for m in ('breath','tremble','be')] + [('S1-06Rb', m) for m in ('breath','tremble','be')]
               + [('S1-08a', m) for m in ('breath','tremble','be')]),
 'M4': ('3x3', [('S1-08b', m) for m in ('breath','tremble','be')] + [('S1-13a', m) for m in ('breath','tremble','be')]
               + [('S1-13b', m) for m in ('breath','tremble','be')]),
 'M5': ('4x2', [('S1-09b', m) for m in ('closed','slight','open','round')] + [('S1-06a', m) for m in ('closed','slight','open','round')]),
 'M6': ('4x2', [('S1-03a', m) for m in ('closed','slight','open','round')] + [('S1-09M', m) for m in ('closed','slight','open','round')]),
 'M7': ('4x2', [('S1-11b', m) for m in ('closed','slight','open','round')] + [('S1-05b', m) for m in ('ee','ee2','ee3','ee4')]),
}
LAY = {'3x3': (1024, 1024, 3, 320, 320), '4x2': (1536, 1024, 4, 368, 488)}
G = 16
def region(p, CW, CH):
    x, y, W = FACES[p]; f = factor(p); X, Y, S = x * f, y * f, W * f
    w = 1.2 * S; h = w * CH / CW; cx, cy = X + S / 2, Y + S / 2
    return [round(cx - w / 2), round(cy - h / 2), round(cx + w / 2), round(cy + h / 2)], [round(X), round(Y), round(S)]
meta = json.load(open('sheets.json'))
for name, (lay, cells) in SHEETS.items():
    Wd, Ht, ncol, CW, CH = LAY[lay]; sh = Image.new('RGB', (Wd, Ht), 'white'); m = []
    for i, (p, mouth) in enumerate(cells):
        r, box = region(p, CW, CH)
        im = Image.open(plate(p)).convert('RGB').crop(r).resize((CW, CH), Image.LANCZOS)
        cx, cy = G + (i % ncol) * (CW + G), G + (i // ncol) * (CH + G)
        sh.paste(im, (cx, cy)); m.append({'cell': i + 1, 'panel': p, 'mouth': mouth, 'region': r, 'box': box})
    sh.save(f'sheet-{name}.png'); meta[name] = m
json.dump(meta, open('sheets.json', 'w'), indent=1)
