import json, sys
sys.path.insert(0, 'projects/chhota-sourabh/ep02-barber/board/jobs-src')
from blocks import *
only = sys.argv[1].split(",") if len(sys.argv) > 1 else None
J = []
def job(id, refs, prompt, note):
    if only and id not in only: return
    J.append({"id": id, "aspect": "9:16", "refs": refs, "prompt": prompt, "out": F + id + ".png", "note": note})
KEEP = ("Edit the first attached image. Keep the camera, the framing, the shop background, the light, the brush in the "
        "foreground, the chair, the boy's size and place, his hair, the cape and every cut-hair clipping on his face and "
        "cape exactly the same, and the same drawing style. Change only what follows. ")
A3 = F + "S1-03a.png"
job("S1-03b", [A3, C1], KEEP +
 "POSE: he is upright again, sitting straight up on the plank, no lean, shoulders a little raised. The barber's left "
 "hand: four fingertips resting on the top of his head. The barber's right hand still holds the long steel scissors OPEN, "
 "right beside the picture-right side of his head at ear height. FACE (timid fear): both irises slid to the UP-RIGHT "
 "corners of his eyes, looking at the open scissors beside his ear; eyes wide, upper lids high; brows up; lips rolled in "
 "and pressed. " + guards("dry") + NOTEXT,
 "S03 F5b: upright again, eyes flick up-right to the open scissors by his ear")
job("S1-03c", [A3, C1], KEEP +
 "POSE: he sits up very straight on purpose, chin tucked a little, shoulders squared under the cape, head facing straight "
 "to the camera, no lean. The barber's left hand: four fingertips on the top of his head. The barber's right hand holds "
 "the long steel scissors beside the picture-right side of his head, blades now closing on a spike of hair. FACE (longing "
 "held in): head facing straight front but both irises pushed hard into the DOWN-LEFT corners of the eyes, onto the "
 "brush in the foreground; brows up at the inner ends; lips pressed shut, small; shoulders stiff. "
 + guards("dry") + NOTEXT,
 "S03 F5: sits straight on purpose; only his eyes creep back down-left to the brush")
job("S1-07", [F + "S1-03c.png", P1, C3], KEEP.replace("the brush in the foreground, ", "") +
 "THE BRUSH: the barber's RIGHT hand comes down from the top right, his forearm reaching down past the boy, and has just "
 "set the neck brush back on the counter in its exact place at the bottom picture-left (same place and size as before, "
 "dome between 52 and 70 % from the top): his fingers and thumb still lightly round the red handle, just letting go. A few "
 "short black cut hairs are now caught in the white bristle tips. The scissors are not in his hand. The barber's LEFT "
 "hand: four fingertips on the boy's crown, kada and red thread on that wrist. THE BOY: upright, no lean. FACE (loss, "
 "small): both irises down and to the picture-left on the brush; inner ends of the brows rising and pinched; mouth shut, "
 "corners turning down; a small clump of clippings on his upper lip as before. " + BRUSH + BARBER + guards("dry") + NOTEXT,
 "S07 F12 small: the brush set back in its place bottom-left with a few hairs in its tips; his eyes on it")
A4 = F + "S1-04a.png"
job("S1-04b", [A4, C1],
 "Edit the first attached image. Keep the camera, the low angle, the framing, the shop background, the light, the boy's "
 "size and place, his hair, the cape and every cut-hair clipping on his face and cape exactly the same, and the same "
 "drawing style. Change: the barber's LEFT hand has lifted off the boy's head and is gone from the frame; nothing holds "
 "his head. The barber's RIGHT hand has carried the neck brush up and across to the picture-right of the boy's face, at "
 "his cheek height, about a hand's width from his cheek, bristles toward him (same brush, same size). HEAD: chin lifted "
 "about 15 degrees and his face turned about 10 degrees toward the picture-right, toward the brush; shoulders raised. "
 "FACE (trust, face offered): both eyes squeezed shut with small creases at the outer corners; nose scrunched; mouth a "
 "tight, small, CLOSED smile, lips pressed together and flat, corners up. The face a small boy makes when his mother "
 "comes at him with a wet towel. " + guards("dry") + NOTEXT,
 "S04 F7: left hand gone; chin up, eyes squeezed shut, nose scrunched, tight closed smile: face offered")
A5 = F + "S1-05a.png"
KEEP5 = ("Edit the first attached image. Keep the camera, the framing, the shop background, the light, the boy's size, "
         "place and head angle (chin lifted), his hair, the cape and every cut-hair clipping on his face and cape, the "
         "barber's left forearm in the same place with its kada, red thread and checked sleeve, and the same drawing "
         "style. Change only what follows. ")
job("S1-05b", [A5, C1], KEEP5 +
 "THE ARM: second stroke: the brush now presses on the barber's WRIST and the back of his hand, moving toward the "
 "knuckles; the whole forearm from the elbow to the kada is a CLEAN stripe of bare skin with no clippings; clippings "
 "remain only on the back of the hand ahead of the brush; a few clippings fall straight DOWN off the arm toward the "
 "bottom edge, nowhere near the boy. FACE (disbelief): BOTH his eyes now wide open, looking down to the picture-right at "
 "the clean arm, irises a little small with white above them; brows lifted and pulled together at the inner ends; mouth "
 "dropped open in a small loose oval, lower lip slack; chin still lifted. Eyes dry, no tears. " +
 guards("dry", mouth=False) + NOTEXT,
 "S05 F9: clean stripe elbow to wrist, brush at the wrist; both eyes wide, mouth dropped open")
