"""Register hook v11.3's SH set onto SH3 (whole-frame scale + shift; the wall right of the door, the slit and the
floor masked out, where the shadows and the light differ). Writes register_v113.json.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/register_v113.py
"""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import panels_v113 as PN  # noqa: E402
import register_v112 as R  # noqa: E402

R.PN = PN  # same method, the v11.3 loader
if __name__ == "__main__":
    mask = [(0.45, 0.05, 1.0, 0.85), (0.15, 0.6, 1.0, 1.0)]
    out = {"SH3": [1.0, 0.0, 0.0]}
    for n in ("SH1", "SH2", "SH4"):
        out[n] = R.register(n, "SH3", mask)
    (H / "register_v113.json").write_text(json.dumps(out, indent=1))
