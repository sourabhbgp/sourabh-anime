# Look check for the anime-walk shot: our frame next to the look target, as full-size crops (face, tee and hands, legs and shadow).
#   python3 tools/look-crops.py <prefix> [frame=60] [ref=07-coloured-line-tinted-shadow.png]
# Reads shots/anime-walk/work/<prefix>-f<frame>.png (from tools/shot-snap.mjs), writes <prefix>-vs07-<name>.png beside it.
# Boxes are for frame 60 (the stride nearest the target's pose) and are scaled by figure height, ours 590 px, the target's 480 px.
import sys
from PIL import Image
prefix = sys.argv[1]; frame = int(sys.argv[2]) if len(sys.argv) > 2 else 60
ref = sys.argv[3] if len(sys.argv) > 3 else '07-coloured-line-tinted-shadow.png'
W = 'shots/anime-walk/work/'
ours = Image.open(f'{W}{prefix}-f{frame:03d}.png').convert('RGB'); tgt = Image.open('public/looks/' + ref).convert('RGB')
BOX = {  # name: (ours x0, y0, x1, y1), (target x0, y0, x1, y1)
  'face': ((880, 270, 1050, 440), (790, 258, 928, 396)),
  'tee': ((850, 390, 1060, 660), (770, 372, 941, 592)),
  'hands': ((905, 560, 1045, 700), (765, 480, 879, 594)),
  'legs': ((840, 620, 1310, 1010), (760, 560, 1142, 877)),
  'figure': ((800, 250, 1320, 1010), (730, 240, 1153, 858)),
}
for name, (a, b) in BOX.items():
  A = ours.crop(a); B = tgt.crop(b)
  h = 900; A = A.resize((round(A.width * h / A.height), h), Image.LANCZOS); B = B.resize((round(B.width * h / B.height), h), Image.LANCZOS)
  out = Image.new('RGB', (A.width + B.width + 12, h), (20, 21, 26)); out.paste(A, (0, 0)); out.paste(B, (A.width + 12, 0))
  out.save(f'{W}{prefix}-vs07-{name}.png'); print('wrote', f'{W}{prefix}-vs07-{name}.png', '(left ours, right target)')
