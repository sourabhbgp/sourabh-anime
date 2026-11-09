"""S1-09h head turn sheet: the S1-09d head and neck crop 8 times (4x2, 1536x1024, cells 368x488)."""
import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..'))
R = (570, 270, 1050, 906)                 # x3 plate px, 480 x 636 = 368:488
c = Image.open(os.path.join(PRJ, 'build/up/S1-09d.png')).convert('RGB').crop(R).resize((368, 488), Image.LANCZOS)
s = Image.new('RGB', (1536, 1024), 'white')
for i in range(8):
    s.paste(c, (16 + (i % 4) * 384, 16 + (i // 4) * 504))
s.save(os.path.join(HERE, 'sheet-H1.png'))
m = json.load(open(os.path.join(HERE, 'sheets.json'))); m['H1'] = dict(src='build/up/S1-09d.png', region=R, cols=4, cell=[368, 488], gutter=16)
json.dump(m, open(os.path.join(HERE, 'sheets.json'), 'w'), indent=1)
