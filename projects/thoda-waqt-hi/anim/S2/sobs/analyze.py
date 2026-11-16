"""Sobs pilot: what a raw model clip did. Per frame, how far each part moved against the PLATE (plate px, + = down),
the seam on the mask's soft edge, sharpness inside the mask, and a strip of the frames.
  python analyze.py raw/r1a-one.mp4   -> work/<clip>-motion.json, work/<clip>-strip.png"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import lib

path = sys.argv[1]
C = lib.Clip(lib.HERE / path)
n = len(C.frames)
rows = {k: [] for k in lib.PARTS}
for i in range(n):
    for k, box in lib.PARTS.items():
        dy, dx, cnt = lib.shift(C.gplate, C.gray[i], lib.box_crop(box))
        rows[k].append((round(dy, 2), round(dx, 2)))
ring = (C.m > 0.05) & (C.m < 0.6)
core = nd.binary_erosion(C.m > 0.95, iterations=12).astype(np.float32)
seam = [round(float(np.abs(f - C.pc).mean(2)[ring].mean()), 2) for f in C.frames]
lap = [round(lib.lap_energy(f, core), 2) for f in C.frames]
name = lib.Path(path).stem
res = dict(clip=name, frames=n, colour_gain=[round(g, 3) for g in C.gain], colour_offset=[round(o, 1) for o in C.off],
           unsharp_k=round(C.k, 2), frame0_vs_plate=round(C.err0, 2), sharpness_plate=round(lib.lap_energy(C.pc, core), 2),
           sharpness_frames_min_max=[min(lap), max(lap)], seam_max=max(seam), seam=seam,
           dy_dx_plate_px={k: v for k, v in rows.items()})
(lib.HERE / "work" / f"{name}-motion.json").write_text(json.dumps(res))
print(name, "frames", n, "unsharp", res["unsharp_k"], "f0 vs plate", res["frame0_vs_plate"], "sharp plate", res["sharpness_plate"],
      "frames", res["sharpness_frames_min_max"], "seam max", res["seam_max"])
for k, v in rows.items():
    dy = [a for a, _ in v]; dx = [b for _, b in v]
    print(f"{k:36s} dy min {min(dy):6.2f} max {max(dy):5.2f} | dx min {min(dx):6.2f} max {max(dx):5.2f} | dy: " + " ".join(f"{a:.1f}" for a in dy))
# strip: every 4th frame, the crop at half size
idx = list(range(0, n, 4))
th = [Image.fromarray(C.on_plate(i)[lib.Y0:lib.Y1, lib.X0:lib.X1].astype(np.uint8)).resize((406, 434), Image.LANCZOS) for i in idx]
strip = Image.new("RGB", (406 * len(th), 434))
for j, t in enumerate(th):
    ImageDraw.Draw(t).text((6, 4), f"f{idx[j]}", fill=(255, 80, 80)); strip.paste(t, (j * 406, 0))
strip.save(lib.HERE / "work" / f"{name}-strip.png")
