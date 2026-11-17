"""v5 #1 (walkcut, QA-v4 #1 + Sourabh 2026-11-17 ~23:55: the b > c jump "very off", c much bigger): the turn plate is
redrawn FROM S6-04b-v4's framing (Codex, refs b + the old c pose): the same hallway, camera and scale, his head in b's
place at b's size, only the turn pose and the warm open smile (raw/S6-04c-v5-t2.png, picked over t1: cleaner hands, the
body turned more). Its blink lids (raw/him64c5-lid*.png) are fitted and pasted with smile4's code, so b > c is a hard swap
inside one blink (b half, b closed | c closed, c half), as the a > b smile swap.
Run: .venv-parler/bin/python build_smile5.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "smile4"))
sys.path.insert(0, str(HERE.parent))
import build_smile4 as S4   # noqa: E402

PL = HERE / "raw" / "S6-04c-v5-t2.png"
a = np.asarray(Image.open(PL).convert("RGB"))
Image.fromarray(a).save(HERE / "S6-04c-v5.png")
for st in ("half", "closed"):
    crop, ed = S4.fitted(HERE / "him64c5.png", HERE / "raw" / f"him64c5-lid{st}.png")
    m = S4.mask(crop, ed, [(130, 74, 128, 34)], thr=12, grow=5)
    comp = S4.paste(crop, ed, m)
    S4.rgba(comp, m).save(HERE / "states" / f"him64c5-{st}.png")
    Image.fromarray(np.concatenate([crop, comp], 1).clip(0, 255).astype(np.uint8)).resize(
        (crop.shape[0] * 6, crop.shape[0] * 3), Image.LANCZOS).save(HERE / "work" / f"lids-him64c5-{st}.png")
    print("states/him64c5-%s.png mask px" % st, int((m > 0.5).sum()))
