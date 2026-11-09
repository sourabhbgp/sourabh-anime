"""Blink sheet: S1-08a eye crop (top row), S1-13a eye crop (bottom row), 2 cols x 2 rows, 1024x1024, cells 488x488."""
import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..'))
R = {'S1-08a': (210, 1050, 570, 1410), 'S1-13a': (810, 540, 1170, 900)}
s = Image.new('RGB', (1024, 1024), 'white')
for j, (p, r) in enumerate(R.items()):
    c = Image.open(os.path.join(PRJ, 'build/up', p + '.png')).convert('RGB').crop(r).resize((488, 488), Image.LANCZOS)
    for i in range(2):
        s.paste(c, (16 + i * 504, 16 + j * 504))
s.save(os.path.join(HERE, 'sheet-B1.png'))
m = json.load(open(os.path.join(HERE, 'sheets.json'))); m['B1'] = dict(regions=R, cols=2, cell=[488, 488], gutter=16); json.dump(m, open(os.path.join(HERE, 'sheets.json'), 'w'), indent=1)
