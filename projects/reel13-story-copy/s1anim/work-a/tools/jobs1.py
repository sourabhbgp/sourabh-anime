#!/usr/bin/env python3
"""Agent A batch 1: crops + jobs1.json (clean plate 01, guide sheets 01/03/06, mouth + blink set 03)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import comp
W = Path(__file__).resolve().parents[1]
REL = "projects/reel13-story-copy/"
WR = REL + "s1anim/work-a/"
F = lambda n: REL + f"board/frames/S1-{n}.png"
BF = W.parents[1] / "board/frames"

KEEP = ("IN-PLACE EDIT of image 1, a frame from our anime film. Return the SAME picture: same framing and size, same "
        "camera, same line art, colours, light, texture, style and every object exactly where it is. Change ONLY this: {c} "
        "Everything else stays pixel-identical. Do not crop, zoom, shift, recolour or restyle anything. No text.")
CROPS = {"03-face": ("03a", (300, 600, 620, 920)), "03-bite": ("03a", (130, 520, 690, 1080))}
for n, (fr, box) in CROPS.items():
    comp.crop(str(BF / f"S1-{fr}.png"), box, str(W / n[:2] / f"in-{n}.png"))
cr = lambda n: WR + f"{n[:2]}/in-{n}.png"
jobs = []
def job(i, prompt, refs, aspect, keep=True):
    jobs.append({"id": i, "prompt": KEEP.format(c=prompt) if keep else prompt, "refs": refs, "aspect": aspect,
                 "out": WR + f"{i[:2]}/{i}.png"})

# 01 clean plate: no lid, no hands, no arms
job("01-clean", "REMOVE the lid and both of the boy's hands and both grey sleeves completely. The steel tiffin box is "
    "now OPEN: show its whole inside from this same high camera, filled like the visible front part: folded burnt "
    "rotis (black charred patches, cracked) on the left two thirds and yellow aloo sabzi cubes on the right third, "
    "same food style. Where the hands and sleeves were, show the dark wooden desk and the red-checked cloth continuing "
    "naturally. The box body, its two side latches, the cloth and the desk stay exactly where they are.",
    [F("01a")], "9:16")
# guides (motion only)
GUIDE = ("Make ONE image: a 4x4 sprite sheet, 16 equal 9:16 cells, read left to right, top to bottom, the frames of a "
         "short animation with a LOCKED camera identical to image 1 (same framing in every cell, same anime style). "
         "Cell 1 = image 1 exactly. {m} Only the moving parts move; the room, table and everything else stay still in "
         "every cell. No numbers, no text, thin white gaps between cells.")
job("01-guide", GUIDE.format(m="The boy's two hands lift the lid off the steel tiffin. Cells 2-3: his left thumb "
    "flicks the left side latch, the lid's left edge pops up a few mm. Cells 4-5: the right latch, the right edge pops "
    "up too. Cells 6-14: both hands, fingers on the lid's side rims, lift the lid straight up toward the camera and "
    "back toward the top of the frame, tilting its near edge up, revealing the burnt rotis and yellow aloo inside. "
    "Cells 15-16: the lid and hands have gone out of the top of the frame; the open box with food stays."),
    [F("01a")], "9:16", keep=False)
job("03-guide", GUIDE.replace("9:16", "square").format(m="The boy (about 11, eyes down) brings the burnt roti piece "
    "in his right hand up to his mouth, opens his mouth, bites a small piece off (lips close on it), the hand pulls the "
    "piece back down to where it started (now a small bite missing), then he chews with his mouth closed: jaw goes "
    "down and up twice, cheek a little full. His head, hair, eyes and shirt stay still."),
    [cr("03-bite")], "1:1", keep=False)
job("06-guide", GUIDE.format(m="The boy's fingers (four fingertips on the top burnt roti, as in image 1) push the "
    "burnt top roti aside to the left: cells 2-6 the fingertips press and slide it left about 4 cm, it slides with "
    "them, showing more of the roti under it; cells 7-10 the fingers lift a little and move back to the right onto the "
    "burnt edge again; cells 11-15 a second push slides it a further 3 cm left and a bit down; cell 16 the fingers rest. "
    "The box, aloo, cloth and desk stay still."), [F("06a")], "9:16", keep=False)
# 03 mouth set + blink on the face crop
BOY = "the boy's face (about 11, anime, looking down at his food, quiet)"
M = {
 "03-m-closed": "his mouth is CLOSED: lips gently together, a short soft mouth line with a hint of the lower lip, same place, "
                "at the normal width of his mouth. Calm, no smile, no frown.",
 "03-m-slight": "his mouth is a little OPEN: a small dark gap between the lips, about a third as tall as it is wide, upper lip "
                "line kept, same place.",
 "03-m-aa": "his mouth is OPEN WIDE as saying 'aa': a clearly open mouth about as tall as it is wide (about twice the size "
            "of the small mouth in image 1), dark inside, a hint of upper teeth and the tongue at the bottom, jaw lower. "
            "Must read clearly at phone size.",
 "03-m-o": "his lips make a ROUND 'o': a small round open mouth, rounded lips, a bit taller than wide, dark inside, clearly "
           "rounder than image 1.",
 "03-m-ee": "his mouth is open in a WIDE FLAT 'ee': stretched sideways, wider than image 1, upper and lower teeth showing "
            "with a thin dark gap, corners pulled to the sides.",
 "03-e-half": "his eyes are HALF CLOSED mid-blink: both upper lids come down to cover the top half of each iris (the "
              "gold iris on picture-left, the brown iris on picture-right keep their colours), lash lines curved; brows "
              "and mouth unchanged.",
 "03-e-closed": "his eyes are fully CLOSED in a blink: each eye is a soft downward-curved lash line in the same place and "
                "width, no iris visible; brows and mouth unchanged.",
}
for i, c in M.items():
    job(i, f"on {BOY} only: {c} Head, hair{"" if "-e-" in i else ", eyes (gold left iris, brown right iris)"}, "
        "skin and everything else unchanged.", [cr("03-face")], "1:1")
json.dump({"jobs": jobs}, open(W / "jobs1.json", "w"), indent=1)
print(len(jobs), "jobs")
