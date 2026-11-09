# Make a strip of rendered frames: python3 strip.py <frames_dir> <out.png> [height]
import sys, pathlib
from PIL import Image
d = pathlib.Path(sys.argv[1]); fs = sorted(d.glob("f_*.png")); H = int(sys.argv[3]) if len(sys.argv) > 3 else 640
ims = [Image.open(f).convert("RGB") for f in fs]; ims = [im.resize((round(im.width * H / im.height), H)) for im in ims]
c = Image.new("RGB", (sum(i.width for i in ims), H)); x = 0
for im in ims: c.paste(im, (x, 0)); x += im.width
c.save(sys.argv[2]); print(sys.argv[2], c.size)
