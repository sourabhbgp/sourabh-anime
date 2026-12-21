"""put_grip.py A B C: three 2:3 singles side by side, written to the S5-grip slot (tmp + rename)."""
import sys, os
from PIL import Image
o = Image.new('RGB', (2781, 1564), (250, 248, 247))
for i, (f, x) in enumerate(zip(sys.argv[1:4], (114, 114, 57))): o.paste(Image.open(f+'.png').convert('RGB').crop((x, 0, x+908, 1536)), (14+i*922, 14))
o.save('../../frames/.S5-grip.tmp.png'); os.rename('../../frames/.S5-grip.tmp.png', '../../frames/S5-grip.png')
