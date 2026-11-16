import sys, os
sys.argv = [sys.argv[0]] + sys.argv[1:]
sys.path.insert(0, '..')
from pathlib import Path
import importlib.util
spec = importlib.util.spec_from_file_location('b', str(Path(__file__).resolve().parents[1] / os.environ.get('BUILDER', 'build_slideshow_v1.py')))
argv = sys.argv; sys.argv = [argv[0]]
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
from PIL import Image, ImageDraw
times = [float(x) for x in argv[2].split(',')]
out = argv[1]
cols = int(argv[3]) if len(argv) > 3 else len(times)
w, h = 270, 480
rows = (len(times) + cols - 1) // cols
sheet = Image.new('RGB', (w * cols, h * rows), 'white')
for i, t in enumerate(times):
    im = Image.fromarray(b.frame(t)).resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 70, 16], fill='black'); d.text((3, 3), f'{t:.2f}', fill='white')
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out, quality=88)
