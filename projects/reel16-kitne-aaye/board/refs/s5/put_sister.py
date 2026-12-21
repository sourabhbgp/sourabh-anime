"""put_sister.py FULL STAND NEAR HEADS: four 16:9 singles as one 2x2 sheet, written to the S5-sister-night slot (tmp + rename)."""
import sys, os
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); W, H, g = 1672, 941, 14
o = Image.new('RGB', (2*W+3*g, 2*H+3*g), (250, 248, 247))
for i, f in enumerate(sys.argv[1:5]):
    m = Image.open(f'{here}/{f}.png').convert('RGB'); assert m.size == (W, H), (f, m.size)
    o.paste(m, (g+(i % 2)*(W+g), g+(i//2)*(H+g)))
t = f'{here}/../../frames/.S5-sister-night.tmp.png'; o.save(t); os.rename(t, f'{here}/../../frames/S5-sister-night.png'); print(o.size)
