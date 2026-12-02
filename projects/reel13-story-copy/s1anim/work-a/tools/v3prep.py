#!/usr/bin/env python3
"""Fix round 2 (v3): reference crops for the Codex jobs (shots 01, 03, 06)."""
import sys
from PIL import Image
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import comp
W = Path(__file__).resolve().parents[1]; BF = W.parents[1] / "board/frames"
P3 = str(BF / "S1-03a.png"); p = lambda n: str(W / "03/p" / f"{n}.png"); v = lambda n: str(W / "03/v2" / f"{n}.png")
V3 = W / "03/v3"
# 03: the hand-down drawing with the PLATE's mouth (no painted mouth): the face crop for the mouth set
comp.frame(P3, str(V3 / "d3-nomouth.png"), [p("hand-bit"), v("p-down3")])
comp.frame(P3, str(V3 / "up-nomouth.png"), [p("hand-bit")])
comp.frame(P3, str(V3 / "d1-nomouth.png"), [p("hand-bit"), v("p-down1")])
comp.frame(P3, str(V3 / "d2-nomouth.png"), [p("hand-bit"), v("p-down2")])
comp.crop(str(V3 / "d3-nomouth.png"), (330, 650, 590, 910), str(V3 / "face-crop.png"), 1024)
# 01: the approved bare child hand from 06 (style ref), the open clip and the food of 01b
Image.open(BF / "S1-06a.png").convert("RGB").crop((0, 300, 330, 900)).save(W / "01/v3/ref-hand06.png")
Image.open(BF / "S1-01b.png").convert("RGB").crop((0, 380, 941, 1250)).save(W / "01/v3/ref-01b-box.png")
print("ok")
