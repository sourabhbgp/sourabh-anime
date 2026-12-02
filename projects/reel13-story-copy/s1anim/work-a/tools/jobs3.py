#!/usr/bin/env python3
"""Agent A batch 3: 06 sweep end (D2 v2), 01 extra lift in-betweens l0 and l35."""
import json
from pathlib import Path
W = Path(__file__).resolve().parents[1]
REL = "projects/reel13-story-copy/"; WR = REL + "s1anim/work-a/"
F = lambda n: REL + f"board/frames/S1-{n}.png"
KEEP = ("IN-PLACE EDIT of image 1, a frame from our anime film. Return the SAME picture: same framing and size, same "
        "camera, same line art, colours, light, texture, style and every object exactly where it is. Change ONLY this: {c} "
        "Everything else stays pixel-identical. Do not crop, zoom, shift, recolour or restyle anything. No text.")
jobs = []
jobs.append({"id": "06-s2", "aspect": "9:16", "out": WR + "06/06-s2.png", "refs": [F("06a")], "prompt": KEEP.format(c=
 "the boy's fingertips have just SCRAPED the black burnt crust off the top roti and pushed it aside to the LEFT: his "
 "hand has slid about 110 px to the left along the roti (index and middle fingertips still touching the roti surface, "
 "pressing, fingers a bit more bent, the same hand, skin and size, thumb hidden, no extra fingers; part of the hand now "
 "goes out of the left edge of the picture). A small heap of black charred crumbs and flakes now sits on the roti right "
 "against the box's LEFT wall in front of his fingertips, and the strip of roti his fingers passed over (about 120 px "
 "long, to the right of his fingertips) now shows lighter golden-brown roti with only a few dark specks. The roti "
 "itself does NOT move: same outline, same place, same cracks elsewhere. The box, the aloo, the lid, the cloth and the "
 "desk do not change.")})
for i, pos in {"01-l0": "lifted only about 2 cm: its front (lower) rim at about y 860 of the picture (it is at about y 905 "
                        "in image 2), a thin dark gap under it all round",
               "01-l35": "high: its front rim at about y 410, its back rim out of the top of the picture; the hands near "
                         "the top edge hold its sides, only the cuffs of the sleeves show"}.items():
    jobs.append({"id": i, "aspect": "9:16", "out": WR + f"01/{i}.png",
                 "refs": [WR + "01/01-clean.png", F("01a")],
                 "prompt": "IN-PLACE EDIT of image 1 (the open tiffin box on the desk, a frame from our anime film). "
                 "ADD the boy's two hands lifting the steel lid off the box: the lid, the hands and the grey frayed "
                 "sleeves look EXACTLY as in image 2 (same lid with its dent and rust spots, same size, flat and level, "
                 f"same skin, thumbs on top of the lid's side rims, fingers under the rims), but the lid is {pos}. The "
                 "arms come down from the top corners as in image 2. Keep everything of image 1 (open box, food, cloth, "
                 "desk, light) pixel-identical wherever the lid and hands do not cover it. Same camera, no text."})
json.dump({"jobs": jobs}, open(W / "jobs3.json", "w"), indent=1); print(len(jobs))
