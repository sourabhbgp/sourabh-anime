#!/usr/bin/env python3
"""Agent A batch 2: 01 latch pops + lift drawings, 03 bite drawings + mouth redos, 06 push 1."""
import json
from pathlib import Path
W = Path(__file__).resolve().parents[1]
REL = "projects/reel13-story-copy/"
WR = REL + "s1anim/work-a/"
F = lambda n: REL + f"board/frames/S1-{n}.png"
KEEP = ("IN-PLACE EDIT of image 1, a frame from our anime film. Return the SAME picture: same framing and size, same "
        "camera, same line art, colours, light, texture, style and every object exactly where it is. Change ONLY this: {c} "
        "Everything else stays pixel-identical. Do not crop, zoom, shift, recolour or restyle anything. No text.")
jobs = []
def job(i, c, refs, aspect):
    jobs.append({"id": i, "prompt": KEEP.format(c=c), "refs": refs, "aspect": aspect, "out": WR + f"{i[:2]}/{i}.png"})

# 01 latch pops (edits of the plate)
job("01-c1", "the steel lid's PICTURE-LEFT side has just popped loose from its latch: the lid's left rim sits about "
    "8 px higher than now, showing a thin dark gap between the lid and the box rim on the left side only (the right "
    "side still seated); the hand on picture-left has pressed its thumb down a little on the lid's rim. Hands keep five "
    "fingers, same skin, same grey sleeves.", [F("01a")], "9:16")
job("01-c2", "the steel lid has popped loose on BOTH sides: the whole lid sits about 8 px higher on its box, showing a "
    "thin dark gap between the lid and the box rim along the left, right and front edges; both hands hold the lid's side "
    "rims ready to lift, thumbs on top. Hands keep five fingers, same skin, same grey sleeves.", [F("01a")], "9:16")
# 01 lift drawings: image 1 = clean open box, image 2 = the plate (hands + lid look), image 3 = guide cell
LIFT = {
 "01-l1": (11, "lifted about 4 cm: its front (lower) rim is now at about y 790 of the picture (it was at about y 905 "
               "in image 2); a soft shadow under it falls on the food; the front part of the food shows under it"),
 "01-l2": (13, "lifted higher: its front rim at about y 640, its back rim near y 160; most of the burnt rotis and the "
               "aloo now show below it"),
 "01-l3": (14, "high: its front rim at about y 480, its back rim near the top of the picture; the whole open box with "
               "food shows below it"),
 "01-l4": (16, "almost gone out of the top of the picture: only its front rim and lower part show, front rim at about "
               "y 250; the hands at the top edge hold its sides, the sleeves out of frame"),
}
for i, (cell, pos) in LIFT.items():
    jobs.append({"id": i, "aspect": "9:16", "out": WR + f"01/{i}.png",
                 "refs": [WR + "01/01-clean.png", F("01a"), WR + f"01/cells/c{cell:02d}.png"],
                 "prompt": "IN-PLACE EDIT of image 1 (the open tiffin box on the desk, a frame from our anime film). "
                 "ADD the boy's two hands lifting the steel lid off the box: the lid, the hands and the grey frayed "
                 "sleeves look EXACTLY as in image 2 (same lid with its dent and rust spots, same size, flat and level, "
                 f"same skin, five fingers each, fingers on the lid's side rims, thumbs on top), but the lid is {pos}. "
                 "Image 3 is only a rough motion guide for the position. The arms come down from the top corners as in "
                 "image 2. Keep everything of image 1 (open box, food, cloth, desk, light) pixel-identical wherever the "
                 "lid and hands do not cover it. Same camera, same framing, no text."})
# 03 bite (crop of the head and hand) with the guide cell
BC = WR + "03/in-03-bite.png"
BITE = {
 "03-b1": (3, "his right hand has raised the burnt roti piece to his mouth: the piece's bitten edge touches his lips "
              "and his mouth is open around it (about as open as an 'aa')"),
 "03-b2": (5, "he is biting: his lips are closed on the edge of the burnt roti piece, the piece held at his mouth by his "
              "right hand, cheek slightly pushed out"),
 "03-b3": (8, "his right hand is back EXACTLY where it is in image 1 holding the piece, but the piece now has a small "
              "fresh bite missing from the edge nearest his mouth; his mouth is CLOSED (chewing), lips together, cheek a "
              "little full"),
}
for i, (cell, c) in BITE.items():
    jobs.append({"id": i, "aspect": "1:1", "out": WR + f"03/{i}.png", "refs": [BC, WR + f"03/cells/c{cell:02d}.png"],
                 "prompt": KEEP.format(c=f"ONLY his right hand with the burnt roti piece, and his mouth: {c}. Pose as "
                 "image 2 (a rough guide only). Hand keeps five fingers, same skin. His head, hair, eyes (gold iris on "
                 "picture-left, brown on picture-right, looking down), brows, shirt, bag strap and background stay "
                 "exactly as image 1.")})
# 03 mouth redos on the face crop
FC = WR + "03/in-03-face.png"
BOY = "the boy's face (about 11, anime, looking down at his food, quiet)"
M = {
 "03-m-o2": "his lips make a ROUND 'o': a round open mouth with rounded lips, about 1.5 times taller than the small "
            "mouth in image 1, dark inside, calm.",
 "03-m-ee2": "his mouth is open in a SOFT 'ee': a little wider than the mouth in image 1, a flat oval opening with a "
             "thin row of upper teeth only, calm and quiet, NOT a grimace, no clenched teeth, about half the size of a "
             "wide-open shout.",
 "03-m-slight2": "his mouth is slightly OPEN: a small dark oval gap between relaxed lips, clearly open but small "
                 "(as between words), calm.",
 "03-m-chew": "he is CHEWING with his mouth closed: lips together and pushed forward a little, the cheek beside the "
              "mouth slightly puffed out with food, the chin a touch lower. Calm.",
}
for i, c in M.items():
    job(i, f"on {BOY} only: {c} Head, hair, eyes (gold left iris, brown right iris), skin and everything else "
        "unchanged.", [FC], "1:1")
# 06 push 1 end
job("06-d2", "his hand has pushed the burnt top folded roti to the LEFT: the whole top roti slid about 50 px left and "
    "about 15 px down, still lying flat in the box, its curved right edge now at about x 540 (it is at about x 590 in "
    "image 1), so a wider strip of the second roti under it shows on its right; his hand moved left with it, the same "
    "four fingertips still pressing on the top roti (fingers slightly more bent from the push), same hand shape, skin "
    "and size, thumb hidden as in image 1, no extra fingers. The box, the aloo, the lid, the cloth and the desk do not "
    "change.", [F("06a"), WR + "06/cells/c04.png"], "9:16")
json.dump({"jobs": jobs}, open(W / "jobs2.json", "w"), indent=1)
print(len(jobs), "jobs")
