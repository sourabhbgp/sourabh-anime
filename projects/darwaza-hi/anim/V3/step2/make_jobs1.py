"""Codex batch 1 for builder2 (S1 SLOW 1 wave + taxi plate, S2 in-betweens and mouth sheets). Writes jobs-b1.json.
Run: python3 make_jobs1.py ; then from the repo root: python3 scripts/codex_image.py --jobs projects/darwaza-hi/anim/V3/step2/jobs-b1.json"""
import json
A = "projects/darwaza-hi/anim/V3/step2/"
S1W = "projects/darwaza-hi/anim/S1/"
MUM1 = ("She stays exactly the same woman: an Indian mother in her forties, black hair with a few grey strands in one long "
        "braid, small red bindi, pink saree with a maroon border and maroon blouse, thin gold bangles.")
MUM2 = ("She stays exactly the same woman: an Indian mother, black hair with grey streaks in one long braid, small red bindi, "
        "pink saree with a maroon border, maroon blouse, thin gold bangles, the same face and age as image 1.")
MUM3 = ("She stays exactly the same woman: an older Indian mother, black hair with grey streaks in one long braid, small red "
        "bindi, faded pink saree with a maroon border, a maroon woollen shawl over her shoulders, thin gold bangles, the "
        "same face and age as image 1.")
KEEP = ("Edit image 1 in place. Keep the whole picture identical: the same framing and size, every object and person, the "
        "room, the light, the anime style and line quality of image 1. Do not move, zoom, crop or mirror anything. ")
END = " Hands have five fingers, natural size. Eyes open. No motion lines, no text, no numbers, no tears."


def edit(id_, out, refs, change, who=""):
    return {"id": id_, "aspect": "9:16", "out": A + out, "refs": refs, "prompt": KEEP + "Change ONLY this: " + change + " " + who + END}


def mouths(id_, who, line, mood, extra=""):
    return {"id": f"{id_}-mouths", "aspect": "1:1", "out": A + f"S2/lipsync/{id_}/mouths-grid.png",
            "refs": [A + f"S2/lipsync/{id_}/face-1024.png"],
            "prompt": ("Lip-sync mouth sheet for this exact face. Make ONE image: a 2x2 grid of four copies of this attached "
                       "face crop, same size, same framing, separated by thin pure white gutters. Copy the picture EXACTLY in "
                       "every cell: the same head position and angle, the same eyes, eyebrows, hair strands, nose, ears, skin "
                       "colour, the background, the light, the same anime cel style, do not simplify, do not "
                       "move or resize anything. ONLY the lips and the jaw change." + extra + f" {who}, {mood}, saying in "
                       f"Hindi: '{line}'. Cell 1 (top left): lips CLOSED, one clean lip line, no teeth. "
                       "Cell 2 (top right): lips slightly parted, a thin dark gap, a hint of upper teeth. Cell 3 (bottom "
                       "left): an open 'aa' sound, mouth clearly open, jaw lowered, upper teeth visible, tongue low, about as "
                       "open as the original. Cell 4 (bottom right): a rounded 'o' sound, lips pushed forward into a round "
                       "opening, narrower than cell 3. Clearly different shapes. No tears. No text, no labels, no numbers.")}


