#!/usr/bin/env python3
"""v6-end: square face crops (upscaled to 1254) sent to Codex for a clean-skin edit. Writes clean/in/<k>.png + clean/crops.json."""
import json
from PIL import Image
SRC = {  # face key: (source drawing, square crop on it)
    "FA": ("betrayal-test/v2/reg/FA.png", (120, 560, 500, 940)),
    "FA-happy": ("betrayal-test/v2/reg/FA-happy.png", (120, 560, 500, 940)),
    "FA-sad": ("betrayal-test/v2/reg/FA-sad.png", (120, 560, 500, 940)),
    "FC-down": ("betrayal-test/v2/reg/FC-down.png", (60, 620, 400, 960)),
    "FD-up": ("betrayal-test/v2/reg/FD-up.png", (170, 600, 700, 1130)),
    "S1-03Wr1": ("final/frames/S1-03Wr1.png", (280, 740, 640, 1100)),
    "S1-03r1": ("final/frames/S1-03r1.png", (190, 680, 770, 1260)),
    "S1-08r2": ("final/frames/S1-08r2.png", (150, 720, 770, 1340)),
}
json.dump(SRC, open("final/v6/end/clean/crops.json", "w"), indent=1)
for k, (p, b) in SRC.items():
    Image.open(p).convert("RGB").crop(b).resize((1254, 1254), Image.LANCZOS).save(f"final/v6/end/clean/in/{k}.png")
    print(k, Image.open(p).size)
