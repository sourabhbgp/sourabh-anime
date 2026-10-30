import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
src, outdir = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert('RGB')).astype(float)
h, w, _ = im.shape
rowbg = np.concatenate([im[:, :15], im[:, -15:]], 1).mean(1)
d = np.sqrt(((im - rowbg[:, None, :]) ** 2).sum(2))
print('edge bg top/bottom', rowbg[0].round(), rowbg[-1].round(), 'd pct', np.percentile(d, [20, 40, 60]).round(1))
cand = Image.fromarray(((d < 45) * 255).astype(np.uint8)).copy()
for seed in [(0, 0), (w - 1, 0), (0, h // 2), (w - 1, h // 2), (w // 2, 0)]:
    if cand.getpixel(seed) == 255:
        ImageDraw.floodfill(cand, seed, 128)
conn = (np.array(cand) == 128)
# grow region by a few px to catch the antialiased band, alpha from distance
from PIL import ImageFilter
grown = np.asarray(Image.fromarray((conn * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))) > 0
a = np.clip(1 - d / 280, 0, 1) * grown
a[conn] = 1
# un-mix the old orange from edge pixels so no fringe remains
fg = (im - a[:, :, None] * rowbg[:, None, :]) / np.maximum(1 - a, 0.05)[:, :, None]
im = np.where(((a > 0) & (a < 1))[:, :, None], np.clip(fg, 0, 255), im)
np.save(outdir + '/alpha.npy', a)
Image.fromarray((a * 255).astype(np.uint8)).save(outdir + '/alpha.png')
colors = {
 'dusk-violet': ((0x9B,0x86,0xD6),(0xF2,0xA0,0xB8)), 'night-purple': ((0x2E,0x24,0x5E),(0x6A,0x4C,0xA8)),
 'lavender': ((0xC4,0xB5,0xEC),(0xA9,0x96,0xDD)), 'sunset': ((0x7B,0x6C,0xC9),(0xF6,0x9A,0x6E)),
 'sky': ((0x9B,0xD6,0xF0),(0x6F,0xB6,0xDE)), 'teal': ((0x4F,0xB3,0xB3),(0x2A,0x80,0x86)),
 'mint': ((0xB8,0xE6,0xC9),(0x8E,0xCF,0xAA)), 'pink': ((0xF7,0xC6,0xD6),(0xEC,0x9D,0xB8)),
 'deep-teal': ((0x1F,0x4E,0x5F),(0x2F,0x7A,0x84)), 'peach-violet': ((0xB9,0xA7,0xE0),(0xFF,0xC9,0xA8)),
}
tiles = []
for n, c in colors.items():
    top = np.array(c[0], float); bot = np.array(c[1], float)
    t = np.linspace(0, 1, h)[:, None, None]
    bg = np.clip(top * (1 - t) + bot * t, 0, 255) * np.ones((1, w, 1))
    out = bg * a[:, :, None] + im * (1 - a[:, :, None])
    o = Image.fromarray(out.astype(np.uint8)); o.save(f'{outdir}/pfp-{n}.png'); tiles.append((n, o))
f = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 28)
T = 340; cols = 5; sheet = Image.new('RGB', (cols * (T + 20) + 20, 2 * (T + 150) + 20), 'white'); dr = ImageDraw.Draw(sheet)
for i, (n, o) in enumerate(tiles):
    x = 20 + (i % cols) * (T + 20); y = 20 + (i // cols) * (T + 150)
    c = o.resize((T, T), Image.LANCZOS); m = Image.new('L', (T, T), 0); ImageDraw.Draw(m).ellipse((0, 0, T, T), fill=255)
    sheet.paste(c, (x, y), m)
    # small on light and dark
    for k, bgc in enumerate(['white', '#0f0f0f']):
        bx = x + k * (T // 2); dr.rectangle((bx, y + T + 8, bx + T // 2 - 4, y + T + 100), fill=bgc, outline='#ccc')
        s = o.resize((72, 72), Image.LANCZOS); ms = Image.new('L', (72, 72), 0); ImageDraw.Draw(ms).ellipse((0, 0, 72, 72), fill=255)
        sheet.paste(s, (bx + 10, y + T + 18), ms)
        s2 = o.resize((36, 36), Image.LANCZOS); ms2 = Image.new('L', (36, 36), 0); ImageDraw.Draw(ms2).ellipse((0, 0, 36, 36), fill=255)
        sheet.paste(s2, (bx + 100, y + T + 36), ms2)
    dr.text((x, y + T + 108), f'{i+1}. {n}', fill='black', font=f)
sheet.save(outdir + '/colors.png')