job("S1-05c", [A5, C1], KEEP5 +
 "THE ARM: completely clean now, bare skin from the elbow to the fingers, no clippings on it. THE BRUSH: lifted off the "
 "arm, held up in the barber's right hand, rising toward the boy, at the height of the boy's chin and a little to the "
 "right of him, bristles toward him. FACE (hope again): his lips snapped shut again and pressed, one corner just starting "
 "to lift, no smile; both eyes open, turned as far as they go toward the brush; inner ends of the brows up. "
 + guards("dry") + NOTEXT,
 "S05 F10: arm clean, the brush rises toward him; lips snap shut, eyes on the bristles")
A8 = F + "S1-08a.png"
KEEP8 = ("Edit the first attached image. Keep EVERYTHING exactly the same: the camera, the framing, the background, the "
         "barber's left palm on the crown, the boy's head (facing front, tipped down about 5 degrees, not turned), his hair, "
         "the cape, every cut-hair clipping, the flat pressed mouth, the brows raised and pinched in the middle, the thin "
         "wet shine on the lower lash lines, and the drawing style. Change ONLY the eyes, as follows. ")
job("S1-08b", [A8, C1], KEEP8 +
 "Both irises in the far UP-RIGHT corners of the eyes, looking at someone tall standing beside him at the picture-right; "
 "the upper lids lowered to a flat straight line across the top of the irises: a flat, unimpressed side-eye; the irises "
 "and their highlights still clearly visible under the lids; brows still moderately raised and pinched in the middle, "
 "never lowered; the same flat pressed mouth. " + guards("glassy") + NOTEXT,
 "S08 F14: the flat side-eye up-right at the barber, head not turned")
job("S1-08c", [A8, C1], KEEP8 +
 "Eyes back down at his chest, upper lids a touch lower than before (about 55 %) but the irises and their highlights "
 "still clearly visible; nothing heavier: same flat mouth, same brows, same thin shine. " + guards("glassy") + NOTEXT,
 "S08 F15: eyes back down, as F13 (lids a touch lower)")
json.dump({"board": B, "jobs": J}, open(B + "/jobs-board-6-wave4.json", "w"), indent=1)
print([j["id"] for j in J])
EYEFIX = (" Keep EVERYTHING else exactly the same: the camera, framing, background, hands, brush, the head, hair, cape, every "
          "clipping, the mouth and the brows. Change ONLY where the pupils point: ")
J2 = []
J2.append({"id": "S1-01e", "aspect": "9:16", "refs": [F + "S1-01e.png"], "out": F + "S1-01e.png",
 "prompt": "Edit the attached image." + EYEFIX + "both irises move to the LOWER-LEFT corners of his eyes, toward the "
 "LEFT edge of the image (the side where his gold eye is): the gold eye's iris touches the lower outer corner of that "
 "eye, the brown eye's iris sits at the lower inner corner of its eye near the nose. Upper lids high, irises fully visible. "
 "He is looking at something low and off frame on the LEFT side of the image. " + guards("dry") + NOTEXT,
 "note": "S01 F4 v2: eyes now down-LEFT (v1 looked down-right)"})
J2.append({"id": "S1-04a", "aspect": "9:16", "refs": [F + "S1-04a.png"], "out": F + "S1-04a.png",
 "prompt": "Edit the attached image." + EYEFIX + "both irises move to the LOWER-LEFT of his eyes, toward the white brush "
 "in the lower-left corner of the image, so he is clearly staring at the brush; eyes wide open, big round highlights. Also "
 "lift both brows a little higher in surprise. The small closed smile stays. " + guards("dry", mouth=False) + NOTEXT,
 "note": "S04 F6 v3: eyes onto the brush at lower-left, brows higher"})
if only is None or "eyefix" in (only or []):
    J = [j for j in J] + J2
json.dump({"board": B, "jobs": J}, open(B + "/jobs-board-6-wave4.json", "w"), indent=1)
print([j["id"] for j in J])
if only and "fix03a" in only:
    J = [j for j in J]
    J.append({"id": "S1-03a", "aspect": "9:16", "refs": [F + "S1-03a.png"], "out": F + "S1-03a.png",
     "prompt": "Edit the attached image." + EYEFIX + "both irises move to the LOWER-LEFT corners of his eyes, toward the "
     "white brush in the lower-left corner of the image: the gold eye's iris touches the lower outer corner of that eye, the "
     "brown eye's iris sits at the lower inner corner near the nose; upper lids high, irises fully visible; inner ends of "
     "the brows softly up. Also: his lips rolled in and pressed shut into a short flat line (no smile). "
     + guards("dry") + NOTEXT,
     "note": "S03 F4 v3: eyes onto the brush at lower-left, lips sealed"})
    json.dump({"board": B, "jobs": J}, open(B + "/jobs-board-7-wave5.json", "w"), indent=1)
    print("wave5", [j["id"] for j in J])
if only and "wave6" in only:
    J = [j for j in J]
    J.append({"id": "S1-04b", "aspect": "9:16", "refs": [F + "S1-04b.png"], "out": F + "S1-04b.png",
     "prompt": "Edit the attached image. Keep everything exactly the same: the camera, the framing, the background, the "
     "boy's face, eyes shut, closed smile, hair, cape and every clipping, the brush and the hand holding it. Change ONLY the "
     "wrist of the hand that holds the red brush: remove the steel bangle and the red thread from that wrist completely; "
     "it is his RIGHT hand and its wrist is bare skin. No other bangle or thread anywhere in the picture. " + NOTEXT,
     "note": "S04 F7 v2: kada and red thread removed from the brush hand (right wrist bare)"})
    json.dump({"board": B, "jobs": J}, open(B + "/jobs-board-8-wave6.json", "w"), indent=1)
    print("wave6", [j["id"] for j in J])
