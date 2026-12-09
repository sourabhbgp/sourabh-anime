"""Cover A plate: r14n frame at 92.4 s moved down 300 px, top band from Codex's outpaint (out-A-1.png, job.json).

The outpaint lines up with a plain resize (941x1672 -> 1080x1920, checked: mean error 6.5 over the room).
Left and centre: the ceiling blends over 60 px. Window side: the outpaint runs 55 px lower (the original's top rows
are motion-blurred there) and blends over 16 px so the curtain rod never doubles.
Run with a Python that has numpy:  ../../../../.venv-parler/bin/python make_plate_A.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
DOWN = 300
frame = Image.open(HERE / "frame-A.png").convert("RGB")
moved = Image.new("RGB", (1080, 1920), (128, 128, 128))
moved.paste(frame, (0, DOWN))
moved.save(HERE / "in-A-down300.png")
O = np.asarray(Image.open(HERE / "out-A-1.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)).astype(float)
I = np.asarray(moved).astype(float)
a = np.zeros((1920, 1080, 1))
a[:DOWN] = 1
for x in range(1080):
    t = min(max((x - 740) / 60, 0), 1)
    start = int(DOWN + t * 55)
    w = int(60 - t * 44)
    a[DOWN:start, x, 0] = 1
    a[start:start + w, x, 0] = np.linspace(1, 0, w)
Image.fromarray((O * a + I * (1 - a)).clip(0, 255).astype("uint8")).save(HERE / "composite-A.png")
print("wrote composite-A.png")
