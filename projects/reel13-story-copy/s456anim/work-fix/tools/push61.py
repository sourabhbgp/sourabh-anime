"""Test frames for the 61 reframe: build.py's own render with MOVE['61'] patched (build.py itself untouched)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import build as B
from PIL import Image
OUT = Path(__file__).resolve().parents[1] / "chk"
z1, fx, fy = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
z0 = float(sys.argv[4]) if len(sys.argv) > 4 else z1 - 0.10
B.MOVE["61"] = (z0, z1, fx, fy, 6)
B.prep()
s = next(x for x in B.SHOTS if x["id"] == "61")
cells = []
for t in [31.0, 34.0, 37.0, 38.5, 41.0, 42.4]:
    f = B.render(s, t)
    f.save(OUT / f"p61-{z1}-{t}.png")
    cells.append(f.resize((270, 480), Image.LANCZOS))
sheet = Image.new("RGB", (270 * len(cells), 480))
for i, c in enumerate(cells):
    sheet.paste(c, (i * 270, 0))
sheet.save(OUT / f"p61-{z1}-phone.png")
