"""Register N5h, N5i, N5j onto N5g (S5 v2) (whole-frame scale + shift; the door and its gap, the light strip and Beta in the
foreground masked out) so the room holds still across S5's cuts (one camera). Writes register_s5v2.json.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/register_s5.py
"""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import panels_v113 as PN  # noqa: E402
import register_v112 as R  # noqa: E402

R.PN = PN
if __name__ == "__main__":
    mask = [(0.42, 0.15, 0.80, 0.80), (0.45, 0.62, 1.0, 1.0)]
    out = {"N5g": [1.0, 0.0, 0.0]}
    for n in ("N5h", "N5i", "N5j"):
        out[n] = R.register(n, "N5g", mask)
    (H / "register_s5v2.json").write_text(json.dumps(out, indent=1))
