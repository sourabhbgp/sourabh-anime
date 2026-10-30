"""Register the SH set's room onto D1 (whole-frame scale + shift) so the shadows extracted from SH1/SH2 and SH4's hair
can be laid onto D1, the night's one drawing (v11.6). The door leaf (drawn turned further in SH), the gap, the floor
light and the shadow area are masked; the window, desk, chair, switch, door frame, ceiling and quilt count.
Writes register_v116.json: {"SH": [scale, tx, ty]} mapping SH px -> D1 px about the drawing's centre.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/register_v116.py
"""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import panels_v115 as PN  # noqa: E402
import register_v112 as R  # noqa: E402


class _PN:  # the unpadded, normalised drawings
    PW, PH = PN.PW, PN.PH

    @staticmethod
    def load(n):
        return PN._base(n)


R.PN = _PN
if __name__ == "__main__":
    mask = [(0.50, 0.17, 0.86, 0.80), (0.86, 0.05, 1.0, 0.70), (0.30, 0.74, 0.75, 1.0)]
    out = {"SH": R.register("SH3", "D1", mask)}
    (H / "register_v116.json").write_text(json.dumps(out, indent=1))
