"""r3/t2: guide cells as pose refs in the base framing (cell upscaled to the base window (250, 0, 1190, 941) on grey)."""
from PIL import Image
R = 'prod/cuts/S1-34/r3/'; G = Image.open(R + 'guide-raw.png').convert('RGB'); c, g = 306, 6
for n in (3, 5, 6, 9, 11, 13, 14):
    i = n - 1; x = g + (i % 4) * (c + g); y = g + (i // 4) * (c + g)
    cv = Image.new('RGB', (1670, 941), (205, 200, 196)); cv.paste(G.crop((x, y, x + c, y + c)).resize((940, 941), Image.LANCZOS), (250, 0)); cv.save(R + 'cell-%02d.png' % n)
