"""Build the 4x2 upload sheets (1536x1024, cells 368x488, 16 px white gutters) from the plate crops."""
import json, os
from PIL import Image
from faces import FACES, plate, factor, PROJ
CW, CH, G = 368, 488, 16
SHEETS = {
 'M1': [('S1-05a','closed'),('S1-05a','slight'),('S1-05a','open'),('S1-05a','round'),
        ('S1-05b','closed'),('S1-05b','slight'),('S1-05b','open'),('S1-05b','round')],
 'M2': [('S1-05c','closed'),('S1-05c','slight'),('S1-05c','open'),('S1-05c','round'),
        ('S1-05a','ee'),('S1-05b','ee'),('S1-05c','ee'),('S1-06Ra','breath')],
 'M3': [('S1-06Ra','tremble'),('S1-06Rb','breath'),('S1-06Rb','tremble'),('S1-08a','breath'),
        ('S1-08a','tremble'),('S1-08b','breath'),('S1-08b','tremble'),('S1-13a','breath')],
 'M4': [('S1-13a','tremble'),('S1-13b','breath'),('S1-13b','tremble'),('S1-06Rb','be'),
        ('S1-09b','closed'),('S1-09b','slight'),('S1-09b','open'),('S1-09b','round')],
 'M5': [('S1-06a','closed'),('S1-06a','slight'),('S1-06a','open'),('S1-06a','round'),
        ('S1-03a','closed'),('S1-03a','slight'),('S1-03a','open'),('S1-03a','round')],
 'M6': [('S1-09M','closed'),('S1-09M','slight'),('S1-09M','open'),('S1-09M','round'),
        ('S1-11b','closed'),('S1-11b','slight'),('S1-11b','open'),('S1-11b','round')],
}
def region(p):
    x, y, W = FACES[p]; f = factor(p); X, Y, S = x * f, y * f, W * f
    w = 1.2 * S; h = w * CH / CW; cx, cy = X + S / 2, Y + S / 2
    return [round(cx - w / 2), round(cy - h / 2), round(cx + w / 2), round(cy + h / 2)], [round(X), round(Y), round(S)]
if __name__ == '__main__':
    meta = {}
    for name, cells in SHEETS.items():
        sh = Image.new('RGB', (1536, 1024), 'white'); m = []
        for i, (p, mouth) in enumerate(cells):
            r, box = region(p)
            im = Image.open(plate(p)).convert('RGB').crop(r).resize((CW, CH), Image.LANCZOS)
            cx, cy = G + (i % 4) * (CW + G), G + (i // 4) * (CH + G)
            sh.paste(im, (cx, cy))
            m.append({'cell': i + 1, 'panel': p, 'mouth': mouth, 'region': r, 'box': box, 'cell_xy': [cx, cy]})
        sh.save(f'sheet-{name}.png'); meta[name] = m
    json.dump(meta, open('sheets.json', 'w'), indent=1)
