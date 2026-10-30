"""Contact sheet of the v5 lightning section, straight from the renderer (no video needed): every strike frame,
dark frames between strikes and the start of the push-back, each labelled with frame number, plate and light level.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/lightning_sheet.py
Writes out/lightning-sheet.png.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cues  # noqa: E402
import render_hook as R  # noqa: E402

segs, _ = cues.timeline()
c = next(s for s in segs if s["kind"] == "hook")["cues"]
F = lambda t: round(t * R.FPS)  # noqa: E731
frames = [0, 1]
for cue, pat in (("s1", cues.FAR), ("s2", cues.MID), ("s3", cues.CLOSE)):
    frames += list(range(F(c[cue]), F(c[cue]) + len(pat) + 1))
    frames.append(F(c[cue]) + len(pat) + 8)  # deep in the dark after the strike
frames += [F(c["push"]) + i for i in (3, 9, 17)]
frames = sorted(set(frames))
TW, TH, COLS = 216, 384, 10
rows = (len(frames) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS * TW, rows * (TH + 18)), (40, 40, 40))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(frames):
    t = f / R.FPS
    img = R.finish(R.compose_hook(c, t, f), f)
    plate, lvl = R.strike_at(c, t)
    luma = float(np.asarray(Image.fromarray(img).convert("L")).mean())
    x, y = (i % COLS) * TW, (i // COLS) * (TH + 18)
    sheet.paste(Image.fromarray(img).resize((TW, TH)), (x, y + 18))
    d.text((x + 3, y + 3), f"f{f} {plate} {lvl:.2f} L{luma:.0f}", fill=(255, 255, 120))
out = R.P / "out/lightning-sheet.png"
sheet.save(out)
print(out, len(frames), "frames")
