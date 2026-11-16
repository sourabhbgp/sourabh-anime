import sys, time
sys.argv = ["x"] + sys.argv[1:]
sys.path.insert(0, "/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim/S1/motion")
import numpy as np
from PIL import Image, ImageDraw
import build_motion_v1 as B
names = sys.argv[1:] or B.PLATES
tiles = []
for n in names:
    t0 = time.time()
    c = B.cfg(n)
    p = c["plate"] / 255.0
    o = p * 0.5
    if c.get("leaf_mask") is not None:
        lm = c["leaf_mask"][..., None]
        o = o * (1 - 0.6 * lm) + np.array([0, 1, 0]) * 0.6 * lm
        lv = c["leaves"][0][0]
        wimg = np.zeros(p.shape[:2]); wimg[lv.ys, lv.xs] = lv.w
        o[..., 2] = np.maximum(o[..., 2], wimg * 0.9)
    if c["ground"] is not None:
        o[..., 2] = np.maximum(o[..., 2], c["ground"].mask * 0.5)
    m = c["mattes"].get("far")
    if m is not None:
        o[..., 0] = np.maximum(o[..., 0], m * 0.6)
    if c["keep"] is not None:
        o[..., 0] = np.maximum(o[..., 0], c["keep"]); o[..., 1] = np.maximum(o[..., 1], c["keep"])
    for f in c["flutters"]:
        o[..., 1] = np.maximum(o[..., 1], f.alpha * 0.8); o[..., 0] = np.maximum(o[..., 0], f.alpha * 0.8)
    im = Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    if c["drips"] is not None:
        for x, y, *_ in c["drips"].em:
            d.ellipse([x - 8, y - 8, x + 8, y + 8], outline=(255, 255, 255), width=3)
    d.text((10, 10), n, fill=(255, 255, 0))
    tiles.append(im.resize((314, 557)))
    print(n, round(time.time() - t0, 1), "s", "leaf px", int((c.get("leaf_mask") if c.get("leaf_mask") is not None else np.zeros(1)).sum()))
cols = 7
sh = Image.new("RGB", (cols * 314, ((len(tiles) + cols - 1) // cols) * 557))
for i, t in enumerate(tiles):
    sh.paste(t, ((i % cols) * 314, (i // cols) * 557))
sh.save("/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim/S1/motion/work/v1/debug.png")
