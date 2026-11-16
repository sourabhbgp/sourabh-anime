import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
src, out, f0, f1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
fps = float(sys.argv[5]) if len(sys.argv) > 5 else 24
w, h = 216, 384
n = f1 - f0
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'select=between(n\\,{f0}\\,{f1-1}),scale={w}:{h}', '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
cols = min(len(fr), 8); rows = (len(fr) + cols - 1) // cols
sheet = Image.new('RGB', (w * cols, h * rows), 'white')
for i, a in enumerate(fr):
    im = Image.fromarray(a); d = ImageDraw.Draw(im); d.rectangle([0, 0, 92, 14], fill='black'); d.text((2, 2), f'{f0+i} {(f0+i)/fps:.3f}', fill='white')
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out, quality=85)
