import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
src, out, f0, f1, x0, y0, x1, y1 = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:9])
fps = float(sys.argv[9]) if len(sys.argv) > 9 else 24
cols = int(sys.argv[10]) if len(sys.argv) > 10 else 8
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'select=between(n\\,{f0}\\,{f1-1}),crop={x1-x0}:{y1-y0}:{x0}:{y0}', '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
w, h = x1 - x0, y1 - y0
fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
rows = (len(fr) + cols - 1) // cols
s = Image.new('RGB', (w * cols, h * rows), 'white')
for i, a in enumerate(fr):
    im = Image.fromarray(a); d = ImageDraw.Draw(im); d.rectangle([0, 0, 96, 13], fill='black'); d.text((2, 1), f'{f0+i} {(f0+i)/fps:.3f}', fill='white')
    s.paste(im, ((i % cols) * w, (i // cols) * h))
s.save(out, quality=88)
