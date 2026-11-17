"""Lean-smooth: dump the plates of the move as v14 shows them (plate size 941x1672) and the v14 strip of the window.
  .venv-parler/bin/python lean-smooth/plates.py
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.argv = [sys.argv[0], "--fps", "24"]
import build_slideshow_v14 as V14
b = V14.b
out = HERE / "work" / "plates"
out.mkdir(parents=True, exist_ok=True)
by = b.SOBS_BY_FRAME()
print("sobs first frames", sorted(by)[:3], [by[k] for k in sorted(by)[:8]])
for n in ("S2-16a", "S2-16ab-lean-1", "S2-16b", "S2-16bc-lean-1", "S2-16bc-lean-2", "S2-16c"):
    im = b.plate(n)[0]
    im.save(out / f"{n}.png")
    print(n, im.size)
for f in (599, 600, 601, 602, 605, 610):
    v = b.variant("S2-16c", (f + 0.5) / 24)
    b.plate(v)[0].save(out / f"sobs-f{f}.png")
    print(f, v)
