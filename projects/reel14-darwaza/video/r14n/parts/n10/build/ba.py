"""before-after.png: per changed range, r14m (top) and n10 (bottom) every 4th frame; then full-size crops.
usage: ba.py <r14m frames dir> <n10 frames dir> <out.png>"""
import sys
from PIL import Image, ImageDraw
M, X, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
RANGES = [(3000, 3039, "chair rise"), (3462, 3572, "two-shot cut-ins"), (3720, 3756, "hand off the bell"),
          (3840, 3858, "rise out of the bow"), (3900, 3982, "pallu wipe"), (4081, 4231, "last picture")]
CROPS = [(3470, (250, 250, 850, 1050)), (3475, (250, 250, 850, 1050)), (3486, (250, 250, 850, 1050)),
         (3500, (250, 250, 850, 1050)), (3503, (250, 250, 850, 1050)), (3505, (200, 300, 1000, 1100)),
         (3508, (200, 300, 1000, 1100)), (3515, (200, 300, 1000, 1100)), (3540, (0, 600, 800, 1400)),
         (3000, (0, 0, 800, 800)), (3005, (0, 0, 800, 800)), (3015, (0, 0, 800, 800)), (3021, (0, 0, 800, 800)),
         (3722, (280, 900, 1080, 1700)), (3732, (280, 900, 1080, 1700)), (3737, (280, 1100, 1080, 1900)),
         (3846, (150, 850, 950, 1650)), (3852, (150, 850, 950, 1650)), (3908, (250, 400, 1050, 1200)),
         (3912, (250, 400, 1050, 1200)), (4100, (300, 700, 1080, 1480))]
TW = 108
rows = []
for a, b, name in RANGES:
    fr = list(range(a, b, 4))
    W = TW * len(fr); H = int(TW * 1920 / 1080)
    im = Image.new("RGB", (max(W, 400), 2 * H + 40), "white"); d = ImageDraw.Draw(im)
    d.text((4, 2), f"{name}  r14m [{a},{b})  top r14m, bottom n10 (every 4th frame)", fill="black")
    for i, f in enumerate(fr):
        for j, src in enumerate((M, X)):
            try:
                t = Image.open(f"{src}/f{f:04d}.png").convert("RGB").resize((TW, H))
            except FileNotFoundError:
                continue
            im.paste(t, (i * TW, 20 + j * (H + 4)))
        d.text((i * TW + 2, 20 + 2 * H + 6), str(f), fill="black")
    rows.append(im)
cs = 400
crow = Image.new("RGB", (cs * 7, ((len(CROPS) + 6) // 7) * (cs + 16)), "white"); d = ImageDraw.Draw(crow)
for i, (f, box) in enumerate(CROPS):
    t = Image.open(f"{X}/f{f:04d}.png").convert("RGB").crop(box).resize((cs, cs))
    x, y = (i % 7) * cs, (i // 7) * (cs + 16)
    crow.paste(t, (x, y + 16)); d.text((x + 3, y + 2), f"n10 {f} full-size crop", fill="black")
rows.append(crow)
W = max(r.width for r in rows); H = sum(r.height for r in rows)
out = Image.new("RGB", (W, H), "white"); y = 0
for r in rows:
    out.paste(r, (0, y)); y += r.height
out.save(OUT); print(OUT, out.size)
