import json, sys
sys.path.insert(0, ".")
from common import *
L = P + "art/r14/s10a/in/"
O = P + "art/r14/s10a/raw/"
jobs = [
 {"id": "S10-04", "refs": [REF, L + "S10-04-layout.png"], "out": O + "S10-04.png", "prompt":
  "Draw image 2's shot with the old woman of image 1 in it. " + LAYOUT("the hall, the white plastic chair, the small wooden stool with the framed boy's photo, steel glass and two pill strips, the old keypad phone on her lap, the window at dusk") +
  "POSE: she is HALF RISING from the plastic chair, leaning forward, weight coming off the seat: her RIGHT hand (picture left) presses down on the chair's arm; her LEFT hand (picture right) is NOT on the chair: it is at her chest, its bony fingers twisting the loose edge of the pallu. Head turned to picture left, toward the hall door, tilted a little too far. FACE: eyes wide open and bright, child-like, iris fully visible, looking at the hall door (picture left); a big bright innocent child-like smile with the lips closed, cheeks lifted, eyebrows lifted, the left brow a little higher; she thinks her little boy has come home. " +
  CHAR + LOOK + AGE + BRUISE("the picture-right side of her forehead in this shot, toward her visible left ear") + END},
 {"id": "S10-09a", "refs": [REF, L + "S10-09a-layout.png"], "out": O + "S10-09a.png", "prompt":
  "Draw image 2's shot with the old woman of image 1 in it: a head-and-shoulders close-up of her at her front door at dusk. " + LAYOUT("the door frame, the wall lamp at the top right, the dusk lane and arches behind") +
  "She has just opened the door expecting her little boy. Body turned a little to picture left; head tilted a little too far to one side, as one tilts to a small child. FACE: joy: eyes wide and bright, iris fully visible, looking DOWN and to picture left at about the height of a man's chest (where a small child's face would be), not up; a bright, sweet child-like smile, lips closed or barely parted, cheeks lifted, eyebrows lifted and a little uneven. One loose white strand falls across her forehead near the bruise but does not cover it. Her hands are not in the frame. " +
  CHAR + LOOK + AGE + BRUISE("the picture-right side of her forehead in this shot") + END},
 {"id": "S10-11a", "refs": [REF, L + "S10-11a-layout.png"], "out": O + "S10-11a.png", "prompt":
  "Draw image 2's shot with the old woman of image 1 in it: a wide two-shot at her open front door at dusk. " + LAYOUT("the open wooden door, the hall behind, the doorbell switch plate, the creeper, the steps, the tall grown man in the black coat and mustard scarf with his grey suitcase, his pose, face and hands") +
  "Keep the man EXACTLY as image 2, every pixel of him: do not redraw or move him. She stands in the doorway on picture left where she stands in image 2, the same size (head at the same place as the grey oval), feet on the same doorstep, in worn grey rubber slippers. She is turned three-quarter toward the man (picture right) but her eyes look PAST him, out to the lane beyond his shoulder, as if looking for someone else; head tilted a little too far; a bright child-like smile, lips closed, cheeks lifted. HANDS: her far hand (her LEFT) at her chest fiddling with the pallu edge between its fingers; her near hand (her RIGHT) resting loosely against her waist. A slight stoop. " +
  CHAR + LOOK + AGE + BRUISE("visible on her forehead even at this distance") + END},
 {"id": "S10-12a", "refs": [REF, L + "S10-12a-layout.png"], "out": O + "S10-12a.png", "prompt":
  "Draw image 2's shot with the old woman of image 1 in it: a head-and-shoulders close-up of her at her front door at dusk. " + LAYOUT("the door frame, the wall lamp at the top right, the dusk lane and arches behind") +
  "She gives a gentle playful scold, as to a little child, but not to the man in front of her: she scolds the doorbell. Head turned a little to picture left and tilted a little too far; her EYES look away to picture RIGHT, toward the door frame where the bell switch is, not at anyone; eyes open, iris fully visible, a little unfocused. FACE: a small fond smile with the lips CLOSED, eyebrows lifted and uneven, mock-stern. HAND: her RIGHT hand (picture left) raised in front of her chin with the index finger up loosely, the other fingers curled softly, the wrist soft and a little limp (as image 2's hand position), bony veined fingers; the pallu slipping off her shoulder. " +
  CHAR + LOOK + AGE + BRUISE("the picture-right side of her forehead in this shot") + END},
]
json.dump({"board": P + "board", "defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-keys.json", "w"), indent=1)