M07B = S1W + "work/m07b-crop.png"
M07C = S1W + "work/m07c-crop.png"
W = A + "S2/work/"
jobs = [
    # ---- S1-07: SLOW 1, her wave (edits of the 07b crop: only her raised right arm and hand change)
    edit("S1-wv1", "S1/edits/wv1.png", [M07B],
         "the woman in the doorway waves: her raised right hand (on the picture right) swings OUTWARD, the forearm tilted "
         "about 25 degrees further toward the picture right than in image 1, palm open facing us, fingers spread. Her face, "
         "her laughing mouth, her closed eyes, the other hand on the door frame, her saree and everything else exactly as image 1.", MUM1),
    edit("S1-wv2", "S1/edits/wv2.png", [M07B],
         "the woman in the doorway waves: her raised right hand (on the picture right) swings INWARD, the forearm now upright "
         "or tilted slightly toward her head, the open hand straight above her right shoulder, palm facing us, the hand never "
         "in front of her face. Her face, her laughing mouth, her closed eyes, the other hand on the door frame, her saree "
         "and everything else exactly as image 1.", MUM1),
    edit("S1-wv3", "S1/edits/wv3.png", [M07B, S1W + "walk/Mbc.png"],
         "the woman in the doorway is slowing her wave: her right hand (on the picture right) is LOWER, at the height of her "
         "ear, a little away from her head (never in front of her face), palm open facing us, forearm upright, elbow down; "
         "halfway between image 1 and image 2. Her face, mouth and eyes, the other hand on the door frame, her saree and "
         "everything else exactly as image 1.", MUM1),
    edit("S1-hang", "S1/edits/hang.png", [S1W + "walk/Mbc.png"],
         "only her face: her smile fades into a quiet, wistful look: lips closed in a soft line with the corners barely up, "
         "eyes OPEN with dark irises, looking toward the picture right (where the car drives away), brows lifted a little in "
         "the middle. Her raised hand, her body, the door and everything else exactly as image 1.", MUM1),
    {"id": "S1-07c-nocar", "aspect": "9:16", "out": A + "S1/edits/07c-nocar.png", "refs": [A + "S1/work/S1-07c.png"],
     "prompt": KEEP + "Change ONLY this: remove the small white taxi car completely. Where it stood, continue what is behind "
                      "it: the road, the kerb, the low wall, the hedge and plants and the house wall, in the same style and "
                      "evening light. The woman in the doorway, the gate, the tree and everything else exactly as image 1. "
                      "No car anywhere. No text, no numbers."},
    # ---- S2-03: the bell jump and rise, then the head back to the front
    edit("S2-03-r1", "S2/edits/r1.png", [W + "S2-03a.png"],
         "the bell has just made her jump: she is LOWER, still seated, her whole body about 10 percent lower in the frame, "
         "her shoulders lifted in a startled jerk, her left hand flat on the table edge, her head snapped toward the door at "
         "the picture right, eyes wide, brows up, mouth slightly open, the phone still at her ear. The room, the door, the "
         "photo, the plant and the table exactly as image 1.", MUM2),
    edit("S2-03-r2", "S2/edits/r2.png", [W + "S2-03a.png"],
         "she is pushing herself up from the chair: her whole body about 5 percent lower in the frame than in image 1, "
         "leaning forward, her left hand pressing on the table edge, her head turned to the door at the picture right, eyes "
         "wide, the phone at her ear. The room, the door, the photo, the plant and the table exactly as image 1.", MUM2),
    edit("S2-03-t1", "S2/edits/t1.png", [W + "S2-03b.png", W + "S2-03a.png"],
         "her head and eyes halfway between image 2 and image 1: her head turned partway back from the door toward the front, "
         "her eyes coming down from the door, her expression between alert surprise and an amused little smile, lips slightly "
         "apart. Her body, the phone at her ear, the room and the table exactly as image 1.", MUM2),
    mouths("m03b", "She is a mother laughing softly at herself on the phone", "Ghanti baji toh laga... tum aa gaye.",
           "amused, a little embarrassed, warm", " Her eyes stay OPEN exactly as in the original."),
    # ---- S2-04: the box from the courier to the hug (edits of the C204 crop)
    edit("S2-04-h1", "S2/edits/h1.png", [W + "S2-04a-C204.png"],
         "the courier has let go: his hands and his navy sleeve are GONE from the picture; the doorway behind shows the gate, "
         "the path and the plants where his arm was. She holds the parcel box alone with both hands at the same place, a soft "
         "happy smile. Everything else exactly as image 1.", MUM2),
    edit("S2-04-h2", "S2/edits/h2.png", [W + "S2-04a-C204.png", W + "S2-04b-C204.png"],
         "halfway between image 1 and image 2: no courier, his hands and sleeve are gone (the doorway shows the gate and plants); "
         "she draws the parcel box in toward her chest with both hands, the box closer to her body and a little higher, elbows "
         "bending, her head tilting down toward it with a tender smile, eyes open. Her feet, her saree hem, the door and the "
         "room exactly as image 1.", MUM2),
    # ---- S2-07: the thermometer turned face down
    edit("S2-07-th1", "S2/edits/th1.png", [W + "S2-07a.png", W + "S2-07b.png"],
         "her hand turns the digital thermometer over: the thermometer is seen almost edge-on, its display turning away from "
         "us toward the table, held between her thumb and fingers a little above the table, the hand rotating toward the pose of "
         "image 2. The glass, the tablet strip, her shawl, her braid and the table exactly as image 1.", MUM3),
    edit("S2-07-th2", "S2/edits/th2.png", [W + "S2-07b.png", W + "S2-07a.png"],
         "the thermometer is not yet on the table: it is face down a finger-width ABOVE the table surface, her hand lowering "
         "it, fingers on top of it as in image 1, the wrist a little higher. The glass, the tablet strip, her shawl, her braid "
         "and the table exactly as image 1.", MUM3),
    # ---- S2-08: her line, the smile going, bell 4, the slow rise
    mouths("m08a", "She is a tired, unwell mother hiding it, smiling on the phone to her son",
           "Bilkul theek hoon, beta. Abhi so ke uthi thi.", "a brave, gentle smile", " Her eyes stay OPEN exactly as in the original."),
    edit("S2-08-f1", "S2/edits/f1.png", [W + "S2-08b.png", W + "S2-08a.png"],
         "only her face: halfway between image 2 and image 1: her smile is fading, lips closed with the corners only slightly "
         "up, eyes open and lowering. Her head position, the phone at her ear, her hands, the room and the table exactly as image 1.", MUM3),
    edit("S2-08-t1", "S2/edits/t1b.png", [W + "S2-08b.png", W + "S2-08c.png"],
         "halfway between image 1 and image 2: the doorbell has rung; her head turns toward the door at the picture right, eyes "
         "widening, brows up, the phone coming down from her ear to the height of her chin, her shoulders starting to lift. "
         "The room, the table, the glass, the tablet strip and the thermometer exactly as image 1.", MUM3),
    edit("S2-08-u1", "S2/edits/u1.png", [W + "S2-08c.png"],
         "she rises slowly from the chair, unwell: her whole body about 4 percent higher in the frame, leaning toward the door "
         "at the picture right, her left hand pushing on the table, the phone held at her chest, her face toward the door, "
         "hopeful and worried. The room, the table, the glass, the tablet strip and the thermometer exactly as image 1.", MUM3),
    edit("S2-08-u2", "S2/edits/u2.png", [W + "S2-08c.png"],
         "she rises slowly from the chair, unwell: her whole body about 9 percent higher in the frame, almost standing, leaning "
         "toward the door at the picture right, her left hand still on the table, the phone held at her chest, her face toward "
         "the door. The room, the table, the glass, the tablet strip and the thermometer exactly as image 1.", MUM3),
    # ---- S2-01: she draws his plate back (edits of the C201 crop)
    edit("S2-01-p1", "S2/edits/p1.png", [W + "S2-01a-C201.png"],
         "her left hand (on the picture left) lifts off the table and reaches forward across the table toward the empty steel "
         "plate near the bottom of the picture, her fingers almost at its rim. Her laughing face, the phone at her ear, the "
         "plates, glasses, doily, chair and sweater exactly as image 1.", MUM2),
    edit("S2-01-p2", "S2/edits/p2.png", [W + "S2-01a-C201.png", W + "S2-01b-C201.png"],
         "her left hand holds the rim of the empty steel plate near the bottom of the picture (the one with the small bowl) and "
         "has slid it about a third of the way up the table toward her and to the right, toward where it sits in image 2; her "
         "face turning softer, a smaller smile. Her own food plate, the glasses, the doily, the chair and the sweater exactly as image 1.", MUM2),
    edit("S2-01-p3", "S2/edits/p3.png", [W + "S2-01b-C201.png", W + "S2-01a-C201.png"],
         "the empty steel plate on the right (with the small bowl) is further from her: lower on the table, about a third of the "
         "way back toward the near edge where it sits in image 2, her left hand still holding its rim, her arm more stretched. "
         "Her face, the phone at her ear, her food plate, the glasses, the doily, the chair and the sweater exactly as image 1.", MUM2),
    # ---- S2-09: the box from the mat onto the stack (edits of the C209 crop), an older unwell woman, slow
    edit("S2-09-q1", "S2/edits/q1.png", [W + "S2-09a-C209.png"],
         "she lets go of the door and bends slowly down toward the parcel box on the doormat to her right, both hands reaching "
         "for it, her back bent like an older woman, still in the doorway, seen from behind as in image 1. The door, the mat, "
         "the stack of boxes and the room exactly as image 1.", MUM3),
    edit("S2-09-q2", "S2/edits/q2.png", [W + "S2-09a-C209.png", W + "S2-09b-C209.png"],
         "she has lifted the parcel box off the mat and holds it at her waist with both hands, standing up again, turning "
         "toward the stack of boxes on the right; the doormat is now EMPTY. Seen from behind and the side. The door, the stack "
         "and the room exactly as image 1.", MUM3),
    edit("S2-09-q2b", "S2/edits/q2b.png", [W + "S2-09a-C209.png", W + "S2-09b-C209.png"],
         "she takes a slow step toward the stack of boxes: she is now halfway between the doorway and the stack, holding the "
         "parcel box at her waist with both hands, seen from the side and behind; the doormat is EMPTY. The door, the stack "
         "and the room exactly as image 1.", MUM3),
    edit("S2-09-q3", "S2/edits/q3.png", [W + "S2-09b-C209.png", W + "S2-09a-C209.png"],
         "she is not yet at the stack: one small step to the LEFT of where she stands in image 1, holding the parcel box at "
         "her chest with both hands, about to place it; the top box of the stack (the one her hand rests on in image 1) is "
         "NOT there yet, it is the box in her hands. The door, the mat, the rest of the stack and the room exactly as image 1.", MUM3),
    edit("S2-09-q4", "S2/edits/q4.png", [W + "S2-09b-C209.png"],
         "her hands are lifting the top parcel box onto the stack: the box is held a hand-width ABOVE its place on the stack, "
         "both her hands on it, not yet set down. Her body, the door, the mat, the rest of the stack and the room exactly as image 1.", MUM3),
]
json.dump({"jobs": jobs}, open("jobs-b1.json", "w"), indent=1)
print(len(jobs), "jobs")
