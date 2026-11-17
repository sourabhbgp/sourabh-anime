"""comp/D1..D7 -> frames/LS-D1..D7.png + frames/chart.json (the drop-in the v15 builder reads).
Also proves the lock: outside the union of the mattes every drawing is P599 bit for bit."""
import json
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent
(HERE / "frames").mkdir(exist_ok=True)
p599 = np.asarray(Image.open(HERE / "P599.png").convert("RGB"), np.int16)
swaps, proof = [], {}
for k in range(1, 8):
    im = Image.open(HERE / "comp" / f"D{k}.png").convert("RGB")
    im.save(HERE / "frames" / f"LS-D{k}.png")
    d = np.abs(np.asarray(im, np.int16) - p599).max(2)
    tp = HERE / "comp" / (f"touched-D{k}.png" if k < 7 else "matte-D7.png")
    t = np.asarray(Image.open(tp).convert("L")) > 0
    ys, xs = np.nonzero(t)
    proof[f"LS-D{k}"] = dict(max_diff_to_P599_outside_the_mattes=int(d[~t].max()), mattes_pct_of_frame=round(float(t.mean() * 100), 2),
                             mattes_bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())])
for i, k in enumerate(range(1, 8)):
    swaps.append(dict(frame=585 + 2 * i, time=round((585 + 2 * i) / 24, 4), image=f"LS-D{k}", hold_frames=2))
json.dump(dict(a="S2-16a", b="S2-16c (+ sobs, v14's)", clock="v11 frames at 24 fps (v12/v14 clock = frame - 64)",
               swaps=swaps, b_from=599, plate="P599.png = v14's picture on frame 599", proof=proof,
               note="hard swaps on twos; 30 fps takes the picture whose time span covers the frame (as v14)"),
          open(HERE / "frames" / "chart.json", "w"), indent=1)
print(json.dumps(proof, indent=1))
