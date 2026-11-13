"""plates + Codex templates for S1-27, S1-28, S1-32 (one builder, run once)."""
import sys; sys.path.insert(0, 'prod/lib'); import s1lib as L
from PIL import Image, ImageDraw
M = {'S1-27': 'ROOSTER', 'S1-28': 'PUMP', 'S1-32': 'HAND-M'}
for c, m in M.items(): L.up2('prod/masters/%s.png' % m, 'prod/cuts/%s/assets/plate.png' % c)
def crop_up(master, box, size, out):
    Image.open(master).convert('RGB').crop(box).resize(size, Image.LANCZOS).save(out)
# S1-27 rooster key: master crop (735,190,1185,490), 3:2
crop_up('prod/masters/ROOSTER.png', (735, 190, 1185, 490), (1536, 1024), 'prod/cuts/S1-27/crop-key.png')
# S1-28 woman key: master crop (970,300,1630,740), 3:2
crop_up('prod/masters/PUMP.png', (970, 300, 1630, 740), (1536, 1024), 'prod/cuts/S1-28/crop-key.png')
# S1-32 drop sheet: 2x2 of master crop (720,560,920,760)
c = Image.open('prod/masters/HAND-M.png').convert('RGB').crop((720, 560, 920, 760)).resize((625, 625), Image.LANCZOS)
T = Image.new('RGB', (1254, 1254), 'white')
for i in range(4): T.paste(c, ((i % 2) * 629, (i // 2) * 629))
T.save('prod/cuts/S1-32/drop-template.png')
print('ok')
