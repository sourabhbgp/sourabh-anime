#!/usr/bin/env python3
"""run_patches.py SPECMODULE [ids...]: patch every finished Codex edit listed in the spec (skip missing)."""
import importlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import comp
EP = Path(__file__).resolve().parents[2]
WK = EP / "step2/day-work"
S = importlib.import_module(sys.argv[1]).S
ids = sys.argv[2:] or list(S)
for i in ids:
    plate, crop, zone, ex = S[i]
    src = WK / i[:2] / f"{i}.png"
    if not src.exists():
        continue
    comp.patch(str(EP / plate), str(src), str(WK / i[:2] / f"p-{i}.png"), zone, crop, ex.get("thr", 22),
               ex.get("whole", False), ex.get("grow", 4), ex.get("ell", False))
