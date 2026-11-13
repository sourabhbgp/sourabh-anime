"""S1-26 sheet templates: 3x2 cells of the master crop CROP (master px), 6 px white lines, 1672x941."""
import sys
from PIL import Image
CROP = (1095, 560, 1549, 941); G = 6; W, H = 1672, 941
CW, CH = (W - 4 * G) // 3, (H - 3 * G) // 2          # 549 x 461
def cell_xy(i): return G + (i % 3) * (CW + G), G + (i // 3) * (CH + G)
def template(cell_imgs, out):
    t = Image.new('RGB', (W, H), 'white')
    for i, im in enumerate(cell_imgs): t.paste(im.resize((CW, CH), Image.LANCZOS), cell_xy(i))
    t.save(out)
def cut(sheet, out_fmt):
    s = Image.open(sheet).convert('RGB').resize((W, H), Image.LANCZOS)
    for i in range(6):
        x, y = cell_xy(i); s.crop((x, y, x + CW, y + CH)).save(out_fmt % (i + 1))
if __name__ == '__main__':
    crop = Image.open('prod/masters/P2-M.png').convert('RGB').crop(CROP)
    crop.save('prod/cuts/S1-26/crop-master.png')
    template([crop] * 6, 'prod/cuts/S1-26/sheet1-template.png')
