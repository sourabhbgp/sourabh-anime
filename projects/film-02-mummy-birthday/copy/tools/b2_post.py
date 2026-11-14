#!/usr/bin/env python3
"""b2 post-patch: after `python3 tools/to_wide.py hook-c b-s5`, rewrite the baked screen quads and spoon rig poses
that the placement alone cannot move. Source of the numbers: b2work/b2_build.py -> b2work/patches.json. Idempotent."""
import json, pathlib, sys
copy = pathlib.Path(__file__).resolve().parent.parent
P = json.load(open(copy / 'b2work/patches.json'))
for sid, pairs in P.items():
    f = copy / f'video/wide/{sid}.html'; t = f.read_text(); n = 0
    for old, new in pairs:
        if old in t: t = t.replace(old, new); n += 1
        elif new not in t: print(f'  [{sid}] NOT FOUND: {old[:70]}')
    f.write_text(t); print(f'{sid}: {n} patches applied')
