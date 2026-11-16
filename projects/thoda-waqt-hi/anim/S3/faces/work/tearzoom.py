import sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
sys.argv = [sys.argv[0], "--fps", "24"]
import build_slideshow_v2 as B, s3_faces, check_faces as C
from PIL import Image, ImageDraw
ts = [37.75, 37.85, 37.96, 38.08, 38.30, 38.60, 38.90, 39.20, 39.45, 39.60]
tiles = []
for t in ts:
    s = C.shot_of("S3-10", t)
    x, y, w, h = B.box_at(s, t)
    _, ox, oy, bw, bh = B.plate("S3-10")
    X0, Y0 = ox + bw * x / 100, oy + bh * y / 100
    sc = B.W / (bw * w / 100)
    bx = [round((500 - X0) * sc), round((770 - Y0) * sc), round((620 - X0) * sc), round((940 - Y0) * sc)]
    im = Image.fromarray(B.frame(t)).crop(bx)
    im = im.resize((im.size[0] * 2, im.size[1] * 2), Image.LANCZOS)
    ImageDraw.Draw(im).text((4, 4), f"{t:.2f}", fill=(255, 255, 0))
    tiles.append(im)
W_, H_ = tiles[0].size
out = Image.new("RGB", (W_ * 5, H_ * 2))
for i, im in enumerate(tiles):
    out.paste(im, ((i % 5) * W_, (i // 5) * H_))
out.save(HERE / "work" / "tear-zoom.png")
print(out.size)
