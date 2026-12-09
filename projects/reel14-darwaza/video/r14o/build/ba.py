"""before-after sheets: per changed range (r14n frames) r14n (top) vs r14o (bottom), every step-th frame; then
full-size crops of every changed face, mouth, hand and prop (r14o). usage: ba.py <outdir>"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
W = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14o/work")
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
def old(f):
    for d in ("n9", "N10"):
        p = W / d / f"n{f:04d}.png"
        if p.exists(): return Image.open(p).convert("RGB")
def new(f):
    p = W / "RN" / f"f{f:04d}.png"
    return Image.open(p).convert("RGB") if p.exists() else old(f)
RANGES = [("1-his-close", 3292, 3316, 2), ("2a-finger-mouths", 3360, 3508, 4), ("2b-aap-kaun", 2959, 3034, 3),
          ("2c-chair", 2819, 2843, 2), ("3-last-picture-heave", 3869, 4019, 6), ("4-watch-insert", 3508, 3529, 1),
          ("5-phone-drop", 2650, 2684, 1), ("6-her-close-shoes", 2358, 2581, 12)]
TW = 120; TH = TW * 16 // 9
for name, a, b, st in RANGES:
    fr = list(range(a, b, st)); cols = min(len(fr), 25); rows = (len(fr) + cols - 1) // cols
    im = Image.new("RGB", (cols * TW, rows * (2 * TH + 30) + 20), "white"); d = ImageDraw.Draw(im)
    d.text((4, 4), f"{name}  r14n [{a},{b})  top r14n, bottom r14o, every {st} frame(s)", fill="black")
    for i, f in enumerate(fr):
        x, y = (i % cols) * TW, 20 + (i // cols) * (2 * TH + 30)
        im.paste(old(f).resize((TW, TH)), (x, y)); im.paste(new(f).resize((TW, TH)), (x, y + TH + 2))
        d.text((x + 2, y + 2 * TH + 6), str(f), fill="black")
    im.save(OUT / f"ba-{name}.jpg", quality=88)
CROPS = [(3300, None), (3311, None), (3402, (380, 640, 780, 960)), (3404, (380, 640, 780, 960)), (3016, (380, 700, 700, 1000)),
         (2990, (380, 700, 700, 1000)), (3880, (300, 1100, 1000, 1700)), (3882, (300, 1100, 1000, 1700)),
         (3508, (330, 1050, 1080, 1800)), (3517, (330, 1150, 1080, 1900)), (3525, (330, 1250, 1080, 1920)),
         (2655, (250, 900, 1080, 1920)), (2656, (250, 900, 1080, 1920)), (2657, (250, 900, 1080, 1920)),
         (2658, (250, 900, 1080, 1920)), (2670, (250, 900, 1080, 1920)), (2400, (0, 700, 400, 1000))]
for f, box in CROPS:
    o, n = old(f), new(f)
    if box: o, n = o.crop(box), n.crop(box)
    w, h = n.size; s = Image.new("RGB", (2 * w + 10, h + 20), "white"); d = ImageDraw.Draw(s)
    s.paste(o, (0, 20)); s.paste(n, (w + 10, 20)); d.text((4, 4), f"r14n {f} (left r14n, right r14o) full size", fill="black")
    s.save(OUT / f"crop-{f}.jpg", quality=90)
print("ok", OUT)
