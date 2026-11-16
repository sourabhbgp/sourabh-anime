"""Frame-by-frame check of every Scene 2 blink on the v10 builder (no video is rendered).

For each blink: every 24 fps frame from 3 before to 3 after, rendered WITHOUT and WITH the patch. Writes
work/strip-<n>-<plate>-<who>.jpg (the eye region of each frame at full size, in order) and prints, per frame, the
box of pixels that changed (must sit on the eyes) and the max change outside it.
Run with .venv-parler from anim/S2:  python ../blinks/S2/check_strips.py [--fps 30] [--builder build_slideshow_v10]
"""
import importlib, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
S2 = HERE.parents[1] / "S2"
sys.path.insert(0, str(S2))
sys.path.insert(0, str(HERE))
name = sys.argv[sys.argv.index("--builder") + 1] if "--builder" in sys.argv else "build_slideshow_v10"
B = importlib.import_module(name)
import s2_blinks as BL  # noqa: E402

orig = {k: B.__dict__[k] for k in ("variant", "plate")}
BL.install(B.__dict__)
patched = {k: B.__dict__[k] for k in ("variant", "plate")}
RF = B.RFPS


def render(t, which):
    B.__dict__.update(which)
    return B.frame(t)


(HERE / "work").mkdir(exist_ok=True)
for i, (p, who, f0, pat, why) in enumerate(BL.EVENTS):
    t0, t1 = (f0 - 3) / 24, (f0 + len(pat) + 3) / 24
    tiles, rows = [], []
    for n in range(int(np.floor(t0 * RF)), int(np.ceil(t1 * RF)) + 1):
        t = n / RF
        a = render(t, orig).astype(np.int16)
        b = render(t, patched)
        d = np.abs(b.astype(np.int16) - a).max(2)
        ys, xs = np.where(d > 2)
        if len(ys):
            bx = (xs.min(), ys.min(), xs.max(), ys.max())
            rows.append(f"  {t:7.3f} f24 {B.f24(t)} changed box {bx} max {d.max()}")
        else:
            bx = None
            rows.append(f"  {t:7.3f} f24 {B.f24(t)} no change")
        tiles.append((t, b, bx))
    boxes = [bx for _, _, bx in tiles if bx]
    if boxes:
        x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes)
        x1 = max(b[2] for b in boxes); y1 = max(b[3] for b in boxes)
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        hw = max(x1 - x0, 160) // 2 + 40
        hh = max(y1 - y0, 90) // 2 + 40
        crop = (max(cx - hw, 0), max(cy - hh, 0), min(cx + hw, B.W), min(cy + hh, B.H))
        ims = [Image.fromarray(b).crop(crop) for _, b, _ in tiles]
        w, h = ims[0].size
        k = min(1.0, 2400 / (w * len(ims)))
        sheet = Image.new("RGB", (round(w * k) * len(ims), round(h * k)))
        for j, im in enumerate(ims):
            sheet.paste(im.resize((round(w * k), round(h * k)), Image.LANCZOS), (j * round(w * k), 0))
        sheet.save(HERE / "work" / f"strip-{RF}-{i:02d}-{p}-{who}.jpg", quality=90)
    print(f"[{i}] {p} {who} f{f0} x{len(pat)}  {why}")
    print("\n".join(rows), flush=True)
